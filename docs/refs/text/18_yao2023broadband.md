# 18 Broadband picometer-scale resolution on-chip spectrometer with reconfigurable photonics

- PDF: `docs/refs/papers/18_yao_2023_broadband_picometer_on_chip_spectrometer.pdf`
- Authors: Yao, Chunhui; Chen, Minjia; Yan, Ting; Ming, Liang; Cheng, Qixiang; Penty, Richard
- Year: 2023
- Venue: Light: Science & Applications
- DOI: 10.1038/s41377-023-01195-2

<!-- page: 1 -->

Yao et al. Light: Science & Applications
https://doi.org/10.1038/s41377-023-01195-2

 (2023) 12:156

Ofﬁcial journal of the CIOMP 2047-7538
www.nature.com/lsa

A R T I C L E

O p e n A c c e s s

Broadband picometer-scale resolution on-chip
spectrometer with reconﬁgurable photonics
Chunhui Yao1, Minjia Chen 1, Ting Yan2, Liang Ming2, Qixiang Cheng 1,2✉

and Richard Penty1

Abstract
Miniaturization of optical spectrometers is important to enable spectroscopic analysis to play a role in in situ, or even
in vitro and in vivo characterization systems. However, scaled-down spectrometers generally exhibit a strong trade-off
between spectral resolution and operating bandwidth, and are often engineered to identify signature spectral peaks
only for speciﬁc applications. In this paper, we propose and demonstrate a novel global sampling strategy with
distributed ﬁlters for generating ultra-broadband pseudo-random spectral responses. The geometry of all-pass ring
ﬁlters is tailored to ensure small self- and cross-correlation for effective information acquisition across the whole
spectrum, which dramatically reduces the requirement on sampling channels. We employ the power of reconﬁgurable
photonics in spectrum shaping by embedding the engineered distributed ﬁlters. Using a moderate mesh of MZIs, we
create 256 diverse spectral responses on a single chip and demonstrate a resolution of 20 pm for single spectral lines
and 30 pm for dual spectral lines over a broad bandwidth of 115 nm, to the best of our knowledge achieving a new
record of bandwidth-to-resolution ratio. Rigorous simulations reveal that this design will readily be able to achieve
single-picometer-scale resolution. We further show that the reconﬁgurable photonics provides an extra degree of
programmability, enabling user-deﬁned features on resolution, computation complexity, and relative error. The use of
SiN integration platform enables the spectrometer to exhibit excellent thermal stability of ±2.0 °C, effectively tackling
the challenge of temperature variations at picometer-scale resolutions.

