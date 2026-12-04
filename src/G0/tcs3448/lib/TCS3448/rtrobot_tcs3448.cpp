/*********************************************************
 * rtrobot_tcs3448.cpp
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
#include "rtrobot_tcs3448.h"
#include <math.h>

// --- Calibration data from ams OSRAM official EVK file ---
const float GAIN_CORRECTION_MATRIX[13][13] = {
	// ... (COPIA Y PEGA AQUÍ LA MATRIZ COMPLETA GAIN_CORRECTION_MATRIX DE TU ARCHIVO .c) ...
	{1.149,1.1,1.06,1.07,1.063,1.051,1.062,1.056,1.049,1.04,1.08,1.038,1.065},
    {1.09,1.128,1.064,1.071,1.063,1.05,1.068,1.055,1.047,1.039,1.075,1.038,1.085},
    {1.083,1.086,1.062,1.07,1.062,1.049,1.057,1.053,1.045,1.038,1.063,1.037,1.069},
    {1.059,1.068,1.056,1.066,1.058,1.046,1.051,1.051,1.044,1.036,1.059,1.035,1.053},
    {1.1,1.109,1.096,1.108,1.099,1.089,1.091,1.092,1.082,1.078,1.1,1.076,1.088},
    {1.099,1.109,1.096,1.108,1.099,1.089,1.091,1.092,1.082,1.078,1.1,1.075,1.087},
    {1.088,1.096,1.085,1.097,1.087,1.078,1.079,1.08,1.071,1.067,1.087,1.064,1.076},
    {1.083,1.091,1.078,1.09,1.079,1.072,1.072,1.073,1.064,1.062,1.08,1.057,1.069},
    {1.076,1.084,1.072,1.085,1.074,1.066,1.062,1.067,1.055,1.056,1.074,1.051,1.061},
    {1.067,1.074,1.063,1.075,1.064,1.059,1.055,1.058,1.049,1.051,1.064,1.044,1.053},
    {1,1,1,1,1,1,1,1,1,1,1,1,1},
    {1.033303799,1.034763846,1.029855028,1.036911191,0.988150555,1.029003533,1.021363211,0.987620863,1.021713366,1.040108258,0.987417711,1.019481392,0.987270087},
    {0.986859134,0.980877244,0.946976891,0.985535329,0.926243932,0.95981477,1.007963878,0.942685213,1.007630558,1.025459975,0.92869626,1.00129663,1.04127521}
};
const float CORRECTION_FACTOR[13] = { 1.0f, 1.0f, 1.0f, 1.0f, 1.0f, 1.0f, 1.0f, 1.0f, 1.0f, 1.0f, 1.0f, 1.0f, 1.0f };
const float OFFSET[13] = { 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 0.0f };

const float XYZ_CONVERSION_MATRIX[13][3] = {
	// ... (COPIA Y PEGA AQUÍ LA MATRIZ COMPLETA XYZ_CONVERSION_MATRIX DE TU ARCHIVO .c) ...
    {0.51008469,0.25188446,1.48497308},
    {1.702797,0.44736992,6.76657847},
    {2.99695431,1.34363309,14.79729231},
    {2.13918056,1.56570601,11.85907489},
    {1.5780188,8.20791291,2.89969381},
    {10.66038855,14.27985823,1.86158334},
    {0,0,-0},
    {13.66798389,11.69684981,0.33849176},
    {11.13950275,5.3173325,0.17942431},
    {2.43641207,1.22424397,0.10951509},
    {0.15333458,0.12389889,0.13886752},
    {-0.07564432,-0.3191039,7.1464946},
    {0,0,0},
};
const float LUX_CORRECTION_FACTOR = 683.0f;

RTrobot_TCS3448::RTrobot_TCS3448() {
    _i2caddr = TCS3448_I2C_ADDRESS;
}

bool RTrobot_TCS3448::begin(rtrobot_tcs3448_dev_t* dev_config) {
    if (dev_config == NULL) return false;
    
    memcpy(&_dev, dev_config, sizeof(rtrobot_tcs3448_dev_t));

    Wire.begin();

    if (!getID()) return false;

    softwareReset();

    configFlickerEngine();
    setALSIntegration();
    setALSGain();
    setSmuxMode();
    setOperateMode();

    return true;
}

bool RTrobot_TCS3448::begin(rtrobot_tcs3448_dev_t* dev_config, int sda, int scl) {
    if (dev_config == NULL) return false;

    memcpy(&_dev, dev_config, sizeof(rtrobot_tcs3448_dev_t));

    Wire.begin(sda, scl);

    if (!getID()) return false;

    softwareReset();

    configFlickerEngine();
    setALSIntegration();
    setALSGain();
    setSmuxMode();
    setOperateMode();

    return true;
}

int8_t RTrobot_TCS3448::_read(uint8_t reg_addr, uint8_t* rev_data, uint32_t length) {
    Wire.beginTransmission(_i2caddr);
    Wire.write(reg_addr);
    if (Wire.endTransmission(false) != 0) {
        return -1; // NACK on address write
    }

    if (Wire.requestFrom(_i2caddr, (uint8_t)length) != length) {
        return -2; // Didn't receive expected number of bytes
    }

    for (uint32_t i = 0; i < length; i++) {
        rev_data[i] = Wire.read();
    }
    return 0;
}

int8_t RTrobot_TCS3448::_write(uint8_t reg_addr, uint8_t* rev_data, uint32_t length) {
    Wire.beginTransmission(_i2caddr);
    Wire.write(reg_addr);
    for (uint32_t i = 0; i < length; i++) {
        Wire.write(rev_data[i]);
    }
    return Wire.endTransmission();
}

int8_t RTrobot_TCS3448::writeRegister(uint8_t reg_addr, uint8_t* data, uint32_t length) {
    return _write(reg_addr, data, length);
}

uint8_t RTrobot_TCS3448::_modifyBit(uint8_t current_value, uint8_t bit_position, int state) {
	if (bit_position > 7) return current_value;
	uint8_t mask = (1 << bit_position);
	if (state == 1) return current_value | mask;
	return current_value & (~mask);
}


bool RTrobot_TCS3448::getID(void) {
	_setConfigMode(RTROBOT_ENABLE);
	uint8_t rev_data[3] = { 0 };
	_read(TCS3448_REG_AUXID, rev_data, 3);
	_setConfigMode(RTROBOT_DISABLE);
	return (rev_data[2] == 0x81);
}

void RTrobot_TCS3448::softwareReset(void) {
	uint8_t send_data = 0x08;
	_write(TCS3448_REG_CONTROL, &send_data, 1);
	delay(20);
}

void RTrobot_TCS3448::setALSIntegration() {
	uint32_t fullscale = (uint32_t)(_dev.adc_time + 1) * (_dev.adc_step + 1);
	_dev.adc_fullscale = (fullscale > 65535) ? 65535 : fullscale;
	_dev.integration_time_ms = (float)fullscale * 2.78f / 1000.0f;

	uint8_t astep_bytes[2];
	astep_bytes[0] = (_dev.adc_step >> 0) & 0xFF;
	astep_bytes[1] = (_dev.adc_step >> 8) & 0xFF;

	_write(TCS3448_REG_ATIME, &_dev.adc_time, 1);
	_write(TCS3448_REG_ASTEP, astep_bytes, 2);
}

bool RTrobot_TCS3448::restartALS(uint8_t atime, uint16_t astep, uint8_t gain,
                                 uint8_t mode, uint8_t wait) {
    uint8_t stopped = mode & ~TCS3448_OPERAT_MODE_ALS_EN;
    uint8_t step[2] = {uint8_t(astep), uint8_t(astep >> 8)};
    uint8_t actual_time, actual_step[2], actual_gain, actual_mode, actual_wait;
    if (_write(TCS3448_REG_ENABLE, &stopped, 1) != 0 ||
        _read(TCS3448_REG_ENABLE, &actual_mode, 1) != 0 || actual_mode != stopped ||
        _write(TCS3448_REG_ATIME, &atime, 1) != 0 ||
        _write(TCS3448_REG_ASTEP, step, 2) != 0 ||
        _write(TCS3448_REG_CFG_1, &gain, 1) != 0 ||
        _write(TCS3448_REG_WTIME, &wait, 1) != 0 ||
        _read(TCS3448_REG_ATIME, &actual_time, 1) != 0 || actual_time != atime ||
        _read(TCS3448_REG_ASTEP, actual_step, 2) != 0 ||
        actual_step[0] != step[0] || actual_step[1] != step[1] ||
        _read(TCS3448_REG_CFG_1, &actual_gain, 1) != 0 || (actual_gain & 0x0F) != gain ||
        _read(TCS3448_REG_WTIME, &actual_wait, 1) != 0 || actual_wait != wait ||
        _write(TCS3448_REG_ENABLE, &mode, 1) != 0 ||
        _read(TCS3448_REG_ENABLE, &actual_mode, 1) != 0 || actual_mode != mode) {
        return false;
    }
    // The storage application owns this exposure and uses the frame-latched gain.
    return true;
}

void RTrobot_TCS3448::setIntegration(uint8_t atime, uint16_t astep) {
	_dev.adc_time = atime;
	_dev.adc_step = astep;
	setALSIntegration();
}

void RTrobot_TCS3448::setALSGain() {
	switch (_dev.als_gain) {
		case TCS3448_GAIN_X0_5: _dev.als_gain_multiplier = 0.5f; break;
		case TCS3448_GAIN_X1: _dev.als_gain_multiplier = 1.0f; break;
		case TCS3448_GAIN_X2: _dev.als_gain_multiplier = 2.0f; break;
		case TCS3448_GAIN_X4: _dev.als_gain_multiplier = 4.0f; break;
		case TCS3448_GAIN_X8: _dev.als_gain_multiplier = 8.0f; break;
		case TCS3448_GAIN_X16: _dev.als_gain_multiplier = 16.0f; break;
		case TCS3448_GAIN_X32: _dev.als_gain_multiplier = 32.0f; break;
		case TCS3448_GAIN_X64: _dev.als_gain_multiplier = 64.0f; break;
		case TCS3448_GAIN_X128: _dev.als_gain_multiplier = 128.0f; break;
		case TCS3448_GAIN_X256: _dev.als_gain_multiplier = 256.0f; break;
		case TCS3448_GAIN_X512: _dev.als_gain_multiplier = 512.0f; break;
		case TCS3448_GAIN_X1024: _dev.als_gain_multiplier = 1024.0f; break;
		case TCS3448_GAIN_X2048: _dev.als_gain_multiplier = 2048.0f; break;
		default: _dev.als_gain_multiplier = 1.0f; break;
	}
	_write(TCS3448_REG_CFG_1, &_dev.als_gain, 1);
}

void RTrobot_TCS3448::setGain(uint8_t gain) {
    if (gain > TCS3448_GAIN_X2048) gain = TCS3448_GAIN_X2048;
    _dev.als_gain = gain;
    setALSGain();
}

uint8_t RTrobot_TCS3448::getGain() {
    return _dev.als_gain;
}

int8_t RTrobot_TCS3448::configFlickerEngine() {
	if (_dev.flicker_time > 0x07FF) return -1;
	if (_dev.flicker_gain > TCS3448_GAIN_X2048) return -1;

	uint8_t fd_time1_data = (uint8_t)(_dev.flicker_time & 0xFF);
	uint8_t time_high_3bits = (uint8_t)((_dev.flicker_time >> 8) & 0x07);
	uint8_t gain_shifted = (uint8_t)(_dev.flicker_gain << 3);
	uint8_t fd_time2_data = gain_shifted | time_high_3bits;

	_write(TCS3448_REG_FD_TIME_1, &fd_time1_data, 1);
	_write(TCS3448_REG_FD_TIME_2, &fd_time2_data, 1);
	return 0;
}

void RTrobot_TCS3448::setOperateMode() {
	if (_dev.wen_mode) {
		_write(TCS3448_REG_WTIME, &_dev.wait_time, 1);
    }
	_write(TCS3448_REG_ENABLE, &_dev.operate_mode, 1);
}


void RTrobot_TCS3448::setLowPowerMode(bool state) {
	if (state) {
		uint8_t send_data = TCS3448_OPERAT_MODE_PON;
		_write(TCS3448_REG_ENABLE, &send_data, 1);
		send_data = 1 << 5;
		_write(TCS3448_REG_CFG_0, &send_data, 1);
	} else {
		uint8_t send_data = 0x00;
		_write(TCS3448_REG_CFG_0, &send_data, 1);
		_write(TCS3448_REG_ENABLE, &_dev.operate_mode, 1);
	}
}

int8_t RTrobot_TCS3448::setInterruptChannels(uint8_t channels, uint16_t max, uint16_t min, uint8_t count) {
	if (count > 15 || max <= min || channels > 5) return -1;

	uint8_t send_data[4];
	send_data[0] = (min >> 0) & 0xff;
	send_data[1] = (min >> 8) & 0xff;
	send_data[2] = (max >> 0) & 0xff;
	send_data[3] = (max >> 8) & 0xff;
	_write(TCS3448_REG_ALS_TH_L_LSB, send_data, 4);
	_write(TCS3448_REG_PERS, &count, 1);
	_setConfigMode(RTROBOT_ENABLE);
	_write(TCS3448_REG_CFG_12, &channels, 1);
	_setConfigMode(RTROBOT_DISABLE);
	setInterruptMode(TCS3448_INTENAB_MODE_ALS_IEN, RTROBOT_ENABLE);
	return 0;
}

void RTrobot_TCS3448::setInterruptFlicker(bool state) {
	_setConfigMode(RTROBOT_DISABLE);
	if (state) {
		uint8_t send_data = 0x40;
		_write(TCS3448_REG_CFG_9, &send_data, 1);
		setInterruptMode(TCS3448_INTENAB_MODE_SIEN, RTROBOT_ENABLE);
	} else {
		uint8_t send_data = 0x00;
		_write(TCS3448_REG_CFG_9, &send_data, 1);
	}
}

void RTrobot_TCS3448::setInterruptMode(uint8_t mode, uint8_t status) {
	_setConfigMode(RTROBOT_DISABLE);
	uint8_t send_data = 0x00;
	_read(TCS3448_REG_INTENAB, &send_data, 1);
	send_data = _modifyBit(send_data, mode, status);
	_write(TCS3448_REG_INTENAB, &send_data, 1);
}

void RTrobot_TCS3448::_setConfigMode(uint8_t value) {
	uint8_t send_data = 0x00;
	_read(TCS3448_REG_CFG_0, &send_data, 1);
	send_data = _modifyBit(send_data, 4, value);
	_write(TCS3448_REG_CFG_0, &send_data, 1);
}

void RTrobot_TCS3448::setLED(uint8_t enable, uint8_t value) {
	uint8_t send_data = value & 0x7F;
	send_data = _modifyBit(send_data, 7, enable);
	_write(TCS3448_REG_LED, &send_data, 1);
}

void RTrobot_TCS3448::setGPIOAsInput(bool inverted) {
	uint8_t gpio_config = (1 << 2);
	if (inverted) gpio_config |= (1 << 3);
	_setConfigMode(RTROBOT_ENABLE);
	_write(TCS3448_REG_GPIO, &gpio_config, 1);
	_setConfigMode(RTROBOT_DISABLE);
}

void RTrobot_TCS3448::setGPIOAsOutput(bool inverted) {
	uint8_t gpio_config = (1 << 1);
	if (inverted) gpio_config |= (1 << 3);
	_setConfigMode(RTROBOT_ENABLE);
	_write(TCS3448_REG_GPIO, &gpio_config, 1);
	_setConfigMode(RTROBOT_DISABLE);
}

void RTrobot_TCS3448::setGPIOOutputLevel(uint8_t level) {
	uint8_t send_data = 0x00;
	_setConfigMode(RTROBOT_ENABLE);
	_read(TCS3448_REG_GPIO, &send_data, 1);
	send_data = _modifyBit(send_data, 1, level);
	_write(TCS3448_REG_GPIO, &send_data, 1);
	_setConfigMode(RTROBOT_DISABLE);
}

uint8_t RTrobot_TCS3448::getGPIOInput(void) {
	uint8_t rev_data = 0x00;
	_setConfigMode(RTROBOT_ENABLE);
	_read(TCS3448_REG_GPIO, &rev_data, 1);
	_setConfigMode(RTROBOT_DISABLE);
	return rev_data & 0x01;
}

void RTrobot_TCS3448::setAutozeroFreq(uint8_t freq_val) {
	_write(TCS3448_REG_AZ_CONFIG, &freq_val, 1);
}

void RTrobot_TCS3448::triggerManualAutozero() {
	uint8_t original_enable_state = 0;
	_read(TCS3448_REG_ENABLE, &original_enable_state, 1);
	uint8_t temp_enable = original_enable_state & ~(1 << 1);
	_write(TCS3448_REG_ENABLE, &temp_enable, 1);
	uint8_t control_reg = 0x00;
	_read(TCS3448_REG_CONTROL, &control_reg, 1);
	control_reg = _modifyBit(control_reg, 2, 1);
	_write(TCS3448_REG_CONTROL, &control_reg, 1);
	delay(15);
	_write(TCS3448_REG_ENABLE, &original_enable_state, 1);
}

int8_t RTrobot_TCS3448::getStatus(rtrobot_tcs3448_status_t* status_data) {
    int8_t i2c_status;
	_setConfigMode(RTROBOT_DISABLE);
	i2c_status = _read(TCS3448_REG_STATUS, &status_data->raw_status, 1); if (i2c_status != 0) return i2c_status;
	i2c_status = _read(TCS3448_REG_STATUS_2, &status_data->raw_status2, 1); if (i2c_status != 0) return i2c_status;
	i2c_status = _read(TCS3448_REG_STATUS_3, &status_data->raw_status3, 1); if (i2c_status != 0) return i2c_status;
	i2c_status = _read(TCS3448_REG_STATUS_5, &status_data->raw_status5, 1); if (i2c_status != 0) return i2c_status;
	i2c_status = _read(TCS3448_REG_STATUS_4, &status_data->raw_status4, 1); if (i2c_status != 0) return i2c_status;
	i2c_status = _read(TCS3448_REG_FD_STATUS, &status_data->raw_fd_status, 1); if (i2c_status != 0) return i2c_status;
	status_data->als_or_flicker_saturation = (status_data->raw_status >> 7) & 1;
	status_data->als_interrupt_triggered = (status_data->raw_status >> 3) & 1;
	status_data->fifo_interrupt_triggered = (status_data->raw_status >> 2) & 1;
	status_data->system_interrupt_triggered = (status_data->raw_status >> 0) & 1;
	status_data->als_measurement_valid = (status_data->raw_status2 >> 6) & 1;
	status_data->digital_saturation = (status_data->raw_status2 >> 4) & 1;
	status_data->analog_saturation = (status_data->raw_status2 >> 3) & 1;
	status_data->flicker_analog_saturation = (status_data->raw_status2 >> 1) & 1;
	status_data->flicker_digital_saturation = (status_data->raw_status2 >> 0) & 1;
	status_data->als_interrupt_high = (status_data->raw_status3 >> 5) & 1;
	status_data->als_interrupt_low = (status_data->raw_status3 >> 4) & 1;
	status_data->fifo_overflow = (status_data->raw_status4 >> 7) & 1;
	status_data->over_temperature = (status_data->raw_status4 >> 5) & 1;
	status_data->flicker_trigger_error = (status_data->raw_status4 >> 4) & 1;
	status_data->als_trigger_error = (status_data->raw_status4 >> 2) & 1;
	status_data->is_in_sleep_after_interrupt = (status_data->raw_status4 >> 1) & 1;
	status_data->is_initializing = (status_data->raw_status4 >> 0) & 1;
	status_data->flicker_status_changed = (status_data->raw_status5 >> 3) & 1;
	status_data->smux_command_finished = (status_data->raw_status5 >> 2) & 1;
	status_data->flicker_measurement_valid = (status_data->raw_fd_status >> 5) & 1;
	status_data->flicker_saturation_detected = (status_data->raw_fd_status >> 4) & 1;
	status_data->flicker_120hz_valid = (status_data->raw_fd_status >> 3) & 1;
	status_data->flicker_100hz_valid = (status_data->raw_fd_status >> 2) & 1;
	status_data->is_flickering_at_120hz = (status_data->raw_fd_status >> 1) & 1;
	status_data->is_flickering_at_100hz = (status_data->raw_fd_status >> 0) & 1;
	return 0;
}

void RTrobot_TCS3448::fifoConfig(const rtrobot_tcs3448_fifo_config_t* config) {
	uint8_t fifo_map_val = 0;
	if (config->store_astatus) fifo_map_val |= (1 << 0);
	if (config->store_ch0) fifo_map_val |= (1 << 1);
	if (config->store_ch1) fifo_map_val |= (1 << 2);
	if (config->store_ch2) fifo_map_val |= (1 << 3);
	if (config->store_ch3) fifo_map_val |= (1 << 4);
	if (config->store_ch4) fifo_map_val |= (1 << 5);
	if (config->store_ch5) fifo_map_val |= (1 << 6);
	_write(TCS3448_REG_FIFO_MAP, &fifo_map_val, 1);
	uint8_t fifo_cfg0_val = 0;
	_read(TCS3448_REG_FD_CFG_0, &fifo_cfg0_val, 1);
	fifo_cfg0_val = _modifyBit(fifo_cfg0_val, 7, config->store_flicker);
	_write(TCS3448_REG_FD_CFG_0, &fifo_cfg0_val, 1);
}

void RTrobot_TCS3448::fifoSetInterrupt(uint8_t threshold, bool enable) {
	uint8_t fifo_th_val;
	switch (threshold) {
		case 1: fifo_th_val = 0; break;
		case 4: fifo_th_val = 1; break;
		case 8: fifo_th_val = 2; break;
		case 16: fifo_th_val = 3; break;
		default: fifo_th_val = 2; break;
	}
	uint8_t cfg8_val = 0;
	_read(TCS3448_REG_CFG_8, &cfg8_val, 1);
	cfg8_val &= 0x3F;
	cfg8_val |= (fifo_th_val << 6);
	_write(TCS3448_REG_CFG_8, &cfg8_val, 1);
	setInterruptMode(TCS3448_INTENAB_MODE_FIEN, enable);
}

uint8_t RTrobot_TCS3448::fifoGetLevel(void) {
	uint8_t level = 0;
	_read(TCS3448_REG_FIFO_LVL, &level, 1);
	return level;
}

int8_t RTrobot_TCS3448::fifoReadALSEntries(uint16_t* buffer, uint8_t count) {
	if (buffer == NULL || count == 0) return -1;
	for (uint8_t i = 0; i < count; i++) {
		uint8_t data_bytes[2] = { 0 };
		_read(TCS3448_REG_FDATA, data_bytes, 2);
		buffer[i] = (uint16_t)(data_bytes[1] << 8) | data_bytes[0];
	}
	return 0;
}

void RTrobot_TCS3448::fifoClear(void) {
	uint8_t control_val = 0;
	_read(TCS3448_REG_CONTROL, &control_val, 1);
	control_val = _modifyBit(control_val, 1, 1);
	_write(TCS3448_REG_CONTROL, &control_val, 1);
}

void RTrobot_TCS3448::setSmuxMode() {
	uint8_t value = 0;
	_read(TCS3448_REG_CFG_20, &value, 1);
	value &= 0x9F;
	value |= (_dev.smux_mode << 5);
	_write(TCS3448_REG_CFG_20, &value, 1);
}

#define GET_16BIT_FROM_BUFFER(buffer, i) ((uint16_t)((buffer)[(i)*2+1] << 8) | (buffer)[(i)*2])

uint8_t RTrobot_TCS3448::readStatus2(void) {
    uint8_t value = 0;
    _read(TCS3448_REG_STATUS_2, &value, 1);
    return value;
}

uint8_t RTrobot_TCS3448::readStatus4(void) {
    uint8_t value = 0;
    _read(TCS3448_REG_STATUS_4, &value, 1);
    return value;
}

bool RTrobot_TCS3448::readAllChannels(rtrobot_tcs3448_data_t* data) {
    uint8_t status2_val = 0;
	if (_read(TCS3448_REG_STATUS_2, &status2_val, 1) != 0) return false;
	if (!((status2_val >> 6) & 1)) return false;

	uint8_t frame[37];
	if (_read(TCS3448_REG_ASTATUS, frame, sizeof(frame)) != 0) return false;
	uint8_t astatus_val = frame[0];
	data->status2_raw = status2_val;
	data->asat_status = (astatus_val >> 7) & 1;
	data->again_status = astatus_val & 0x0F;
	data->astatus_raw = astatus_val;

	const uint8_t* raw_data_buffer = frame + 1;

	switch (_dev.smux_mode) {
		case AUTO_SMUX_MODE_6_CHAN:
			data->fz = GET_16BIT_FROM_BUFFER(raw_data_buffer, 0);
			data->fy = GET_16BIT_FROM_BUFFER(raw_data_buffer, 1);
			data->fxl = GET_16BIT_FROM_BUFFER(raw_data_buffer, 2);
			data->nir = GET_16BIT_FROM_BUFFER(raw_data_buffer, 3);
			data->vis_1 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 4);
			break;
		case AUTO_SMUX_MODE_12_CHAN:
			data->fz = GET_16BIT_FROM_BUFFER(raw_data_buffer, 0);
			data->fy = GET_16BIT_FROM_BUFFER(raw_data_buffer, 1);
			data->fxl = GET_16BIT_FROM_BUFFER(raw_data_buffer, 2);
			data->nir = GET_16BIT_FROM_BUFFER(raw_data_buffer, 3);
			data->vis_1 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 4);
			data->f2 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 6);
			data->f3 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 7);
			data->f4 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 8);
			data->f6 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 9);
			data->vis_2 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 10);
			break;
		case AUTO_SMUX_MODE_18_CHAN:
			data->fz = GET_16BIT_FROM_BUFFER(raw_data_buffer, 0);
			data->fy = GET_16BIT_FROM_BUFFER(raw_data_buffer, 1);
			data->fxl = GET_16BIT_FROM_BUFFER(raw_data_buffer, 2);
			data->nir = GET_16BIT_FROM_BUFFER(raw_data_buffer, 3);
			data->vis_1 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 4);
			data->f2 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 6);
			data->f3 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 7);
			data->f4 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 8);
			data->f6 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 9);
			data->vis_2 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 10);
			data->f1 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 12);
			data->f7 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 13);
			data->f8 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 14);
			data->f5 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 15);
			data->vis_3 = GET_16BIT_FROM_BUFFER(raw_data_buffer, 16);
			break;
	}
	return true;
}

void RTrobot_TCS3448::calculateCCTLux(rtrobot_tcs3448_data_t* data) {
    uint16_t raw_counts[13] = { data->f1, data->f2, data->fz, data->f3, data->f4, data->fy, data->f5, data->fxl, data->f6, data->f7, data->f8, data->nir, data->vis_1 };
	float corrected_counts[13];
	for (int i = 0; i < 13; i++) {
		float basic_count = 0.0f;
		if (_dev.als_gain_multiplier > 0.0f && _dev.integration_time_ms > 0.0f) {
			basic_count = (float)raw_counts[i] / (_dev.als_gain_multiplier * _dev.integration_time_ms);
		}
		float gain_correction = GAIN_CORRECTION_MATRIX[_dev.als_gain][i];
		corrected_counts[i] = basic_count * gain_correction * CORRECTION_FACTOR[i] - OFFSET[i];
	}
	data->x = 0.0f; data->y = 0.0f; data->z = 0.0f;
	for (int i = 0; i < 13; i++) {
		data->x += corrected_counts[i] * XYZ_CONVERSION_MATRIX[i][0];
		data->y += corrected_counts[i] * XYZ_CONVERSION_MATRIX[i][1];
		data->z += corrected_counts[i] * XYZ_CONVERSION_MATRIX[i][2];
	}
	data->lux = data->y * LUX_CORRECTION_FACTOR;

	float sum_xyz = data->x + data->y + data->z;
	if (sum_xyz > 0) {
		data->cie_x = data->x / sum_xyz;
		data->cie_y = data->y / sum_xyz;
	} else {
		data->cie_x = 0.0f;
		data->cie_y = 0.0f;
	}

	if (data->cie_x > 0.30f && data->cie_x < 0.50f) {
		data->cie_x = 1.70f * data->cie_x - 0.327f;
		data->cie_y = 2.06f * data->cie_y - 0.464f;
	}

	if (sum_xyz < 1e-6f || data->cie_x < 0.1f || data->cie_y < 0.05f) {
		data->cct = 0.0f;
	} else {
		float n_denominator = (data->cie_y - 0.1858f);
		if (fabsf(n_denominator) < 1e-9f) data->cct = 0.0f;
		else {
			float n = (data->cie_x - 0.3320f) / n_denominator;
			data->cct = -449.0f * powf(n, 3.0f) + 3525.0f * powf(n, 2.0f) - 6823.3f * n + 5520.33f;
		}
		if (data->cct < 1000 || data->cct > 20000) data->cct = 0.0f;
	}
}

int8_t RTrobot_TCS3448::fifoReadFlickerWords(uint16_t* buffer, uint8_t count) {
	if (buffer == NULL || count == 0) return -1;
	for (uint8_t i = 0; i < count; i++) {
		uint8_t data_bytes[2] = { 0 };
		_read(TCS3448_REG_FDATA, data_bytes, 2);
		buffer[i] = (uint16_t)(data_bytes[1] << 8) | data_bytes[0];
	}
	return 0;
}
