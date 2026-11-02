#include <Arduino.h>
#include <Wire.h>
#include <stdio.h>
#include "rtrobot_tcs3448.h"

// G0 TCS3448 raw-channel debug firmware.
// ASCII line protocol, 115200 8N1.
// Commands: I = info, R <n> = capture n frames, S = single frame, ? = help.

RTrobot_TCS3448 tcs;
rtrobot_tcs3448_dev_t dev = {0};
rtrobot_tcs3448_data_t data = {0};

static uint8_t  current_atime = 35;
static uint16_t current_astep = 999;
static uint8_t  current_gain  = TCS3448_GAIN_X128;
static const uint8_t  SDA_PIN = 20;
static const uint8_t  SCL_PIN = 21;

static bool sensor_ok = false;
static String cmd;

static float integrationMs() {
    return (float)((uint32_t)(current_atime + 1) * (uint32_t)(current_astep + 1)) * 2.78f / 1000.0f;
}

static const char* gainLabel(uint8_t gain) {
    static const char* labels[] = {"x0.5", "x1", "x2", "x4", "x8", "x16", "x32",
                                   "x64", "x128", "x256", "x512", "x1024", "x2048"};
    return gain <= TCS3448_GAIN_X2048 ? labels[gain] : "?";
}

static void printInfo() {
    Serial.printf(
        "#INFO,sensor=TCS3448,id=%s,atime=%u,astep=%u,gain_idx=%u,gain=%s,integration_ms=%.2f,smux=18,agc=off\n",
        sensor_ok ? "OK" : "FAIL", current_atime, current_astep, current_gain, gainLabel(current_gain),
        integrationMs());
}

static void printHelp() {
    Serial.println("#HELP,I|R <n>|S|G <0..12>|T <atime> <astep>|?");
}

static bool readFrame(uint16_t* ch, int* sat_digital, int* sat_analog, uint8_t attempts = 60) {
    for (uint8_t i = 0; i < attempts; i++) {
        if (tcs.readAllChannels(&data)) {
            ch[0] = data.f1;  ch[1] = data.f2;  ch[2] = data.fz;
            ch[3] = data.f3;  ch[4] = data.f4;  ch[5] = data.fy;
            ch[6] = data.f5;  ch[7] = data.fxl; ch[8] = data.f6;
            ch[9] = data.f7;  ch[10] = data.f8; ch[11] = data.nir;
            ch[12] = data.vis_1;

            // Status reads can disturb the measurement sequence on this board.
            // For the first debug pass, keep status unknown and infer saturation
            // from the raw counts offline.
            *sat_digital = -1;
            *sat_analog = -1;
            return true;
        }
        delay(10);
    }
    return false;
}

static void printFrame(uint16_t frame, const uint16_t* ch, int sat_digital, int sat_analog) {
    char buf[512];
    snprintf(buf, sizeof(buf),
             "#FRAME,ms=%lu,frame=%u,f1=%u,f2=%u,fz=%u,f3=%u,f4=%u,fy=%u,f5=%u,fxl=%u,f6=%u,f7=%u,f8=%u,nir=%u,vis=%u,sat_digital=%d,sat_analog=%d",
             (unsigned long)millis(), frame,
             ch[0], ch[1], ch[2], ch[3], ch[4], ch[5], ch[6],
             ch[7], ch[8], ch[9], ch[10], ch[11], ch[12],
             sat_digital, sat_analog);
    Serial.println(buf);
}

static void capture(uint16_t frames) {
    if (!sensor_ok) {
        Serial.println("#ERROR,code=SENSOR_NOT_READY");
        return;
    }
    Serial.printf("#BEGIN,%u\n", frames);
    // Discard two frames after a gain/integration change; the first frames can be transient.
    for (uint8_t warm = 0; warm < 2; warm++) {
        delay((uint16_t)(integrationMs() * 2.0f + 100.0f));
        uint16_t ch[13] = {0};
        int sat_digital = -1;
        int sat_analog = -1;
        if (!readFrame(ch, &sat_digital, &sat_analog)) {
            Serial.printf("#ERROR,code=I2C_READ,warmup=%u\n", warm);
            return;
        }
    }
    for (uint16_t i = 1; i <= frames; i++) {
        delay((uint16_t)(integrationMs() * 2.0f + 100.0f));  // leave margin for long integrations
        uint16_t ch[13] = {0};
        int sat_digital = -1;
        int sat_analog = -1;
        if (!readFrame(ch, &sat_digital, &sat_analog)) {
            Serial.printf("#ERROR,code=I2C_READ,frame=%u\n", i);
            return;
        }
        printFrame(i, ch, sat_digital, sat_analog);
    }
    Serial.printf("#DONE,%u\n", frames);
}

static void handleCommand(String line) {
    line.trim();
    if (line == "I") {
        printInfo();
    } else if (line == "?") {
        printHelp();
    } else if (line == "S") {
        capture(1);
    } else if (line.startsWith("G ")) {
        int gain = line.substring(2).toInt();
        if (gain >= 0 && gain <= TCS3448_GAIN_X2048) {
            tcs.setGain((uint8_t)gain);
            current_gain = (uint8_t)gain;
            printInfo();
        } else {
            Serial.println("#ERROR,code=BAD_GAIN");
        }
    } else if (line.startsWith("T ")) {
        int first = line.indexOf(' ', 2);
        if (first > 0) {
            int atime = line.substring(2, first).toInt();
            int astep = line.substring(first + 1).toInt();
            if (atime >= 0 && atime <= 255 && astep >= 0 && astep <= 65535) {
                current_atime = (uint8_t)atime;
                current_astep = (uint16_t)astep;
                tcs.setIntegration(current_atime, current_astep);
                printInfo();
            } else {
                Serial.println("#ERROR,code=BAD_INTEGRATION");
            }
        } else {
            Serial.println("#ERROR,code=BAD_INTEGRATION");
        }
    } else if (line.startsWith("R")) {
        long n = line.substring(1).toInt();
        if (n <= 0 || n > 1000) n = 30;
        capture((uint16_t)n);
    } else {
        Serial.println("#ERROR,code=UNKNOWN_CMD");
    }
}

void setup() {
    Serial.begin(115200);
    delay(1200);

    dev.operate_mode = TCS3448_OPERAT_MODE_PON | TCS3448_OPERAT_MODE_ALS_EN | TCS3448_OPERAT_MODE_WEN;
    dev.wen_mode = true;
    dev.wait_time = 38;
    dev.als_gain = current_gain;
    dev.adc_step = current_astep;
    dev.adc_time = current_atime;
    dev.smux_mode = AUTO_SMUX_MODE_18_CHAN;

    sensor_ok = tcs.begin(&dev, SDA_PIN, SCL_PIN);
    if (!sensor_ok) {
        Serial.println("#ERROR,code=SENSOR_INIT");
    } else {
        sensor_ok = tcs.getID();
        if (!sensor_ok) Serial.println("#ERROR,code=SENSOR_ID");
    }
    printInfo();
    Serial.println("#READY");
    Serial.flush();
}

void loop() {
    while (Serial.available()) {
        char c = (char)Serial.read();
        if (c == '\n' || c == '\r') {
            if (cmd.length() > 0) {
                handleCommand(cmd);
                cmd = "";
            }
        } else if (cmd.length() < 64) {
            cmd += c;
        }
    }
    delay(2);
}