;
,
:
)
(
0
9
8
7
6
5
4
3
2
1

;
,
:
)
(
0
9
8
7
6
5
4
3
2
1

;
,
:
)
(
0
9
8
7
6
5
4
3
2
1

;
,
:
)
(
0
9
8
7
6
5
4
3
2
1

Introduction

The optical spectrometer is one of the most essential
tools in chemical and biological sensing, material char-
acterization, and astronomical science1,2. Conventional
benchtop spectrometers are usually built using bulky
dispersive components, which makes them inadequate to
meet the rapidly growing demands for compact and low-
cost spectrum analysis, such as the wearable devices for
healthcare monitoring3,4, smartphone or drone based
remote sensing5,6, and space exploration7. Over the past
decades, extensive efforts have been devoted from both
academia and industry to develop miniaturized spectro-
meters. Nevertheless, the size reduction of spectrometers
inevitably forces them to make trade-offs between reso-
lution, bandwidth, signal-to-noise ratio, and etc.8,9. None

Correspondence: Qixiang Cheng (qc223@cam.ac.uk)
1Centre for Photonic Systems, Electrical Engineering Division, Department of
Engineering, University of Cambridge, Cambridge CB3 0FA, UK
2GlitterinTech Limited, Xuzhou 221000, China

of the scaled-down demonstrations so far can break the
technical bottleneck to simultaneously achieve ultra-high
resolution (down to picometer-scale) and broad band-
width (>100 nm)8,10. These
essential
requirements towards an analytical spectroscopy tool for
many biomedical sensing11,12 and industrial chemical
monitoring applications13,14, and miniaturized optical
imaging systems, for example, spectral-domain optical
coherence tomography (SD-OCT) that demands both
large imaging depth and high spatial resolution15.

are, however,

Demultiplexing-and-detection spectrometers usually
rely on dispersive elements or narrowband ﬁlters that
decompose the incident light spectrally into either spatial
or temporal detection channels16,17. This creates a linear
mapping between the spectral components and channeled
power. The channel number consequently deﬁnes the
bandwidth-to-resolution ratio, which is bounded either by
the minimum detectable power each channel or the
Leveraging
acceptable

complexity/footprint.

device

© The Author(s) 2023

Open Access This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction
in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons license, and indicate if
changes were made. The images or other third party material in this article are included in the article’s Creative Commons license, unless indicated otherwise in a credit line to the material. If
material is not included in the article’s Creative Commons license and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain
permission directly from the copyright holder. To view a copy of this license, visit http://creativecommons.org/licenses/by/4.0/.

<!-- page: 2 -->

Yao et al. Light: Science & Applications

 (2023) 12:156

Page 2 of 10

a

c

b

Vdrive

Passive designs with channeled spectrum filter

Active designs with tunable spectral responses

Waveguides

Phase shifter

Spectral filter

Phase shifter

MZI

Fan out

Reconfigurable photonics

Fan in (optional)

Fig. 1 Concept of the proposed reconﬁgurable spectrometer. a Schematic of passive RS designs based on channeled spectrum ﬁlters with
passive channel splitting. Here, we use a disordered scattering medium as an example. The reduction in the spectrum amplitude results from the
inherent power splitting losses. b Schematic of active RS designs with tunable spectral responses using lumped structures, which inevitably have a
high cross-correlation between sampling channels. Here, a MEMS-enabled tunable RS is shown as an example. c Concept illustration of our proposed
reconﬁgurable RS. A reconﬁgurable network based on switchable elements is used to actively route the incident signal via different optical paths
without inducing any splitting loss. Broadband spectral ﬁlters are distributed after each switchable element to generate a highly uncorrelated spectral
response for each channel

compressive sampling, the reconstructive spectrometer
(RS) emerges as a new paradigm for efﬁcient spectrum
acquisition. Using a limited number of sampling channels
encoded with varied spectral responses, RSs can sample
the entire incident spectrum with aggregated optical
powers and resolve a larger number of spectral pixels,
though trading off with more complex spectral-to-spatial
mapping18. The nature of such underdetermined systems
would best facilitate the development of on-chip spec-
trometers as minimum resources are required. However,
RS would still require a large number of broadband
sampling channels
that are highly uncorrelated to
approach an ultra-high bandwidth-to-resolution ratio.
Figure 1a presents a generic schematic of reported min-
iaturized RSs based on passive spectrum ﬁlters, via, e.g.,
disordered scattering media19–21, metasurface-, photonic
crystal-, or quantum dot-based ﬁlter arrays22–24. Whilst
they represent the neatest form of an ultra-compact RS,
the channel numbers can be restricted due to the passive
splitting loss. Recent studies have also developed active
RSs with tunable spectral responses, e.g., the detector-
only RSs with tunable absorption spectra25,26, ﬁlter-based
RSs with MEMS27 or thermally tunable resonators28, as

illustrated by Fig. 1b. However, the ways of generating
sampling channels reported so far by using lumped
structures exhibit limited decorrelation, posing a con-
straint towards ultra-high bandwidth-to-resolution ratio,
in accordance with the theory of compressive sensing29.
In this paper, we present a signiﬁcant step towards an
ultra-broadband picometer-scale resolution spectrometer
on a photonic integrated chip by introducing a novel
method with distributed ﬁlters for generating ultra-
broadband pseudo-random spectral
responses. The
resulted sampling channels are thus highly uncorrelated,
allowing computational reconstruction. We embed the
distributed ﬁlters in a reconﬁgurable photonic network on
a chip, as shown by Fig. 1c, in turn allowing a superior
scalability in the number of sampling channels without
sacriﬁcing the decorrelation among them. By properly
engineering the spectral properties of each distributed
ﬁlter, the series of overlaid transmission spectra can form
a sampling matrix with small self- and cross-correlation
for effective information acquisition throughout
the
whole spectrum. Reconﬁgurable photonic circuits have
found their applications in a variety of emerging ﬁelds
including optical and quantum computing30, optical

<!-- page: 3 -->

Yao et al. Light: Science & Applications

 (2023) 12:156

Page 3 of 10

switching and signal processing31, and optical network-
ing32, enabled by the silicon-on-insulator (SOI) plat-
form33. Embedding ﬁlters
in such a reconﬁgurable
photonic network allows spectrum shaping. While the
design can readily be implemented with the nanophotonic
silicon circuits, we instead choose to use the CMOS-
compatible silicon nitride (SiN) platform for its superior
thermal robustness, as the temperature variations will
limit the reconstruction accuracy when the spectrometer
goes down to picometer-scale resolution8.

Micro-rings have been proposed to form a single-
resonator spectrometer, leveraging its add-drop ﬁlter-
ing to form a tunable local sampler34. In our design, a
strategy to efﬁciently sample the entire input spectrum
using a cascade of all-pass micro-ring resonators
(MRRs) is employed. These all-pass ring ﬁlters operate
in the over-coupling region with limited extinction
ratios that minimizes the sampling loss. The capability
of global sampling dramatically reduces the require-
ment on sampling times, i.e. temporal sampling chan-
nels. Using reconﬁgurable photonics, user-deﬁned
performance can be enabled providing an extra degree
of programmability, depending on the trade-offs
between resolution, computation complexity, and
relative error. This can broaden its applications, cov-
ering use cases for both identifying signature spectral
peaks with acceptable levels of performance35 and
relative metrology with ultra-high resolution and low
errors36. Using a moderate mesh of
interconnected
Mach-Zehnder interferometers (MZIs) that creates up
to 256 reconﬁgurable states, we demonstrate an on-
chip spectrometer with ultra-high resolution (<30 pm)
and ultra-broad bandwidth (>115 nm), yielding, to the
best of our knowledge,
the highest bandwidth-to-
resolution ratio of RSs reported to date (see detailed
performance comparison in Supplementary Section
S1). With experimentally ﬁtted data and an equivalent
level of measurement error, we further reveal that this
approach can readily achieve single-picometer-scale
resolution. Despite of the global sampling strategy that
aggregates noise power at detection, we successfully
resolve a narrowband laser signal with only 2 dB optical
signal-to-noise ratio (OSNR). We further show that our
device features excellent thermal stability of ±2.0 °C,
thanks to the SiN platform,
indicating a clear path
towards on-chip spectrometers with an accuracy
comparable to or even beyond benchtop spectrometer
products.

Results
Principle and design

The operation principle of the RS can be mathemati-
cally described such that when an unknown incident
spectrum Φ λð Þ propagates through one of its broadband

sampling channels with a spectral response S λð Þ, the
output signal intensity is:

Z

I ¼

SðλÞΦðλÞdλ

ð1Þ

Likewise, when the incident signal passes through i
channels, each encoded with distinctive spectral respon-
ses, Eq. (1) can be discretized and written in matrix for-
mat:

I i ´ 1 ¼ Si ´ jΦj ´ 1

ð2Þ

where j deﬁnes the spectral pixels in the incident
spectrum, i.e., deﬁning the bandwidth-to-resolution ratio.
With mathematical algorithms and engineering of the
sampling matrix Si ´ j, Eq. (2) can be solved under the case
when i (cid:2) j, which reveals the key privilege of the global
sampling strategy of RSs. Figure 2a shows the schematic
of our demonstrated spectrometer with meshes of
switchable MZIs and distributed MRR ﬁlters. Except for
the fan-out, each stage contains two 2 × 2 balanced MZIs
in vertical arrangement and are followed by a waveguide
crossing that interconnects the upper and lower MZIs
between adjacent stages,
forming a chain-link fence
pattern. Note that the switching of MZIs requires a π
phase shift, and thus has no requirement for ﬁne tuning,
being resilient to possible electrical ﬂuctuations27,28. A set
of MRRs is allocated to the four MZI outputs at each stage
and act as distributed broadband spectral ﬁlters. There-
fore, by reconﬁguring the state of each MZI (i.e., to either
cross or bar state), an incident light can be successively
routed through different paths
to establish varying
spectral responses. As each MZI cell is set in a binary
fashion, the channel number grows exponentially with the
increase in number of stages. Numerically, the stage
number N, the number of MZI N MZI , and the number of
total channels N channel follow:
N channel ¼ 2Nþ1
N MZI ¼ 2N þ 1

ð3Þ

(cid:2)

While a great number of sampling channels can be
created following this topology, a successful RS still lies in
tailoring the channel spectral responses (i.e. the sampling
matrix). In general, each channel’s transmission spectrum
should have a small self-correlation length, namely rapid
ﬂuctuations in the wavelength domain to allow high
sampling resolution. In addition, the transmission spectra
of different channels
should be disparate (ideally,
orthogonal) to provide uncorrelated spectrum sampling.
To efﬁciently achieve both requirements, we develop a
distributed spectral ﬁltering method with all-pass race-
track MRRs. By tweaking the geometries of an MRR, its
spectral response, including the free spectral range (FSR),

<!-- page: 4 -->

Yao et al. Light: Science & Applications

 (2023) 12:156

Page 4 of 10

a

b

2 × 2 MZI
switches

Waveguide shuffle
with MRRs

Fan out

Stage 1

Stage 2

Stage 3

Stage 4

…

Stage N

Increasing spectral randomness

1.0

0.5

0.0

1500

1520

1540

1560

1580

1600

Wavelength (nm)

i

i

n
o
s
s
m
s
n
a
r
T

c

i

i

n
o
s
s
m
s
n
a
r
T

i

i

n
o
s
s
m
s
n
a
r
T

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

1500

1520

1540

1560

1580

1600

1620

Closest channels

0.0

1540

1542

1544

1546

1548

1550

Wavelength (nm)

1

2

s
R
R
M
d
e
d
a
c
s
a
c
f
o
r
e
b
m
u
N

3

4

5

6

7

d

1.0

)
(cid:3)
(cid:4)
C

