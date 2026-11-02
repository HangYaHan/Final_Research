# TCS3448 Datasheet DS001121 v1-01

- PDF: `src/C0/TCS3448/TCS3448_DS001121_1-01.pdf`

<!-- page: 1 -->

TCS3448

Datasheet

Published by ams-OSRAM AG
Tobelbader Strasse 30, 8141 Premstaetten, Austria
Phone +43 3136 500-0
ams-osram.com
© All rights reserved

<!-- page: 2 -->

TCS3448
Table of contents

Table of contents

1  General description ................................................. 4
Key benefits & features ........................................................... 5
Applications ............................................................................ 5
Block diagram ......................................................................... 6

1.1
1.2
1.3

2  Ordering information ............................................... 6

3  Pin assignment ........................................................ 7
Pin diagram ............................................................................. 7
Pin description ........................................................................ 7

3.1
3.2

4  Absolute maximum ratings ..................................... 8

5  Electrical characteristics ......................................... 9

6  Optical characteristics .......................................... 10

7  Typical operating characteristics ......................... 13

8  Functional description........................................... 14
8.1  Device architecture ............................................................... 15
Sensor array ......................................................................... 15
8.2
8.3  GPIO ..................................................................................... 16
Interrupt (INT) ....................................................................... 16
8.4
LED driver (LDR) .................................................................. 16
8.5

9

I²C interface ............................................................ 17
I²C address ........................................................................... 17
9.1
I²C write transaction .............................................................. 17
9.2
I²C read transaction .............................................................. 18
9.3
Timing characteristics ........................................................... 18
9.4
Timing diagrams ................................................................... 19
9.5
Selection of I²C bus interface voltage ................................... 19
9.6

10  Register description .............................................. 20
10.1  Register overview ................................................................. 20

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

2 / 58

/

<!-- page: 3 -->

TCS3448
Table of contents

10.2  Detailed register description ................................................. 23

11  Application information ......................................... 47
11.1  Schematic ............................................................................. 47
11.2  PCB pad layout ..................................................................... 48
11.3  Application optical requirements ........................................... 49

12  Package drawings & markings ............................. 50

13  Tape & reel information ......................................... 52

14  Soldering & storage information .......................... 54
14.1  Storage information .............................................................. 55

15  Revision information ............................................. 57

16  Legal information ................................................... 58

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

3 / 58

/

<!-- page: 4 -->

TCS3448
General description

TCS3448 14-Channel multi-spectral sensor

1  General description

The TCS3448 is a 14-channel highly versatile, multi-purpose spectral light sensor. It is
optimized to sense spectral components of ambient light in the visible range. Such spectral
information is used for camera enhancement (CCT, AWB, exposure time).

The spectral response is defined by individual channels covering approximately 380 nm to
1000 nm with 11 channels centered in the visible spectrum (VIS), plus one near-infrared (NIR)
and a clear channel. Applications can be assisted to allow classification of ambient light and an
integrated flicker detection channel that can automatically flag ambient light flicker at 50/60 Hz
as well as buffer data for externally calculating other flicker frequencies.

TCS3448 integrates high-precision optical interference filters directly deposited on photodiodes
which are embedded in CMOS silicon. A built-in aperture controls the light entering the sensor
array to increase accuracy. A programmable digital GPIO and LED driver enable light source
and trigger/sync control. Device control and spectral data access is implemented through a
serial I²C 1.2 V/1.8 V interface. The device is available in an ultra-low profile package with
dimensions of 3.1 mm x 2 mm x 1 mm.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

4 / 58

/

<!-- page: 5 -->

TCS3448
General description

1.1

Key benefits & features

The benefits and features of TCS3448, 14-Channel multi-spectral sensor are listed below:

Table 1: Added value of using TCS3448

Benefits

Features

Highly versatile multi-purpose spectral sensor

Highest sensitivity

•  14 channels between 380 nm and 1000 nm
•  Reflective, transmissive and emissive applications

•  Enables ultra-low light operation
•  Enables operation behind dark glass

Low power consumption and minimum I²C traffic

Ultra-high integration

•  1.8 V supply voltage
•  1.2 V/1.8 V I²C bus voltage
•  Configurable sleep mode
•  Interrupt-driven device

•  On chip interference filter technology
•  Integrated LED driver and 6 ADCs
•  3.1 mm x 2 mm x 1 mm package outline

1.2

Applications

•  Accurate ambient light measurement for camera enhancement.

•  Calculation of reconstructed spectra, light source ID and ambient light flicker.

•  Highly accurate CCT and LUX measurement.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

5 / 58

/

<!-- page: 6 -->

TCS3448
Ordering information

1.3

Block diagram

The functional blocks of this device are shown below:

Figure 1: Functional blocks of TCS3448

2  Ordering information

Ordering code

Package

Delivery form

Delivery quantity

TCS34488

TCS34488M

OLGA-8

OLGA-8

Tape & reel 13-inch

10000 pcs/reel

Tape & reel 7-inch

500 pcs/reel

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

6 / 58

/

TCS3448VDDSCLSDA1.8VINTGPIO 14CH Spectral Sensor380-1000nmGNDMCU1.2V/1.8VLDRPGNDVLEDLED (opt.)Trig/SyncVIO

<!-- page: 7 -->

TCS3448
Pin assignment

3

Pin assignment

3.1

Pin diagram

Figure 2: Pin diagram of TCS3448 (Top View)

3.2

Pin description

Table 2: Pin description of TCS3448

Pin number  Pin name

Pin type(1)  Description

1

2

3

4

5

6

7

8

VDD

SCL

GND

LDR

P

DI

P

Positive supply voltage terminal.

Serial interface clock signal line for I²C interface.

Connect pull up resistor to 1.2 V or 1.8 V.

Ground. All voltages referenced to GND.

A_I/O

LED current sink input. If not used leave pin open.

PGND

P

Ground. All voltages referenced to GND.

GPIO

D_I/O

General purpose input/output. Pin is used to select 1.2 V or 1.8 V I²C I/O voltage.
Please refer to chapter “Selection of I²C bus interface voltage”.

INT

DO_OD

Interrupt. Open drain output active low. Connect pull up resistor to 1.8 V. If not
used leave pin unconnected.

SDA

D_I/O

Serial interface data signal line for I²C interface.

Connect pull up resistor to 1.2 V or 1.8 V.

(1)  Explanation of abbreviations:

DI = Digital Input, D_I/O = Digital Input/Output, DO_OD = Digital output, Open drain, P = Power pin, A_I/O = Analog pin

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

7 / 58

/

VDDSCLTOP VIEWINTSDAGPIO23487651GNDLDRPGND

<!-- page: 8 -->

TCS3448
Absolute maximum ratings

4

Absolute maximum ratings

Stresses beyond those listed under “Absolute Maximum Ratings” may cause permanent
damage to the device. These are stress ratings only. Functional operation of the device at
these or any other conditions beyond those indicated under “Operating Conditions” is not
implied. Exposure to absolute maximum rating conditions for extended periods may affect
device reliability. All voltages with respect to GND/PGND. Device parameters are guaranteed
at VDD=1.8 V and TA=25 °C unless otherwise noted.

Table 3: Absolute maximum ratings of TCS3448

Symbol

Parameter

Min

Max

Unit

Comments

Input current (latch-up immunity)

±100

Output terminal current

-1

20

Electrical parameters

VDD / VGND

Supply voltage to ground

VANA_MAX

Analog pins

VIO

Digital pins

Digital pins

VBUS

ISCR

IO

TA

TSTRG

TBODY

RHNC

MSL

Electrostatic discharge

ESDHBM

Electrostatic discharge HBM

ESDCDM

Electrostatic discharge CDM

Temperature ranges and storage conditions

Operating ambient temperature

Storage temperature range

Package body temperature

Relative humidity (non-
condensing)

-0.3

-0.3

-0.3

-0.3

1.98

3.6

3.6

1.98

±2000

±500

-30

-40

5

85

85

260

85

Applicable for pin VDD

Applicable for pin LDR

Applicable for pins GPIO and
INT

Applicable for pins SCL and
SDA

AEC-Q100-004E

JS-001-2017

JS-002-2018

IPC/JEDEC J-STD-020(1)

V

V

V

V

mA

mA

V

V

°C

°C

°C

%

Moisture sensitivity level

3

Maximum floor life time of 168h

(1)  The reflow peak soldering temperature (body temperature) is specified according to IPC/JEDEC J-STD-020 “Moisture/Reflow
Sensitivity Classification for Nonhermetic Solid State Surface Mount Devices.” The lead finish for Pb-free leaded packages is
“Matte Tin” (100 % Sn).

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

8 / 58

/

<!-- page: 9 -->

TCS3448
Electrical characteristics

5  Electrical characteristics
All limits are guaranteed. The parameters with Min and Max values are guaranteed with
production tests or SQC (Statistical Quality Control) methods. All voltages with respect to
GND/PGND. Device parameters are guaranteed at V =1.8 V and T =25 °C unless otherwise
|     |     |     | DD  | A   |     |
| --- | --- | --- | --- | --- | --- |
noted. While the device is operational across the temperature range, functionality will vary with
temperature.
Table 4: Electrical characteristics of TCS3448
| Symbol  | Parameter       | Conditions  | Min  | Typ  Max   | Unit  |
| ------- | --------------- | ----------- | ---- | ---------- | ----- |
| V DD    | Supply voltage  |             | 1.7  | 1.8  1.98  | V     |
Operating free-air
| T A   | temperature(1)  |     | -30  | 25  85  | °C  |
| ----- | --------------- | --- | ---- | ------- | --- |
Power consumption
VDD=1.8 V; T A  =25 °C
|     |     |     |     | 210  280  | µA  |
| --- | --- | --- | --- | --------- | --- |
Active mode(3)
VDD=1.8 V; T  =25 °C
| IDD  | Supply current(2)  | A   |     | 40  60  | µA  |
| ---- | ------------------ | --- | --- | ------- | --- |
Idle mode(4)
VDD=1.8 V; T A  =25 °C
|     |     |     |     | 0.7  5  | µA  |
| --- | --- | --- | --- | ------- | --- |
Sleep mode(5)
Digital pins
| Vbus1.2   | Vbus I/O voltage         | Vbus = 1.2 V           | 1.08         | 1.2  1.32     | V   |
| --------- | ------------------------ | ---------------------- | ------------ | ------------- | --- |
| Vbus1.8   | Vbus I/O voltage         | Vbus = 1.8 V           | 1.62         | 1.8  1.98     | V   |
| VIL-      | INT and GPIO input low   |                        |              |   0.54        | V   |
| INT/GPIO  | voltage                  |                        |              |               |     |
| VIH-      | INT and GPIO input high  |                        |              |               |     |
|           |                          |                        | 0.84         |               | V   |
| INT/GPIO  | voltage                  |                        |              |               |     |
| VIL1-     | SCL, SDA input low       |                        |              |               |     |
|           |                          | Vbus = 1.2 V or 1.8 V  | -0.1 x Vbus  |   0.3 x Vbus  | V   |
| SCL/SDA   | voltage                  |                        |              |               |     |
| VIH-      | SCL, SDA input high      |                        |              |               |     |
|           |                          | Vbus = 1.2 V or 1.8 V  | 0.7 x Vbus   |               | V   |
| SCL/SDA   | voltage                  |                        |              |               |     |
INT, SDA output low
| VOL  |     | 6 mA sink current  |     |   0.4  | V   |
| ---- | --- | ------------------ | --- | ------ | --- |
voltage
| CI  | Input pin capacitance  |     |     |   10  | pF  |
| --- | ---------------------- | --- | --- | ----- | --- |
Leakage current into SCL,
| Ileak  |     |     | -5  |   5  | µA  |
| ------ | --- | --- | --- | ---- | --- |
SDA, INT pins
GPIO
Maximum capacitive load
| CLOAD  |     |     |     |   20  | pF  |
| ------ | --- | --- | --- | ----- | --- |
GPIO

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  9 / 58
/

<!-- page: 10 -->

TCS3448
Optical characteristics

| Symbol  | Parameter  | Conditions  |     | Min  | Typ  | Max  Unit  |
| ------- | ---------- | ----------- | --- | ---- | ---- | ---------- |
LED driver
I_LDR= 4 mA ;
|     |     |     |     |     |     | 240  mV  |
| --- | --- | --- | --- | --- | --- | -------- |
LED_HALF = “0”
I_LDR= 4 mA ;
|     |     |     |     |     |     | 130    |
| --- | --- | --- | --- | --- | --- | ------ |
LED_HALF = “1”
| V_LDR  | LDR compliance voltage  |     |     |     |     |     |
| ------ | ----------------------- | --- | --- | --- | --- | --- |
I_LDR = 134 mA ;
|     |     |     |     |     |     | 280  |
| --- | --- | --- | --- | --- | --- | ---- |
LED_HALF = “0”
mV
I_LDR = 134 mA ;
|     |     |     |     |     |     | 180  |
| --- | --- | --- | --- | --- | --- | ---- |
LED_HALF = “1”

