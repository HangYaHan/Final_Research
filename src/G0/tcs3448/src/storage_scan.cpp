#include <Arduino.h>
#include <Wire.h>
#include <SPIFFS.h>
#include <stdio.h>
#include "rtrobot_tcs3448.h"
#include "buttons.h"
#include "oled.h"

// TCS3448 standalone storage firmware.
// Raw 13-channel counts only. AGC off. No CCT/Lux.
// Page A: live status + spectrum. Page B: stored sample list.
// One sample per /Sxxxxx.CSV file. Config in /CONFIG.CSV.

RTrobot_TCS3448 tcs;
rtrobot_tcs3448_dev_t dev = {0};
rtrobot_tcs3448_data_t data = {0};

static const uint8_t BTN_PINS[BTN_COUNT] = {35, 36, 37, 38, 39, 40};
#define OLED_SCK  17
#define OLED_MOSI 18
#define OLED_CS   4
#define OLED_DC   5
#define OLED_RES  6

static const char* CONFIG_PATH = "/CONFIG.CSV";
static const char* CSV_HEADER =
    "sample_id,ms,atime,astep,integration_ms,gain_idx,gain,f1,f2,fz,f3,f4,fy,f5,fxl,f6,f7,f8,nir,vis,sat";
static const uint8_t PRESET_ATIME[] = {0, 3, 9, 35, 71, 143};
static const uint8_t PRESET_COUNT = sizeof(PRESET_ATIME) / sizeof(PRESET_ATIME[0]);
static const uint16_t MAX_LIST = 200;

static uint8_t  atime = 35;
static uint16_t astep = 999;
static uint8_t  gain = TCS3448_GAIN_X128;
static uint8_t  preset_index = 3;
static uint32_t next_id = 1;
static uint32_t sample_count = 0;
static uint32_t sample_ids[MAX_LIST];
static uint16_t cursor_idx = 0;
static bool sensor_ok = false;
static bool page_b = false;
static bool detail_on = false;
static uint8_t prev_buttons = 0;
static String cmd;

static uint16_t last_ch[13] = {0};
static uint8_t last_sat = 0;
static uint32_t last_live_t0 = 0;
static char flash_msg[32] = "";
static uint32_t flash_t0 = 0;

static const char* gainLabel(uint8_t g) {
    static const char* labels[] = {"x0.5", "x1", "x2", "x4", "x8", "x16", "x32",
                                   "x64", "x128", "x256", "x512", "x1024", "x2048"};
    return g <= TCS3448_GAIN_X2048 ? labels[g] : "?";
}

static float integrationMs() {
    return (float)((uint32_t)(atime + 1) * (uint32_t)(astep + 1)) * 2.78f / 1000.0f;
}

static uint32_t fullscale() {
    uint32_t f = (uint32_t)(atime + 1) * (uint32_t)(astep + 1);
    return f > 65535 ? 65535 : f;
}

static uint16_t settleDelayMs() {
    uint32_t d = (uint32_t)(integrationMs() * 2.0f) + 100;
    return d < 120 ? 120 : (uint16_t)d;
}

