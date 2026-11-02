#include "buttons.h"

Buttons buttons;

void Buttons::begin(const uint8_t pins[BTN_COUNT]) {
    for (int i = 0; i < BTN_COUNT; i++) {
        _pins[i] = pins[i];
        pinMode(_pins[i], INPUT_PULLUP);
        _prev[i] = false;
    }
}

uint8_t Buttons::read() {
    uint8_t mask = 0;
    for (int i = 0; i < BTN_COUNT; i++) {
        if (digitalRead(_pins[i]) == LOW) {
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
