#include <Arduino.h>
#include <Wire.h>
#include <SPIFFS.h>
#include <math.h>
#include <stdio.h>
#include "rtrobot_tcs3448.h"
#include "buttons.h"
#include "oled.h"
#include "model_params.h"

static const uint8_t BTN_PINS[BTN_COUNT] = {35, 36, 37, 38, 39, 40};
#define OLED_SCK  17
#define OLED_MOSI 18
#define OLED_CS   4
#define OLED_DC   5
#define OLED_RES  6

static const char* CONFIG_PATH = "/CONFIG.CSV";
static const char* CSV_HEADER =
    "sample_id,ms,atime,astep,integration_ms,gain_idx,gain,f1,f2,fz,f3,f4,fy,f5,fxl,f6,f7,f8,nir,vis,sat,asat,dsat,als_valid,als_trig,frame_sat,vis2,vis3,astatus_raw,again_status";

static uint8_t mon_atime = 0;
static uint16_t mon_astep = 999;
static bool auto_exposure = true;
static const uint16_t CAP_ASTEP_OPTIONS[] = {999, 7025};
static const uint8_t CAP_ASTEP_COUNT =
    sizeof(CAP_ASTEP_OPTIONS) / sizeof(CAP_ASTEP_OPTIONS[0]);
static const float MAX_CAPTURE_MS = 8000.26f;
static const uint8_t GAIN_MAX = TCS3448_GAIN_X2048;
static const uint16_t MAX_LIST = 200;

struct CaptureStage {
    uint8_t gain;
    uint8_t atime;
    uint16_t astep;
};

static const CaptureStage CAPTURE_STAGES[] = {
    {0, 0, 999},     // S1  x0.5,  2.78 ms
    {2, 0, 999},     // S2  x2,    2.78 ms
    {4, 0, 999},     // S3  x8,    2.78 ms
    {6, 0, 999},     // S4  x32,   2.78 ms
    {2, 65, 999},    // S5  x2,    183.48 ms
    {4, 65, 999},    // S6  x8,    183.48 ms
    {6, 65, 999},    // S7  x32,   183.48 ms
    {8, 65, 999},    // S8  x128,  183.48 ms
    {10, 65, 999},   // S9  x512,  183.48 ms
    {11, 131, 999},  // S10 x1024, 366.96 ms
    {11, 74, 7025},  // S11 x1024, 1464.75 ms
    {11, 255, 7025},  // S12 x1024, 5000.26 ms
    {11, 255, 11240}, // S13 x1024, 8000.00 ms
    {12, 255, 7025},  // S14 x2048, 5000.26 ms
    {12, 255, 11240}, // S15 x2048, 8000.00 ms
};
static const uint8_t CAPTURE_STAGE_COUNT =
    sizeof(CAPTURE_STAGES) / sizeof(CAPTURE_STAGES[0]);

RTrobot_TCS3448 tcs;
rtrobot_tcs3448_dev_t dev = {0};
rtrobot_tcs3448_data_t data = {0};

static uint8_t mon_gain = 0;
static uint8_t cap_stage = CAPTURE_STAGE_COUNT - 1;
static uint8_t cap_gain = CAPTURE_STAGES[CAPTURE_STAGE_COUNT - 1].gain;
static uint8_t cap_atime = CAPTURE_STAGES[CAPTURE_STAGE_COUNT - 1].atime;
static uint16_t cap_astep = CAPTURE_STAGES[CAPTURE_STAGE_COUNT - 1].astep;
static uint8_t stage_candidate = CAPTURE_STAGE_COUNT - 1;
static uint8_t stage_candidate_count = 0;

static bool sensor_ok = false;
static bool page_b = false;
enum PageBView { PB_LIST, PB_DETAIL, PB_PCA, PB_RIDGE, PB_MLP };
static PageBView pb_view = PB_LIST;
static float inference_curve[100];
static bool inference_ok = false;
static uint32_t inference_sample = 0;
static uint8_t inference_model = 0;
static uint16_t inference_peak_nm = 0;
static bool capture_active = false;
static bool busy = false;

static uint8_t capture_attempt = 0;
static uint32_t capture_t0 = 0;
static uint32_t capture_ready_ms = 0;
static uint32_t capture_frame_seq = 0;
static uint32_t capture_estimate_ms = 0;
static uint32_t sensor_ready_ms = 0;

static uint16_t stream_remaining = 0;
static uint32_t frame_seq = 0;
static uint16_t last_ch[13] = {0};
static uint8_t last_sat = 0;
static uint8_t last_asat = 0;
static uint8_t last_dsat = 0;
static uint8_t last_valid = 0;
static uint8_t last_als_trig = 0;
static uint8_t last_frame_sat = 0;
static uint16_t last_vis2 = 0;
static uint16_t last_vis3 = 0;
static uint8_t last_astatus_raw = 0;
static uint8_t last_again_status = 0;
static uint8_t last_store_sat = 0;

static uint16_t mon_peak = 0;
static uint32_t mon_fullscale = 1;
static uint8_t mon_frame_count = 0;
static uint16_t cap_target_peak = 0;
static uint32_t cap_target_fullscale = 1;

static uint32_t sample_count = 0;
static uint32_t next_id = 1;
static uint32_t sample_ids[MAX_LIST];
static uint16_t cursor_idx = 0;
static uint8_t prev_buttons = 0;
static String cmd;

static char flash_msg[32] = "";
static uint32_t flash_t0 = 0;
static char status_msg[20] = "MON";
static uint32_t status_t0 = 0;

static void drawPageA(U8G2& u);
static void drawPageB(U8G2& u);

static float gainMultiplier(uint8_t g) {
    static const float values[] = {0.5f, 1.0f, 2.0f, 4.0f, 8.0f, 16.0f, 32.0f,
                                   64.0f, 128.0f, 256.0f, 512.0f, 1024.0f, 2048.0f};
    return g <= TCS3448_GAIN_X2048 ? values[g] : 1.0f;
}