static void samplePath(uint32_t id, char* buf, size_t len) {
    snprintf(buf, len, "/S%05lu.CSV", (unsigned long)id);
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

static uint16_t listCount() {
    return sample_count < MAX_LIST ? (uint16_t)sample_count : MAX_LIST;
}

struct StoredSample {
    uint32_t id = 0;
    uint32_t ms = 0;
    uint8_t atime = 0;
    uint16_t astep = 0;
    float integration_ms = 0;
    uint8_t gain_idx = 0;
    char gain[8] = "";
    uint16_t ch[13] = {0};
    uint8_t sat = 0;
    bool valid = false;
};

static bool readSample(uint32_t id, StoredSample* s) {
    char path[32];
    samplePath(id, path, sizeof(path));
    File f = SPIFFS.open(path, "r");
    if (!f) return false;
    f.readStringUntil('\n');
    String row = f.readStringUntil('\n');
    f.close();
    unsigned long sid = 0, ms = 0;
    unsigned at = 0, as = 0, gi = 0;
    float integ = 0;
    char gtxt[8] = "";
    unsigned c[13] = {0};
    unsigned sat = 0;
    int n = sscanf(row.c_str(),
                   "%lu,%lu,%u,%u,%f,%u,%7[^,],%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u",
                   &sid, &ms, &at, &as, &integ, &gi, gtxt,
                   &c[0], &c[1], &c[2], &c[3], &c[4], &c[5], &c[6],
                   &c[7], &c[8], &c[9], &c[10], &c[11], &c[12], &sat);
    if (n < 21) return false;
    s->id = (uint32_t)sid;
    s->ms = (uint32_t)ms;
    s->atime = (uint8_t)at;
    s->astep = (uint16_t)as;
    s->integration_ms = integ;
    s->gain_idx = (uint8_t)gi;
    snprintf(s->gain, sizeof(s->gain), "%s", gtxt);
    for (uint8_t i = 0; i < 13; i++) s->ch[i] = (uint16_t)c[i];
    s->sat = (uint8_t)sat;
    s->valid = true;
    return true;
}

static void printSample(uint32_t id) {
    StoredSample s;
    if (!readSample(id, &s)) {
        Serial.printf("#ERROR,code=SAMPLE_READ,id=%lu\n", (unsigned long)id);
        return;
    }
    Serial.printf(
        "#SAMPLE,id=%lu,ms=%lu,atime=%u,astep=%u,T=%.2f,gain_idx=%u,gain=%s,sat=%u,"
        "f1=%u,f2=%u,fz=%u,f3=%u,f4=%u,fy=%u,f5=%u,fxl=%u,f6=%u,f7=%u,f8=%u,nir=%u,vis=%u\n",
        (unsigned long)s.id, (unsigned long)s.ms, s.atime, s.astep, s.integration_ms,
        s.gain_idx, s.gain, s.sat,
        s.ch[0], s.ch[1], s.ch[2], s.ch[3], s.ch[4], s.ch[5], s.ch[6],
        s.ch[7], s.ch[8], s.ch[9], s.ch[10], s.ch[11], s.ch[12]);
}

static void scanSamples() {    sample_count = 0;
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
            if (sample_count < MAX_LIST) sample_ids[sample_count] = id;
            sample_count++;
        }
        file = root.openNextFile();
    }
    root.close();
    sortSampleIds();
    if (next_id <= max_id) next_id = max_id + 1;
    if (cursor_idx >= sample_count) cursor_idx = sample_count ? sample_count - 1 : 0;
}

static void loadConfig() {
    if (!SPIFFS.exists(CONFIG_PATH)) return;
    File f = SPIFFS.open(CONFIG_PATH, "r");
    if (!f) return;
    String line = f.readStringUntil('\n');
    f.close();
    unsigned a = atime, s = astep, g = gain;
    unsigned long n = next_id;
    if (sscanf(line.c_str(), "%u,%u,%u,%lu", &a, &s, &g, &n) >= 3) {
        if (a <= 255 && s <= 65535 && g <= TCS3448_GAIN_X2048) {
            atime = (uint8_t)a;
            astep = (uint16_t)s;
            gain = (uint8_t)g;
            next_id = n > 0 ? (uint32_t)n : 1;
        }
        for (uint8_t i = 0; i < PRESET_COUNT; i++) {
            if (atime == PRESET_ATIME[i] && astep == 999) preset_index = i;
        }
    }
}

static void saveConfig() {
    File f = SPIFFS.open(CONFIG_PATH, "w");
    if (!f) return;
    f.printf("%u,%u,%u,%lu\n", atime, astep, gain, (unsigned long)next_id);
    f.close();
}

static void applyConfig() {
    if (!sensor_ok) return;
    tcs.setGain(gain);
    tcs.setIntegration(atime, astep);
}

static void setFlash(const char* text) {
    snprintf(flash_msg, sizeof(flash_msg), "%s", text);
    flash_t0 = millis();
}

static void printInfo() {
    Serial.printf("#INFO,atime=%u,astep=%u,T=%.2fms,gain_idx=%u,gain=%s,agc=off,samples=%lu,next_id=%lu\n",
                  atime, astep, integrationMs(), gain, gainLabel(gain),
                  (unsigned long)sample_count, (unsigned long)next_id);
}

static void printHelp() {
    Serial.println("#HELP,I|G <0..12>|T <atime> <astep>|P <0..5>|S|V <id>|R <n>|EXPORT|CLEAR|?");
}

static bool readFrame(uint16_t* ch, uint8_t* sat, uint8_t attempts = 80) {
    for (uint8_t i = 0; i < attempts; i++) {
        if (tcs.readAllChannels(&data)) {
            ch[0] = data.f1;  ch[1] = data.f2;  ch[2] = data.fz;
            ch[3] = data.f3;  ch[4] = data.f4;  ch[5] = data.fy;
            ch[6] = data.f5;  ch[7] = data.fxl; ch[8] = data.f6;
            ch[9] = data.f7;  ch[10] = data.f8; ch[11] = data.nir;
            ch[12] = data.vis_1;
            uint16_t peak = 0;
            for (uint8_t k = 0; k < 13; k++) if (ch[k] > peak) peak = ch[k];
            *sat = (peak >= (uint16_t)(fullscale() * 98 / 100)) ? 1 : 0;
            return true;
        }
        delay(10);
    }
    return false;
}

