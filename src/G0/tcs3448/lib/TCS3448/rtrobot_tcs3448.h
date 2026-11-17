/*********************************************************
 * rtrobot_tcs3448.h
 * Copyright (c) 2012 - 2025 RTrobot Inc.
 *
 * Unless otherwise stated, the use of this software is subject to the following conditions:
 * 1. Any form of redistribution must include the original copyright notice and the following disclaimer.
 * 2. Not for commercial use without explicit written permission, including but not limited to sales, licensing, or commercial support.
 * 3. Any modifications to this software must be clearly marked with attribution and documented in the modified files.
 * 4. If modifications are made, they must be clearly indicated in the modified files.
 * 5. Without explicit written permission, the names of the authors or original contributors may not be used to endorse or promote derived products.
 *
 * This software is provided "as is," without any warranties of any kind, express or implied, including but not limited to the warranties of merchantability or fitness for a particular purpose.
 * The authors are not liable for any direct, indirect, incidental, special, exemplary, or consequential damages arising in any way out of the use of this software.
 *********************************************************/
#ifndef RTROBOT_TCS3448_H
#define RTROBOT_TCS3448_H

#include <Arduino.h>
#include <Wire.h>

/**
 * @brief I2C address of the TCS3448 sensor.
 */
#define TCS3448_I2C_ADDRESS 0x59

//==============================================================================
// REGISTER DEFINITIONS (Internal use)
//==============================================================================
// Register Bank 1 (REG_BANK = 1)
#define TCS3448_REG_AUXID	0x58
#define TCS3448_REG_REVID	0x59
#define TCS3448_REG_ID	0x5A
#define TCS3448_REG_CFG_10	0x65
#define TCS3448_REG_CFG_12	0x66
#define TCS3448_REG_GPIO	0x6B
// Register Bank 0 (REG_BANK = 0)
#define TCS3448_REG_ENABLE	0x80
#define TCS3448_REG_ATIME	0x81
#define TCS3448_REG_WTIME	0x83
#define TCS3448_REG_ALS_TH_L_LSB	0x84
#define TCS3448_REG_ALS_TH_L_MSB	0x85
#define TCS3448_REG_ALS_TH_H_LSB	0x86
#define TCS3448_REG_ALS_TH_H_MSB	0x87
#define TCS3448_REG_STATUS	0x93
#define TCS3448_REG_ASTATUS	0x94
#define TCS3448_REG_ADATA0_L	0x95
#define TCS3448_REG_ADATA17_H	0xB8
#define TCS3448_REG_STATUS_2	0x90
#define TCS3448_REG_STATUS_3	0x91
#define TCS3448_REG_STATUS_5	0xBB
#define TCS3448_REG_STATUS_4	0xBC
#define TCS3448_REG_CFG_0	0xBF
#define TCS3448_REG_CFG_1	0xC6
#define TCS3448_REG_CFG_3	0xC7
#define TCS3448_REG_CFG_6	0xF5
#define TCS3448_REG_CFG_8	0xC9
#define TCS3448_REG_CFG_9	0xCA
#define TCS3448_REG_PERS	0xCF
#define TCS3448_REG_ASTEP	0xD4
#define TCS3448_REG_CFG_20	0xD6
#define TCS3448_REG_LED		0xCD
#define TCS3448_REG_AGC_GAIN_MAX	0xD7
#define TCS3448_REG_AZ_CONFIG	0xDE
#define TCS3448_REG_FD_TIME_1	0xE0
#define TCS3448_REG_FD_TIME_2	0xE2
#define TCS3448_REG_FD_CFG_0	0xDF
#define TCS3448_REG_FD_STATUS	0xE3
#define TCS3448_REG_INTENAB	0xF9
#define TCS3448_REG_CONTROL	0xFA
#define TCS3448_REG_FIFO_MAP	0xFC
#define TCS3448_REG_FIFO_LVL	0xFD
#define TCS3448_REG_FDATA	0xFE

//==============================================================================
// PUBLIC MACROS AND DEFINITIONS
//==============================================================================
#define RTROBOT_ENABLE	1
#define RTROBOT_DISABLE	0

#define TCS3448_INTENAB_MODE_ASIEN	7
#define TCS3448_INTENAB_MODE_ALS_IEN	3
#define TCS3448_INTENAB_MODE_FIEN	2
#define TCS3448_INTENAB_MODE_SIEN	0

#define TCS3448_OPERAT_MODE_FDEN    (1<<6)
#define TCS3448_OPERAT_MODE_SMUXEN	(1<<4)
#define TCS3448_OPERAT_MODE_WEN	    (1<<3)
#define TCS3448_OPERAT_MODE_ALS_EN	(1<<1)
#define TCS3448_OPERAT_MODE_PON	    (1<<0)

#define TCS3448_GAIN_X0_5   0
#define TCS3448_GAIN_X1     1
#define TCS3448_GAIN_X2     2
#define TCS3448_GAIN_X4     3
#define TCS3448_GAIN_X8     4
#define TCS3448_GAIN_X16    5
#define TCS3448_GAIN_X32    6
#define TCS3448_GAIN_X64    7
#define TCS3448_GAIN_X128   8
#define TCS3448_GAIN_X256   9
#define TCS3448_GAIN_X512   10
#define TCS3448_GAIN_X1024  11
#define TCS3448_GAIN_X2048  12