static const char* gainLabel(uint8_t g) {
    static const char* labels[] = {"x0.5", "x1", "x2", "x4", "x8", "x16", "x32",
                                   "x64", "x128", "x256", "x512", "x1024", "x2048"};
    return g <= TCS3448_GAIN_X2048 ? labels[g] : "?";
}

static uint32_t fullscaleFor(uint8_t a, uint16_t s) {
    uint32_t f = (uint32_t)(a + 1) * (uint32_t)(s + 1);
    return f > 65535 ? 65535 : f;
}

static float integrationFor(uint8_t a, uint16_t s) {
    return (float)((uint32_t)(a + 1) * (uint32_t)(s + 1)) * 2.78f / 1000.0f;
}

static uint16_t settleFor(float ms) {
    uint32_t d = (uint32_t)(ms * 1.2f) + 100;
    return d < 150 ? 150 : (uint16_t)d;
}

static void setFlash(const char* text) {
    snprintf(flash_msg, sizeof(flash_msg), "%s", text);
    flash_t0 = millis();
}

static void configureWaitFor(uint8_t a, uint16_t s) {
    float integration_ms = integrationFor(a, s);
    if (integration_ms <= 711.68f) {
        int wait = (int)ceilf(integration_ms / 2.78f) - 1 + 2;
        if (wait < 0) wait = 0;
        if (wait > 255) wait = 255;
        dev.wait_time = (uint8_t)wait;
        dev.wen_mode = true;
        dev.operate_mode |= TCS3448_OPERAT_MODE_WEN;
    } else {
        dev.wait_time = 255;
        dev.wen_mode = false;
        dev.operate_mode &= (uint8_t)~TCS3448_OPERAT_MODE_WEN;
    }
    tcs.setOperateMode();
}

static void applyMonitor() {
    if (!sensor_ok) return;
    tcs.setGain(mon_gain);
    tcs.setIntegration(mon_atime, mon_astep);
    configureWaitFor(mon_atime, mon_astep);
    sensor_ready_ms = millis() + settleFor(integrationFor(mon_atime, mon_astep));
}

static void applyCapture() {
    if (!sensor_ok) return;
    tcs.setGain(cap_gain);
    tcs.setIntegration(cap_atime, cap_astep);
    configureWaitFor(cap_atime, cap_astep);
    sensor_ready_ms = millis() + settleFor(integrationFor(cap_atime, cap_astep));
}

static uint16_t channelPeak() {
    uint16_t peak = 0;
    for (uint8_t i = 0; i < 13; i++) if (last_ch[i] > peak) peak = last_ch[i];
    return peak;
}

static void printInfo() {
    Serial.printf("#INFO,mon_gain=%s,mon_T=%.2fms,ae=%u,mon_atime=%u,mon_astep=%u,mon_gain_idx=%u,fullscale=%lu,wtime=%u,wen=%u,busy=%u,capture=%u,stream=%u,cap_stage=S%u/%u,cap_gain=%s,cap_atime=%u,cap_astep=%u,cap_T=%.2fms,samples=%lu,next_id=%lu\n",
                  gainLabel(mon_gain), integrationFor(mon_atime, mon_astep),
                  auto_exposure ? 1 : 0, mon_atime, mon_astep, mon_gain,
                  (unsigned long)fullscaleFor(mon_atime, mon_astep),
                  dev.wait_time, dev.wen_mode ? 1 : 0,
                  busy ? 1 : 0, capture_active ? 1 : 0, (unsigned)stream_remaining,
                  cap_stage + 1, CAPTURE_STAGE_COUNT,
                  gainLabel(cap_gain), cap_atime, cap_astep,
                  integrationFor(cap_atime, cap_astep),
                  (unsigned long)sample_count, (unsigned long)next_id);
}

static void printHelp() {
    Serial.println("#HELP,I|STATE|ABORT|RESET|AE 0|1|T <atime> <astep>|G <gain_idx>|AF 0|1|CLR|A|S|V <id>|R <n>|RAW [n]|EXPORT|CLEAR|?");
}

static void abortMeasurement() {
    capture_active = false;
    busy = false;
    stream_remaining = 0;
    stage_candidate_count = 0;
    applyMonitor();
    strcpy(status_msg, "MON");
    status_t0 = millis();
    Serial.println("#ABORTED");
    printInfo();
}

static const char* appStateName() {
    if (strcmp(status_msg, "ADJ STAGE") == 0) return "ADJ_STAGE";
    return status_msg;
}

static const char* hwStateName(uint8_t status4) {
    if ((status4 & 0x01) != 0) return "INIT";
    if ((status4 & 0x02) != 0) return "SLEEP_SAI";
    if ((dev.operate_mode & TCS3448_OPERAT_MODE_PON) == 0) return "SLEEP";
    if ((dev.operate_mode & TCS3448_OPERAT_MODE_ALS_EN) == 0) return "IDLE";
    if ((dev.operate_mode & TCS3448_OPERAT_MODE_WEN) != 0) return "ACTIVE_WAIT";
    return "ACTIVE_FREE";
}

static void printState() {
    uint8_t status2 = tcs.readStatus2();
    uint8_t status4 = tcs.readStatus4();
    float wait_ms = dev.wen_mode ? ((float)(dev.wait_time + 1) * 2.78f) : 0.0f;
    Serial.printf("#STATE,app=%s,hw=%s,pon=%u,als_en=%u,wen=%u,sai=%u,int_busy=%u,als_valid=%u,als_trig=%u,asat=%u,dsat=%u,frame_sat=%u,vis2=%u,vis3=%u,astatus_raw=%u,again_status=%u,wtime=%u,wt_ms=%.2f\n",
                  appStateName(), hwStateName(status4),
                  (dev.operate_mode & TCS3448_OPERAT_MODE_PON) ? 1 : 0,
                  (dev.operate_mode & TCS3448_OPERAT_MODE_ALS_EN) ? 1 : 0,
                  (dev.operate_mode & TCS3448_OPERAT_MODE_WEN) ? 1 : 0,
                  (status4 >> 1) & 1, status4 & 1,
                  (status2 >> 6) & 1, (status4 >> 2) & 1,
                  (status2 >> 3) & 1, (status2 >> 4) & 1,
                  last_frame_sat, last_vis2, last_vis3, last_astatus_raw, last_again_status,
                  dev.wait_time, wait_ms);
}