static void updateLive() {
    if (!sensor_ok || millis() - last_live_t0 < 200) return;
    last_live_t0 = millis();
    if (tcs.readAllChannels(&data)) {
        last_ch[0] = data.f1;  last_ch[1] = data.f2;  last_ch[2] = data.fz;
        last_ch[3] = data.f3;  last_ch[4] = data.f4;  last_ch[5] = data.fy;
        last_ch[6] = data.f5;  last_ch[7] = data.fxl; last_ch[8] = data.f6;
        last_ch[9] = data.f7;  last_ch[10] = data.f8; last_ch[11] = data.nir;
        last_ch[12] = data.vis_1;
        uint16_t peak = 0;
        for (uint8_t k = 0; k < 13; k++) if (last_ch[k] > peak) peak = last_ch[k];
        last_sat = (peak >= (uint16_t)(fullscale() * 98 / 100)) ? 1 : 0;
    }
}

static void formatRow(char* buf, size_t len, uint32_t id, const uint16_t* ch, uint8_t sat) {
    snprintf(buf, len,
             "%lu,%lu,%u,%u,%.2f,%u,%s,"
             "%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u",
             (unsigned long)id, (unsigned long)millis(), atime, astep, integrationMs(),
             gain, gainLabel(gain),
             ch[0], ch[1], ch[2], ch[3], ch[4], ch[5], ch[6],
             ch[7], ch[8], ch[9], ch[10], ch[11], ch[12], sat);
}

static bool warmup(uint8_t frames) {
    for (uint8_t i = 0; i < frames; i++) {
        delay(settleDelayMs());
        uint16_t ch[13] = {0};
        uint8_t sat = 0;
        if (!readFrame(ch, &sat)) {
            Serial.println("#ERROR,code=I2C_READ,warmup=1");
            setFlash("ERROR I2C");
            return false;
        }
    }
    return true;
}

static bool storeFrame() {
    uint16_t ch[13] = {0};
    uint8_t sat = 0;
    if (!readFrame(ch, &sat)) {
        Serial.println("#ERROR,code=I2C_READ");
        setFlash("ERROR I2C");
        return false;
    }
    char path[32];
    samplePath(next_id, path, sizeof(path));
    File f = SPIFFS.open(path, "w");
    if (!f) {
        Serial.println("#ERROR,code=SPIFFS_OPEN");
        setFlash("ERROR SPIFFS");
        return false;
    }
    f.println(CSV_HEADER);
    char row[512];
    formatRow(row, sizeof(row), next_id, ch, sat);
    f.println(row);
    f.close();
    Serial.printf("#STORED,id=%lu,sat=%u\n", (unsigned long)next_id, sat);
    addSampleId(next_id);
    next_id++;
    saveConfig();
    char msg[24];
    snprintf(msg, sizeof(msg), "SAVED #%lu", (unsigned long)(next_id - 1));
    setFlash(msg);
    return true;
}

static bool storeOne() {
    if (!sensor_ok) {
        setFlash("NO SENSOR");
        return false;
    }
    if (!warmup(2)) return false;
    return storeFrame();
}

static void streamFrames(uint16_t n) {
    if (!sensor_ok) {
        Serial.println("#ERROR,code=SENSOR_NOT_READY");
        return;
    }
    if (n == 0 || n > 500) n = 10;
    Serial.println(CSV_HEADER);
    if (!warmup(1)) return;
    for (uint16_t i = 0; i < n; i++) {
        delay(settleDelayMs());
        uint16_t ch[13] = {0};
        uint8_t sat = 0;
        if (!readFrame(ch, &sat)) {
            Serial.println("#ERROR,code=I2C_READ,stream=1");
            return;
        }
        char row[512];
        formatRow(row, sizeof(row), 0, ch, sat);
        Serial.println(row);
    }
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
    detail_on = false;
    saveConfig();
    setFlash("CLEARED");
    Serial.println("#CLEARED");
}

static void setPreset(uint8_t idx) {
    if (idx >= PRESET_COUNT) idx = 0;
    preset_index = idx;
    atime = PRESET_ATIME[idx];
    astep = 999;
    applyConfig();
    saveConfig();
    printInfo();
}