(1)  While the device is operational across the temperature range, functionality will vary with temperature.
(2)  Supply current values are shown at the VDD pin and do not include current through pin LDR.
(3)  Active state occurs during active integration (PON = “1” ; ALS_EN = “1”). If wait is enabled (WEN = “1”), supply current is
lower during the wait period.
(4)  Idle state occurs when PON = “1” and all functions are disabled.
(5)  Sleep state occurs when PON = “0” and I²C bus is idle. If I²C traffic is active device automatically enters idle mode.

6  Optical characteristics
Parameters listed under Test Level 4 are guaranteed with production tests and SQC
(Statistical Quality Control). Parameters listed under Test Level 3 are measured in-line with
transparent monitor glasses. Parameters listed under Test Level 2 are measured in lab bench
characterization. Parameters listed under Test Level 1 are guaranteed by design. All Test
Levels are measured with V  = 1.8 V and T  = 25 °C unless otherwise noted. While the
|     |     | DD  | A   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
device is operational across the temperature range, functionality will vary with temperature.
Table 5: TCS3448 filter wavelength summary
Peak wavelength [nm](1)(2)  Full width half maximum [nm]  Test level
Channel
|      | (min)  | λp (typ)  | (max)  | (typ)  |      |      |
| ---- | ------ | --------- | ------ | ------ | ---- | ---- |
| F1   | 397    | 407       | 417    |        | 28   | 2+3  |
| F2   | 414    | 424       | 434    |        | 29   | 2+3  |
| FZ   | 440    | 450       | 460    |        | 67   | 2+3  |
| F3   | 463    | 473       | 483    |        | 38   | 2+3  |
| F4   | 506    | 516       | 526    |        | 48   | 2+3  |
| FY   | 550    | 560       | 570    |        | 123  | 2+3  |
| F5   | 536    | 546       | 556    |        | 44   | 2+3  |
| FXL  | 586    | 596       | 606    |        | 93   | 2+3  |

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  10 / 58
/

<!-- page: 11 -->

TCS3448
Optical characteristics

Peak wavelength [nm](1)(2)  Full width half maximum [nm]  Test level
Channel
|      | (min)  | λp (typ)  | (max)  | (typ)  |     |      |
| ---- | ------ | --------- | ------ | ------ | --- | ---- |
| F6   | 626    | 636       | 646    | 58     |     | 2+3  |
| F7   | 677    | 687       | 697    | 63     |     | 2+3  |
| F8   | 738    | 748       | 758    | 77     |     | 2+3  |
| NIR  | 845    | 855       | 865    | 61     |     | 2+3  |

(1)  Peak Wavelength and Full Width Half Max is validated by smoothed/averaged results from spectral scans under diffused light
with a reference monochromator in ams OSRAM optical lab. Please observe that comparison measurements between two
monochromators in different optical labs will first require correlation measurements between these two monochromators.
(2)  Repeated temperature stress during e.g. soldering may alter measurements results and optical performance.

Table 6: TCS3448 irradiance responsivity of spectral channels, AGAIN: 1024x, int. time: 27.8 ms
Test
| Symbol  Parameter(1)(2)  |     | Conditions  |     | Min  Typ  | Max  Unit  |     |
| ------------------------ | --- | ----------- | --- | --------- | ---------- | --- |
level
| Irradiance        |     | LED_396 nm ; Ee= 155 mW/m²  |     |             |                |     |
| ----------------- | --- | --------------------------- | --- | ----------- | -------------- | --- |
| R   responsivity  |     |                             |     | 6108  8144  | 10180  counts  | 4   |
e_F1
| channel F1  |     | LED_408 nm ; Ee= 155 mW/m²  |     |     |     |     |
| ----------- | --- | --------------------------- | --- | --- | --- | --- |
Irradiance
LED_408 nm ; Ee= 155 mW/m²
| R   responsivity  |     |                             |     | 1871  2495  | 3118  counts  | 4   |
| ----------------- | --- | --------------------------- | --- | ----------- | ------------- | --- |
| e_F2              |     | LED_448 nm ; Ee= 155 mW/m²  |     |             |               |     |
channel F2
Irradiance
LED_428 nm ; Ee= 155 mW/m²
| R   responsivity  |     |                             |     | 2122  2830  | 3536  counts  | 4   |
| ----------------- | --- | --------------------------- | --- | ----------- | ------------- | --- |
| e_FZ              |     | LED_480 nm ; Ee= 155 mW/m²  |     |             |               |     |
channel FZ
| Irradiance             |     | LED_448 nm ; Ee= 155 mW/m²  |     |           |               |     |
| ---------------------- | --- | --------------------------- | --- | --------- | ------------- | --- |
| R e_F3   responsivity  |     |                             |     | 711  949  | 1185  counts  | 4   |
LED_500 nm ; Ee= 155 mW/m²
channel F3
| Irradiance        |     | LED_500 nm ; Ee= 155 mW/m²  |     |             |               |     |
| ----------------- | --- | --------------------------- | --- | ----------- | ------------- | --- |
| R   responsivity  |     |                             |     | 3002  4003  | 5003  counts  | 4   |
e_F4
| channel F4  |     | LED_534 nm ; Ee= 155 mW/m²  |     |     |     |     |
| ----------- | --- | --------------------------- | --- | --- | --- | --- |
Irradiance
LED_534 nm ; Ee= 155 mW/m²
| R   responsivity  |     |                             |     | 2989  3985  | 4981  counts  | 4   |
| ----------------- | --- | --------------------------- | --- | ----------- | ------------- | --- |
| e_FY              |     | LED_593 nm ; Ee= 155 mW/m²  |     |             |               |     |
channel FY
Irradiance
LED_531 nm ; Ee= 155 mW/m²
| R   responsivity  |     |                             |     | 1238  1651  | 2063  counts  | 4   |
| ----------------- | --- | --------------------------- | --- | ----------- | ------------- | --- |
| e_F5              |     | LED_594 nm ; Ee= 155 mW/m²  |     |             |               |     |
channel F5
Irradiance
LED_593 nm ; Ee= 155 mW/m²
| R e_FXL   responsivity  |     |     |     | 3905  5206  | 6508  counts  | 4   |
| ----------------------- | --- | --- | --- | ----------- | ------------- | --- |
LED_628 nm ; Ee= 155 mW/m²
channel FXL
| Irradiance             |     | LED_618 nm ; Ee= 155 mW/m²  |     |             |               |     |
| ---------------------- | --- | --------------------------- | --- | ----------- | ------------- | --- |
| R e_F6   responsivity  |     |                             |     | 2768  3690  | 4613  counts  | 4   |
| channel F6             |     | LED_665 nm ; Ee= 155 mW/m²  |     |             |               |     |
Irradiance
LED_685 nm ; Ee= 155 mW/m²
| R   responsivity  |     |     |     | 4403  5872  | 7339  counts  | 4   |
| ----------------- | --- | --- | --- | ----------- | ------------- | --- |
e_F7
| channel F7  |     | LED_715 nm ; Ee= 155 mW/m²  |     |     |     |     |
| ----------- | --- | --------------------------- | --- | --- | --- | --- |

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  11 / 58
/

<!-- page: 12 -->

TCS3448
Optical characteristics

Test
| Symbol  | Parameter(1)(2)  | Conditions  | Min  Typ  | Max  | Unit  |
| ------- | ---------------- | ----------- | --------- | ---- | ----- |
level
|     | Irradiance    | LED_715 nm ; Ee= 155 mW/m²  |            |       |            |
| --- | ------------- | --------------------------- | ---------- | ----- | ---------- |
| R   | responsivity  |                             | 578  1095  | 1722  | counts  4  |
e_F8
|     | channel F8  | LED_766 nm ; Ee= 155 mW/m²  |     |     |     |
| --- | ----------- | --------------------------- | --- | --- | --- |
Irradiance
LED_849 nm ; Ee= 155 mW/m²
| R     | responsivity  |                             | 6002  8002  | 10003  | counts  4  |
| ----- | ------------- | --------------------------- | ----------- | ------ | ---------- |
| e_NIR |               | LED_903 nm ; Ee= 155 mW/m²  |             |        |            |
channel NIR
LED_593 nm ; Ee= 155 mW/m²
Irradiance
R e_FD   responsivity  LED_766 nm ; Ee= 155 mW/m²  3373  4497  5621  counts  4
channel Flicker
FD_GAIN=64x
LED_396 nm ; Ee= 155 mW/m²
Irradiance
R e_VIS   responsivity  LED_766 nm ; Ee= 155 mW/m²  847  1129  1411  counts  4
channel VIS
2 VIS PDs read-out

(1)  Irradiance responsivity is measured under diffused light.
(2)  Repeated temperature stress during e.g. soldering may alter measurements results and optical performance.

Table 7: Optical characteristics of TCS3448, AGAIN: 128x, integration time: 11 ms (unless otherwise noted)
| Symbol  | Parameter  | Conditions  | Min  Typ  | Max  | Unit  Test  |
| ------- | ---------- | ----------- | --------- | ---- | ----------- |
level
Ee = 0 μW/cm2
AGAIN: 512x
| Dark_1(2)  | Dark ADC count value  |     |   0  | 5   | counts  4  |
| ---------- | --------------------- | --- | ---- | --- | ---------- |
Integration time:
98 ms
|     |     | AGAIN: 0.5x  | 2.71(1)  2.9    | 3.06(1)   | 2       |
| --- | --- | ------------ | --------------- | --------- | ------- |
|     |     | AGAIN: 1x    | 6.61(1)  7.05   | 7.41(1)   | 2       |
|     |     | AGAIN: 2x    | 14.49(1)  15.3  | 16.11(1)  | See  2  |
note(4)
|     |     | AGAIN: 4x   | 23.5  31.4     | 38.8   | 4   |
| --- | --- | ----------- | -------------- | ------ | --- |
|     |     | AGAIN: 8x   | 53.4  61.05    | 68.4   | 4   |
|     |     | AGAIN: 16x  | 115.6  123.02  | 130.7  | 4   |
Optical gain ratios, relative
| Gain ratio(3)  |     | AGAIN: 32x  | 1/4.16  1/4.04  | 1/3.89  | 4   |
| -------------- | --- | ----------- | --------------- | ------- | --- |
to 128x gain setting
|     |     | AGAIN: 64x    | 1/2.06  1/2  | 1/1.91  | 4    |
| --- | --- | ------------- | ------------ | ------- | ---- |
|     |     | AGAIN: 128x   |   1(3)       |         | 4    |
|     |     | AGAIN: 256x   | 1.91  2.05   | 2.19    |   4  |
|     |     | AGAIN: 512x   | 4.01  4.3    | 4.78    | 4    |
|     |     | AGAIN: 1024x  | 7.09  8.3    | 9.43    | 4    |
|     |     | AGAIN: 2048x  | 12.1  17.6   | 22.9    | 4    |
White LED, 2700K
| ADC noise(5)  |     | Integration time:  |   0.05  |     | % full  1  |
| ------------- | --- | ------------------ | ------- | --- | ---------- |
scale
100 ms
ASTEP = 599
Typical integration time(6)
| t int    |     |     |   50  |     | ms  1  |
| -------- | --- | --- | ----- | --- | ------ |
ATIME = 29

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  12 / 58
/

<!-- page: 13 -->

TCS3448
Typical operating characteristics

Symbol

Parameter

Conditions

Min

Typ

Max

Unit

tASTEP

hca

Integration time step size

ASTEP = 999

Half cone angle(7)

On the sensor

2.78

37

ms

deg

Test
level

1

1

(1)  Test light irradiance of ATE too small for measurement of gain ratio variation. Variation has been measured during lab bench

characterization.

(2)  The typical 3-sigma distribution is between 0 and 1 counts for AGAIN setting of 16x.
(3)  The gain ratios are relative to 128x gain setting. The ratio states the worst value measured over the 6 channels.
(4)  AGAIN ratio 0.5x to 16x is multiplied by 1000 for easier readability.
(5)  ADC noise is calculated as the standard deviation of relative to full scale.
(6)
(7)  Simulated value for center photodiode.

Integration time, in milliseconds, is equal to: (ATIME + 1) x (ASTEP + 1) x 2.78 µs.

7

Typical operating characteristics

Figure 3: Typical spectral responsivity

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

13 / 58