static float stageExposure(uint8_t index) {
    const CaptureStage& s = CAPTURE_STAGES[index];
    return gainMultiplier(s.gain) * integrationFor(s.atime, s.astep);
}

static void setStage(uint8_t index) {
    if (index >= CAPTURE_STAGE_COUNT) index = CAPTURE_STAGE_COUNT - 1;
    cap_stage = index;
    cap_gain = CAPTURE_STAGES[index].gain;
    cap_atime = CAPTURE_STAGES[index].atime;
    cap_astep = CAPTURE_STAGES[index].astep;
}

static void updateCaptureStage() {
    if (!auto_exposure) return;
    uint8_t candidate = CAPTURE_STAGE_COUNT - 1;
    if (mon_peak == 0 || mon_fullscale == 0) {
        candidate = CAPTURE_STAGE_COUNT - 1;
    } else if (mon_peak >= (uint16_t)(mon_fullscale * 98 / 100)) {
        candidate = 0;
    } else {
        float monitorExposure = gainMultiplier(mon_gain) *
                                integrationFor(mon_atime, mon_astep);
        float best = 1e30f;
        for (uint8_t i = 0; i < CAPTURE_STAGE_COUNT; i++) {
            const CaptureStage& s = CAPTURE_STAGES[i];
            uint32_t fs = fullscaleFor(s.atime, s.astep);
            float targetCounts = 0.45f * (float)fs;
            float targetExposure = monitorExposure * targetCounts / (float)mon_peak;
            float err = fabsf(logf(targetExposure / stageExposure(i)));
            if (err < best) {
                best = err;
                candidate = i;
            }
        }
    }

    if (candidate == cap_stage) {
        stage_candidate = cap_stage;
        stage_candidate_count = 0;
        return;
    }
    if (candidate == stage_candidate) {
        if (stage_candidate_count < 255) stage_candidate_count++;
    } else {
        stage_candidate = candidate;
        stage_candidate_count = 1;
    }
    if (stage_candidate_count < 2) return;

    uint8_t old_stage = cap_stage;
    setStage(candidate);
    stage_candidate = candidate;
    stage_candidate_count = 0;
    strcpy(status_msg, "ADJ STAGE");
    status_t0 = millis();
    Serial.printf("#CAP_STAGE,from=S%u,to=S%u,T=%.2fms,gain=%s\n",
                  old_stage + 1, cap_stage + 1,
                  integrationFor(cap_atime, cap_astep), gainLabel(cap_gain));
}

static void autoGainMonitor() {
    if (!auto_exposure) return;
    if (mon_fullscale == 0) return;
    bool changed = false;
    if (mon_peak > mon_fullscale * 80 / 100 && mon_gain > 0) {
        mon_gain--;
        changed = true;
    } else if (mon_peak < mon_fullscale * 5 / 100 && mon_gain < GAIN_MAX) {
        mon_gain++;
        changed = true;
    }
    if (changed) {
        applyMonitor();
        strcpy(status_msg, "AGC");
        status_t0 = millis();
        Serial.printf("#AGC,peak=%u,fullscale=%lu,gain=%s\n",
                      mon_peak, (unsigned long)mon_fullscale, gainLabel(mon_gain));
    }
}

static bool pollSensor() {
    if (!sensor_ok) return false;
    if ((int32_t)(millis() - sensor_ready_ms) < 0) return false;
    if (!tcs.readAllChannels(&data)) return false;

    last_ch[0] = data.f1;  last_ch[1] = data.f2;  last_ch[2] = data.fz;
    last_ch[3] = data.f3;  last_ch[4] = data.f4;  last_ch[5] = data.fy;
    last_ch[6] = data.f5;  last_ch[7] = data.fxl; last_ch[8] = data.f6;
    last_ch[9] = data.f7;  last_ch[10] = data.f8; last_ch[11] = data.nir;
    last_ch[12] = data.vis_1;

    uint16_t peak = channelPeak();
    uint32_t scale = fullscaleFor(capture_active ? cap_atime : mon_atime,
                                  capture_active ? cap_astep : mon_astep);
    last_sat = (peak >= (uint16_t)(scale * 98 / 100)) ? 1 : 0;
    uint8_t status2 = tcs.readStatus2();
    uint8_t status4 = tcs.readStatus4();
    last_asat = (status2 >> 3) & 1;
    last_dsat = (status2 >> 4) & 1;
    last_valid = 1;
    last_als_trig = (status4 >> 2) & 1;
    last_frame_sat = data.asat_status;
    last_vis2 = data.vis_2;
    last_vis3 = data.vis_3;
    last_astatus_raw = data.astatus_raw;
    last_again_status = data.again_status;
    frame_seq++;
    return true;
}

static void formatRow(char* buf, size_t len, uint32_t id,
                      uint8_t a, uint16_t s, uint8_t g,
                      const uint16_t* ch, uint8_t sat) {
    snprintf(buf, len,
             "%lu,%lu,%u,%u,%.2f,%u,%s,"
             "%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u",
             (unsigned long)id, (unsigned long)millis(), a, s,
             integrationFor(a, s), g, gainLabel(g),
             ch[0], ch[1], ch[2], ch[3], ch[4], ch[5], ch[6],
             ch[7], ch[8], ch[9], ch[10], ch[11], ch[12], sat,
             last_asat, last_dsat, last_valid, last_als_trig, last_frame_sat,
             last_vis2, last_vis3, last_astatus_raw, last_again_status);
}

static bool isSampleName(const String& raw) {
    String name = raw.startsWith("/") ? raw.substring(1) : raw;
    return name.startsWith("S") && name.endsWith(".CSV");
}

static void addSampleId(uint32_t id) {
    if (sample_count < MAX_LIST) sample_ids[sample_count] = id;
    sample_count++;
}

