#ifndef OLED_H
#define OLED_H

#include <Arduino.h>
#include <U8g2lib.h>

typedef void (*oled_draw_cb_t)(U8G2& u8g2);

class OLED {
public:
    OLED();
    void begin(uint8_t sck, uint8_t mosi, uint8_t cs, uint8_t dc, uint8_t reset);
    void render(oled_draw_cb_t draw_cb);
    U8G2_SSD1306_128X64_NONAME_F_4W_SW_SPI* u8g2;
};

extern OLED oled;

#endif