/

<!-- page: 14 -->

TCS3448
Functional description

8

Functional description

Upon power-up (POR), the device initializes. During initialization (typically 200 μs), the device
will deterministically send NAK on I²C and cannot accept I²C transactions. All communication
with the device must be delayed and all outputs from the device must be ignored including
interrupts. After initialization, the device enters the SLEEP state. In this operational state, the
internal oscillator and other circuitry are not active, resulting in ultra-low power consumption. If
an I²C transaction occurs during this state, the I²C core wakes up temporarily to service the
communication. Once the Power ON bit, “PON”, is enabled, the device enters the IDLE state in
which the internal oscillator and attendant circuitry are active, but power consumption remains
low. Whenever the ALS measurement is enabled (ALS_EN = “1”), the device enters the
ACTIVE state. If the ALS measurement is disabled (ALS_EN = “0”), the device returns to the
IDLE state. The figure below describes a simplified state diagram and the typical supply
currents in each state.

If Sleep after Interrupt is enabled (SAI = “1” in register 0xC7), the state machine will enter
SLEEP when an interrupt occurs. Entering SLEEP does not automatically change any of the
register settings (e.g. PON bit is still high, but the normal operational state is over-ridden by
SLEEP state). SLEEP state is terminated when the SAI_ACTIVE bit is cleared (the status bit is
in register 0xBC and the clear status bit is in register 0xFA).

Figure 4: Simplified state diagram

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

14 / 58

/

Power OnVDD > VDD_PORPON =  1"ALS_EN =  1"ALS_EN =  0"PON =  0"SLEEPIDLEACTIVEALS/Flicker

<!-- page: 15 -->

TCS3448
Functional description

8.1  Device architecture
The device features six independent 16-bit ADCs. Gain and integration time of the six ADCs
can be adjusted with the I²C interface. A wait time can be programed to automatically set a
delay between two consecutive ALS measurements and to reduce overall power consumption.
Once a measurement is started, the device is automatically processing the channels and
storing the measurement data on chip in the corresponding data registers.
Figure 5: Simplified block diagram
| VDD |            |     |     |     |      | LDR |
| --- | ---------- | --- | --- | --- | ---- | --- |
| GND | SYNC input |     |     |     | LED  |     |
automatic
|     |     | measurement engine |     |     | Driver | PGND |
| --- | --- | ------------------ | --- | --- | ------ | ---- |
GPIO
|     |     |     | CH0 ADC | Data 1 |     |     |
| --- | --- | --- | ------- | ------ | --- | --- |
SCL
|     |     |     | CH1 ADC | Data 2 | I2C        |     |
| --- | --- | --- | ------- | ------ | ---------- | --- |
|     |     | S   |         |        | Interface  | SDA |
|     |     | M   | CH2 ADC | Data 3 |            |     |
|     |     | U   | CH3 ADC | .      |            |     |
|     |     | X   |         |        | interrupt  | INT |
|     |     |     | CH4 ADC | .      |            |     |
handling
|     |     |     | CH5 ADC | Data 18 |     |     |
| --- | --- | --- | ------- | ------- | --- | --- |
18 x 16bit
|     |     |     | 6 x 16bit   | DATA  |     |     |
| --- | --- | --- | ----------- | ----- | --- | --- |
ADC
Register
|                   |     |            |     | 256 byte | RC- |     |
| ----------------- | --- | ---------- | --- | -------- | --- | --- |
| 5x5 PD array      |     |            |     |          | OTP |     |
|                   |     | Flicker PD |     | FIFO     | osc |     |
| on chip IF Filter |     |            |     |          |     |     |

8.2  Sensor array
The device features a 5 x 5-photodiode array. On top and below the photodiode array there
are two photodiodes with dedicated functions such as flicker detection (“FD”) and near-
infrared response (“NIR”). The photodiode “C” represents a photodiode without filter and is
responsive in the visible spectral range (“VIS”).

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  15 / 58
/

<!-- page: 16 -->

TCS3448
Functional description

Figure 6: Sensor array

8.3

GPIO

The GPIO can be used synchronization input to start/stop the ALS measurement. It also allows
synchronizing the LED driver (LDR) with an external start/stop signal. Default state of the
GPIO is “output”.

8.4

Interrupt (INT)

The interrupt (INT) can be used to define thresholds and read-out the device only when the
channel threshold has been reached. The pin is active low.

8.5

LED driver (LDR)

The LED driver is programmable and can be used to drive external LEDs. It is also possible to
synchronize the LED driver with an external start/stop signal via pin GPIO.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

16 / 58

/

<!-- page: 17 -->

TCS3448
I²C interface

9

I²C interface

The device uses I²C serial communication protocol for communication. The device supports 7-
bit chip addressing and both standard and full-speed clock frequency modes. Read and Write
transactions comply with the standard set by Philips (now NXP). Internal to the device, an 8-bit
buffer stores the register address location of the desired byte to read or write. This buffer auto-
increments upon each byte transfer and is retained between transaction events (i.e. valid even
after the master issues a STOP command and the I²C bus is released). During consecutive
Read transactions, the future/repeated I²C Read transaction may omit the memory address
byte normally following the chip address byte; the buffer retains the last register address +1.
All 16-bit fields have a latching scheme for reading and writing. In general, it is recommended
to use I²C bursts whenever possible, especially in this case when accessing two bytes of one
logical entity. When reading these fields, the low byte must be read first, and it triggers a 16-bit
latch that stores the 16-bit field. The high byte must be read immediately afterwards. When
writing to these fields, the low byte must be written first, immediately followed by the high byte.
Reading or writing to these registers without following these requirements will cause errors.

9.1

I²C address

Table 8: TCS3448 I²C slave address

Device

I²C address

TCS3448

0x59

9.2

I²C write transaction

A Write transaction consists of a START, CHIP-ADDRESSWRITE, REGISTER-ADDRESS
WRITE, DATA BYTE(S), and STOP (P). Following each byte (9th clock pulse) the slave places
an ACKNOWLEDGE/NOT- ACKNOWLEDGE (A/N) on the bus. If the slave transmits N, the
master may issue a STOP.

Figure 7: I²C byte write

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

17 / 58

/

<!-- page: 18 -->

TCS3448
I²C interface

9.3  I²C read transaction
A Read transaction consists of a START, CHIP-ADDRESSWRITE, REGISTER-ADDRESS,
RESTART, CHIP-ADDRESSREAD, DATA BYTE(S), and STOP. Following all but the final byte
the master places an ACK on the bus (9th clock pulse). Termination of the Read transaction is
indicated by a NACK being placed on the bus by the master, followed by STOP.
Figure 8: I²C read
|     | S DW | A WA | A Sr DR | A data | N P |     |
| --- | ---- | ---- | ------- | ------ | --- | --- |
|     |      |      |         | RA++   |     |     |

9.4  Timing characteristics
Parameters listed under Test Level 4 are guaranteed with production tests and SQC
(Statistical Quality Control). Parameters listed under Test Level 3 are measured in-line with
transparent monitor glasses. Parameters listed under Test Level 2 are measured in lab bench
characterization. Parameters listed under Test Level 1 are guaranteed by design. All Test
Levels are measured with VDD = 1.8 V and T  = 25°C unless otherwise noted.
A
Table 9: I²C timing characteristics
| Symbol  Parameter          |     |     | Min  | Typ  | Max  Unit  | Test level  |
| -------------------------- | --- | --- | ---- | ---- | ---------- | ----------- |
| fSCL  I²C clock frequency  |     |     |      |      | 1  MHz     | 4           |
Bus free time between start and stop
| tBUF  |     |     | 1.3  |     |     | 1   |
| ----- | --- | --- | ---- | --- | --- | --- |
condition
Hold time after (repeated) start condition.
| tHD;STA  After this period, the first clock is  |     |     | 0.6  |     |     | 1   |
| ----------------------------------------------- | --- | --- | ---- | --- | --- | --- |
generated.
µs
| tSU;STA  Repeated start condition setup time  |     |     | 0.6  |     |     | 1   |
| --------------------------------------------- | --- | --- | ---- | --- | --- | --- |
| tSU;STO  Stop condition setup time            |     |     | 0.6  |     |     | 1   |
| tLOW  SCL clock low period                    |     |     | 1.3  |     |     | 1   |
| tHIGH  SCL clock high period                  |     |     | 0.6  |     |     | 1   |
| tHD;DAT  Data hold time                       |     |     | 0    |     |     | 1   |
| tSU;DAT  Data setup time                      |     |     | 100  |     |     | 1   |
ns
| tF  Clock/data fall time  |     |     |     |     | 300  | 1   |
| ------------------------- | --- | --- | --- | --- | ---- | --- |
| tR  Clock/data rise time  |     |     |     |     | 300  | 1   |

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  18 / 58
/

<!-- page: 19 -->

TCS3448
I²C interface

9.5

Timing diagrams

Figure 9: I²C slave timing diagram

9.6

Selection of I²C bus interface voltage1

Only once, 600 µs after startup, the voltage level at the GPIO pin will be measured. There is
no I²C communication possible before 600 µs. “Startup” is determined by a “Power on Reset”
at the VDD pin.

If the voltage level at the GPIO pin is higher than 1.5 V (±0.15 V), 1.8 V is selected as I/O
voltage for SCL and SDA pins. If the voltage level at the GPIO pin lower than 1.5 V (±0.15 V),
1.2 V is selected as I/O voltage for SCL and SDA pins.

If the GPIO pin is connected to VSS, the I/O voltage for SCL and SDA pins will always be
1.2 V.

After Startup and GPIO pin scan (which takes 600 µs) the GPIO pin is configured as open
drain I/O as known from pin-compatible earlier products.

It is NOT allowed to leave the GPIO pin floating. It shall always be connected to VSS or VBUS.
VBUS is usually identical to VDD of the host processor but can also be a separate supply rail
for the I²C bus.

For exact I/O voltage levels please refer to Electrical characteristics.

1 ams OSRAM patents pending.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

19 / 58

/

<!-- page: 20 -->

TCS3448
Register description

10  Register description
The device is controlled and monitored by registers accessed through the I²C serial interface.
These registers provide device control functions and can be read to determine device status
and acquire device data.
The register set is summarized below. The values of all registers and fields that are listed as
reserved or are not listed must not be changed at any time. Two-byte fields are always latched
with the low byte followed by the high byte. The “Name” column illustrates the purpose of each
register by highlighting the function associated to each bit. The bits are shown from MSB (D7)
to LSB (D0). GRAY fields are reserved and their values must not be changed at any time.
In order to access registers from 0x58 to 0x66 bit REG_BANK in register CFG0 (0xBF) needs
to be set to “1”.
10.1  Register overview
Table 10: Register overview
| Addr  Name    | <D7>  <D6>  | <D5>  | <D4>  <D3>          | <D2>   | <D1>             | <D0>  |
| ------------- | ----------- | ----- | ------------------- | ------ | ---------------- | ----- |
| 0x58  AUXID   |             |       |                     |        | AUXID [3:0]      |       |
| 0x59  REVID   |             |       |                     |        | REVID [2:0]      |       |
| 0x5A  ID      |             |       | ID [7:0]            |        |                  |       |
| 0x66  CFG12   |             |       |                     |        | ALS_TH_CH [2:0]  |       |
| 0x80  ENABLE  |   FDEN      |       | SMUXEN              | WEN    | ALS_EN           | PON   |
| 0x81  ATIME   |             |       | ATIME [7:0]         |        |                  |       |
| 0x83  WTIME   |             |       | WTIME [7:0]         |        |                  |       |
| 0x84          |             |       | ALS_TH_L_LSB [7:0]  |        |                  |       |
ALS_TH_L
| 0x85  |     |     | ALS_TH_L_MSB [7:0]  |     |     |     |
| ----- | --- | --- | ------------------- | --- | --- | --- |
| 0x86  |     |     | ALS_TH_H_LSB [7:0]  |     |     |     |
ALS_TH_H
| 0x87          |         |     | ALS_TH_H_MSB [7:0]  |       |     |       |
| ------------- | ------- | --- | ------------------- | ----- | --- | ----- |
| 0x93  STATUS  | ASAT    |     |   AINT              | FINT  |     | SINT  |
ASAT_
| 0x94  ASTATUS  |     |     |     | AGAIN_STATUS [3:0]  |     |     |
| -------------- | --- | --- | --- | ------------------- | --- | --- |
STATUS
| 0x95  |     |     | ADATA0_L [7:0]  |     |     |     |
| ----- | --- | --- | --------------- | --- | --- | --- |
ADATA0
| 0x96  |     |     | ADATA0_H [7:0]  |     |     |     |
| ----- | --- | --- | --------------- | --- | --- | --- |
| 0x97  |     |     | ADATA1_L [7:0]  |     |     |     |
ADATA1
| 0x98  |     |     | ADATA1_H [7:0]  |     |     |     |
| ----- | --- | --- | --------------- | --- | --- | --- |
| 0x99  |     |     | ADATA2_L [7:0]  |     |     |     |
ADATA2
| 0x9A  |     |     | ADATA2_H [7:0]  |     |     |     |
| ----- | --- | --- | --------------- | --- | --- | --- |

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  20 / 58
/