static void sortSampleIds() {
    uint16_t n = sample_count < MAX_LIST ? sample_count : MAX_LIST;
    for (uint16_t i = 0; i + 1 < n; i++) {
        for (uint16_t j = i + 1; j < n; j++) {
            if (sample_ids[i] > sample_ids[j]) {
                uint32_t t = sample_ids[i];
                sample_ids[i] = sample_ids[j];
                sample_ids[j] = t;
            }
        }
    }
}

static void scanSamples() {
    sample_count = 0;
    uint32_t max_id = 0;
    File root = SPIFFS.open("/");
    if (!root) return;
    File file = root.openNextFile();
    while (file) {
        String name = file.name();
        file.close();
        if (isSampleName(name)) {
            String base = name.startsWith("/") ? name.substring(2) : name.substring(1);
            uint32_t id = (uint32_t)base.substring(0, base.length() - 4).toInt();
            if (id > max_id) max_id = id;
            addSampleId(id);
        }
        file = root.openNextFile();
    }
    root.close();
    sortSampleIds();
    next_id = max_id + 1;
}

static void samplePath(uint32_t id, char* buf, size_t len) {
    snprintf(buf, len, "/S%05lu.CSV", (unsigned long)id);
}

struct StoredSample {
    uint32_t id;
    float integration_ms;
    uint8_t gain_idx;
    uint8_t sat;
    uint16_t ch[13];
};

static bool readSample(uint32_t id, StoredSample* s) {
    char path[32];
    samplePath(id, path, sizeof(path));
    File f = SPIFFS.open(path, "r");
    if (!f) return false;
    f.readStringUntil('\n');
    String line = f.readStringUntil('\n');
    f.close();
    line.trim();
    String parts[21];
    uint8_t count = 0;
    while (count < 21) {
        int comma = line.indexOf(',');
        if (comma < 0) {
            parts[count++] = line;
            break;
        }
        parts[count++] = line.substring(0, comma);
        line = line.substring(comma + 1);
    }
    if (count < 21) return false;
    s->id = (uint32_t)parts[0].toInt();
    s->integration_ms = parts[4].toFloat();
    s->gain_idx = (uint8_t)parts[5].toInt();
    for (uint8_t i = 0; i < 13; i++) s->ch[i] = (uint16_t)parts[7 + i].toInt();
    s->sat = (uint8_t)parts[20].toInt();
    return s->integration_ms > 0.0f;
}

static float relu(float value) {
    return value > 0.0f ? value : 0.0f;
}

static void reconstruct(const float* coeff, float* spectrum) {
    for (uint16_t wavelength = 0; wavelength < EMBEDDED_PCA_GRID; wavelength++) {
        float value = EMBEDDED_PCA_MEAN[wavelength];
        for (uint8_t k = 0; k < EMBEDDED_PCA_K; k++) {
            value += coeff[k] * EMBEDDED_PCA_BASIS[k][wavelength];
        }
        spectrum[wavelength] = value;
    }
}

static bool computeInference(uint8_t model, StoredSample& sample) {
    float scale = gainMultiplier(sample.gain_idx) * sample.integration_ms;
    if (scale <= 0.0f) return false;
    float x[13];
    float xs[13];
    for (uint8_t i = 0; i < 13; i++) {
        x[i] = (float)sample.ch[i] / scale;
        xs[i] = (x[i] - EMBEDDED_MLP_X_MEAN[i]) / EMBEDDED_MLP_X_SCALE[i];
    }

    float coeff[EMBEDDED_PCA_K] = {0};
    if (model == 0 || model == 1) {
        const float (*weights)[13] = model == 0 ? EMBEDDED_OLS_W : EMBEDDED_RIDGE_W;
        const float* bias = model == 0 ? EMBEDDED_OLS_B : EMBEDDED_RIDGE_B;
        for (uint8_t k = 0; k < EMBEDDED_PCA_K; k++) {
            float value = bias[k];
            for (uint8_t i = 0; i < 13; i++) value += weights[k][i] * xs[i];
            coeff[k] = value;
        }
    } else {
        float h0[32];
        float h1[16];
        float out[8];
        for (uint8_t j = 0; j < 32; j++) {
            float value = EMBEDDED_MLP_B0[j];
            for (uint8_t i = 0; i < 13; i++) value += xs[i] * EMBEDDED_MLP_W0[i][j];
            h0[j] = relu(value);
        }
        for (uint8_t j = 0; j < 16; j++) {
            float value = EMBEDDED_MLP_B1[j];
            for (uint8_t i = 0; i < 32; i++) value += h0[i] * EMBEDDED_MLP_W1[i][j];
            h1[j] = relu(value);
        }
        for (uint8_t k = 0; k < 8; k++) {
            float value = EMBEDDED_MLP_B2[k];
            for (uint8_t j = 0; j < 16; j++) value += h1[j] * EMBEDDED_MLP_W2[j][k];
            out[k] = value;
        }
        for (uint8_t k = 0; k < EMBEDDED_PCA_K; k++) {
            coeff[k] = out[k] * EMBEDDED_MLP_Y_SCALE[k] + EMBEDDED_MLP_Y_MEAN[k];
        }
    }

    float spectrum[381];
    reconstruct(coeff, spectrum);
    float peak = 0.0f;
    uint16_t peak_index = 0;
    for (uint16_t i = 0; i < EMBEDDED_PCA_GRID; i++) {
        if (spectrum[i] > peak) {
            peak = spectrum[i];
            peak_index = i;
        }
    }
    if (peak <= 0.0f) return false;
    for (uint16_t i = 0; i < EMBEDDED_PCA_GRID; i++) {
        spectrum[i] = fmaxf(0.0f, spectrum[i] / peak);
    }
    for (uint8_t i = 0; i < 100; i++) {
        uint16_t index = (uint16_t)((uint32_t)i * (EMBEDDED_PCA_GRID - 1) / 99);
        inference_curve[i] = spectrum[index];
    }
    inference_peak_nm = 400 + peak_index;
    inference_sample = sample.id;
    inference_model = model;
    inference_ok = true;
    return true;
}