static void drawFlash(U8G2& u) {
    if (!flash_msg[0] || millis() - flash_t0 > 800) return;
    u.setDrawColor(1);
    u.drawBox(4, 27, 120, 14);
    u.setDrawColor(0);
    u.setFont(u8g2_font_6x10_tf);
    int w = u.getStrWidth(flash_msg);
    u.drawStr((128 - w) / 2, 38, flash_msg);
    u.setDrawColor(1);
}

static void drawPageA(U8G2& u) {
    char buf[40];
    u.setFont(u8g2_font_5x8_tf);
    u.drawStr(0, 8, "TCS3448 storage");
    snprintf(buf, sizeof(buf), "T:%.2fms G:%s", integrationMs(), gainLabel(gain));
    u.drawStr(0, 18, buf);
    snprintf(buf, sizeof(buf), "N:%lu", (unsigned long)sample_count);
    u.drawStr(0, 28, buf);
    uint16_t peak = 0;
    for (uint8_t i = 0; i < 13; i++) if (last_ch[i] > peak) peak = last_ch[i];
    snprintf(buf, sizeof(buf), "PK:%u OVR:%s", peak, last_sat ? "YES" : "NO");
    u.drawStr(0, 38, buf);

    for (uint8_t i = 0; i < 13; i++) {
        int h = (peak > 0) ? ((int)last_ch[i] * 16 / peak) : 0;
        if (h < 1 && last_ch[i] > 0) h = 1;
        u.drawBox(2 + i * 9, 60 - h, 8, h);
    }
    u.drawHLine(0, 61, 128);
    u.drawStr(0, 63, "K1:S K2- K3+ K4:T K6:FL");
    if (last_sat) {
        u.drawBox(82, 31, 44, 10);
        u.setDrawColor(0);
        u.drawStr(86, 39, "OVER");
        u.setDrawColor(1);
    }
    drawFlash(u);
}

static void drawSampleDetail(U8G2& u) {
    char buf[48];
    uint16_t n = listCount();
    if (n == 0) {
        u.drawStr(28, 34, "No samples");
        u.drawStr(0, 63, "K6:BACK");
        return;
    }
    StoredSample s;
    if (!readSample(sample_ids[cursor_idx], &s)) {
        u.drawStr(0, 30, "READ ERROR");
        u.drawStr(0, 63, "K1:BACK K6:A");
        return;
    }
    u.setFont(u8g2_font_5x8_tf);
    snprintf(buf, sizeof(buf), "SAMPLE #%05lu", (unsigned long)s.id);
    u.drawStr(0, 8, buf);
    snprintf(buf, sizeof(buf), "T:%.2f G:%s", s.integration_ms, s.gain);
    u.drawStr(0, 18, buf);
    snprintf(buf, sizeof(buf), "sat:%u ms:%lu", s.sat, (unsigned long)s.ms);
    u.drawStr(0, 28, buf);
    snprintf(buf, sizeof(buf), "F1:%u F2:%u FZ:%u F3:%u", s.ch[0], s.ch[1], s.ch[2], s.ch[3]);
    u.drawStr(0, 37, buf);
    snprintf(buf, sizeof(buf), "F4:%u FY:%u F5:%u FXL:%u", s.ch[4], s.ch[5], s.ch[6], s.ch[7]);
    u.drawStr(0, 46, buf);
    snprintf(buf, sizeof(buf), "F6:%u F7:%u F8:%u NIR:%u", s.ch[8], s.ch[9], s.ch[10], s.ch[11]);
    u.drawStr(0, 55, buf);
    snprintf(buf, sizeof(buf), "VIS:%u  K1:BACK", s.ch[12]);
    u.drawStr(0, 63, buf);
}

static void drawPageB(U8G2& u) {
    char buf[40];
    if (detail_on) {
        drawSampleDetail(u);
        return;
    }
    u.setFont(u8g2_font_5x8_tf);
    snprintf(buf, sizeof(buf), "FILES:%lu", (unsigned long)sample_count);
    u.drawStr(0, 8, buf);
    uint16_t n = listCount();
    if (n == 0) {
        u.drawStr(28, 34, "No samples");
        u.drawStr(0, 63, "K6:BACK");
        drawFlash(u);
        return;
    }
    int visible = 5;
    int start = (int)cursor_idx - 2;
    if (start < 0) start = 0;
    if (start > (int)n - visible) start = (int)n - visible;
    if (start < 0) start = 0;
    for (int i = 0; i < visible && start + i < (int)n; i++) {
        int idx = start + i;
        const char* mark = (idx == (int)cursor_idx) ? ">" : " ";
        snprintf(buf, sizeof(buf), "%s#%05lu", mark, (unsigned long)sample_ids[idx]);
        u.drawStr(0, 19 + i * 9, buf);
    }
    u.drawStr(0, 63, "K1:VIEW K2/K3:NAV K6:BACK");
    drawFlash(u);
}