<!-- page: 21 -->

TCS3448
Register description

| Addr  Name  | <D7>  <D6>  | <D5>  | <D4>  <D3>      | <D2>  <D1>  | <D0>  |
| ----------- | ----------- | ----- | --------------- | ----------- | ----- |
| 0x9B        |             |       | ADATA3_L [7:0]  |             |       |
ADATA3
| 0x9C  |     |     | ADATA3_H [7:0]  |     |     |
| ----- | --- | --- | --------------- | --- | --- |
| 0x9D  |     |     | ADATA4_L [7:0]  |     |     |
ADATA4
| 0x9E  |     |     | ADATA4_H [7:0]  |     |     |
| ----- | --- | --- | --------------- | --- | --- |
| 0x9F  |     |     | ADATA5_L [7:0]  |     |     |
ADATA5
| 0xA0  |     |     | ADATA5_H [7:0]  |     |     |
| ----- | --- | --- | --------------- | --- | --- |
| 0xA1  |     |     | ADATA6_L [7:0]  |     |     |
ADATA6
| 0xA2  |     |     | ADATA6_H [7:0]  |     |     |
| ----- | --- | --- | --------------- | --- | --- |
| 0xA3  |     |     | ADATA7_L [7:0]  |     |     |
ADATA7
| 0xA4  |     |     | ADATA7_H [7:0]  |     |     |
| ----- | --- | --- | --------------- | --- | --- |
| 0xA5  |     |     | ADATA8_L [7:0]  |     |     |
ADATA8
| 0xA6  |     |     | ADATA8_H [7:0]  |     |     |
| ----- | --- | --- | --------------- | --- | --- |
| 0xA7  |     |     | ADATA9_L [7:0]  |     |     |
ADATA9
| 0xA8  |     |     | ADATA9_H [7:0]   |     |     |
| ----- | --- | --- | ---------------- | --- | --- |
| 0xA9  |     |     | ADATA10_L [7:0]  |     |     |
ADATA10
| 0xAA  |     |     | ADATA10_H [7:0]  |     |     |
| ----- | --- | --- | ---------------- | --- | --- |
| 0xAB  |     |     | ADATA11_L [7:0]  |     |     |
ADATA11
| 0xAC  |     |     | ADATA11_H [7:0]  |     |     |
| ----- | --- | --- | ---------------- | --- | --- |
| 0xAD  |     |     | ADATA12_L [7:0]  |     |     |
ADATA12
| 0xAE  |     |     | ADATA12_H [7:0]  |     |     |
| ----- | --- | --- | ---------------- | --- | --- |
| 0xAF  |     |     | ADATA13_L [7:0]  |     |     |
ADATA13
| 0xB0  |     |     | ADATA13_H [7:0]  |     |     |
| ----- | --- | --- | ---------------- | --- | --- |
| 0xB1  |     |     | ADATA14_L [7:0]  |     |     |
ADATA14
| 0xB2  |     |     | ADATA14_H [7:0]  |     |     |
| ----- | --- | --- | ---------------- | --- | --- |
| 0xB3  |     |     | ADATA15_L [7:0]  |     |     |
ADATA15
| 0xB4  |     |     | ADATA15_H [7:0]  |     |     |
| ----- | --- | --- | ---------------- | --- | --- |
| 0xB5  |     |     | ADATA16_L [7:0]  |     |     |
ADATA16
| 0xB6  |     |     | ADATA16_H [7:0]  |     |     |
| ----- | --- | --- | ---------------- | --- | --- |
| 0xB7  |     |     | ADATA17_L [7:0]  |     |     |
ADATA17
| 0xB8            |           |     | ADATA17_H [7:0]  |       |         |
| --------------- | --------- | --- | ---------------- | ----- | ------- |
|                 |           |     | ASAT_  ASAT_     | FDSAT | FDSAT_  |
| 0x90  STATUS 2  |   AVALID  |     |                  |       |         |
|                 |           |     | DIG  ANA         | _ANA  | DIG     |
INT_AL
| 0x91  STATUS 3  |     | INT_ALS_H  |     |     |     |
| --------------- | --- | ---------- | --- | --- | --- |
S_L
SINT  SINT
| 0xBB  STATUS 5  |     |     |     |     |     |
| --------------- | --- | --- | --- | --- | --- |
_FD  _SMUX
|                 | FIFO_  |         | FD_TRI | ALS_TRI SAI_  | INT_BUS |
| --------------- | ------ | ------- | ------ | ------------- | ------- |
| 0xBC  STATUS 4  |        | OVTEMP  |        |               |         |
|                 | OV     |         | G      | G  ACT        | Y       |
|                 |        | LOW_    | REG_   |               |         |
| 0xBF  CFG 0     |        |         |        | WLONG         |         |
|                 |        | POWER   | BANK   |               |         |

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  21 / 58
/

<!-- page: 22 -->

TCS3448
Register description

| Addr  Name  | <D7>  <D6>  | <D5>  | <D4>  | <D3>  | <D2>        | <D1>  | <D0>  |
| ----------- | ----------- | ----- | ----- | ----- | ----------- | ----- | ----- |
| 0xC6  CFG1  |             |       |       |       | AGAIN[4:0]  |       |       |
| 0xC7  CFG3  |             |       | SAI   |       |             |       |       |
SMUX_
| 0xF5  CFG6  |     |     |     |     |     |     |     |
| ----------- | --- | --- | --- | --- | --- | --- | --- |
CMD [4:3]
| 0xC9  CFG8   | FIFO_TH [7:6]  |       |              |        |              |                |        |
| ------------ | -------------- | ----- | ------------ | ------ | ------------ | -------------- | ------ |
|              |                | SIEN  | SIEN         |        |              |                |        |
| 0xCA  CFG9   |                |       |              |        |              |                |        |
|              |                | _FD   | _SMUX        |        |              |                |        |
| 0x65  CFG10  |                |       |              |        |              | FD_PERS [2:0]  |        |
| 0xCF  PERS   |                |       |              |        | APERS [3:0]  |                |        |
|              |                |       |              | GPIO_  | GPIO_        | GPIO_          | GPIO_  |
| 0x6B  GPIO   |                |       |              |        |              |                |        |
|              |                |       |              | INV    | IN_EN        | OUT            | IN     |
| 0xD4         |                |       | ASTEP [7:0]  |        |              |                |        |
ASTEP
| 0xD5  |     |     | ASTEP [15:8]  |     |     |     |     |
| ----- | --- | --- | ------------- | --- | --- | --- | --- |
FD_FIF
| 0xD6  CFG20  |     | auto_SMUX  |     |     |     |     |     |
| ------------ | --- | ---------- | --- | --- | --- | --- | --- |
O_8b
LED_AC
| 0xCD  LED  |     |     |     | LED_DRIVE [6:0]  |     |     |     |
| ---------- | --- | --- | --- | ---------------- | --- | --- | --- |
T
AGC_GAIN_
| 0xD7  | AGC_FD_GAIN_MAX [7:4]  |     |     |     |     |     |     |
| ----- | ---------------------- | --- | --- | --- | --- | --- | --- |
MAX
| 0xDE  AZ_CONFIG  |     |                | AT_NTH_ITERATION [7:0]  |     |     |                 |     |
| ---------------- | --- | -------------- | ----------------------- | --- | --- | --------------- | --- |
| 0xE0  FD_TIME_1  |     |                | FD_TIME [7:0]           |     |     |                 |     |
| 0xE2  FD_TIME_2  |     | FD_GAIN [7:3]  |                         |     |     | FD_TIME [10:8]  |     |
FIFO_W
| 0xDF  FD_CFG0  | RITE_F   |     |     |     |     |     |     |
| -------------- | -------- | --- | --- | --- | --- | --- | --- |
D
|                  |          |        |      | FD_      | FD_     |        |          |
| ---------------- | -------- | ------ | ---- | -------- | ------- | ------ | -------- |
|                  |          | FD_    | FD_  |          |         | FD_    | FD_      |
| 0xE3  FD_STATUS  |          |        |      | 120Hz_   | 100Hz_  |        |          |
|                  |          | VALID  | SAT  |          |         | 120Hz  | 100Hz    |
|                  |          |        |      | VALID    | VALID   |        |          |
| 0xF9  INTENAB    | ASIEN    |        |      | ALS_IEN  | FIEN    |        | SIEN     |
|                  |          |        |      | SW_      | ALS_MA  | FIFO_  | CLEAR_   |
| 0xFA  CONTROL    |          |        |      |          |         |        |          |
|                  |          |        |      | RESET    | N_AZ    | CLR    | SAI_ACT  |
ASTATU
0xFC  FIFO_MAP    FIFO_WRITE_CH5_DATA – FIFO_WRITE_CH0_DATA [6:1]
S
| 0xFD  FIFO_LVL  |     |     | FIFO_LVL [7:0]  |     |     |     |     |
| --------------- | --- | --- | --------------- | --- | --- | --- | --- |
| 0xFE            |     |     | FDATA_L [7:0]   |     |     |     |     |
FDATA
| 0xFF   |     |     | FDATA_H [15:8]  |     |     |     |     |
| ------ | --- | --- | --------------- | --- | --- | --- | --- |

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  22 / 58
/

<!-- page: 23 -->

TCS3448
Register description

10.2  Detailed register description
For easier readability, the detailed register description is done in groups of registers related to
dedicated device functions. This is not necessarily related to its register address.
Explanation of register access abbreviations:
RW = Read or write
R = Read only
W = Write only
SC = Self-clearing after access
10.2.1  Enable and configuration registers
Table 11: ENABLE register
| Addr: 0x80     | ENABLE   |         |                  |
| -------------- | -------- | ------- | ---------------- |
| Bit  Bit name  | Default  | Access  | Bit description  |
| 7  Reserved    | 0        | RW      | Reserved         |
Flicker Detection Enable.
| 6  FDEN  | 0   | RW  | 0: Flicker Detection disabled.  |
| -------- | --- | --- | ------------------------------- |
1: Flicker Detection enabled.
| 5  Reserved  | 0   | RW  | Reserved  |
| ------------ | --- | --- | --------- |
SMUX Enable.
| 4  SMUXEN  | 0   | RW  | 1: Starts SMUX command.  |
| ---------- | --- | --- | ------------------------ |
Note: This bit gets cleared automatically as soon as
SMUX operation is finished.
Wait Enable.
0: Wait time between two consecutive ALS
| 3  WEN  | 0   | RW  | measurements disabled.  |
| ------- | --- | --- | ----------------------- |
1: Wait time between two consecutive ALS
measurements enabled.
| 2  Reserved  | 0   | RW  | Reserved  |
| ------------ | --- | --- | --------- |
ALS Measurement Enable.
| 1  ALS_EN  | 0   | RW  | 0: ALS measurement disabled.  |
| ---------- | --- | --- | ----------------------------- |
1: ALS measurement enabled.
Power ON.
0: TCS3448 disabled.
| 0  PON  | 0   | RW  |     |
| ------- | --- | --- | --- |
1: TCS3448 enabled.
Note: When bit is set, internal oscillator is activated,
allowing timers and ADC channels to operate.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  23 / 58
/

<!-- page: 24 -->

TCS3448
Register description

10.2.1.1  GPIO register (Address 0x6B)
Table 12: GPIO register
| Addr: 0x6B     | GPIO     |         |                  |
| -------------- | -------- | ------- | ---------------- |
| Bit  Bit name  | Default  | Access  | Bit description  |
| 7:4  Reserved  | 0        |         | Reserved         |
GPIO Invert.
| 3  GPIO_INV  | 0   | RW  |     |
| ------------ | --- | --- | --- |
If set, the GPIO output is inverted.
GPIO Input Enable.
| 2  GPIO_IN_EN  | 0   | RW  |     |
| -------------- | --- | --- | --- |
If set, the GPIO pin accepts a non-floating input.
GPIO Output.
| 1  GPIO_OUT  | 1   | RW  |     |
| ------------ | --- | --- | --- |
If set, the output state of the GPIO is active directly.
GPIO Input.
| 0  GPIO_IN  | 0   | R   | Indicates the status of the GPIO input if  |
| ----------- | --- | --- | ------------------------------------------ |
GPIO_IN_EN is set.