typedef enum {
	AUTO_SMUX_MODE_6_CHAN  = 0,
	AUTO_SMUX_MODE_12_CHAN = 2,
	AUTO_SMUX_MODE_18_CHAN = 3
} rtrobot_tcs3448_smux_mode_t;

typedef struct
{
	uint8_t operate_mode;
	bool wen_mode;
	uint8_t wait_time;
	uint8_t adc_time;
	uint16_t adc_step;
	uint16_t flicker_time;
	uint8_t flicker_gain;
	uint8_t als_gain;
	rtrobot_tcs3448_smux_mode_t smux_mode;
	uint32_t adc_fullscale;
	float integration_time_ms;
	float als_gain_multiplier;
} rtrobot_tcs3448_dev_t;

typedef struct
{
	bool als_or_flicker_saturation;
	bool als_interrupt_triggered;
	bool fifo_interrupt_triggered;
	bool system_interrupt_triggered;
	bool als_measurement_valid;
	bool digital_saturation;
	bool analog_saturation;
	bool flicker_analog_saturation;
	bool flicker_digital_saturation;
	bool als_interrupt_high;
	bool als_interrupt_low;
	bool fifo_overflow;
	bool over_temperature;
	bool flicker_trigger_error;
	bool als_trigger_error;
	bool is_in_sleep_after_interrupt;
	bool is_initializing;
	bool flicker_status_changed;
	bool smux_command_finished;
	bool flicker_measurement_valid;
	bool flicker_saturation_detected;
	bool flicker_120hz_valid;
	bool flicker_100hz_valid;
	bool is_flickering_at_120hz;
	bool is_flickering_at_100hz;
	uint8_t raw_status;
	uint8_t raw_status2;
	uint8_t raw_status3;
	uint8_t raw_status4;
	uint8_t raw_status5;
	uint8_t raw_fd_status;
} rtrobot_tcs3448_status_t;

typedef struct {
	bool store_astatus;
	bool store_flicker;
	bool store_ch0;
	bool store_ch1;
	bool store_ch2;
	bool store_ch3;
	bool store_ch4;
	bool store_ch5;
} rtrobot_tcs3448_fifo_config_t;

typedef struct {
	uint16_t f1, f2, f3, f4, f5, f6, f7, f8;
	uint16_t fz, fy, fxl, nir;
	uint16_t vis_1, vis_2, vis_3;
	uint16_t flicker_data;
	uint8_t asat_status;
	uint8_t again_status;
	uint8_t astatus_raw;
	float cct;
	float lux;
	float x, y, z;
	float cie_x;
	float cie_y;
} rtrobot_tcs3448_data_t;


class RTrobot_TCS3448 {
public:
    RTrobot_TCS3448();
    bool begin(rtrobot_tcs3448_dev_t* dev_config);
    bool begin(rtrobot_tcs3448_dev_t* dev_config, int sda, int scl);
    bool getID(void);
    void softwareReset(void);

    void setALSIntegration();
    void setIntegration(uint8_t atime, uint16_t astep);
    void setALSGain();
    void setGain(uint8_t gain);
    uint8_t getGain();
    int8_t configFlickerEngine();
    void setFlickerConfig(uint16_t time, uint8_t gain, bool enable);
    void setOperateMode();
    void setLowPowerMode(bool state);
    
    int8_t setInterruptChannels(uint8_t channels, uint16_t max, uint16_t min, uint8_t count);
    void setInterruptFlicker(bool state);
    void setInterruptMode(uint8_t mode, uint8_t status);

    void setLED(uint8_t enable, uint8_t value);
    void setGPIOAsInput(bool inverted);
    void setGPIOAsOutput(bool inverted);
    void setGPIOOutputLevel(uint8_t level);
    uint8_t getGPIOInput(void);

    void setSmuxMode();
    void setAutozeroFreq(uint8_t freq_val);
    void triggerManualAutozero();

    int8_t getStatus(rtrobot_tcs3448_status_t* status_data);
    void clearSaturationStatus(void);
    uint8_t readStatus2(void);
    uint8_t readStatus4(void);
    bool readAllChannels(rtrobot_tcs3448_data_t* data);
    int8_t readRawFrame(uint8_t* astatus, uint8_t* status2, uint8_t* status4, uint16_t* adata18);
    void calculateCCTLux(rtrobot_tcs3448_data_t* data);

    void fifoConfig(const rtrobot_tcs3448_fifo_config_t* config);
    void fifoClear(void);
    void fifoSetInterrupt(uint8_t threshold, bool enable);
    uint8_t fifoGetLevel(void);
    int8_t fifoReadALSEntries(uint16_t* buffer, uint8_t count);
    int8_t fifoReadFlickerWords(uint16_t* buffer, uint8_t count);
    
    // Low level write for advanced use (e.g., enabling flicker without re-init)
    int8_t writeRegister(uint8_t reg_addr, uint8_t* data, uint32_t length);

private:
    rtrobot_tcs3448_dev_t _dev;
    uint8_t _i2caddr;

    void _setConfigMode(uint8_t value);
    int8_t _read(uint8_t reg_addr, uint8_t* rev_data, uint32_t length);
    int8_t _write(uint8_t reg_addr, uint8_t* rev_data, uint32_t length);
    uint8_t _modifyBit(uint8_t current_value, uint8_t bit_position, int state);
};

#endif //RTROBOT_TCS3448_H