(

0.5

0.0

(cid:2)(cid:3) = 0.59 nm

e

(cid:3)
(cid:2)

i

h
t
d
w
n
o
i
t
a
e
r
r
o
C

l

0.9

0.8

0.7

0.6

0.5

f

l

n
o
i
t
a
e
r
r
o
c
-
s
s
o
r
C

1.0

0.8

0.6

0.4

0.2

–0.5

0

1

2
(cid:4)(cid:3) (nm)

3

4

4

5

6

7

8

9

0.0

0.0

0.5

1.0

Stage number N

Lag normalized to data length

Fig. 2 Reconﬁgurable spectrometer based on meshes of MZIs and distributed MRRs a Schematic of our demonstrated reconﬁgurable
spectrometer based on meshes of switchable MZIs and distributed all-pass MRR ﬁlters. The green and red light paths represent two conﬁgured
optical channels passing through different combinations of MRRs, thus having different spectral responses. b Simulated transmission spectra when
different number of MRRs are cascaded, which results in the generation of pseudo-random spectral responses using distributed ﬁlters. c Several
example channel spectral responses from a 7-stage design. The red solid and dashed lines represent the closest pair of channels that share six of the
same MRRs but still feature a signiﬁcant spectral difference. d The calculated spectral self-correlation function C (Δλ) when the stage number is 7, with
a correlation width δλ of 0.59 nm. e The correlation width δλ at different stage numbers. f The absolute value of the averaged cross-correlation
between one speciﬁc channel and all the other channels

full width at half maximum (FWHM), extinction ratio
(ER), and resonance wavelengths, can be fully manipu-
lated. Since each reconﬁgured path comprises a unique
combination of MRRs, the overlaid transmission spec-
trum can exhibit strong diversities among different
channels. Note that we design the MRRs to be over-
coupled with small extinction ratios, aiming to develop a
high global sampling efﬁciency and induce a low sampling
loss. Detailed discussions about the parameter design can

be found in Methods and Supplementary Section S2.
Figure 2b shows the evolution of
the transmission
spectrum as the number of cascaded MRRs increases. As
can be seen, the overlaid spectra quickly lose the original
periodicities and presents increasingly randomness. Figure 2c
plots the transmission spectra of representative paths in a
7-stage design, including two channels with six identical
MRRs in their path. Note that such a case only happens
twice for any channel (see Supplementary Section S3 for

<!-- page: 5 -->

Yao et al. Light: Science & Applications

 (2023) 12:156

Page 5 of 10

more details), suggesting sufﬁcient overall diversity in the
channel spectral responses.

To further quantify the performance of the spectral
response generated by the distributed MRRs, the spectral
self-correlation of each channel can be assessed by:

C 4λ; i

ð

Þ ¼ Iðλ; iÞIðλ þ 4λ; iÞ
i
i Iðλ þ 4λ; iÞ
i
h

h
Iðλ; iÞ

h

(cid:3) 1

ð4Þ

ð

where Iðλ; iÞ is the transmission intensity at channel i for
wavelength λ, and (cid:4) (cid:4) (cid:4)
i corresponds to the average over
h
Þ can then be averaged over all the
wavelength. C 4λ; i
Þ. The half width at half maximum
channels, as C 4λð
(HWHM) of C 4λð
Þ, namely the spectral correlation
width δλ, can be used to denote the channel sampling
resolution37. Figure 2d presents the calculated C 4λð
Þ for
a 7-stage case with a δλ of 0.59 nm. It should be noted that
the δλ can be further reduced by increasing the number of
cascaded MRRs, as illustrated by Fig. 2e. Also note that
the channel sampling resolution refers only to the overall
sampling efﬁciency of individual ﬁlters38. In the following
section, we show that
the resolved resolution can
signiﬁcantly exceed the channel sampling resolution if a
sufﬁcient number of channels is used. On the other hand,
the cross-correlations between the channels are calculated
the spectral
to be mostly below 0.1,
response of different channels are highly uncorrelated, as
shown by Fig. 2f.

indicating that

Experimental characterization

Figure 3a shows the fabricated reconﬁgurable spectro-
meter device and its packaging. We choose a 7-stage
design in this demonstration, out of consideration of
device performance,
footprint, and system complexity.
Figure 3b–d shows the enlarged views of the key building
blocks, respectively, including a 2 × 2 thermo-optic (TO)
MZI with multimode interferometers (MMIs),
inter-
connected waveguide shufﬂe, and a pair of MRRs. The
chip is wire-bonded to a customized PCB board for elec-
trical fan-out, as shown in Fig. 3e. Ultra-high-NA (UHNA)
ﬁber array is used for optical coupling shown by Fig. 3f.
We ﬁrst calibrate the whole chip and derive the look-up
table detailing the binary state bias voltages of all 7-stage
MZIs. We then calibrate the channel spectral responses
by launching the ampliﬁed spontaneous emission (ASE) of
a semiconductor optical ampliﬁer (SOA) through the chip
and measuring the transmission spectra with a commer-
cial spectrum analyzer (see Supplementary Fig. S4) for
each channel. Figure 4a shows the spectral responses of
the 256 sampling channels. The inset depicts the trans-
mission spectra of several representative sampling chan-
nels, showing a high degree of randomness in the
wavelength domain with a large ﬂuctuation range. Spe-
ciﬁcally, the δλ is calculated to be 0.61 nm, aligning well

with the simulation results, and the cross-correlation is
mostly below 0.2, as shown by Fig. 4b and c, respectively.
Subsequently, we launch light from distributed feedback
laser (DFB) diodes at different wavelengths as narrowband
signal
inputs to characterize the device. An electrical
control plane programmed via a microcontroller unit is
developed to automatically deploy the bias voltages for all
sampling channels and collect the output signal intensity I
from an optical power meter temporally, which completes
the whole measurement within 0.3 s (see more details in
Supplementary Section 4). Here, the sampling spectral
window is set between 1501 nm and 1616 nm. Accord-
ingly, the sampling matrix S is extracted from the pre-
calibrated channel spectral responses. To solve Eq. (2)
under the case of i (cid:2) j, nonlinear optimization algorithms
can be applied to ﬁnd the incident spectrum that can
minimize:

jjI (cid:3) SΦjj

2subject to 0 (cid:5) Φ (cid:5) 1

ð5Þ

We use the CVX optimization algorithm for spectrum
recovery39. The relative error is used to quantify the
reconstruction accuracy as38:

ε ¼

jjS0 (cid:3) Sjj
jjS0jj

2

2

ð6Þ

where S is the reconstructed spectrum, S0 is reference.
Figure 4d shows the resolved spectra for all the laser signals
with calculated error ε ranging between 0.029 to 0.083,
indicating high reconstruction accuracy. The FWHM of the
resolved peaks maintain consistently at about 20 pm. We
also test the case of dual spectral lines by simultaneously
launching two laser signals at different wavelengths. The
spacing between the two spectral lines is reduced from
105 nm down to 30 pm, as shown by Fig. 4e. It can be seen
that all peak intensities can be well distinguished, illustrat-
ing an ultra-high resolution of 30 pm.

Besides, we demonstrate the reconstruction of con-
tinuous broadband spectra, which is widely recognized as
a more challenging case for RS. This is because the con-
trast of spectral patterns in the sampling ﬁlters gets
compromised during the integration of light over wave-
length40. This is particularly pronounced when the sam-
pling matrix is ill-conditioned that minor measurement
error or noise may lead to considerable reconstruction
error. Hence, we introduce additional regulation terms to
Eq. (5) to improve the reconstruction accuracy41, as

jjI (cid:3) SΦjj

þ αjjΓ1Φjj

þ βjjΓ2Φjj

2subject to 0 (cid:5) Φ (cid:5) 1

1

2

ð7Þ

where the α and β are two weight coefﬁcients that can be
optimized via cross-validation analysis27, while Γ1 and Γ2
correspond to the matrices used to compute the ﬁrst and

<!-- page: 6 -->

Yaoetal.Light:Science&Applications         (2023) 12:156
Page6of10
a
Stage 1 Stage 2 Stage 3 Stage 4 Stage 5 Stage 6 Stage 7 Fan out
Input
Output 1
Output 2
Output 3
Output 4
200 µm
| b   |           | c                 |     | d   |     |      | e   |     |     | f   |     |     |     |     |
| --- | --------- | ----------------- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | 2 × 2 MZI | Waveguide shuffle |     |     |     | MRRs |     |     |     |     |     |     |     |     |
Wire-bonded
|     | TO  p h a s e  | W   | a v e g u id e  |     |     |           |     |     |     |     |       |       |     |     |
| --- | -------------- | --- | --------------- | --- | --- | --------- | --- | --- | --- | --- | ----- | ----- | --- | --- |
|     | sh if te r s   |     | c r o s s in g  |     |     | Coupling  |     |     |     |     | Edge  | UHNA  |     |     |
region
|     |     |     |     |     |     |     |     |     |     |     | couplers | fiber array |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | -------- | ----------- | --- | --- |
2 × 2 MMIs
TEC
Fig.3Fabricatedspectrometeranditspackaging.aMicroscopeimageofthefabricatedon-chipspectrometerina7-stagedesign.b–dEnlarged
viewsofa2×2thermo-opticMZI,interconnectedwaveguideshuffle,andapairofMRRs,respectively.ePhotographofthephotonicchipwire
bondedtoacustomizedPCBboardwithathermoelectriccooler(TEC)placedunderneath.fThecouplingfacetbetweentheedgecouplersandthe
UHNAfiberarray
Φ,
second order derivatives of respectively. The experi- correlationbetweenreconstructionresolution(validatedby
| mental | procedures | are | the same | as  | those | for the |              |          |     |        |                 |         |     |      |
| ------ | ---------- | --- | -------- | --- | ----- | ------- | ------------ | -------- | --- | ------ | --------------- | ------- | --- | ---- |
|        |            |     |          |     |       |         | solving dual | spectral |     | lines) | and the channel | number. |     | With |
narrowband signals expect that the light sources under fitted
|     |     |     |     |     |     |     | experimentally |     |     | data and | an equivalent | level | of  | mea- |
| --- | --- | --- | --- | --- | --- | --- | -------------- | --- | --- | -------- | ------------- | ----- | --- | ---- |
testaretheASEspectraofanSOAandanErbium-doped surement error, we also perform simulations with larger
fiber amplifier (EDFA) followed by a bandpass filter, meshesofdiscretespectralfilters,i.e.,8and9stages.Itcan
respectively.Figure4fshowsthereconstructedbroadband be seen that the resolution follows an evident downward
ε
spectra with of 0.082 and 0.074, respectively. We trend as the channel number increases, approaching a
| attribute | the reconstruction |     | error | to  | the calibration |     |          |            |      |     |                  |        |     |     |
| --------- | ------------------ | --- | ----- | --- | --------------- | --- | -------- | ---------- | ---- | --- | ---------------- | ------ | --- | --- |
|           |                    |     |       |     |                 |     | spectral | resolution | down | to  | single picometer | scale. |     |     |
variation owning to the use of an ASE source that is Another unique feature offered by the design of active
| unpolarized. | This | can, however, |     | be effectively | solved | by  |     |     |     |     |     |     |     |     |
| ------------ | ---- | ------------- | --- | -------------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
fan-outandroutingishighsensitivity.Weinvestigatethis
| using an | ultra-broadband |     | tunable | laser source | instead. | In  |         |       |                |     |       |               |     |     |
| -------- | --------------- | --- | ------- | ------------ | -------- | --- | ------- | ----- | -------------- | --- | ----- | ------------- | --- | --- |
|          |                 |     |         |              |          |     | feature | using | a “convergence |     | test” | by recovering |     | a   |
addition, advance reconstruction algorithms with better decreasingpowerofasinglelinespectrumgeneratedbya
noise tolerance may also help provide higher reconstruc- floor
|     |     |     |     |     |     |     | DFB laser | combined |     | with | a noise | maintained |     | at  |
| --- | --- | --- | --- | --- | --- | --- | --------- | -------- | --- | ---- | ------- | ---------- | --- | --- |
tionaccuracy29,butareoutsideofthescopeofthispaper.
|     |     |     |     |     |     |     | about −55 | dBm. | This | case, | of a narrowband |     | signal | with |
| --- | --- | --- | --- | --- | --- | --- | --------- | ---- | ---- | ----- | --------------- | --- | ------ | ---- |
Thanks to the global sampling strategy, only dozens of broadband noise, represents the worst-case OSNR since
sampling channels would be capable of reconstructing the the RS captures aggregated power per channel. We
input spectrum coarsely. This offers great flexibility in managed to reconstruct the narrowband signals with a
−27.5dBm,
programming the spectrometer by grouping different peak power down to i.e., an OSNR with
combinations of sampling channels that can decide the aggregated noise of only 2dB, as illustrated by Fig. 5c.
trade-offsbetweenitsresolution,computationalcomplexity, Further degradation of OSNR leads to distortion of
and reconstruction accuracy. This facilitates a user- reconstructed spectral shape with non-negligible error in
definable performance to suit different application scenar- wavelengths. A tunable bandpass filter can be imple-
ios8.Torevealtheunderlyinglinks,weexaminetherelative reconfigurable
|     |     |     |     |     |     |     | mented | to work | in  | tandem | with | the |     |     |
| --- | --- | --- | --- | --- | --- | --- | ------ | ------- | --- | ------ | ---- | --- | --- | --- |
error against channel number, along with the consumed spectrometer to improve the sensitivity by removing
band42,43.
computingtime(runningtheMATLABCVXalgorithmon excess noise outside of the signal
a Xeon 7980 CPU), utilizing the ASE spectrum from an Temperature variation is also an issue for spectrometer
EDFA as an example case. As depicted in Fig. 5a, the performance as it may distort the channel spectral respon-
ses28.Owningtothelowthermo-opticefficiencyofSiN,the
| reconstruction | error | steadily | drops | with | an increase | in  |     |     |     |     |     |     |     |     |
| -------------- | ----- | -------- | ----- | ---- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
sampling channels, but at the cost of a linearly increasing channel spectral response of our device only redshifts by
computation time. Furthermore, Fig. 5b illustrates the about 0.16nm with a 10°C temperature rise, while the

<!-- page: 7 -->

Yaoetal.Light:Science&Applications         (2023) 12:156
Page7of10
a
0.8
noissimsnarT
0.6
1.0
0.4
0.8
noissimsnarT
| 0.6 |     |     |     |     |     | 0.2 |      |      |      |      |      |
| --- | --- | --- | --- | --- | --- | --- | ---- | ---- | ---- | ---- | ---- |
| 0.4 |     |     |     |     |     | 0.0 |      |      |      |      |      |
|     |     |     |     |     |     |     | 1520 | 1540 | 1560 | 1580 | 1600 |
0.2
Wavelength (nm)
0.0
250
|     |     |     |     |     |     | b   |     |     | c   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | 1.0 |     |     | 1.0 |     |     |
200
|     |     |     |     |     |     |     |     |     | noitalerroc-ssorC 0.8 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --------------------- | --- | --- |
C 1 5 0
|     | hannel  |     |     |     |     |     | (cid:2)(cid:3)=0.61 nm |     | 0.6 |     |     |
| --- | ------- | --- | --- | --- | --- | --- | ---------------------- | --- | --- | --- | --- |
)(cid:3)(cid:4)(C 0.5
1 00
|     | n um |     |      |      |      |     |     |     | 0.4 |     |     |
| --- | ---- | --- | ---- | ---- | ---- | --- | --- | --- | --- | --- | --- |
|     | b 50 |     |      |      | 1600 |     |     |     |     |     |     |
|     | er   |     | 1560 | 1580 |      | 0.0 |     |     | 0.2 |     |     |
1540
|     | 0    | 1520 | Wavelength (nm) |     |     |     |     |                      |     |                                |         |
| --- | ---- | ---- | --------------- | --- | --- | --- | --- | -------------------- | --- | ------------------------------ | ------- |
|     | 1500 |      |                 |     |     |     |     |                      | 0.0 |                                |         |
|     |      |      |                 |     |     |     | 0 1 | 2 3                  | 4   | 0.0                            | 0.5 1.0 |
|     |      |      |                 |     |     |     |     | (cid:4)(cid:3) (nm)  |     | Lag normalized to data length  |         |
d
1.0
1505.84 nm 1528.72 nm 1534.16 nm 1541.16 nm 1550.14 nm 1562.34 nm 1611.08 nm
ytisnetni dezilamroN 0.8
0.6
0.4
0.2 (cid:5) = 0.031 (cid:5) = 0.049 (cid:5) = 0.071 (cid:5) = 0.029 (cid:5) = 0.057 (cid:5) = 0.077 (cid:5) = 0.083
0.0
1505.5 1506.0 1528.5 1529.0 1534.0 1534.5 1541.0 1541.5 1550.0 1550.51562.0 1562.5 1611.0 1611.5
Wavelength (nm)
e
| 1.0                      |            |            |     | 1.0 |     |            |     | 1.0 |     | (cid:4)(cid:3) = 30 pm |     |
| ------------------------ | ---------- | ---------- | --- | --- | --- | ---------- | --- | --- | --- | ---------------------- | --- |
|                          | 1505.84 nm | 1611.08 nm |     |     |     | 1562.34 nm |     |     |     |                        |     |
| ytisnetni dezilamroN 0.8 |            |            |     | 0.8 |     |            |     | 0.8 |     |                        |     |
| 0.6                      |            |            |     | 0.6 |     |            |     | 0.6 |     |                        |     |
1541.16 nm
| 0.4 |     |                 |     | 0.4 |     |     |                 | 0.4 |     |     |                 |
| --- | --- | --------------- | --- | --- | --- | --- | --------------- | --- | --- | --- | --------------- |
| 0.2 |     |                 |     | 0.2 |     |     |                 | 0.2 |     |     |                 |
|     |     | (cid:5) = 0.081 |     |     |     |     | (cid:5) = 0.066 |     |     |     | (cid:5) = 0.144 |
| 0.0 |     |                 |     | 0.0 |     |     |                 | 0.0 |     |     |                 |
1500 1520 1540 1560 1580 1600 1620 1500 1520 1540 1560 1580 1600 1620 1545.0 1545.5 1546.0
|     | Wavelength (nm) |     |     |     | Wavelength (nm) |     |     |     | Wavelength (nm) |     |     |
| --- | --------------- | --- | --- | --- | --------------- | --- | --- | --- | --------------- | --- | --- |
f
| 1.0                      |     |     |     |                 |     | 1.0 |     |     |     |     |                 |
| ------------------------ | --- | --- | --- | --------------- | --- | --- | --- | --- | --- | --- | --------------- |
|                          |     |     |     | Reconstruction  |     |     |     |     |     |     | Reconstruction  |
| ytisnetni dezilamroN 0.8 |     |     |     | Reference       |     | 0.8 |     |     |     |     | Reference       |
| 0.6                      |     |     |     |                 |     | 0.6 |     |     |     |     |                 |
| 0.4                      |     |     |     |                 |     | 0.4 |     |     |     |     |                 |
| 0.2                      |     |     |     |                 |     | 0.2 |     |     |     |     |                 |
|                          |     |     |     | (cid:5) = 0.082 |     |     |     |     |     |     | (cid:5) = 0.074 |
| 0.0                      |     |     |     |                 |     | 0.0 |     |     |     |     |                 |
1500 1520 1540 1560 1580 1600 1620 1500 1520 1540 1560 1580 1600 1620
|     |     | Wavelength (nm) |     |     |     |     |     |     | Wavelength (nm) |     |     |
| --- | --- | --------------- | --- | --- | --- | --- | --- | --- | --------------- | --- | --- |
Fig.4Calibrationandtestingofthereconfigurablespectrometer.aMeasuredspectralresponsesforthe256reconfiguredsamplingchannels.
Theinsetshowsthetransmissionspectraofseveralexamplesofthesamplingchannels.b,cThecalculatedspectralself-correlationfunction(Δλ)and
theaveragedcross-correlationbetween256channels,respectively.dReconstructedspectraforaseriesofnarrowbandspectrallinesacrossa115nm
bandwidth.Theblackdashedlinesmarktheircenterwavelengths.eReconstructedspectrafordualspectrallinesatdifferentwavelengths:dualpeaks
at1505.84nmand1611.08nm(left),dualpeaksat1541.16nmand1562.34nm(middle),anddualpeakswithaspectralspacingof30pm,
respectively.fReconstructedspectraforcontinuous,broadbandsignals:theASEfromanSOA(left)andanEDFA(right)filteredbyabandpassfilter,
respectively

<!-- page: 8 -->

Yaoetal.Light:Science&Applications         (2023) 12:156
Page8of10
| a   |     |     |     |     |     | b   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
10
0.30
100
|     |     |     |     |     | 8   | 50  |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
)s( emit gnitupmoC )mp( noituloseR
 (cid:5) rorre evitaleR
6
| 0.15 |     |     |     |     |     |     | Commercial bench-top |     |     |     |     |
| ---- | --- | --- | --- | --- | --- | --- | -------------------- | --- | --- | --- | --- |
10
spectrum analyzer
5
4
7 stages, Exp.
8 stages, Sim.
9 stages, Sim.
| 0.00 |             |                |     |             | 2   | 1   |       |     |                |     |      |
| ---- | ----------- | -------------- | --- | ----------- | --- | --- | ----- | --- | -------------- | --- | ---- |
|      | 50 100      | 150            | 200 | 250         |     |     | 50    | 100 |                | 500 | 1000 |
|      |             | Channel number |     |             |     |     |       |     | Channel number |     |      |
| c    |             |                |     |             |     | d   |       |     |                |     |      |
|      |             |                |     | 0           |     | 1.0 |       |     |                |     |      |
|      |             |                |     | )mBd( rewoP |     |     | 20 °C |     |                |     |      |
|      | )mBd( rewoP |                |     | –20         |     |     |       |     |                |     |      |
|      | 0           |                |     |             |     |     | 25 °C |     |                |     |      |
|      | –20         |                |     | –40         |     |     | 30 °C |     |                |     |      |
0.5
| 1.0 | –40 |     |     | –60 |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
–60
|                      |                  |     |     | 1490 1500       | 1510 1520 | ytisnetni dezilamroN |     |     |     |     |     |
| -------------------- | ---------------- | --- | --- | --------------- | --------- | -------------------- | --- | --- | --- | --- | --- |
| ytisnetni dezilamroN | 1490150015101520 |     |     | Wavelength (nm) |           |                      |     |     |     |     |     |
0.0
Wavelength (nm)
|     |     |     |     |     |     | 1520 |     | 1540 |     | 1560 | 1580 |
| --- | --- | --- | --- | --- | --- | ---- | --- | ---- | --- | ---- | ---- |
33
|     |     |     |     |     |     | 0.75 |     |     | 0.75 |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- | ---- | --- | --- |
| 0.5 |     |     |     | 20  |     |      |     |     |      |     |     |
B)
R (d
|     |     |     |     | 2   |     | 0.50 |     |         | 0.50 |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | ------- | ---- | --- | --- |
|     |     |     |     | N   |     |      |     | 0.16 nm |      |     |     |
1 S
O
0.25
|     |     |     | 0   |     |     | 0.25 |     |     |     | 0.16 nm |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | ------- | --- |
0.0
|     | 1505.41505.61505.81506.01506.2 |     |     |     |     | 1543 |     | 1544            | 1545 | 1568 1569 | 1570 |
| --- | ------------------------------ | --- | --- | --- | --- | ---- | --- | --------------- | ---- | --------- | ---- |
|     | Wavelength (nm)                |     |     |     |     |      |     | Wavelength (nm) |      |           |      |
Fig.5Furtherexplorationsabouttheprogrammability,resolutionscalability,sensitivity,andthermalstabilityofthereconfigurable
spectrometer.aReconstructionaccuracyandcomputingtimevs.thechannelnumber.bSpectrometerresolutionvs.thechannelnumber,
includingtheexperimentalresultsfroma7-stagedesignandthesimulatedresultsfrom8-and9-stagedesigns.Thecontinuousdownwardtrends
revealthepathtowardspicometer-scalespectralresolution,reachingasamelevelwithcommercialbench-topproducts(YOKOGAWAAQseries47).
cThereconstructedspectraofanarrowbandsignalunderdifferentOSNRwithaggregatednoise.Theinsetsshowtwospectraofinputswith
constantnoisefloorat−55dBm.dThemeasuredspectralresponseofonesamplingchannelatdifferenttemperatures.Theinsetsshowthesmall
redshiftofthespectralresponsewithincreasingtemperature
waveform remains unchanged, as shown by Fig. 5d. sampling strategy significantly reduces the need of sam-
Accordingly, we model the thermal stability of the spectro- pling channels as to reconstruct an ultra-large number of
meter, as detailed in Supplementary Section S5. The results spectral pixels, which in turn produces programmability
indicatethatuptoatemperaturechangeof±2.0°C,theinput that offers user-defined features, broadening its applica-
spectracanstillbeaccuratelyrecovered.Inpractice,on-chip tions. Based on a commercial SiN photonic integration
temperature stabilization techniques can be used to mini- platform,werealizeanon-chipspectrometerusinga256-
drift44.
mize temperature In addition, it is feasible to offset state photonic network using embedded all-pass MRRs
the spectral response shift from the algorithmic perspective that demonstrates a 30pm spectral resolution over a
via real-time temperature monitoring. 115nm bandwidth. This, to the best of our knowledge,
|     |     |     |     |     | represents |     | the highest |     | bandwidth-to-resolution |     | ratio of |
| --- | --- | --- | --- | --- | ---------- | --- | ----------- | --- | ----------------------- | --- | -------- |
Discussion RSs ever reported. We also show that the current level of
In this paper, we introduce a novel global sampling performance in the fabricated device can be further
|     |     |     | filters |     |     |     |     |     |     |     | reconfigurable |
| --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | -------------- |
method with ultra-broadband distributed that cre- improved by scaling up the embedded
ateshighlyuncorrelatedsamplingchannels.Bypopulating networktoapproachapicometer-scalespectralresolution.
thediscretefiltersinareconfigurablephotoniccircuit,we
|     |     |     |     |     | Furthermore, |     | using | basic | building | blocks | with ultra- |
| --- | --- | --- | --- | --- | ------------ | --- | ----- | ----- | -------- | ------ | ----------- |
demonstrate a broadband picometer-scale resolution broadband responses, e.g., MMIs and waveguide cross-
spectrometeronasinglephotonicchip.Theuseofaglobal ings45,46,therecoveredspectralrangecanbeextendedtoa

<!-- page: 9 -->

Yao et al. Light: Science & Applications

 (2023) 12:156

Page 9 of 10

few hundreds of nanometers (please ﬁnd more simulation
results in Supplementary Section 1). Thereby, we foresee
that this design would lead to a new class of chip-scale
spectrometer with comparable performance levels to
commercial benchtop spectrum analyziers47.

The use of SiN, a CMOS-compatible integration plat-
form, permits the reuse of processes that have been
developed to build complex photonic integrated cir-
cuits48. This means a route to mass-manufacturing at low-
cost. Furthermore, the ultra-low thermal sensitivity of SiN
brings an additional beneﬁt of temperature robustness,
in scenarios, such as in vivo health
which is critical
monitoring49. The sampling speed can be escalated by
upgrading the electrical control plane for a higher data
transmission rate. To trade off
for smaller footprint,
higher reconﬁguration speed, or better electro-optic efﬁ-
integration platforms, such as silicon,
ciency, other
indium phosphide,
lithium niobate, or heterogeneous
integration schemes50,51, can also be exploited. The
demonstrated chip-scale reconﬁgurable spectrometer can
play a role in a vast range of applications, from the bio-
medical sensing for blood glucose or urea, to the indus-
trial chemical detection for fuel or water pollution18.
More importantly, the proposed spectrometer can be
imaging systems for
seamlessly integrated into optical
real-time, noninvasive detections, such as OCT—a stan-
dard imaging technique for ophthalmologic care. The
application of chip-scale high-performance spectrometers
holds a great promise to reduce the size and cost of OCT
systems for diagnostic applications36.

Methods
Distributed spectral ﬁlters design with MRRs

In pursuance of small self-correlation length and large
diversity of the spectral responses, we conclude a few key
design criteria to the MRR-based ﬁlters.

(1)

(2)

Small FSR is desired to induce rapid ﬂuctuations for
high sampling resolution. Meanwhile, the FSR of
each set of MRRs must differ
to break the
periodicity of the overlaid spectra. In this design,
the FSR of the MRRs varies from 4.7 nm to 8.1 nm.
Small ﬁnesse (i.e.
large FWHM) is required to
perturb the spectrum efﬁciently, and we choose to
use over-coupled MRRs and set the ﬁnesse between
about 5 to 7.

(3) Modest ER is favored in such a cascading scheme
and thus the intensity contrast in the overlaid
spectra can be maximized without excess loss. Here,
the MRRs are tailored to allow the transmission
intensity to vary in between 0 and 0.9.

(4) The resonance peaks of each set of MRRs are
located at different wavelengths to ensure the
diversity
achieved by
adjusting the circumferences of MRRs.

among paths. This

is

Chip fabrication, design, and loss analysis

The chip was fabricated via the CORNERSTONE SiN
multi-project wafer run using standard DUV lithography
with a feature size of 250 nm. The integration platform
includes a 300 nm thick LPCVD SiN layer, a 3 µm buried
oxide layer, and a 2 µm silicon dioxide top cladding. The size
of the fabricated device is about 2.0 × 7.6 mm2. The single-
mode waveguides in the circuit are fully etched strip wave-
guide with a width of 1200 nm, featuring a propagation loss
−1. We design and optimize the basic building
of <1 dB cm
blocks, including 2 × 2 MMI, waveguide crossing, and edge
coupler, using a commercial simulator, i.e., Lumerical FDTD
Solution. The cascaded 2 × 2 MMI couplers are believed to
impose the bandwidth limitation of the spectrometer and it is
designed to have a 120 nm bandwidth with an insertion loss
of <0.5 dB. Each 2 × 2 balanced MZI cell is equipped with
two thermal tuners that get separated by over 300 µm to
suppress thermal crosstalk. The extinction ratio of MZI cells
is characterized to be over 30 dB. The edge couplers are
designed to have a mode diameter of about 3.5 µm in a
reverse taper structure. Thus, an UHNA ﬁber array is applied
with a matched mode size, and this yields a coupling loss of
about 2.8 dB per facet. A reconﬁgurable photonic network
chip without the distributed MRR ﬁlters is fabricated on the
same die for loss analysis and normalization. The measured
on-chip loss is about 4.9 dB at the wavelength of 1550 nm.
This can be mainly attributed to the excess loss of MMIs and
the propagation loss of waveguides.

Electrical and thermal control

The electrical control signals are initially generated from
a microcontroller unit (MCU), which is programmed to
transmit the pre-calibrated voltage look-up table to a high-
resolution digital-to-analogue converter
(DAC) at a
−1. Accordingly, the DAC
transmission rate of 750 kb s
outputs the analog electrical signals that are subsequently
ampliﬁed by a customized driving board and imported into
the spectrometer chip for automatic channel sweeping. An
analogue-to digital converter (ADC) module embedded in
the MCU is used to collect the real-time output signals
from the photodiode. A thermoelectric cooler is placed
underneath the chip for global temperature stabilizing,
which is set to be 25 °C during our measurements.

Acknowledgements
This work was supported by UK EPSRC, project QUDOS (EP/T028475/1). The
authors thank CORNERSTONE for providing free access to their ﬁrst SiN MPW
run (funded by the CORNERSTONE 2 project under Grant EP/T019697/1). The
authors also thank Ms. Wanlu Zhang, Mr. Adrian Wonfor, and Mr. Zhengwei
Chen for helpful discussions. Chunhui Yao acknowledges the ﬁnancial support
provided by the CSC-Trust Scholarship for his doctoral studies.

Author contributions
C.Y. and Q.C. conceived the idea of the spectrometer design. C.Y. performed all
the optical simulations, designed the chip layout, carried out the experimental
measurements, and analyzed the experimental data. M.C. developed the
electrical control system. T.Y. and L.M. contributed to the spectrum

<!-- page: 10 -->

Yao et al. Light: Science & Applications

 (2023) 12:156

Page 10 of 10

reconstruction. C.Y. and Q.C. wrote the manuscript, with inputs from R.P. Q.C.
and R.P. supervised the project.

Data availability
Data underlying the results presented in this paper are available from the
authors upon reasonable request.

Conﬂict of interest
The authors declare no competing interests.

Supplementary information The online version contains supplementary
material available at https://doi.org/10.1038/s41377-023-01195-2.

22. Xiong, J. et al. Dynamic brain spectrum acquired by a real-time ultraspectral
imaging chip with reconﬁgurable metasurfaces. Optica 9, 461–468 (2022).
23. Wang, Z. et al. Single-shot on-chip spectral sensors based on photonic crystal

slabs. Nat. Commun. 10, 1020 (2019).

24. Bao, J. & Bawendi, M. G. A colloidal quantum dot spectrometer. Nature 523,

67–70 (2015).

25. Yuan, S. F. et al. A wavelength-scale black phosphorus spectrometer. Nat.

Photonics 15, 601–607 (2021).

26. Yoon, H. H. et al. Miniaturized spectrometers with a tunable van der Waals

junction. Science 378, 296–299 (2022).

27. Qiao, Q. F. et al. MEMS-enabled on-chip computational mid-infrared spec-
trometer using silicon photonics. ACS Photonics 9, 2367–2377 (2022).
Sun, C. L. et al. Scalable on-chip microdisk resonator spectrometer. Laser
Photonics Rev. (in the press).

28.

Received: 7 January 2023 Revised: 19 May 2023 Accepted: 26 May 2023

30.

References

Savage, N. Spectrometers. Nat. Photonics 3, 601–602 (2009).

1.
2. Bacon, C. P., Mattley, Y. & DeFrece, R. Miniature spectroscopic instrumentation:
applications to biology and chemistry. Rev. Sci. Instrum. 75, 1–16 (2004).
3. Malinen, J. et al. Advances in miniature spectrometer and sensor develop-
ment. Proc. SPIE 9101, Next-Generation Spectroscopic Technologies VII. (SPIE,
Baltimore, Maryland, 2014).

4. Crocombe, R. A. Portable spectroscopy. Appl. Spectrosc. 72, 1701–1751 (2018).
Edwards, P. et al. Smartphone based optical spectrometer for diffusive
5.
reﬂectance spectroscopic measurement of hemoglobin. Sci. Rep. 7, 12224
(2017).

6. Hakala, T. et al. Direct reﬂectance measurements from drones: sensor absolute
radiometric calibration and system tests for forest reﬂectance characterization.
Sensors 18, 1417 (2018).

7. Blind, N. et al. Spectrographs for astrophotonics. Opt. Express 25, 27341–27369

(2017).

8. Yang, Z. Y. et al. Miniaturization of optical spectrometers. Science 371,

eabe0722 (2021).

9. Karabchevsky, A. et al. On-chip nanophotonics and future challenges. Nano-

photonics 9, 3733–3753 (2020).

10. Zhang, L. et al. Ultrahigh-resolution on-chip spectrometer with silicon pho-

tonic resonators. Opto-Electron. Adv. 5, 210100 (2022).

11. Ramasahayam, S. & Chowdhury, S. R. Non invasive estimation of blood urea
concentration using near infrared spectroscopy. Int. J. Smart Sens. Intell. Syst. 9,
449–467 (2016).

12. Yadav, J. et al. Prospects and limitations of non-invasive blood glucose
monitoring using near-infrared spectroscopy. Biomed. Signal Process. Control
18, 214–227 (2015).

13. Cabernard, L. et al. Comparison of Raman and Fourier transform infrared
spectroscopy for the quantiﬁcation of microplastics in the aquatic environ-
ment. Environ. Sci. Technol. 52, 13279–13288 (2018).

14. Cossel, K. C. et al. Open-path dual-comb spectroscopy to an airborne retro-

reﬂector. Optica 4, 724–728 (2017).

15. Wojtkowski, M. et al. In vivo human retinal imaging by Fourier domain optical

coherence tomography. J. Biomed. Opt. 7, 457–463 (2002).

16. Cheben, P. et al. A high-resolution silicon-on-insulator arrayed waveguide
grating microspectrometer with sub-micrometer aperture waveguides. Opt.
Express 15, 2299–2306 (2007).

17. Ma, X., Li, M. Y. & He, J. J. CMOS-compatible integrated spectrometer based on
echelle diffraction grating and MSM photodetector array. IEEE Photonics J. 5,
6600807 (2013).
Li, A. et al. Advances in cost-effective integrated spectrometers. Light Sci. Appl.
11, 174 (2022).

18.

19. Redding, B. et al. Compact spectrometer based on a disordered photonic

chip. Nat. Photonics 7, 746–751 (2013).

49.

20. Hartmann, W. et al. Waveguide-integrated broadband spectrometer based on

tailored disorder. Adv. Optical Mater. 8, 1901602 (2020).

21. Hadibrata, W. et al. Compact, high-resolution inverse-designed on-chip
spectrometer based on tailored disorder modes. Laser Photonics Rev. 15,
2000556 (2021).

51.

29. Ye, Y. L. et al. Research on a spectral reconstruction method with noise

tolerance. Curr. Opt. Photonics 5, 562–575 (2021).
Liu, W. L. et al. A fully reconﬁgurable photonic integrated signal processor. Nat.
Photonics 10, 190–195 (2016).

32.

31. Priti, R. B. & Liboiron-Ladouceur, O. Reconﬁgurable and scalable multimode
silicon photonics switch for energy-efﬁcient mode-division-multiplexing sys-
tems. J. Lightwave Technol. 37, 3851–3860 (2019).
Kodi, A. K. & Louri, A. Energy-efﬁcient and bandwidth-reconﬁgurable photonic
networks for high-performance computing (HPC) systems.
IEEE J. Sel. Top.
Quantum Electron. 17, 384–395 (2011).
Su, Y. K. et al. Silicon photonic platform for passive waveguide devices:
materials, fabrication, and applications. Adv. Mater. Technol. 5, 1901153 (2020).
Integrated single-resonator spectrometer beyond the free-

34. Xu, H. N. et al.

33.

spectral-range limit. ACS Photonics 10, 654–666 (2023).
35. Manley, M. Near-infrared spectroscopy and hyperspectral

imaging: non-
destructive analysis of biological materials. Chem. Soc. Rev. 43, 8200–8214
(2014).

36. Rank, E. A. et al. Toward optical coherence tomography on a chip: in vivo
three-dimensional human retinal imaging using photonic integrated circuit-
based arrayed waveguide gratings. Light Sci. Appl. 10, 6 (2021).

37. Wan, Y. Y., Fan, X. Y. & He, Z. Y. Review on speckle-based spectrum analyzer.

Photonic Sens. 11, 187–202 (2021).

38. Zhang, Z. Y. et al. Compact high resolution speckle spectrometer by using
linear coherent integrated network on silicon nitride platform at 776 nm. Laser
Photonics Rev. 15, 2100039 (2021).

39. Grant, M. C. & Boyd, S. P. CVX: matlab software for disciplined convex pro-

40.

41.

gramming, version 2.2. http://cvxr.com/cvx. (2020).
Liu, Q. Q. et al. Low-cost micro-spectrometer based on a Nano-imprint and
spectral-feature reconstruction algorithm. Opt. Lett. 47, 2923–2926 (2022).
Liew, S. F. et al. Broadband multimode ﬁber spectrometer. Opt. Lett. 41,
2029–2032 (2016).

42. Gorgulu, K. & Magden, E. S. Compact adiabatic silicon photonic ﬁlters with
arbitrary and ultra-broadband response. Optical Fiber Communication Con-
ference 2022. (Optica Publishing Group, San Diego, California, 2022).
Jiang, J. F. et al. Broadband tunable ﬁlter based on the loop of multimode
Bragg grating. Opt. Express 26, 559–566 (2018).

43.

44. Purdy, T. P. & Stamper-Kurn, D. M. Integrating cavity quantum electrodynamics
and ultracold-atom chips with on-chip dielectric mirrors and temperature
stabilization. Appl. Phys. B 90, 401–405 (2008).
Sun, L. et al. Subwavelength structured silicon waveguides and photonic
devices. Nanophotonics 9, 1321–1340 (2020).

45.

46. Halir, R. et al. Ultra-broadband nanophotonic beamsplitter using an anisotropic
sub-wavelength metamaterial. Laser Photonics Rev. 10, 1039–1046 (2016).
47. Yokogawa Test & Measurement Corporation. AQ6380 Highest Performance
Optical Spectrum Analyzer. https://tmi.yokogawa.com/solutions/products/
optical-measuring-instruments/optical-spectrum-analyzer/aq6380-optical-
spectrum-analyzer/#Documents-Downloads. (2021)

48. Blumenthal, D. J. et al. Silicon nitride in silicon photonics. Proc.

IEEE 106,

2209–2231 (2018).
Kim, J. A., Wales, D. J. & Yang, G.-Z. Optical spectroscopy for in vivo medical
diagnosis—a review of the state of the art and future perspectives. Prog.
Biomed. Eng. 2, 042001 (2020).

50. Dupuis, N. et al. Nanosecond-scale Mach–Zehnder-based CMOS photonic

switch fabrics. J. Lightwave Technol. 35, 615–623 (2017).
Smit, M., Williams, K. & Van Der Tol, J. Past, present, and future of InP-based
photonic integration. APL Photonics 4, 050901 (2019).