10.2.1.2  LED register (Address 0xCD)
Table 13: LED register
| Addr: 0xCD     | LED      |         |                  |
| -------------- | -------- | ------- | ---------------- |
| Bit  Bit name  | Default  | Access  | Bit description  |
LED Control.
7  LED_ACT  0  RW  0: External LED connected to pin LDR off.
1: External LED connected to pin LDR on.
LED Driving Strength.
000 0000: 4 mA
000 0001: 6 mA
000 0010: 8 mA
| 6:0  LED_DRIVE  | 000 0100  | RW  | 000 0011: 10 mA  |
| --------------- | --------- | --- | ---------------- |
000 0100: 12 mA
……
111 1110: 256 mA
111 1111: 258 mA

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  24 / 58
/

<!-- page: 25 -->

TCS3448
Register description

10.2.1.3  INTENAB register (Address 0xF9)
Table 14: INTENAB register
| Addr: 0xF9     | INTENAB  |         |                  |
| -------------- | -------- | ------- | ---------------- |
| Bit  Bit name  | Default  | Access  | Bit description  |
ALS and Flicker Detect Saturation Interrupt
Enable.
| 7  ASIEN  | 0   | RW  |     |
| --------- | --- | --- | --- |
When asserted permits saturation interrupts to be
generated.
| 6:4  Reserved  |     |     | Reserved  |
| -------------- | --- | --- | --------- |
ALS Interrupt Enable.
3  ALS_IEN  0  RW  When asserted permits interrupts to be generated,
subject to the ALS thresholds and persistence filter.
Bit is mirrored in the ENABLE register.
FIFO Buffer Interrupt Enable.
When asserted permits interrupt to be generated
| 2  F_IEN  | 0   | RW  |     |
| --------- | --- | --- | --- |
when FIFO_LVL exceeds the FIFO threshold
condition.
| 1  Reserved  | 0   |     | Reserved  |
| ------------ | --- | --- | --------- |
System Interrupt Enable.
0  SIEN    RW  When asserted permits system interrupts to be
generated. Indicates that flicker detection status has
changed or SMUX operation has finished.

10.2.1.4  CONTROL register (Address 0xFA)
Table 15: CONTROL register
| Addr: 0xFA     | CONTROL  |         |                  |
| -------------- | -------- | ------- | ---------------- |
| Bit  Bit name  | Default  | Access  | Bit description  |
| 7:4  Reserved  | 0        |         | Reserved         |
Software Reset
| 3  SW_RESET  | 0   | RW  |     |
| ------------ | --- | --- | --- |
When set the device will force a power on reset.
ALS Engine Manual Autozero.
Starts a manual autozero of the ALS engines. Set
| 2  ALS_MAN_AZ  | 0   | RW  |     |
| -------------- | --- | --- | --- |
ALS_EN = 0 before starting a manual autozero for it
to work.
FIFO Buffer Clear.
1  FIFO_CLR  0  RW  Clears all FIFO data, FINT, FIFO_OV, and
FIFO_LVL.
Clear Sleep-After-Interrupt Active.
| 0  CLEAR_SAI_ACT  | 0   | RW  |     |
| ----------------- | --- | --- | --- |
Clears SAI_ACTIVE, ends sleep, and restarts device
operation.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  25 / 58
/

<!-- page: 26 -->

TCS3448
Register description

10.2.2

ADC timing configuration / integration time

The integration time is set using the ATIME (0x81) and ASTEP (0xD4, 0xD5) registers. The
integration time, in milliseconds, is equal to:

Equation 1: Setting the integration time

𝑡𝑖𝑛𝑡 = (𝐴𝑇𝐼𝑀𝐸 + 1) × (𝐴𝑆𝑇𝐸𝑃 + 1) × 2.78 µ𝑠

It is not allowed that both settings –ATIME and ASTEP – are set to “0”.

The integration time also defines the full-scale ADC value, which is equal to:

Equation 2: ADC full scale value2

𝐴𝐷𝐶𝑓𝑢𝑙𝑙𝑠𝑐𝑎𝑙𝑒 = (𝐴𝑇𝐼𝑀𝐸 + 1) × (𝐴𝑆𝑇𝐸𝑃 + 1)

10.2.2.1  ATIME register (Address 0x81)

Table 16: ATIME register

Addr: 0x81

ATIME

Bit

Bit name

Default

Access

Bit description

7:0

ATIME

0x00

RW

Integration Time.

Sets the number of integration steps from 1 to 255.

Value

0

n

255

Integration Time

ASTEP

ASTEP x (n+1)

ASTEP x 256

2 The maximum ADC count is 65535. Any ATIME/ASTEP field setting resulting in higher ADC full-scale values would result in a
full-scale of 65535.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

26 / 58

/

<!-- page: 27 -->

TCS3448
Register description

10.2.2.2  ASTEP register (Address 0xD4, 0xD5)
Table 17: ASTEP register
| Addr: 0xD4, 0xD5  | ASTEP    |         |                  |     |     |
| ----------------- | -------- | ------- | ---------------- | --- | --- |
| Bit  Bit name     | Default  | Access  | Bit description  |     |     |
Integration Time Step Size.
Sets the integration time per step in increments of
2.78 µs. The default value is 999 (0x03E7).
| 7:0  ASTEP LOW  |     |     | VALUE  |     | STEP SIZE  |
| --------------- | --- | --- | ------ | --- | ---------- |
0xE7
0xD4  ASTEP HIGH
|     |     |     | 0          (0x0000)  |     | 2.78 µs          |
| --- | --- | --- | -------------------- | --- | ---------------- |
|     |     |     | n                    |     | 2.78 µs x (n+1)  |
RW
|       |     |     | 599      (0x0257)  |     | 1.67 ms           |
| ----- | --- | --- | ------------------ | --- | ----------------- |
|       |     |     | 999      (0x03E7)  |     | 2.78 ms(default)  |
| 15:8  |     |     | 17999   (0x464F)   |     | 50 ms             |
ASTEP HIGH  0x03
| 0xD5  |     |     | 65534   (0xFFFE)  |     | 182 ms                 |
| ----- | --- | --- | ----------------- | --- | ---------------------- |
|       |     |     | 65535   (0xFFFE)  |     | Reserved, do not use.  |

10.2.2.3  WTIME register (Address 0x83)
If wait is enabled (WEN = “1” register 0x80), each new measurement is started based on
WTIME. It is necessary for WTIME to be sufficiently long for ALS integration and any other
functions to be completed within the period. The device will warn the user if the timing is
configured incorrectly. If WTIME is too short, then ALS_TRIG in register STATUS6 (ADDR:
0xBC) will be set to “1”.
Table 18: WTIME register
| Addr: 0x83     | WTIME    |         |                  |     |     |
| -------------- | -------- | ------- | ---------------- | --- | --- |
| Bit  Bit name  | Default  | Access  | Bit description  |     |     |
ALS Measurement Wait Time.
8-bit value to specify the delay between two
consecutive ALS measurements.
|             |       |     | Value  | Wait Cycles  | Wait Time        |
| ----------- | ----- | --- | ------ | ------------ | ---------------- |
| 7:0  WTIME  | 0x00  | RW  |        |              |                  |
|             |       |     | 0x00   | 1            | 2.78 ms          |
|             |       |     | 0x01   | 2            | 5.56 ms          |
|             |       |     | n      | n            | 2.78 ms x (n+1)  |
|             |       |     | 0xff   | 256          | 711 ms           |

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  27 / 58
/

<!-- page: 28 -->

TCS3448
Register description

10.2.2.4  FD_TIME register (Address 0xE0, 0xE2)

The register FD_Time_1 and FD_Time_2 can be used to configure the integration time and
gain (ADC 5) of the flicker detection independently from the other ADCs. The FD_TIME
register is an 11-bit register with the MSB in register 0xDA (bit 10:8) and the LSB in register
0xD8 (bit 7:0). The bit FDEN (register 0x80) must be set to “1” in order to use the FD_TIME
registers. If the bit FDEN is not set, ADC5 runs automatically with the same gain and
integration time as ADC0 to ADC4.

Equation 3: Calculating the flicker detection integration time

𝑡𝑖𝑛𝑡_𝐹𝐷 = 𝐹𝐷_𝑇𝐼𝑀𝐸 × 2.78 µ𝑠

Table 19: FD_Time_1 register

Addr: 0xE0

FD_TIME_1

Bit

Bit name

Default

Access

Bit description

7:0

FD_TIME [7:0]

0110 0111

RW

LSB of flicker detection integration time.

Note: Must not be changed during FDEN = 1 and
PON = 1.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

28 / 58

/

<!-- page: 29 -->

TCS3448
Register description

Table 20: FD_Time_2 register
| Addr: 0xE2     | FD_TIME_2  |         |                  |     |
| -------------- | ---------- | ------- | ---------------- | --- |
| Bit  Bit name  | Default    | Access  | Bit description  |     |
Flicker Detection Gain Setting (ADC5)
|               |     |     | VALUE  | GAIN   |
| ------------- | --- | --- | ------ | ------ |
|               |     |     | 0      | 0.5x   |
|               |     |     | 1      | 1x     |
|               |     |     | 2      | 2x     |
|               |     |     | 3      | 4x     |
|               |     |     | 4      | 8x     |
| 7:3  FD_GAIN  | 9   | RW  | 5      | 16x    |
|               |     |     | 6      | 32x    |
|               |     |     | 7      | 64x    |
|               |     |     | 8      | 128x   |
|               |     |     | 9      | 256x   |
|               |     |     | 10     | 512x   |
|               |     |     | 11     | 1024x  |
|               |     |     | 12     | 2048x  |
MSB of flicker detection integration time. Note: Must
| 2:0  FD_TIME [10:8]  | 1   | RW  |     |     |
| -------------------- | --- | --- | --- | --- |
not be changed during FDEN = 1 and PON = 1.

10.2.3  ADC configuration
The following registers provide configuration for the 6 integrated ADCs (CH0 to CH5). It is
possible to adjust the gain and setup the auto zero compensation for the ADCs.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  29 / 58
/

<!-- page: 30 -->

TCS3448
Register description

10.2.3.1  CFG1 register (Address 0xC6)

Addr: 0xC6

CFG1

Bit

7:5

Bit name

Reserved

Default

Access

Bit description

0

Reserved

ALS Engines Gain Setting.

Sets the ALS sensitivity.

4:0

AGAIN

9

RW

VALUE

0

1

2

3

4

5

6

7

8

9

10

11

12

GAIN

0.5x

1x

2x

4x

8x

16x

32x

64x

128x

256x

512x

1024x

2048x

10.2.3.2  CFG10 register (Address 0x65)

Table 21: CFG10 register

Addr: 0x65

CFG10

Bit

7:3

Bit name

Reserved

Default

Access

Bit description

Reserved

Reserved

Reserved

2:0

FD_PERS

2

RW

Flicker Detect Persistence.

Sets the number of consecutive flicker detect results
that must be different before the flicker detect status
will be changed. Flicker detection interrupts on SINT
are affected by this setting. Flicker detect
persistence is equal to 2(𝐹𝐷𝑃𝐸𝑅𝑆−1)
Setting “0” equals to every time.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

30 / 58

/

<!-- page: 31 -->

TCS3448
Register description

10.2.3.3  AZ_CONFIG register (Address 0xDE)

The following register configures how often the ALS engine offsets are reset (auto zero) to
compensate for changes of the device temperature. The typical time auto zero needs to be
completed is 15 ms.

Table 22: AZ_CONFIG register

Addr: 0xDE

AZ_CONFIG

Bit

Bit name

Default

Access

Bit description

7:0

AZ_NTH_ITERATION

255

RW

AUTOZERO FREQUENCY.

Sets the frequency at which the device performs auto
zero of the ALS engines.

Note: If FDEN = “1” auto zero is also done for ADC 5.
The flicker detection measurement will be interrupted
and restarted in this case.

VALUE

AUTOZERO FREQUENCY

0

1

2

…

254

255

Never (not recommended)

Every integration cycle

Every 2 cycles

Every “AZ_NTH_ITERATION” cycle

Every 254 cycles

Only before first measurement cycle

10.2.3.4  AGC_GAIN_MAX register (Address 0xD7)

Table 23: AGC_GAIN_MAX register

Addr: 0xD7

AGC_GAIN_MAX

Bit

Bit name

Default

Access

Bit description

7:4

AGC_FD_GAIN_MAX

9

RW

Flicker Detection AGC Gain Max.

Sets the maximum gain for flicker detection to
2𝐴𝐺𝐶_𝐹𝐷_𝐺𝐼𝐴𝑁_𝑀𝐴𝑋
Default value is 9 (256x). The range can be set from
0 (0.5x) to 10 (2048x).