static bool saveSample(const uint16_t* ch, uint8_t sat) {
    char path[32];
    samplePath(next_id, path, sizeof(path));
    File f = SPIFFS.open(path, "w");
    if (!f) {
        Serial.println("#ERROR,code=SPIFFS_OPEN");
        setFlash("ERROR");
        return false;
    }
    f.println(CSV_HEADER);
    char row[512];
    formatRow(row, sizeof(row), next_id, cap_atime, cap_astep, cap_gain, ch, sat);
    f.println(row);
    f.close();
    Serial.printf("#STORED,id=%lu,sat=%u,frames=1,stage=S%u,T=%.2fms,gain=%s\n",
                  (unsigned long)next_id, sat, cap_stage + 1,
                  integrationFor(cap_atime, cap_astep), gainLabel(cap_gain));
    addSampleId(next_id);
    next_id++;
    char msg[24];
    snprintf(msg, sizeof(msg), "SAVED #%lu", (unsigned long)(next_id - 1));
    setFlash(msg);
    return true;
}

static bool reduceCapture(uint16_t peak, uint32_t scale) {
    if (cap_stage == 0) {
        Serial.println("#ERROR,code=SATURATED_AT_S1");
        return false;
    }
    uint8_t old_stage = cap_stage;
    setStage(cap_stage - 1);
    applyCapture();
    Serial.printf("#CAPTURE_RETRY,from=S%u,to=S%u,peak=%u,fullscale=%lu,T=%.2fms,gain=%s\n",
                  old_stage + 1, cap_stage + 1, peak, (unsigned long)scale,
                  integrationFor(cap_atime, cap_astep), gainLabel(cap_gain));
    return true;
}

static void failCapture(const char* code) {
    capture_active = false;
    busy = false;
    strcpy(status_msg, "SAT");
    status_t0 = millis();
    applyMonitor();
    setFlash("OVEREXPOSED");
    Serial.printf("#ERROR,code=%s\n", code);
}

static void handleCaptureFrame() {
    uint16_t peak = channelPeak();
    uint32_t scale = fullscaleFor(cap_atime, cap_astep);
    last_store_sat = last_sat;

    uint32_t elapsed = millis() - capture_t0;
    int32_t delta = (int32_t)elapsed - (int32_t)capture_estimate_ms;
    Serial.printf("#CAPTURE_DONE,attempt=%u,elapsed_ms=%lu,estimate_ms=%lu,delta_ms=%ld,sat=%u,peak=%u,fullscale=%lu\n",
                  capture_attempt + 1, (unsigned long)elapsed,
                  (unsigned long)capture_estimate_ms, (long)delta,
                  last_store_sat, peak, (unsigned long)scale);

    if (!last_store_sat) {
        bool ok = saveSample(last_ch, 0);
        capture_active = false;
        busy = false;
        strcpy(status_msg, "MON");
        status_t0 = millis();
        applyMonitor();
        if (!ok) Serial.println("#ERROR,code=SAVE_FAILED");
        return;
    }

    Serial.println("#WARN,code=SATURATED");
    strcpy(status_msg, "SAT");
    status_t0 = millis();
    if (capture_attempt >= 2) {
        failCapture("SATURATED");
        return;
    }

    if (!reduceCapture(peak, scale)) {
        failCapture("SATURATED_AT_S1");
        return;
    }
    capture_attempt++;
    capture_ready_ms = millis() + settleFor(integrationFor(cap_atime, cap_astep));
    capture_frame_seq = frame_seq;
    capture_estimate_ms = settleFor(integrationFor(cap_atime, cap_astep)) + 500;
}

static void startCapture() {
    if (!sensor_ok || capture_active || stream_remaining) return;
    if (busy) return;
    capture_active = true;
    capture_attempt = 0;
    capture_t0 = millis();
    capture_ready_ms = millis() + settleFor(integrationFor(cap_atime, cap_astep));
    capture_frame_seq = frame_seq;
    capture_estimate_ms = settleFor(integrationFor(cap_atime, cap_astep)) + 500;
    busy = true;
    applyCapture();
    last_store_sat = 0;
    strcpy(status_msg, "SETTLE");
    status_t0 = millis();
    Serial.printf("#CAPTURE_START,stage=S%u,T=%.2fms,gain=%s,estimate_ms=%lu\n",
                  cap_stage + 1, integrationFor(cap_atime, cap_astep), gainLabel(cap_gain),
                  (unsigned long)capture_estimate_ms);
}

static void startStream(uint16_t n) {
    if (!sensor_ok || capture_active) {
        Serial.println("#ERROR,code=SENSOR_BUSY");
        return;
    }
    if (n == 0 || n > 500) n = 10;
    stream_remaining = n;
    strcpy(status_msg, "STREAM");
    Serial.println(CSV_HEADER);
}

static void onMonitorFrame() {
    if (capture_active) {
        if (millis() < capture_ready_ms) return;
        if (frame_seq <= capture_frame_seq) return;
        capture_frame_seq = frame_seq;
        handleCaptureFrame();
        return;
    }

    mon_peak = channelPeak();
    mon_fullscale = fullscaleFor(mon_atime, mon_astep);

    if (stream_remaining > 0) {
        char row[512];
        formatRow(row, sizeof(row), 0, mon_atime, mon_astep, mon_gain, last_ch, last_sat);
        Serial.println(row);
        stream_remaining--;
        if (stream_remaining == 0) strcpy(status_msg, "MON");
        return;
    }

    updateCaptureStage();
    mon_frame_count++;
    if (mon_frame_count >= 4) {
        mon_frame_count = 0;
        autoGainMonitor();
    }
    if (millis() - status_t0 > 800) {
        strcpy(status_msg, "MON");
    }
}

static void printSample(uint32_t id) {
    char path[32];
    samplePath(id, path, sizeof(path));
    File f = SPIFFS.open(path, "r");
    if (!f) {
        Serial.printf("#ERROR,code=SAMPLE_READ,id=%lu\n", (unsigned long)id);
        return;
    }
    while (f.available()) Serial.println(f.readStringUntil('\n'));
    f.close();
}