static void handleCommand(String line) {
    line.trim();
    if (line == "I") {
        printInfo();
    } else if (line == "?") {
        printHelp();
    } else if (line.startsWith("G")) {
        int g = line.substring(1).toInt();
        if (g >= 0 && g <= TCS3448_GAIN_X2048) {
            gain = (uint8_t)g;
            applyConfig(); saveConfig(); printInfo();
        } else {
            Serial.println("#ERROR,code=BAD_GAIN");
        }
    } else if (line.startsWith("T")) {
        String rest = line.substring(1);
        rest.trim();
        int sp = rest.indexOf(' ');
        int a = -1, s = -1;
        if (sp > 0) {
            a = rest.substring(0, sp).toInt();
            s = rest.substring(sp + 1).toInt();
        }
        if (a >= 0 && a <= 255 && s >= 0 && s <= 65535) {
            atime = (uint8_t)a;
            astep = (uint16_t)s;
            applyConfig(); saveConfig(); printInfo();
        } else {
            Serial.println("#ERROR,code=BAD_INTEGRATION");
        }
    } else if (line.startsWith("P")) {
        int p = line.substring(1).toInt();
        if (p >= 0 && p < PRESET_COUNT) setPreset((uint8_t)p);
        else Serial.println("#ERROR,code=BAD_PRESET");
    } else if (line == "S") {
        storeOne();
    } else if (line.startsWith("V")) {
        printSample((uint32_t)line.substring(1).toInt());
    } else if (line.startsWith("R")) {
        streamFrames((uint16_t)line.substring(1).toInt());
    } else if (line == "EXPORT") {
        exportAll();
    } else if (line == "CLEAR") {
        clearSamples();
    } else {
        Serial.println("#ERROR,code=UNKNOWN_CMD");
    }
}

static void handleButtons(uint8_t pressed) {
    if (page_b) {
        if (detail_on) {
            if (pressed & (1 << 0)) detail_on = false;
            if (pressed & (1 << 5)) {
                detail_on = false;
                page_b = false;
            }
            return;
        }
        if (pressed & (1 << 0)) {
            if (listCount() > 0) detail_on = true;
        }
        if (pressed & (1 << 1)) {
            uint16_t n = listCount();
            if (n > 0) cursor_idx = (cursor_idx + n - 1) % n;
        }
        if (pressed & (1 << 2)) {
            uint16_t n = listCount();
            if (n > 0) cursor_idx = (cursor_idx + 1) % n;
        }
        if (pressed & (1 << 5)) page_b = false;
        return;
    }

    if (pressed & (1 << 0)) storeOne();
    if (pressed & (1 << 1)) {
        if (gain > 0) gain--;
        applyConfig(); saveConfig(); printInfo();
    }
    if (pressed & (1 << 2)) {
        if (gain < TCS3448_GAIN_X2048) gain++;
        applyConfig(); saveConfig(); printInfo();
    }
    if (pressed & (1 << 3)) setPreset((preset_index + 1) % PRESET_COUNT);
    if (pressed & (1 << 5)) {
        page_b = true;
        detail_on = false;
        uint16_t n = listCount();
        cursor_idx = n ? n - 1 : 0;
    }
}

void setup() {
    Serial.begin(115200);
    delay(1000);

    if (!SPIFFS.begin(true)) Serial.println("#ERROR,code=SPIFFS_MOUNT");
    loadConfig();

    dev.operate_mode = TCS3448_OPERAT_MODE_PON | TCS3448_OPERAT_MODE_ALS_EN | TCS3448_OPERAT_MODE_WEN;
    dev.wen_mode = true;
    dev.wait_time = 38;
    dev.als_gain = gain;
    dev.adc_step = astep;
    dev.adc_time = atime;
    dev.smux_mode = AUTO_SMUX_MODE_18_CHAN;
    sensor_ok = tcs.begin(&dev, 20, 21);
    if (sensor_ok) sensor_ok = tcs.getID();
    if (!sensor_ok) Serial.println("#ERROR,code=SENSOR_INIT");

    scanSamples();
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
    if (pressed) handleButtons(pressed);

    updateLive();

    static uint32_t render_t0 = 0;
    if (millis() - render_t0 >= 150) {
        render_t0 = millis();
        oled.render(page_b ? drawPageB : drawPageA);
    }
    delay(5);
}