3:0

Reserved

9

Reserved

Reserved

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

31 / 58

/

<!-- page: 32 -->

TCS3448
Register description

10.2.3.5  CFG8 register (Address 0xC9)
Table 24: CFG8 register
| Addr: 0xC9     | CFG8     |         |                  |
| -------------- | -------- | ------- | ---------------- |
| Bit  Bit name  | Default  | Access  | Bit description  |
FIFO Threshold.
Sets a threshold on the FIFO level that triggers the
first FIFO buffer interrupt (FINT).
VALUE  FIFO_LVL
| 7:6  FIFO_TH  | 2   | RW  |     |
| ------------- | --- | --- | --- |
0  1
1  4
2  8
3  16
| 5:0  Reserved  | 0   |     | Reserved  |
| -------------- | --- | --- | --------- |

10.2.4  Device identification
The following registers provided device identification. Device ID, revision ID and auxiliary ID
are read only.
10.2.4.1  AUXID register (Address 0x58)
Table 25: AUXID register
| Addr: 0x58     | AUXID    |         |                                   |
| -------------- | -------- | ------- | --------------------------------- |
| Bit  Bit name  | Default  | Access  | Bit description                   |
| 7:4  Reserved  |          |         | Reserved                          |
| 3:0  AUXID     | 0000     | R       | Auxiliary Identification TCS3448  |

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  32 / 58
/

<!-- page: 33 -->

TCS3448
Register description

10.2.4.2  REVID register (Address 0x59)
Table 26: REVID register
| Addr: 0x59     | REVID    |         |                                  |
| -------------- | -------- | ------- | -------------------------------- |
| Bit  Bit name  | Default  | Access  | Bit description                  |
| 7:3  Reserved  |          |         | Reserved                         |
| 2:0  REV_ID    | 000      | R       | Revision Number Identification   |

10.2.4.3  ID register (Address 0x5A)
Table 27: ID register
| Addr: 0x5A     | ID       |         |                  |
| -------------- | -------- | ------- | ---------------- |
| Bit  Bit name  | Default  | Access  | Bit description  |
Part Number Identification
| 7:0  ID  | 10000001  | R   |     |
| -------- | --------- | --- | --- |
Value 10000001

10.2.5  ALS interrupt configuration
The ALS interrupt threshold registers provide 16-bit values to be used as the high and low
thresholds for comparison to the 16-bit CH0_DATA values (ADC CH0). If ALS_IEN (register
0xF9) is enabled and CH0_DATA is not between the two thresholds for the number of
consecutive measurements specified in APERS (register 0xBD) an interrupt is set.
10.2.5.1  ALS_TH_L_LSB register (Address 0x84)
Table 28: ALS_TH_L_LSB register
| Addr: 0x84     | ALS_TH_L_LSB  |         |                  |
| -------------- | ------------- | ------- | ---------------- |
| Bit  Bit name  | Default       | Access  | Bit description  |
ALS Low Threshold LSB
| 7:0  ALS_TH_L_LSB  | 0x00  | RW  |     |
| ------------------ | ----- | --- | --- |
This register provides the low byte of the low
interrupt threshold (CH0).

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  33 / 58
/

<!-- page: 34 -->

TCS3448
Register description

10.2.5.2  ALS_TH_L_MSB register (Address 0x85)

Table 29: ALS_TH_L_MSB register

Addr: 0x85

ALS_TH_L_MSB

Bit

Bit name

Default

Access

Bit description

7:0

ALS_TH_L_MSB

0x00

RW

ALS Low Threshold MSB

This register provides the high byte of the low
interrupt threshold (CH0).

Both ALS_TH_L registers are combined to a 16-bit
threshold. If the value captured by channel 0 is
below the low threshold and the APERS value is
reached the bit ALS_IEN is set and an interrupt is
generated.

There is an 8-bit data latch implemented that stores
the written low byte until the high byte is written.
Both bytes will be applied at the same time to avoid
an invalid threshold.

Note: The LSB register cannot be changed without
writing to the MSB register. It is recommended to
write to ALS_TH_L_LSB and ALS_TH_L_MSB
within one I²C command.

10.2.5.3  ALS_TH_H_LSB Register (Address 0x86)

Table 30: ALS_TH_H_LSB register

Addr: 0x86

ALS_TH_H_LSB

Bit

Bit name

Default

Access

Bit description

7:0

ALS_TH_H_LSB

0x00

RW

ALS High Threshold LSB

This register provides the low byte of the high
interrupt threshold (CH0).

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

34 / 58

/

<!-- page: 35 -->

TCS3448
Register description

10.2.5.4  ALS_TH_H_MSB register (Address 0x87)

Table 31: ALS_TH_H_MSB register

Addr: 0x87

ALS_TH_H_MSB

Bit

Bit name

Default

Access

Bit description

7:0

ALS_TH_H_MSB

0x00

RW

ALS High Threshold MSB

This register provides the high byte of the high
interrupt threshold (CH0).

Both ALS_TH_H registers are combined to a 16-bit
threshold. If the value captured by channel 0 is
above the high threshold and the APERS value is
reached the bit ALS_IEN is set and an interrupt is
generated.

10.2.5.5  CFG12 register (Address 0x66)

Table 32: CFG12 register

Addr: 0x66

CFG12

Bit

7:3

Bit name

Reserved

Default

Access

Bit description

0

Reserved

2:0

ALS_TH_CH

0

RW

ALS Threshold Channel.

Sets the channel used for interrupts and persistence,
if enabled, to determine device status and gain
settings.

VALUE

CHANNEL

0

1

2

3

4

5

CH0

CH1

CH2

CH3

CH4

CH5

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

35 / 58

/

<!-- page: 36 -->

TCS3448
Register description

10.2.6

Device status registers

The following registers provide status of the device and indicate details about saturation,
interrupts, over temperature, device execution and ambient light flicker detection.

10.2.6.1  STATUS register (Address 0x93)

The primary status register for TCS3448 indicates if there are saturation or interrupt events
that need to be handled by the user. This register is self-clearing, meaning that writing a “1” to
any bit in the register clears that status bit. In this way, the user should read the STATUS
register, handle all indicated event(s) and then write the register value back to STATUS to
clear the handled events. Writing “0” will not clear those bits if they have a value of “1”, which
means that new events that occurred since the last read of the STATUS register will not be
accidentally cleared. In case channel saturation has happened (ASAT or FDSAT) it is
recommended to discard the measurement results and re-configure device configuration such
as AGAIN and Integration Time to avoid saturation.

Table 33: STATUS register

Addr: 0x93

STATUS

Bit

Bit name

Default

Access

Bit description

7

ASAT

6:4

Reserved

3

AINT

2

1

0

FINT

Reserved

SINT

0

0

0

0

0

0

R, SC

ALS and Flicker Detect Saturation.

If ASIEN is set, indicates ALS saturation. Check
STATUS2 register to distinguish between analog or
digital saturation.

R

Reserved

R, SC

R, SC

ALS Channel Interrupt.

If ALS_IEN is set, indicates that a ALS event that
met the programmed thresholds and persistence
(APERS) occurred.

FIFO Buffer Interrupt.

If FIEN is set, indicates that the FIFO_LVL fulfills the
threshold condition. If cleared by writing 1, the
interrupt will be asserted again as more data is
collected. To fully clear this interrupt, all data must
be read from the FIFO buffer.

R

Reserved

System Interrupt.

R, SC

If SIEN is set, indicates that system interrupt is set.
Refer to Status5 register.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

36 / 58

/

<!-- page: 37 -->

TCS3448
Register description

10.2.6.2  STATUS 2 register (Address 0x90)
Table 34: STATUS 2 register
| Addr: 0x90     | STATUS 2  |         |                  |
| -------------- | --------- | ------- | ---------------- |
| Bit  Bit name  | Default   | Access  | Bit description  |
| 7  Reserved    | 0         |         | Reserved         |
ALS Valid.
| 6  AVALID  | 0   | R   |     |
| ---------- | --- | --- | --- |
Indicates that the ALS measurement has been
completed.
| 5  Reserved  | 0   |     | Reserved  |
| ------------ | --- | --- | --------- |
Digital Saturation.
Indicates that the maximum counter value has been
| 4  ASAT_DIGITAL  | 0   | R   |     |
| ---------------- | --- | --- | --- |
reached. Maximum counter value depends on
integration time set in the ATIME register.
Analog Saturation.
Indicates that the intensity of ambient light has
| 3  ASAT_ANALOG  | 0   | R   |     |
| --------------- | --- | --- | --- |
exceeded the maximum integration level for the ALS
analog circuit.
| 2  Reserved  | 0   | R   | Reserved  |
| ------------ | --- | --- | --------- |
Flicker Detect Analog Saturation.
1  FDSAT_ANALOG  0  R  Indicates that the intensity of ambient light has
exceeded the maximum integration level for the
analog circuit for flicker detection.
Flicker Detect Digital Saturation.
0  FDSAT_DIGITAL  0  R  Indicates that the maximum counter value has been
reached during flicker detection.

10.2.6.3  STATUS 3 register (Address 0x91)
Table 35: STATUS 3 register
| Addr: 0x91     | STATUS 3  |         |                  |
| -------------- | --------- | ------- | ---------------- |
| Bit  Bit name  | Default   | Access  | Bit description  |
| 7:6  Reserved  | 0         |         | Reserved         |
ALS Interrupt High.
5  INT_ALS_H  0  R  Indicates that a ALS interrupt occurred because the
data exceeded the high threshold.
ALS Interrupt Low.
4  INT_ALS_L  0  R  Indicates that a ALS interrupt occurred because the
data is below the low threshold.
| 3:0  Reserved  | 0   |     | Reserved  |
| -------------- | --- | --- | --------- |

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  37 / 58
/

<!-- page: 38 -->

TCS3448
Register description

10.2.6.4  STATUS 5 register (Address 0xBB)
Table 36: STATUS 5 register
| Addr: 0xBB     | STATUS 5  |         |                  |
| -------------- | --------- | ------- | ---------------- |
| Bit  Bit name  | Default   | Access  | Bit description  |
| 7:4  Reserved  | 0         |         | Reserved         |
Flicker Detect Interrupt.
| 3  SINT_FD  | 0   | R   |     |
| ----------- | --- | --- | --- |
If SIEN_FD is set, indicates that the FD_STATUS
register status has changed.
SMUX Operation Interrupt.
2  SINT_SMUX  0  R  Indicates that SMUX command execution has
finished.
| 1:0  Reserved  | 0   |     | Reserved  |
| -------------- | --- | --- | --------- |

10.2.6.5  STATUS 4 register (Address 0xBC)
Table 37: STATUS 4 register
| Addr: 0xBC     | STATUS 4  |         |                  |
| -------------- | --------- | ------- | ---------------- |
| Bit  Bit name  | Default   | Access  | Bit description  |
FIFO Buffer Overflow.
Indicates that the FIFO buffer overflowed and
| 7  FIFO_OV  | 0   | R   |     |
| ----------- | --- | --- | --- |
information has been lost. Bit is automatically
cleared when the FIFO buffer is read
| 6  Reserved  | 0   | R   | Reserved  |
| ------------ | --- | --- | --------- |
Over Temperature Detected.
5  OVTEMP  0  R  Indicates the device temperature is too high. Write 1
to clear this bit.
Flicker Detect Trigger Error.
4  FD_TRIG  0  R  Indicates that there is a timing error that prevents
flicker detect from working correctly.
| 3  Reserved  | 0   |     | Reserved  |
| ------------ | --- | --- | --------- |
ALS Trigger Error.
2  ALS_TRIG  0  R  Indicates that there is a timing error. The WTIME is
too short for the selected ATIME.
Sleep after Interrupt Active.
1  SAI_ACTIVE  0  R  Indicates that the device is in SLEEP due to an
interrupt. To exit SLEEP mode, clear this bit.
Initialization Busy.
Indicates that the device is initializing. This bit will
| 0  INT_BUSY  | 0   | R   |     |
| ------------ | --- | --- | --- |
remain 1 for about 300 μs after power on. Do not
interact with the device until initialization is complete.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  38 / 58
/

<!-- page: 39 -->

TCS3448
Register description

