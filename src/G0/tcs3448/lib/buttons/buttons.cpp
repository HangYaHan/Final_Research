#include "buttons.h"

static const uint32_t DEBOUNCE_MS = 25;

Buttons buttons;

void Buttons::begin(const uint8_t pins[BTN_COUNT]) {
    for (int i = 0; i < BTN_COUNT; i++) {
        _pins[i] = pins[i];
        pinMode(_pins[i], INPUT_PULLUP);
        _prev[i] = false;
        _last[i] = false;
        _stable[i] = false;
        _change_t0[i] = millis();
    }
}

uint8_t Buttons::read() {
    uint8_t mask = 0;
    uint32_t now = millis();
    for (int i = 0; i < BTN_COUNT; i++) {
        bool raw = (digitalRead(_pins[i]) == LOW);
        if (raw != _last[i]) {
            _last[i] = raw;
            _change_t0[i] = now;
        }
        if (now - _change_t0[i] >= DEBOUNCE_MS) {
            _stable[i] = _last[i];
        }
        if (_stable[i]) {
            mask |= (1 << i);
        }
    }
    return mask;
}

bool Buttons::pressed(uint8_t n) {
    if (n >= BTN_COUNT) return false;
    bool cur = (digitalRead(_pins[n]) == LOW);
    bool edge = (cur && !_prev[n]);
    _prev[n] = cur;
    return edge;
}

int8_t Buttons::waitAny() {
    while (true) {
        for (int i = 0; i < BTN_COUNT; i++) {
            if (digitalRead(_pins[i]) == LOW) {
                delay(50);
                if (digitalRead(_pins[i]) == LOW) {
                    while (digitalRead(_pins[i]) == LOW);
                    return i;
                }
            }
        }
        delay(10);
    }
}

bool Buttons::isPressed(uint8_t n) {
    if (n >= BTN_COUNT) return false;
    return digitalRead(_pins[n]) == LOW;
}