static void exportAll() {
    Serial.println("#EXPORT_BEGIN");
    for (uint32_t id = 1; id < next_id; id++) {
        char path[32];
        samplePath(id, path, sizeof(path));
        if (!SPIFFS.exists(path)) continue;
        Serial.printf("#FILE,%s\n", path + 1);
        File f = SPIFFS.open(path, "r");
        if (!f) continue;
        while (f.available()) Serial.println(f.readStringUntil('\n'));
        f.close();
    }
    Serial.println("#EXPORT_END");
}

static void clearSamples() {
    File root = SPIFFS.open("/");
    if (root) {
        File file = root.openNextFile();
        while (file) {
            String name = file.name();
            file.close();
            if (isSampleName(name)) {
                String path = name.startsWith("/") ? name : "/" + name;
                SPIFFS.remove(path);
            }
            file = root.openNextFile();
        }
        root.close();
    }
    sample_count = 0;
    next_id = 1;
    cursor_idx = 0;
    Serial.println("#CLEARED");
}

static void printRawFrame() {
    uint8_t astatus = 0;
    uint8_t status2 = 0;
    uint8_t status4 = 0;
    uint16_t adata[18] = {0};
    int8_t rc = tcs.readRawFrame(&astatus, &status2, &status4, adata);
    if (rc != 0) {
        Serial.printf("#RAW_ERROR,code=%d,status2=0x%02X,avalid=%u\n",
                      rc, status2, (status2 >> 6) & 1);
        return;
    }

    uint32_t fs = fullscaleFor(mon_atime, mon_astep);
    uint16_t vis_max = adata[4];
    if (adata[10] > vis_max) vis_max = adata[10];
    if (adata[16] > vis_max) vis_max = adata[16];
    uint16_t ch5_max = adata[5];
    if (adata[11] > ch5_max) ch5_max = adata[11];
    if (adata[17] > ch5_max) ch5_max = adata[17];

    uint16_t spectral_max = 0;
    const uint8_t spectral_slots[] = {0, 1, 2, 3, 6, 7, 8, 9, 12, 13, 14, 15};
    for (uint8_t i = 0; i < sizeof(spectral_slots); i++) {
        uint16_t v = adata[spectral_slots[i]];
        if (v > spectral_max) spectral_max = v;
    }

    Serial.printf("#RAW,astatus=0x%02X,frame_sat=%u,again_status=%u,status2=0x%02X,asat_ana=%u,asat_dig=%u,als_valid=%u,status4=0x%02X,atime=%u,astep=%u,T=%.2fms,gain=%s,fullscale=%lu\n",
                  astatus, (astatus >> 7) & 1, astatus & 0x0F,
                  status2, (status2 >> 3) & 1, (status2 >> 4) & 1, (status2 >> 6) & 1,
                  status4, mon_atime, mon_astep,
                  integrationFor(mon_atime, mon_astep), gainLabel(mon_gain),
                  (unsigned long)fs);
    Serial.printf("#RAW_CH,fz=%u,fy=%u,fxl=%u,nir=%u,vis_1=%u,ch5_1=%u,f2=%u,f3=%u,f4=%u,f6=%u,vis_2=%u,ch5_2=%u,f1=%u,f7=%u,f8=%u,f5=%u,vis_3=%u,ch5_3=%u\n",
                  adata[0], adata[1], adata[2], adata[3], adata[4], adata[5],
                  adata[6], adata[7], adata[8], adata[9], adata[10], adata[11],
                  adata[12], adata[13], adata[14], adata[15], adata[16], adata[17]);
    Serial.printf("#RAW_AUX,vis_max=%u,ch5_max=%u,ch5_pct=%.1f,spectral_max=%u,spectral_pct=%.1f\n",
                  vis_max, ch5_max,
                  fs ? (float)ch5_max * 100.0f / (float)fs : 0.0f,
                  spectral_max,
                  fs ? (float)spectral_max * 100.0f / (float)fs : 0.0f);
}

static void handleCommand(String line) {
    line.trim();
    if (line == "I") {
        printInfo();
    } else if (line == "STATE") {
        printState();
    } else if (line == "ABORT") {
        abortMeasurement();
    } else if (line == "RESET") {
        Serial.println("#RESETTING");
        delay(100);
        ESP.restart();
    } else if (line == "AE 0" || line == "AE 1") {
        auto_exposure = (line == "AE 1");
        applyMonitor();
        printInfo();
    } else if (line.startsWith("T ")) {
        unsigned atime_value = 0;
        unsigned astep_value = 0;
        if (sscanf(line.c_str(), "T %u %u", &atime_value, &astep_value) == 2 &&
            atime_value <= 255 && astep_value >= 1 && astep_value <= 65535 &&
            integrationFor((uint8_t)atime_value, (uint16_t)astep_value) <= MAX_CAPTURE_MS) {
            mon_atime = (uint8_t)atime_value;
            mon_astep = (uint16_t)astep_value;
            applyMonitor();
            printInfo();
        } else {
            Serial.println("#ERROR,code=BAD_T");
        }
    } else if (line.startsWith("G ")) {
        unsigned gain_value = 0;
        if (sscanf(line.c_str(), "G %u", &gain_value) == 1 && gain_value <= 12) {
            mon_gain = (uint8_t)gain_value;
            applyMonitor();
            printInfo();
        } else {
            Serial.println("#ERROR,code=BAD_G");
        }
    } else if (line == "A") {
        mon_frame_count = 3;
        setFlash("AE");
        Serial.println("#AGC_REQUEST");
    } else if (line == "AF 0" || line == "AF 1") {
        bool enable = (line == "AF 1");
        tcs.setFlickerConfig(999, 0, enable);
        Serial.printf("#FLICKER,enabled=%u,fd_time=999,fd_gain=x0.5\n", enable ? 1 : 0);
        printInfo();
    } else if (line == "CLR") {
        tcs.clearSaturationStatus();
        Serial.println("#STATUS_CLEARED");
    } else if (line == "RAW" || line.startsWith("RAW ")) {
        if (capture_active || busy || stream_remaining) {
            Serial.println("#ERROR,code=SENSOR_BUSY");
            return;
        }
        unsigned frames = line.length() > 3 ? line.substring(3).toInt() : 1;
        if (frames < 1) frames = 1;
        if (frames > 20) frames = 20;
        for (unsigned i = 0; i < frames; i++) {
            printRawFrame();
            if (i + 1 < frames) {
                delay(settleFor(integrationFor(mon_atime, mon_astep)) + 50);
            }
        }
    } else if (line == "S") {
        startCapture();
    } else if (line.startsWith("V")) {
        printSample((uint32_t)line.substring(1).toInt());
    } else if (line.startsWith("R")) {
        startStream((uint16_t)line.substring(1).toInt());
    } else if (line == "EXPORT") {
        exportAll();
    } else if (line == "CLEAR") {
        clearSamples();
    } else if (line == "?") {
        printHelp();
    } else {
        Serial.println("#ERROR,code=UNKNOWN_CMD");
    }
}