10.2.6.6  FD_STATUS Register (Address 0xE3)
Table 38: FD STATUS register
| Addr: 0xE3     | FD_STATUS        |                  |
| -------------- | ---------------- | ---------------- |
| Bit  Bit name  | Default  Access  | Bit description  |
| 7:6  Reserved  |                  | Reserved         |
Flicker Detection Measurement Valid.
FD_MEASUREMENT_
| 5   | 0  R  |     |
| --- | ----- | --- |
Indicates that flicker detection measurement is complete.
| VALID  |     | Write 1 to this bit to clear this field.  |
| ------ | --- | ----------------------------------------- |
Flicker Saturation Detected.
FD_SATURATION_
Indicates that saturation occurred during the last flicker
| 4   | 0  R  |     |
| --- | ----- | --- |
DETECTED  detection measurement, and the result may not be valid.
Write 1 to this bit to clear this field.
Flicker Detection 120 Hz Flicker Valid.
FD_120Hz_FLICKER_
3  0  R  Indicates that the 120 Hz flicker detection calculation is
VALID
valid. Write 1 to this bit to clear this field.
Flicker Detection 100 Hz Flicker Valid.
FD_100Hz_FLICKER_
| 2   | 0  R  |     |
| --- | ----- | --- |
Indicates that the 100 Hz flicker detection calculation is
VALID
valid. Write 1 to this bit to clear this field.
Flicker Detected at 120 Hz.
| 1  FD_120Hz_FLICKER  | 0  R  |     |
| -------------------- | ----- | --- |
Indicates if an ambient light source is flickering at 120 Hz.
Flicker Detected at 100 Hz.
| 0  FD_100Hz_FLICKER  | 0  R  |     |
| -------------------- | ----- | --- |
Indicates if an ambient light source is flickering at 100 Hz.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  39 / 58
/

<!-- page: 40 -->

TCS3448
Register description

10.2.7  ALS data and status
The ASTATUS register provides saturation and gain status associated to each set of ALS
data. Reading the ASTATUS register (0x94) latches all 36 ALS data bytes to that status read.
Reading these bytes consecutively (0x94 to 0xB8) ensures that the data is concurrent. All ALS
data are stored as 16-bit values. If flicker detection is enabled, ALS channel five (CH5 ADC) is
used for the flicker detection function. The ASTATUS and ALS data registers are read only.
10.2.7.1  ASTATUS register (Address 0x94)
Table 39: ASTATUS register
| Addr: 0x94     | ASTATUS  |         |                  |
| -------------- | -------- | ------- | ---------------- |
| Bit  Bit name  | Default  | Access  | Bit description  |
Saturation Status.
7  ASAT_STATUS  0  R, SC  Indicates if the latched data is affected by analog or
digital saturation.
| 6:4  Reserved  | 0   | R   | Reserved  |
| -------------- | --- | --- | --------- |
Gain Status.
| 3:0  AGAIN_STATUS  | 0   | R, SC  |     |
| ------------------ | --- | ------ | --- |
Indicates the gain applied for the ALS data latched
to this ASTATUS read.

10.2.7.2  DATA register (Address 0x95/0xB8)
Table 40: DATA_L register
| Addr: 0x95/97/99..B7  | DATA_L   |         |                      |
| --------------------- | -------- | ------- | -------------------- |
| Bit  Bit name         | Default  | Access  | Bit description      |
| 7:0  DATA_L           | 0        | R       | ALS Data – low byte  |

Table 41: DATA_H register
| Addr: 0x96/98/9A..B8  | DATA_H   |         |                       |
| --------------------- | -------- | ------- | --------------------- |
| Bit  Bit name         | Default  | Access  | Bit description       |
| 7:0  DATA_H           | 0        | R       | ALS Data – high byte  |

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  40 / 58
/

<!-- page: 41 -->

TCS3448
Register description

10.2.8  Miscellaneous configuration
10.2.8.1  CFG0 register (Address 0xBF)
Table 42: CFG0 register
| Addr: 0xBF     | CFG0     |         |                  |
| -------------- | -------- | ------- | ---------------- |
| Bit  Bit name  | Default  | Access  | Bit description  |
| 7:6  Reserved  | 0        |         | Reserved         |
Low Power Idle.
5  LOW_POWER  0  RW  When asserted, the device will automatically run in a
low power mode whenever all functions are in wait
states or disabled.
Register Bank Access
0: Register access to register 0x80 and above.
1: Register access to register 0x20 to 0x7F.
| 4  REG_BANK  | 0   | RW  |     |
| ------------ | --- | --- | --- |
Note: Bit needs to be set to access registers 0x20 to
0x7F. If registers 0x80 and above needs to be
accessed bit needs to be set to “0”.
| 3  Reserved  | 0   |     | Reserved  |
| ------------ | --- | --- | --------- |
Trigger Long.
| 2  WLONG  | 0   | RW  |     |
| --------- | --- | --- | --- |
Increases the WTIME setting by a factor of 16.
| 1:0  Reserved  | 0   |     | Reserved  |
| -------------- | --- | --- | --------- |

10.2.8.2  CFG3 register (Address 0xC7)
Table 43: CFG3 register
| Addr: 0xC7     | CFG3     |         |                  |
| -------------- | -------- | ------- | ---------------- |
| Bit  Bit name  | Default  | Access  | Bit description  |
| 7:5  Reserved  | 0        |         | Reserved         |
Sleep After Interrupt.
If set, the oscillator is turned off whenever an
4  SAI  0  RW  interrupt is active. SAI_ACTIVE is set in this event.
To activate the oscillator again, clear all interrupts
and clear the SAI_ACTIVE bit.
| 3:0  Reserved  | 0xC  |     | Reserved  |
| -------------- | ---- | --- | --------- |

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  41 / 58
/

<!-- page: 42 -->

TCS3448
Register description

10.2.8.3  CFG6 register (Address 0xF5)
Table 44: CFG6 register
| Addr: 0xF5     | CFG6     |         |                  |
| -------------- | -------- | ------- | ---------------- |
| Bit  Bit name  | Default  | Access  | Bit description  |
SMUX Command.
Selects the SMUX command to execute when
setting SMUXEN gets set. Do not change during
ongoing SMUX operation.
VALUE  SMUX_CMD
0  ROM code initialization of SMUX
| 4:3  SMUX_CMD  | 2   | RW  |     |
| -------------- | --- | --- | --- |
1  Read SMUX configuration to RAM
from SMUX chain
2  Write SMUX configuration from
RAM to SMUX chain
3  Reserved, do not use

10.2.8.4  CFG9 register (Address 0xCA)
Table 45: CFG9 register
| Addr: 0xCA     | CFG9     |         |                  |
| -------------- | -------- | ------- | ---------------- |
| Bit  Bit name  | Default  | Access  | Bit description  |
| 7  Reserved    | 0        |         | Reserved         |
System Interrupt Flicker Detection.
| 6  SIEN_FD  | 0   | RW  |     |
| ----------- | --- | --- | --- |
Enables system interrupt when flicker detection
status change has occurred.
| 5  Reserved  |     |     | Reserved  |
| ------------ | --- | --- | --------- |
System Interrupt SMUX Operation.
4  SIEN_SMUX  0  RW  Enables system interrupt when SMUX command has
finished
| 3:0  Reserved  |     |     | Reserved  |
| -------------- | --- | --- | --------- |

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  42 / 58
/

<!-- page: 43 -->

TCS3448
Register description

10.2.8.5  CFG20 register (Address 0xD6)

Table 46: CFG20 register

Addr: 0xD6

CFG20

Bit

Bit name

Default

Access

Bit description

7

FD_FIFO_8b

0

RW

6:5

auto_smux

0

RW

Enable 8-bit FIFO mode for Flicker Detection.

0: Disabled

1: Enabled

Note: FD_TIME must be smaller than 256, else
flicker data might be larger than 8 bits. In that case
flicker data gets saturated to 0xFF.

Automatic channel read-out

0: 6 Channel

FZ, FY, FXL, NIR, 2xVIS, FD

1: Reserved

2: Automatic 12 channel

Cycle 1: FZ, FY, FXL, NIR, 2xVIS, FD

Cycle 2: F2, F3, F4, F6, 2xVIS, FD

3: Automatic 18 channel

Cycle 1: FZ, FY, FXL, NIR, 2xVIS, FD

Cycle 2: F2, F3, F4, F6, 2xVIS, FD

Cycle 3: F1, F7, F8, F5, 2xVIS, FD

Note: The bit “auto_smux” should only be changed
before a measurement is started.

Once a measurement is started, the device is
automatically processing the channels as per
definition above and storing the measurement
results in the eighteen data registers.

2xVIS: Per default the “Top Left” and “Both Right”
VIS/CLEAR PD is read-out.

4:0

Reserved

Reserved

10.2.8.6  PERS Register (Address 0xCF)

Table 47: PERS register

Addr: 0xCF

PERS

Bit

7:4

Bit name

Reserved

Default

Access

Bit description

0

Reserved

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

43 / 58

/

<!-- page: 44 -->

TCS3448
Register description

Addr: 0xCF

PERS

Bit

Bit name

Default

Access

Bit description

3:0

APERS

0

RW

ALS Interrupt Persistence.

Defines a filter for the number of consecutive
occurrences that ALS data must remain outside the
threshold range between ALS_TH_L and
ALS_TH_H before an interrupt is generated. The
ALS data channel used for the persistence filter is
set by ALS_TH_CHANNEL. Any sample that is
inside the threshold range resets the counter to 0.

VALUE

CHANNEL

0

1

2

3

4

5

…

14

15

Every ALS cycle generates an interrupt

1

2

3

5

10

5 x (APERS – 3)

55

60

10.2.9

FIFO buffer data and status

The FIFO buffer is used to poll ALS data with fewer I²C read and write transactions. The FIFO
buffer is 256 bytes of RAM containing 128 two-byte datasets. If the FIFO overflows (i.e. 129
datasets before host reads data from the FIFO buffer), an overflow flag will be set and new
data will be lost. The Host acquires data by reading addresses: 0xFE – 0xFF. The register
address pointer automatically wraps from 0xFF to 0xFE as data are read. Data can be read
one byte at a time or in blocks, (there is no block-read length limit). When reading single bytes,
the internal FIFO read pointer and the FIFO Buffer Level, FIFO_LVL, are updated each time
register 0xFF is read. For block-reads, the internal FIFO read pointer and the FIFO Buffer
Level, FIFO_LVL update for each two-byte entry. If the FIFO continues to be accessed after
FIFO_LVL = 0, the device will return 0 for all data. The FINT interrupt indicates when there is
valid data in the FIFO buffer. The amount of unread data is indicated by the FIFO_LVL.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

44 / 58

/

<!-- page: 45 -->

TCS3448
Register description

10.2.9.1  FIFO_MAP register (Address 0xFC)
Table 48: FIFO_MAP register
| Addr: 0xFC     | FIFO_MAP  |         |                  |
| -------------- | --------- | ------- | ---------------- |
| Bit  Bit name  | Default   | Access  | Bit description  |
| 7  Reserved    | 0         |         | Reserved         |
FIFO Write CH5 Data.
If set, CH5 data is written to the FIFO Buffer. (two
| 6  FIFO_WRITE_CH5_DATA  | 0   | RW  | bytes per sample)  |
| ----------------------- | --- | --- | ------------------ |
Note: If flicker detection is enabled, this bit is
ignored. Refer to register 0xD7 for FDEN=”1”.
FIFO Write CH4 Data.
5  FIFO_WRITE_CH4_DATA  0  RW  If set, CH4 data is written to the FIFO Buffer. (two
bytes per sample).
FIFO Write CH3 Data.
| 4  FIFO_WRITE_CH3_DATA  | 0   | RW  |     |
| ----------------------- | --- | --- | --- |
If set, CH3 data is written to the FIFO Buffer. (two
bytes per sample).
FIFO Write CH2 Data.
3  FIFO_WRITE_CH2_DATA  0  RW  If set, CH2 data is written to the FIFO Buffer. (two
bytes per sample).
FIFO Write CH1 Data.
| 2  FIFO_WRITE_CH1_DATA  | 0   | RW  |     |
| ----------------------- | --- | --- | --- |
If set, CH1 data is written to the FIFO Buffer. (two
bytes per sample).
FIFO Write CH0 Data.
1  FIFO_WRITE_CH0_DATA  0  RW  If set, CH0 data is written to the FIFO Buffer. (two
bytes per sample).
FIFO Write Status.
0  FIFO_WRITE_ASTATUS  0  RW  If set, ASTATUS (one byte per sample) is written to
the FIFO Buffer.

10.2.9.2  FIFO_CFG0 register (Address 0xDF)
Table 49: FIFO_CFG0 register
| Addr: 0xDF     | FIFO_CFG0  |         |                  |
| -------------- | ---------- | ------- | ---------------- |
| Bit  Bit name  | Default    | Access  | Bit description  |
FIFO Write Flicker Detection
If set flicker raw data is written into FIFO (one byte
| 7  FIFO_WRITE_FD  | 0   | RW  | per sample).  |
| ----------------- | --- | --- | ------------- |
Note: This bit is ignored if flicker detection is
disabled. Refer to register 0xFC for FDEN=”0”.
| 6:0  Reserved  | 0100001  |     | Reserved, do not change.  |
| -------------- | -------- | --- | ------------------------- |

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  45 / 58
/

