#include "oled.h"

OLED oled;

OLED::OLED() : u8g2(nullptr) {}

void OLED::begin(uint8_t sck, uint8_t mosi, uint8_t cs, uint8_t dc, uint8_t reset) {
    u8g2 = new U8G2_SSD1306_128X64_NONAME_F_4W_SW_SPI(U8G2_R0, sck, mosi, cs, dc, reset);
    u8g2->begin();
}

void OLED::render(oled_draw_cb_t draw_cb) {
    if (!u8g2) return;
    u8g2->clearBuffer();
    if (draw_cb) draw_cb(*u8g2);
    u8g2->sendBuffer();
}