static void drawBusy(U8G2& u) {
    char buf[24];
    uint32_t elapsed = millis() - capture_t0;
    u.setFont(u8g2_font_6x10_tf);
    u.drawStr(0, 10, "BUSY");
    u.setFont(u8g2_font_5x8_tf);
    u.drawStr(0, 26, status_msg);
    snprintf(buf, sizeof(buf), "%.1fs/%.1fs", (float)elapsed / 1000.0f,
             (float)capture_estimate_ms / 1000.0f);
    u.drawStr(0, 40, buf);
    u.drawStr(0, 63, "PLEASE WAIT");
}

static void drawFlash(U8G2& u) {
    if (!flash_msg[0] || millis() - flash_t0 > 800) return;
    u.setFont(u8g2_font_5x8_tf);
    u.drawStr(0, 63, flash_msg);
}

static void drawPageA(U8G2& u) {
    char buf[40];
    if (busy) {
        drawBusy(u);
        return;
    }
    u.setFont(u8g2_font_5x8_tf);
    snprintf(buf, sizeof(buf), "TCS3448 S%u/%u", cap_stage + 1, CAPTURE_STAGE_COUNT);
    u.drawStr(0, 8, buf);
    snprintf(buf, sizeof(buf), "M%.0f %s pk:%u/%lu",
             integrationFor(mon_atime, mon_astep), gainLabel(mon_gain),
             mon_peak, (unsigned long)mon_fullscale);
    u.drawStr(0, 18, buf);
    snprintf(buf, sizeof(buf), "C:S%u %.0fms %s", cap_stage + 1,
             integrationFor(cap_atime, cap_astep), gainLabel(cap_gain));
    u.drawStr(0, 28, buf);
    snprintf(buf, sizeof(buf), "N:%lu %s%s", (unsigned long)sample_count,
             status_msg, last_store_sat ? " OVR" : "");
    u.drawStr(0, 38, buf);

    uint16_t peak = channelPeak();
    for (uint8_t i = 0; i < 13; i++) {
        int h = (peak > 0) ? ((int)last_ch[i] * 16 / peak) : 0;
        if (h < 1 && last_ch[i] > 0) h = 1;
        u.drawBox(2 + i * 9, 60 - h, 8, h);
    }
    u.drawHLine(0, 61, 128);
    u.drawStr(0, 63, "K1:S K6:PAGE");
    drawFlash(u);
}

static void drawSampleDetail(U8G2& u) {
    char buf[48];
    uint16_t n = sample_count < MAX_LIST ? sample_count : MAX_LIST;
    if (n == 0) {
        u.drawStr(28, 34, "No samples");
        u.drawStr(0, 63, "K6:BACK");
        return;
    }
    char path[32];
    samplePath(sample_ids[cursor_idx], path, sizeof(path));
    File f = SPIFFS.open(path, "r");
    if (!f) {
        u.drawStr(0, 30, "READ ERROR");
        u.drawStr(0, 63, "K1:BACK");
        return;
    }
    f.readStringUntil('\n');
    String line = f.readStringUntil('\n');
    f.close();
    u.setFont(u8g2_font_5x8_tf);
    snprintf(buf, sizeof(buf), "SAMPLE #%05lu", (unsigned long)sample_ids[cursor_idx]);
    u.drawStr(0, 8, buf);
    u.drawStr(0, 18, line.substring(0, 21).c_str());
    u.drawStr(0, 28, line.substring(21, 42).c_str());
    u.drawStr(0, 38, line.substring(42, 63).c_str());
    u.drawStr(0, 63, "K1:NEXT K6:BACK");
}

static const char* curveLabel(uint8_t model) {
    if (model == 0) return "PCA";
    if (model == 1) return "PCA+Ridge";
    return "PCA+MLP";
}

static void drawCurvePage(U8G2& u) {
    char buf[40];
    uint16_t n = sample_count < MAX_LIST ? sample_count : MAX_LIST;
    if (n == 0) {
        u.drawStr(28, 34, "No samples");
        u.drawStr(0, 63, "K6:BACK");
        return;
    }
    uint8_t model = (uint8_t)pb_view - PB_PCA;
    if (!inference_ok || inference_sample != sample_ids[cursor_idx] || inference_model != model) {
        StoredSample sample;
        inference_ok = false;
        if (readSample(sample_ids[cursor_idx], &sample)) {
            computeInference(model, sample);
        }
    }
    u.setFont(u8g2_font_5x8_tf);
    snprintf(buf, sizeof(buf), "%s  #%05lu  REL", curveLabel(model),
             (unsigned long)sample_ids[cursor_idx]);
    u.drawStr(0, 8, buf);
    if (!inference_ok) {
        u.drawStr(0, 30, "INFERENCE ERROR");
        u.drawStr(0, 63, "K1:NEXT K6:BACK");
        return;
    }
    u.drawFrame(0, 12, 128, 38);
    for (uint8_t i = 0; i < 99; i++) {
        int x0 = 2 + (int)i * 124 / 99;
        int x1 = 2 + (int)(i + 1) * 124 / 99;
        int y0 = 49 - (int)(inference_curve[i] * 35.0f);
        int y1 = 49 - (int)(inference_curve[i + 1] * 35.0f);
        if (y0 < 13) y0 = 13;
        if (y0 > 49) y0 = 49;
        if (y1 < 13) y1 = 13;
        if (y1 > 49) y1 = 49;
        u.drawLine(x0, y0, x1, y1);
    }
    snprintf(buf, sizeof(buf), "PK%unm K1:NEXT K6:BACK", inference_peak_nm);
    u.drawStr(0, 63, buf);
}

