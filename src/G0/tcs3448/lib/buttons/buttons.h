#ifndef BUTTONS_H
#define BUTTONS_H

#include <Arduino.h>

#define BTN_COUNT 6

class Buttons {
public:
    void begin(const uint8_t pins[BTN_COUNT]);
    uint8_t read();
    int8_t waitAny();
    bool isPressed(uint8_t n);
    bool pressed(uint8_t n);

private:
    uint8_t  _pins[BTN_COUNT];
    bool     _prev[BTN_COUNT];
    bool     _last[BTN_COUNT];
    bool     _stable[BTN_COUNT];
    uint32_t _change_t0[BTN_COUNT];
};

extern Buttons buttons;

#endif