<!-- page: 46 -->

TCS3448
Register description

10.2.9.3  FIFO_LVL register (Address 0xFD)
Table 50: FIFO_LVL register
| Addr: 0xFD     | FIFO_LVL  |         |                  |
| -------------- | --------- | ------- | ---------------- |
| Bit  Bit name  | Default   | Access  | Bit description  |
FIFO Buffer Level.
Indicates the number of entries (each are 2 bytes)
7:0  FIFO_LVL  0  R  available in the FIFO buffer waiting for readout. The
FIFO RAM is 256 byte, the FIFO_LVL range is from
0 entries to 128 entries.

10.2.9.4  FDATA register (Address 0xFE and 0xFF)
Table 51: FDATA_L register
| Addr: 0xFE     | FDATA_L  |         |                   |
| -------------- | -------- | ------- | ----------------- |
| Bit  Bit name  | Default  | Access  | Bit description   |
| 7:0  FDATA     | 0        | R       | FIFO Buffer Data  |

Table 52: FDATA_H register
| Addr: 0xFF     | FDATA_H  |         |                   |
| -------------- | -------- | ------- | ----------------- |
| Bit  Bit name  | Default  | Access  | Bit description   |
| 15:8  FDATA    | 0        | R       | FIFO Buffer Data  |

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  46 / 58
/

<!-- page: 47 -->

TCS3448
Application information

11  Application information

11.1

Schematic

Figure 10: Application example

Pin GPIO is used to select the I²C bus interface voltage during start-up of the device. Please
refer to chapter “Selection of I²C bus interface voltage” for details.

Configuration examples:
VGPIO = GND : VBUS = 1.2 V
VGPIO = 1.2 V : VBUS = 1.2 V
VGPIO = 1.8 V : VBUS = 1.8 V
VGPIO = 3.3 V : VBUS = 1.8 V

Pins GPIO and INT are both 3 V compliant (3.6 V abs max) and do not have to be connected
to the same VIO voltage.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

47 / 58

/

<!-- page: 48 -->

TCS3448
Application information

11.2

PCB pad layout

Figure 11: Recommended PCB pad layout

(1)  All dimensions are in millimeters.
(2)  Dimension tolerances are 0.05 mm unless otherwise noted.
(3)  This drawing is subject to change without notice.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

48 / 58

/

<!-- page: 49 -->

TCS3448
Application information

11.3

Application optical requirements

For stable performance, an achromatic diffuser shall be placed above the device aperture. The
recommended solution is a bulk diffuser that meets the minimum recommended scattering
characteristic shown below. For more details refer to the optical design guide or contact
ams OSRAM.

Figure 12: Diffuser characteristics

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

49 / 58

/

<!-- page: 50 -->

TCS3448
Package drawings & markings

12  Package drawings & markings

Table 53: OLGA8 package outline drawing

(1)  All dimensions are in millimeters. Angles in degrees.
(2)  Dimensioning and tolerance conform to ASME Y14.5M-1994.
(3)  This package contains no lead (Pb).
(4)  This drawing is subject to change without notice.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

50 / 58

/

<!-- page: 51 -->

TCS3448
Package drawings & markings

Figure 13: OLGA8 package marking

(1)  Marking code consists of random characters or digits. Placeholder is indicated with “AAAAA” in drawing.
(2)  All dimensions are in millimeters. Angles in degrees.
(3)  Dimensioning and tolerance conform to ASME Y14.5M-1994.
(4)  This package contains no lead (Pb).
(5)  This drawing is subject to change without notice.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

51 / 58

/

<!-- page: 52 -->

TCS3448
Tape & reel information

13  Tape & reel information

Figure 14: TCS3448 OLGA8 tape dimensions

(1)  All dimensions are in millimeters. Angles in degrees.
(2)  This drawing is subject to change without notice.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

52 / 58

/

<!-- page: 53 -->

TCS3448
Tape & reel information

Figure 15: TCS3448 OLGA8 reel dimensions

(1)  All dimensions are in millimeters. Angles in degrees.
(2)  This drawing is subject to change without notice.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

53 / 58

/

<!-- page: 54 -->

TCS3448
Soldering & storage information

14  Soldering & storage information
The module has been tested and has demonstrated an ability to be reflow-soldered to a PCB
substrate. Please observe, however, that such repeated temperature stress may alter
measurements results and optical performance and will influence color measurement
accuracy. The solder reflow profile describes the expected maximum heat exposure of
components during the solder reflow process of product on a PCB. Temperature is measured
on top of component. The components should be limited to a maximum of three passes
through this solder reflow profile.
Figure 16: Solder reflow profile graph

Table 54: Solder reflow profile
| Parameter                                   | Reference  | Device          |
| ------------------------------------------- | ---------- | --------------- |
| Average temperature gradient in preheating  |            | 2.5 °C/s        |
| Soak time                                   | tsoak      | 2 to 3 minutes  |
| Time above 217 °C (T1)                      | t1         | Max 60 s        |
| Time above 230 °C (T2)                      | t2         | Max 50 s        |
| Time above Tpeak – 10 °C (T3)               | t3         | Max 10 s        |
| Peak temperature in reflow                  | Tpeak      | 260 °C          |
| Temperature gradient in cooling             |            | Max −5 °C/s     |

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06  54 / 58
/

<!-- page: 55 -->

TCS3448
Soldering & storage information

14.1

Storage information

14.1.1  Moisture sensitivity

Optical characteristics of the device can be adversely affected during the soldering process by
the release and vaporization of moisture that has been previously absorbed into the package.

To ensure the package contains the smallest amount of absorbed moisture possible, each
device is baked prior to being dry packed for shipping. Devices are dry packed in a sealed
aluminized envelope called a moisture-barrier bag with silica gel to protect them from ambient
moisture during shipping, handling, and storage before use.

14.1.2

Shelf life

The calculated shelf life of the device in an unopened moisture barrier bag is 24 months from
the date code on the bag when stored under the following conditions:

•  Shelf Life: 24 months

•  Ambient Temperature: <40 °C

•  Relative Humidity: <90%

Re-baking of the devices will be required if the devices exceed the 24 months shelf life or the
Humidity Indicator Card shows that the devices were exposed to conditions beyond the
allowable moisture region. Please observe, however, that such repeated temperature stress
may alter measurements results and optical performance and will influence color measurement
accuracy.

14.1.3

Floor life

The module has been assigned a moisture sensitivity level of MSL 3. As a result, the floor life
of devices removed from the moisture barrier bag is 168 hours from the time the bag was
opened, provided that the devices are stored under the following conditions:

•  Floor Life: 168 hours

•  Ambient Temperature: <30 °C

•  Relative Humidity: <60%

If the floor life or the temperature/humidity conditions have been exceeded, the devices must
be re-baked prior to solder reflow or dry packing. Please observe, however, that such repeated

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

55 / 58

/

<!-- page: 56 -->

TCS3448
Soldering & storage information

temperature stress may alter measurements results and optical performance and will influence
color measurement accuracy.

14.1.4

Re-baking instructions

When the shelf life or floor life limits have been exceeded, re-bake at 50 °C for 12 hours.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

56 / 58

/

<!-- page: 57 -->

TCS3448
Revision information

15  Revision information

Document status

Product status

Definition

Product Preview

Pre-development

Preliminary Datasheet

Pre-production

Datasheet

Production

Information in this datasheet is based on product ideas in the planning phase
of development. All specifications are design goals without any warranty and
are subject to change without notice

Information in this datasheet is based on products in the design, validation or
qualification phase of development. The performance and parameters shown
in this document are preliminary without any warranty and are subject to
change without notice

Information in this datasheet is based on products in ramp-up to full production
or full production which conform to specifications in accordance with the terms
of ams-OSRAM AG standard warranty as given in the General Terms of Trade

Other definitions

Draft / Preliminary:
The draft / preliminary status of a document indicates that the content is still under internal review and subject to change without notice. ams-OSRAM
AG does not give any warranties as to the accuracy or completeness of information included in a draft / preliminary version of a document and shall
have no liability for the consequences of use of such information.

Short datasheet:
A short datasheet is intended for quick reference only, it is an extract from a full datasheet with the same product number(s) and title. For detailed
and full information always see the relevant full datasheet. In case of any inconsistency or conflict with the short datasheet, the full datasheet shall
prevail.

Changes from previous released version to current revision v1-01

Page

Document security class is updated to “PUBLIC” in the footer

●

●

Page and figure numbers for the previous version may differ from page and figure numbers in the current revision.

Correction of typographical errors is not explicitly mentioned.

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

57 / 58

/

<!-- page: 58 -->

TCS3448
Legal information

16  Legal information

Copyright & disclaimer

Copyright ams-OSRAM AG, Tobelbader Strasse 30, 8141 Premstaetten, Austria-Europe. Trademarks Registered. All rights reserved. The material
herein may not be reproduced, adapted, merged, translated, stored, or used without the prior written consent of the copyright owner.

Devices sold by ams-OSRAM AG are covered by the warranty and patent indemnification provisions appearing in its General Terms of Trade. ams-
OSRAM AG makes no warranty, express, statutory, implied, or by description regarding the information set forth herein. ams-OSRAM AG reserves
the right to change specifications and prices at any time and without notice. Therefore, prior to designing this product into a system, it is necessary to
check with ams-OSRAM AG for current information. This product is intended for use in commercial applications. Applications requiring extended
temperature range, unusual environmental requirements, or high reliability applications, such as military, medical life-support or life-sustaining
equipment are specifically not recommended without additional processing by ams-OSRAM AG for each application. This product is provided by
ams-OSRAM AG “AS IS” and any express or implied warranties, including, but not limited to the implied warranties of merchantability and fitness for
a particular purpose are disclaimed.

ams-OSRAM AG shall not be liable to recipient or any third party for any damages, including but not limited to personal injury, property damage, loss
of profits, loss of use, interruption of business or indirect, special, incidental or consequential damages, of any kind, in connection with or arising out
of the furnishing, performance or use of the technical data herein. No obligation or liability to recipient or any third party shall arise or flow out of ams-
OSRAM AG rendering of technical or other services.

Product and functional safety devices/applications or medical devices/applications:
ams-OSRAM AG components are not developed, constructed or tested for the application as safety relevant component or for the application in
medical devices. ams-OSRAM AG products are not qualified at module and system level for such application.

In case buyer – or customer supplied by buyer – considers using ams-OSRAM AG components in product safety devices/applications or medical
devices/applications, buyer and/or customer has to inform the local sales partner of ams-OSRAM AG immediately and ams-OSRAM AG and buyer
and /or customer will analyze and coordinate the customer-specific request between ams-OSRAM AG and buyer and/or customer.

ams OSRAM RoHS and REACH compliance statements for semiconductor products

RoHS compliant: The term “RoHS compliant” means that semiconductor products from ams OSRAM fully comply with current RoHS directives, and
China RoHS. Our semiconductor products do not contain any chemicals for all 6 substance categories plus additional 4 substance categories (per
amendment EU2015/863) above the defined threshold limit in the Annex II.

REACH compliant: Semiconductor products from ams OSRAM are free of Substances of Very High Concern (SVHC) according Article 33 of the
REACH Regulation 2006/1907/EC; please refer to the Candidate List of Substances of ECHA here.

Important information: The information provided in this statement represents ams OSRAM knowledge and belief as of the date that it is provided.
ams OSRAM bases its knowledge and belief on information provided by third parties, and makes no representation or warranty as to the accuracy of
such information. We are undertaking efforts to better integrate information from third parties. ams OSRAM has taken and will continue to take
reasonable steps to provide representative and accurate information but may not have conducted destructive testing or chemical analysis on
incoming materials and chemicals. ams OSRAM and its suppliers consider certain information to be proprietary, and thus CAS numbers and other
limited information may not be available for release.

Headquarters

ams-OSRAM AG

Please visit our website at ams-osram.com

For information about our products go to Products

Tobelbader Strasse 30

For technical support use our Technical Support Form

8141 Premstaetten

Austria, Europe

For feedback about this document use Document Feedback

For sales offices and branches go to Sales Offices / Branches

Tel: +43 (0) 3136 500 0

For distributors and sales representatives go to Channel Partners

Datasheet • PUBLIC • Document Feedback
DS001121 • v1-01 • 2025-Feb-06

58 / 58

/