static void drawPageB(U8G2& u) {
    char buf[40];
    if (busy) {
        drawBusy(u);
        return;
    }
    if (pb_view == PB_DETAIL) {
        drawSampleDetail(u);
        return;
    }
    if (pb_view >= PB_PCA) {
        drawCurvePage(u);
        return;
    }
    u.setFont(u8g2_font_5x8_tf);
    snprintf(buf, sizeof(buf), "FILES:%lu", (unsigned long)sample_count);
    u.drawStr(0, 8, buf);
    uint16_t n = sample_count < MAX_LIST ? sample_count : MAX_LIST;
    if (n == 0) {
        u.drawStr(28, 34, "No samples");
        u.drawStr(0, 63, "K6:BACK");
        drawFlash(u);
        return;
    }
    int start = (int)cursor_idx - 2;
    if (start < 0) start = 0;
    if (start > (int)n - 5) start = (int)n - 5;
    if (start < 0) start = 0;
    for (int i = 0; i < 5 && start + i < (int)n; i++) {
        int idx = start + i;
        const char* mark = (idx == (int)cursor_idx) ? ">" : " ";
        snprintf(buf, sizeof(buf), "%s#%05lu", mark, (unsigned long)sample_ids[idx]);
        u.drawStr(0, 19 + i * 9, buf);
    }
    u.drawStr(0, 63, "K1:VIEW K2/K3:NAV K6:BACK");
    drawFlash(u);
}

static void handleButtons(uint8_t pressed) {
    if (capture_active) {
        if (pressed & (1 << 5)) {
            page_b = !page_b;
            pb_view = PB_LIST;
        }
        return;
    }
    if (page_b) {
        uint16_t n = sample_count < MAX_LIST ? sample_count : MAX_LIST;
        switch (pb_view) {
            case PB_LIST:
                if (pressed & (1 << 0)) {
                    if (n > 0) {
                        pb_view = PB_DETAIL;
                        inference_ok = false;
                    }
                }
                if (pressed & (1 << 1)) {
                    if (n > 0) cursor_idx = (cursor_idx + n - 1) % n;
                }
                if (pressed & (1 << 2)) {
                    if (n > 0) cursor_idx = (cursor_idx + 1) % n;
                }
                if (pressed & (1 << 5)) page_b = false;
                break;
            case PB_DETAIL:
                if (pressed & (1 << 0)) {
                    if (n > 0) {
                        pb_view = PB_PCA;
                        inference_ok = false;
                    }
                }
                if (pressed & (1 << 5)) pb_view = PB_LIST;
                break;
            case PB_PCA:
                if (pressed & (1 << 0)) {
                    pb_view = PB_RIDGE;
                    inference_ok = false;
                }
                if (pressed & (1 << 5)) pb_view = PB_LIST;
                break;
            case PB_RIDGE:
                if (pressed & (1 << 0)) {
                    pb_view = PB_MLP;
                    inference_ok = false;
                }
                if (pressed & (1 << 5)) pb_view = PB_LIST;
                break;
            case PB_MLP:
                if (pressed & ((1 << 0) | (1 << 5))) pb_view = PB_LIST;
                break;
        }
        return;
    }

    if (pressed & (1 << 0)) startCapture();
    if (pressed & (1 << 5)) {
        page_b = true;
        pb_view = PB_LIST;
        uint16_t n = sample_count < MAX_LIST ? sample_count : MAX_LIST;
        cursor_idx = n ? n - 1 : 0;
    }
}

void setup() {
    Serial.begin(115200);
    delay(500);

    if (!SPIFFS.begin(true)) Serial.println("#ERROR,code=SPIFFS_MOUNT");
    scanSamples();

    dev.operate_mode = TCS3448_OPERAT_MODE_PON | TCS3448_OPERAT_MODE_ALS_EN;
    dev.wen_mode = false;
    dev.wait_time = 0;
    dev.als_gain = mon_gain;
    dev.adc_step = mon_astep;
    dev.adc_time = mon_atime;
    dev.smux_mode = AUTO_SMUX_MODE_18_CHAN;
    sensor_ok = tcs.begin(&dev, 20, 21);
    if (sensor_ok) sensor_ok = tcs.getID();
    if (!sensor_ok) Serial.println("#ERROR,code=SENSOR_INIT");

    if (sensor_ok) applyMonitor();
    if (sensor_ok) tcs.setFlickerConfig(999, 0, true);
    printInfo();
    buttons.begin(BTN_PINS);
    oled.begin(OLED_SCK, OLED_MOSI, OLED_CS, OLED_DC, OLED_RES);
    Serial.println("#READY");
}

void loop() {
    while (Serial.available()) {
        char c = (char)Serial.read();
        if (c == '\n' || c == '\r') {
            if (cmd.length() > 0) {
                handleCommand(cmd);
                cmd = "";
            }
        } else if (cmd.length() < 80) {
            cmd += c;
        }
    }

    uint8_t now = buttons.read();
    uint8_t pressed = now & ~prev_buttons;
    prev_buttons = now;

    if (pressed) {
        Serial.printf("#BTN,mask=%u\n", pressed);
        handleButtons(pressed);
    }

    if (capture_active && (millis() - capture_t0) > (capture_estimate_ms * 2 + 3000)) {
        failCapture("CAPTURE_TIMEOUT");
    }

    if (pollSensor()) {
        if (capture_active) {
            if (millis() >= capture_ready_ms && frame_seq > capture_frame_seq) {
                capture_frame_seq = frame_seq;
                handleCaptureFrame();
            }
        } else {
            onMonitorFrame();
        }
    }

    static uint32_t render_t0 = 0;
    if (millis() - render_t0 >= 150) {
        render_t0 = millis();
        oled.render(page_b ? drawPageB : drawPageA);
    }
    delay(5);
}






