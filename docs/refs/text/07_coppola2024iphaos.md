# 07 i-PHAOS: An Overview with an Open-Source Collaborative Database on Miniaturized Integrated Spectrometers

- PDF: `docs/refs/papers/07_coppola_2024_iphaos.pdf`
- Authors: Coppola, Carla Maria; De Carlo, Martino; De Leonardis, Francesco; Passaro, Vittorio M. N.
- Year: 2024
- Venue: Sensors
- DOI: 10.3390/s24206715

<!-- page: 1 -->

Review
i-PHAOS: An Overview with an Open-Source Collaborative
Database on Miniaturized Integrated Spectrometers

Carla Maria Coppola *

, Martino De Carlo

, Francesco De Leonardis

and Vittorio M. N. Passaro

Photonics Research Group, Dipartimento di Ingegneria Elettrica e dell’Informazione, Politecnico di Bari,
Via E. Orabona, 4, 70126 Bari, Italy; martino.decarlo@poliba.it (M.D.C.); francesco.deleonardis@poliba.it (F.D.L.);
vittorio.passaro@poliba.it (V.M.N.P.)
* Correspondence: c.coppola2@phd.poliba.it

Abstract: On-chip spectrometers are increasingly becoming tools that might help in everyday life
needs. The possibility offered by several available integration technologies and materials to be
used to miniaturize spectrometers has led to a plethora of very different devices, that in principle
can be compared according to their metrics. Having access to a reference database can help in
selecting the best-performing on-chip spectrometers and being up to date in terms of standards and
developments. In this paper, an overview of the most relevant publications available in the literature
on miniaturized spectrometers is reported and a database is provided as an open-source project to
which researchers can have access and participate in order to improve the share of knowledge in the
interested scientific community.

Keywords: integrated spectrometers; spectral analysis; miniaturization; integration technology;
database

1. Introduction

Important information concerning an object is carried by its spectrum; the temperature,
as well as the chemical composition and the relative speed with respect to the observer, can
be derived by an accurate analysis of the absorption and/or emission spectrum of a body.
An optical spectrometer is an instrument used to investigate the wavelength-dependent
properties of light; it is able to solve the frequency components of light, measuring the
intensity of power associated to each frequency component. The use of tools to analyze
spectrum has increasingly shown its power, demanding spectrometers to decrease their
sizes and be implemented in everyday life devices such as smartphones. The process of
miniaturization is not trivial, and it copes with multiple challenges. Indeed, on one hand,
one should find the best integration technology to have a compact and low footprint device.
On the other hand, the resolution should be as high as possible to guarantee a meaningful
spectral analysis of a sample. The miniaturization of optical spectrometers is attracting
the interest of the scientific community not only for academic but also for commercial
reasons. Indeed, the future market for miniaturized spectrometers is foreseen to be worth
900 million dollars [1].

The increasing demand for portable spectral analysis devices is pushing the miniatur-
ization of these devices towards the centimeter and millimeter scale. The aim of realizing
lab-on-chips or smartphone-based sensing devices is driven by a wide range of applications
including environmental monitoring, biomedical diagnoses, food and beverage analysis,
remote sensing, chemical analysis, astronomy, security and defense. The first review paper
discussing miniaturized on-chip spectrometers is dated 2004 [2], where the work by Gold-
man et al. published in 1990 [3] is reported as the first example of a miniaturized optical
spectrometer for chemical analysis based on planar waveguides and grating couplers. Since
then, many works have been published increasing the knowledge and the development of
new models, architectures and technologies; this led to the need to classify and categorize

Citation: Coppola, C.M.; De Carlo, M.;

De Leonardis, F.; Passaro, V.M.N.

i-PHAOS: An Overview with an

Open-Source Collaborative Database

on Miniaturized Integrated

Spectrometers. Sensors 2024, 24, 6715.

https://doi.org/10.3390/s24206715

Academic Editor: Barry K. Lavine

Received: 25 September 2024

Revised: 14 October 2024

Accepted: 15 October 2024

Published: 18 October 2024

Copyright: © 2024 by the authors.

Licensee MDPI, Basel, Switzerland.

This article is an open access article

distributed under the terms and

conditions of the Creative Commons

Attribution (CC BY) license (https://

creativecommons.org/licenses/by/

4.0/).

Sensors 2024, 24, 6715. https://doi.org/10.3390/s24206715

https://www.mdpi.com/journal/sensors

sensors

<!-- page: 2 -->

Sensors 2024, 24, 6715

2 of 25

integrated spectrometers. Recently, detailed reviews have then been published, focused
on the description of the basic working principles and integration technologies used to
fabricate micro- and nanospectrometers [4–6].

The ability to resolve very-close-by optical wavelengths often requires long optical
paths, leading to a trade-off between size and resolution, thus explaining the challenge in
the miniaturization of high-performance spectrometers. Apart from size and resolution,
there are other important parameters to be optimized in the design of a high-performance
integrated spectrometer, namely spectral range, bandwidth-to-resolution ratio, dynamic
range and measuring speed. A plethora of data concerning the main metrics of integrated
spectrometers can already be found in the scientific literature. However, a useful tool to
collect and compare data has not yet been published. This work is motivated by the urge
to organize and easily compare the values of the several relevant metrics in a referenced
and updatable database. Together with the collected metrics, processing tools to analyze
the data are also provided in terms of Python scripts that can be customized to obtain the
desired plots. Thus, differently from previous published reviews on integrated spectrom-
eters, this work contains a robust framework to allow for an easier comparison among
metrics and features (like materials and technologies implemented), defining miniaturized
spectrometers and photodetectors.

The paper is organized as follows. In the first section, the main metrics that describe a
spectrometer are summarized. In the second section, an overview of the classification of
miniaturized spectrometers according to their basic working principles is provided, while,
in the third section, on-chip spectrometers are characterized according to the materials
used to fabricate them. An insight into the mathematical models is also reported both in
the second and third sections. In the fourth section, an open-source project is suggested,
that collects a database including the fundamental metrics of integrated spectrometers and
a Python script to analyze the database entries. The database will be available on GitHub
and periodically updated by the community. Conclusions are drawn at the end.

2. Spectrometers: Definitions and Performance Metrics

In order to classify and compare spectrometers, it is worth summarizing the main
measurable physical quantities typically used to determine their performances and features.
In the following. they will be listed, grouped according to the physical measure they relate
to and then briefly described.

Spectral range: this represents how large the window of detectable wavelengths is; it is
provided as the range between the maximum and minimum distinguishable wavelengths.
Target peak or central operating wavelength: this represents the central wavelength of

the spectral range.

Spectral resolution: this gives a measure of the ability to distinguish between close-by
wavelengths; it is usually provided as the difference between the two nearest distinguish-
able input wavelengths.

Bandwidth-to-resolution ratio: this gives the number of distinguishable wavelength
channels within the spectral range. It is strictly related to spectral range and spectral
resolution.

Dynamic range: this represents the range of input power that can be distinguished
by the spectrometer. It is usually given as the ratio between the maximum and minimum
input power.

Footprint: this is an important measure of the area occupation of the spectrometer
on the chip. Usually, the footprint of an integrated chip is proportional to the cost of the
device fabrication.

Measuring speed: this provides a useful way to evaluate the total time required for
a full reconstruction of the input spectrum. It can be also given as the maximum rate of
spectrum acquisitions.

Together with the above-mentioned measurables, spectrometers can also be described
according to other quantities, e.g., their scalability, i.e., the intrinsic possibility to miniaturize

<!-- page: 3 -->

Sensors 2024, 24, 6715

3 of 25

them, given their architecture and the fabrication technology. While the miniaturization
process makes the field of possible applications of spectrometers wider, it compromises the
spectral resolution and the bandwidth [7].

There are other parameters affecting the quality of spectrometers and related to the
photodetectors implemented in the spectrometer architecture. Specifically, these parameters
are listed below.

External Quantum Efficiency EQE: this is defined as the ratio between the charge

carriers (electrons or electron–hole pairs) generated by absorbing photons.

Internal Quantum Efficiency IQE η: this represents the ratio between the number of

absorbed photons and emitted electrons (or recombined electron–hole pairs), ncarriers:

η =

nphotons
ncarriers

.

(1)

Responsivity R [AW−1]: this is a wavelength-dependent quantity, defined as the
ratio between the output current, ioutput, or voltage, Voutput, produced and the input opti-
cal power:

R =

ioutput
Pinput

[AW−1].

As a function of the frequency, the responsivity can be expressed as follows:

R( f ) =

(cid:114)

R(0)
(cid:16) f
fc

1 +

(cid:17)2

(2)

(3)

where fc represents the so-called cut-off frequency, i.e., the frequency at which the response
decreases as 1/e, while R(0) represents the responsivity for the null frequency.

Noise Equivalent Power NEP [W Hz−1]: this is defined as the input power per square

root of the bandwidth resulting in a signal-to-noise ratio SNR = 1:

NEP =

Pmin
(cid:112)∆ f

=

N
R

[WHz−1/2]

(4)

Given a specific SNR, using the NEP, it is possible to evaluate the lowest input signal

to obtain the desired SNR:

(5)
Detectivity D = NEP−1: this represents the inverse of the NEP; hence, the higher the

Pmin = NEP

(cid:112)∆ f SNR

detectivity, the better the photodetector:

D =

1
NEP

[W−1Hz1/2]

(6)

Specific Detectivity D∗ [Jones]: this is defined as the inverse of the NEP multiplied by

the square root of the detection area A of the photodetector:

D∗ =

√

A
NEP

[Jones]

(7)

where 1 Jones = cm·Hz1/2W−1 [8].

Risetime and falltime [s]: given an optical impulse or a square-pulse signal, they are
defined as the time at which the produced photocurrent increases from 10% to 90% or
decreases from 90% to 10% of the maximum value achievable with constant illumination of
the spectrometer, respectively.

<!-- page: 4 -->

Sensors 2024, 24, 6715

4 of 25

−3 dB bandwidth f−3dB: using the definition of responsivity, the −3 dB bandwidth

f−3dB is defined as the frequency at which the output power, R2, halves:

R2( f−3dB) =

R2(0)

1
2

(8)

Full width half maximum (FWHM): the wavelength range where the responsivity is
higher than half of its maximum value. According to this parameter, a photodetector can
be defined as narrowband or broadband. For a deeper analysis, it is suggested to read the
book by Liu [9].

3. Mechanism-Based Classification of Spectrometers

The main way to classify spectrometers considers their working principles; in this
perspective, spectrometers can be classified as wavelength demultiplexing (WDM) and
wavelength multiplexing (WM). In an alternative but equivalent way, they are respec-
tively called split-channel and digital spectrometers. The classification is summarized in a
diagram in Figure 1.

Figure 1. Classification of on-chip spectrometers according to their basic working principles.

3.1. Wavelength Demultiplexing Spectrometers

These are based on the spatial separation of different wavelength components of light;
this is the reason why they are also referred to as split-channel spectrometers. Because the
main components for this first kind of spectrometer are dispersive elements (mainly grat-
ings) or filters, wavelength demultiplexing (WdM) spectrometers can be further classified
as dispersive or filter-based ones. Integrated dispersive spectrometers are based on similar
principles that are commonly implemented in non-miniaturized spectrometers, for example
in the Czerny–Turner [10], or Fastie–Ebert [11,12] configuration spectrometers. In WdM
spectrometers, different wavelength components of the input spectrum Sin(λ) (hereafter
λ represents the wavelength in a vacuum) are spatially separated by the split-channel
optical components, and they are detected by N photodetectors. The detected current Ii
at the i-th photodetector is related to the input spectrum Sin(λ) via the i-th photodetector

<!-- page: 5 -->

Sensors 2024, 24, 6715

5 of 25

responsivity Rin(λ) and the optical transmitted fraction, Ci, of the input spectrum to the
i-th photodetector. Ii can then be expressed as follows:

(cid:90)

Ii =

Ri(λ)Ci(λ)S(λ)dλ,

i = 1, . . . ,N

(9)

It is worth noting that possible losses are accounted for in Ri(λ). The full set of output
currents can be arranged in an Nx1 vector, I. In a split-channel spectrometer, N corresponds
to the bandwidth-to-resolution ratio. Moreover, in an ideal case, Ci(λ) is proportional to a
delta function centered on the i-th filtered wavelength.

Typical components of dispersive spectrometers are gratings, like echelle gratings,
planar concave gratings and arrayed waveguided gratings (AWGs). In most of the cases,
both before and after interacting with the grating, light freely propagates in slab regions
called free propagation regions (FPRs); in the case of AWGs, such regions are named
star couplers (see Figure 2). Gratings in integrated spectrometers can be used in both
transmission and reflection.

The basic principle of dispersive spectrometers is the multi-path interference of light.
The optical paths are designed to have different lengths such that light experiences different
known phase shifts. The optical path differences are typically obtained by either confining
light in one dimension using slab waveguides and diffracting it via gratings with specific
geometries (as in the case of echelle gratings and planar concave gratings, PCGs), or by
confining light in two dimensions using waveguides (e.g., strip or rib) with different lengths
(as in the case of AWGs). For this reason, the first and second kinds of spectrometers can be
labeled as 1D- (or slab) and 2D-phase shift driven spectrometers. In the echelle gratings,
light is diffracted via saw-like grooves, that might be placed following the circumference of
the so-called Rowland circle. This geometrical figure was suggested by Henry A. Rowland
in 1883 [13] as an improvement on the shape of gratings used in optics. The advantages of
concave gratings mainly lie in their better light focusing and in the reduction in aberration
effects [14]. Rowland circles are also used in designing the free propagation regions of
AWGs.

It is worth noting that, in the case of 1D-phase shift-driven spectrometers, the region
of the slab where light propagates from the input to the grating is also used for light to
reach the output photodetectors. This aspect can suggest an optimized way of using the
available space on the chip compared to the case of, e.g., AWGs. However, reflection-type
AWGs have been suggested to use the same free propagation region for both the input and
output of light [15]. Moreover, the freedom in organizing the architecture of the device
enables additional flexibility in the layout design of AWG-based on-chip spectrometers.

In [16], SOI AWGs and PCGs were demonstrated to perform better for high- and

low-resolution applications, respectively.

(a)

(b)

Figure 2. Schematic diagrams describing demultiplexing dispersive spectrometers. (a) Grating.
(b) Arrayed waveguide grating.

<!-- page: 6 -->

Sensors 2024, 24, 6715

6 of 25

The class of filter-based units in wavelength demultiplexing spectrometers is character-
ized by the usage of non-resonant filters such as cascaded Mach–Zehnder interferometers
and resonant filters, like Fabry–Perot interferometers, photonic crystal (PhC) cavities, Bragg
gratings and microdonut or ring resonators. Non-resonant filters are also referred to as
finite-impulse response (FIR) filters. The working principle of these spectrometers is sug-
gested by their name. Indeed, different optical filters separate the wavelength components
of the input light. Such filters are designed to be as selective as possible in the wavelength
domain. For this reason, they are labeled as narrowband filters. Differently from dispersive
gratings that only implement a spatial separation of the light components, narrowband fil-
ters can both work through spatially or temporally separate light. The spatial separation is
typically achieved in arrayed narrowband filters, while tunable narrowband spectrometers
implement a temporal separation (see Figure 3).

A review on silicon-based optical microspectrometers implementing Fabry–Perot
filters has been presented in [17]. Emadi et al. [18] showed the design and fabrication of a
high-resolution microspectrometer based on a Fabry–Perot filter with a linearly variable
distance between the dielectric mirrors, integrated with a detector array. The resolution
of the spectrometer goes from 2.2 nm in the broadband design down to 0.7 nm in the
narrowband configuration (spectral ranges 570–740 nm and 610–680 nm, respectively).

PhC cavities can be used as wavelength filters because of their intrinsic periodic
structure, as for the case of Bragg gratings. Spectrometers based on PhC cavities could
either be constituted of an array of tuned cavities or of a single dynamically tunable cavity.
Liapis et al. [19] fabricated a high-quality factor single tunable PhC cavity in SOI technology.
Its resolution is reported to be 0.02 nm around 1550 nm. Sharma et al. [20] developed a
spectrometer based on TiO2 and SiO2 alternating-stacked layers. These materials have been
chosen because of their low absorption and high refractive index contrast, that in principle
makes it possible to have a spectral range in the visible region (400–700 nm).

Concerning integrated microspectrometers employing ring resonators or microdonut
resonators as wavelength filters, in 2016, Zheng et al. [21] suggested a high-resolution
spectrometer with a tunable micro-ring resonator filter, with a 19 nm spectral range and
0.15 nm resolution. Eventually, Zheng et al. [22] proposed a remarkable architecture
combining ring resonators and AWGs, where a 25.4 nm spectral range and a 0.1 nm
resolution were achieved in an extremely reduced footprint compared to devices that
purely implement only AWGs. Recently, Chen et al. [23] have suggested a spectrometer
based on a micro-ring resonator array, having a very compact footprint, an operating
spectral range greater than 12 nm and a spectral resolution of 0.17 nm.

As in Zheng et al. [22], it is also possible to find mixed approaches that include
both dispersive and filter-based optical components in the same prototyped miniaturized
spectrometer. For example, in [24], a biochemical sensing spectrometer implementing both
a cascaded micro-ring resonator and an AWG was shown, with a high spectral resolution
of 0.42 nm and spectral range of 90 nm. In 2022, Zhang et al. [25] proposed an integrated
spectrometer based on a tunable micro-ring resonator and an AWG, with a 70 nm optical
spectral range and 0.2 nm resolution. In other designs, several filters of different kinds
have been used in the same on-chip spectrometer. For example, Horie et al. [26] adopted
a Fabry–Perot filter together with Bragg reflectors while Alshamrani et al. [27] used an
add-drop ring resonator as a narrowband filter, combined with a distributed Bragg reflector
as a broadband filter.

The bandwidth-to-resolution ratio of arrayed-filter spectrometers corresponds to the
number of the adopted filters, while the resolution is limited by the transmission function
of each filter.

A description of the differences among the performance metrics of dispersive (AWGs,
PCGs) and filter-based (Mach–Zehnder filters) components developed in SOI technology
that can be used to realize spectrometers can be found in [28].

<!-- page: 7 -->

Sensors 2024, 24, 6715

7 of 25

(a)

(b)

Figure 3. Schematic diagrams describing demultiplexing filter-based spectrometers. (a) Arrayed
narrowband filters. (b) Tunable narrowband filter spectrometer.

3.2. Wavelength Multiplexing Spectrometers

As suggested by their name, the wavelength multiplexing spectrometers are based
on the principle of wavelength multiplexing. They can be divided into Fourier transform
spectrometers (FTSs) and reconstructive spectrometers (or computational spectrometers,
CSs, or bandgap dispersion spectrometers), typically implementing Fourier transform
interferometers and sets of distinct tunable broadband filters, respectively.

3.2.1. Fourier Transform Spectrometers (FTSs)

FTSs are based on the interference of light. Their main advantages are a large optical
throughput and a high signal-to-noise ratio, which allow them to be suitable in detecting
even faint signals in dark conditions. The architecture of the FTSs consists of a series of
interferometers; the output signal power at the detector is as follows [29]:

Pout(l) =

(cid:90) ∞

0

1
2

S(ν)[1 + cos (2πνl)dν]

(10)

where ν is the wavenumber in vacuum of the input light and l is the optical path difference
between the interferometer arms. By defining ¯Pout(l) = 2P(l) − Pout(0) (that is called the
interferogram) and using the Fourier theorem, ¯Pout(l) and S(ν) are related as follows:

¯Pout(l) =

(cid:90) ∞

0

S(ν)[cos (2πνl)dν] ⇐⇒ S(ν) =

(cid:90) ∞

0

¯Pout(l)[cos (2πνl)dl]

(11)

In practice, the integration to be performed to obtain the input spectrum is carried
out up to a maximum value of optical path difference l0. So, the input spectrum can be
approximated as follows:

S(ν) ≈ ¯S(ν) =

(cid:90) l0

0

¯Pout(l) cos (2πνl)dl

Since the expression for S(ν) can be rewritten as follows:

S(ν) =

(cid:90) +∞

−∞

1
2

¯Pout(l) exp (−2πiνl)dl

(12)

(13)

<!-- page: 8 -->

Sensors 2024, 24, 6715

8 of 25

S(ν) can also be approximated as follows:

S(ν) ≈ ¯S(ν) =

1
2

(cid:90) l0

−l0

¯Pout(l) exp (−2πiνl)dl

(14)

Limiting the integration domain corresponds to multiplying by a box-car function
(equal to 1 between S(ν) and sinc(l0ν)). According to the Rayleigh criterion, the resolution
is thus obtained as follows:

1
l0
Consequently, the input spectrum can be approximated at a discrete finite number
of wavenumbers (between ν0 and νK). Moreover, experimentally the interferograms are
collected at discrete and finite values of optical path differences equal or lower than l0, so
the interferogram can be written as follows:

δν =

(15)

¯Pout(ln) =

K
∑
k=0

¯S(νk)[cos (2πνkln)],

for n = 0, . . . ,N

(16)

Equation (16) can be solved with different numeric methods (i.e., minimum least

squares), in order to obtain ¯Sνk .

There are several advantages related to FTSs if compared to a wavelength demultiplex-
ing spectrometer. These advantages are usually named after the scientists that underlined
them, namely Peter Berners Fellgett, Pierre Jacquinot and Janine Connes. Fellgett’s ad-
vantage concerns the possibility of retrieving information from all wavelengths at once:
because the scanning time is reduced, this also implies a higher signal-to-noise ratio [30].
Jacquinot’s advantage is also called the throughput advantage, and it is related to the fact
that FTSs possess a larger input area compared to the linear apertures usually adopted in
dispersive spectrometers, thus allowing for a higher throughput of incident light. Connes’s
advantage [31] is connected to FTSs’ higher wavelength accuracy. FTSs can be subcatego-
rized into on-chip static spectrometers and on-chip spectrometers with moving parts. An
interesting review on miniaturized FTSs has been recently published [32]. Considering
only the static spectrometers, it is possible to have FTSs that are spatially, temporally
or spatially-and-temporally modulated. In the first group, it is possible to mention the
stationary-wave integrated FTSs (SWIFTSs) and the spatial heterodyne FTSs (SH-FTSs).
SWIFTSs can be built using two different arrangements, called the Lippmann and the
Gabor (or counter-propagative) configurations, respectively. They are named after Gabriel
Lippmann and Dennis Gabor, both awarded with the Nobel Prize in Physics. In both
configurations, nanodetectors are periodically placed on the waveguides in order to feel
the evanescent field of the waveguides themselves. The Lippmann configuration consists
in the injection of light in a waveguide where a mirror is placed at the end, while the Gabor
configuration corresponds to the case in which there is light input from both the extremities
of the waveguide; in the latter case, light is injected into the waveguide extremities via a
Y-junction. When a monochromatic light enters in the SWIFTSs, both in the Lippmann and
in the Gabor configurations, stationary waves are formed along the waveguides. However,
if white light is injected, different interference patterns will appear. Specifically, in the case
of the Lippmann configuration, the so-called Lippmann interferogram is created, charac-
terized by the presence of the black central fringe at the mirror interface and resulting
from the superposition of several stationary waves. In the case of the Gabor configuration,
the waves interfere in a counter-propagating way, thus producing a Fourier interferogram
with the black fringe at the center of the device when the difference in their phase is null.
In the Gabor configuration, it is then possible to have information both on the spectrum
and on the phase of the interfering electromagnetic waves (Figure 4, see also [33,34]). The
first integrated implementation of a SWIFTS has been reported by Cavalier et al. 2011 [35],
where superconducting nanowires are used as single-photon detectors along a SiN waveg-
uide. An integrated implementation of this configuration can be found in [36], where the

<!-- page: 9 -->

Sensors 2024, 24, 6715

9 of 25

interferograms are under-sampled in the interference region with golden nanorods and
obtained by changing the phase of the input light signals using electro-optical modulation.

Figure 4. Schematic diagrams describing multiplexing/spatial heterodyne FTSs. Top part: Lippmann
configuration, i.e., the light enters in the waveguide and is reflected by a mirror; in the case of
monochromatic light, a standing wave forms, while in the case of white input light an interference
figure appears close to the mirror, showing a black fringe at that side. Bottom part: Gabor configura-
tion, i.e., the light enters in the waveguide from both sides; if monochromatic, standing wave forms,
otherwise the interference figure shows up along the waveguide. The interferogram is centered if the
phases of the interfering waves are the same.

Temporally modulated spectrometers are also called temporal heterodyne FTSs (TH-
FTSs) or active scanning FTSs because of the presence of both passive and active parts on
the photonic integrated circuit (hereafter PIC). The active part is performed by means of
the thermo-optical or electro-optical effect. In TH-FTSs, the interferogram is obtained as an
ensemble of output power collected at different times, corresponding to different applied
phase shifts. In Figure 5, an example of SH-FTSs is reported, where the differences in the
optical paths are achieved using unbalanced Mach–Zehnder interferometers (MZIs). SH-
FTSs typically employ arrays of unbalanced Mach–Zehnder interferometers with linearly
increasing differences in the optical path differences. In Heidari et al., 2019, an example is
provided using silicon-on-sapphire technology [37]. In this configuration, the interferogram
is obtained as the collection at the output at spatially displaced photodetectors.

In Figure 6, a schematic example of the working principle of a TH-FTS is reported.
Typically, the phase change ∆Φ can be achieved either via the thermo-optic or the electro-
optic effect. In Zheng et al., 2019 [38], an example of a spatially-and-temporally modulated
FTS is reported; such an alternative FTS is obtained by cascading a tunable micro-ring
resonator with a tunable Mach–Zehnder interferometer. More recently, Xu et al., 2024 [39]
demonstrated an integrated spectrometer with a resolution of 250 pm over a 200 nm
bandwidth with a configuration implementing both spatial and temporal modulation,
referred to as a 2D Fourier transform spectrometer. Li et al., 2024 [40] suggested an
inversely designed integrated spectrometer in which the spectrometer can work under two
different regimes and it is based on a programmable photonic circuit.

<!-- page: 10 -->

Sensors 2024, 24, 6715

10 of 25

Figure 5. Schematic diagram describing multiplexing spatial heterodyne Fourier transform spectrom-
eters (SH-FTSs).

Figure 6. Schematic diagram describing multiplexing temporal heterodyne Fourier transform spec-
trometers (TH-FTSs) or active spectrometer.

3.2.2. Reconstructive Spectrometers (or Computational Spectrometers) (RSs)

Reconstructive spectrometers are special kinds of spectrometers in which the input
spectrum is acquired at all wavelengths at once and it is reconstructed by means of post-
processing algorithms applied to the output optical powers collected by a photodetector
matrix. In particular, they are designed such that the input light interacts with special
optical components, designed such that their response functions ensure the orthogonality
among output vectors.

The reconstruction procedure is based on the theoretically demonstrated finding by
Wang and Yu in 2014 [41] that random spectral filters can help in gaining high spectral
resolution. This can be achieved together with using advanced signal processing methods,
e.g., compressive sensing or others (see, e.g., [7,42–45] for a detailed description). Based
on this finding, the first experimental computational spectrometer has been shown in the
seminal work by Bao and Bawendi [46]. Successive works have been conducted by [47–49].
RSs can also be called bandgap dispersion spectrometers because the typical basic elements
in the optical detection are photonic crystal slabs or nanostructured semiconductors. In
general, broadband filters are implemented in RCs as detecting units that separate light

<!-- page: 11 -->

Sensors 2024, 24, 6715

11 of 25

components. As in the case of narrowband filters, broadband filters can be also arranged as
an array or in a tunable configuration (Figure 7).

(a)

(b)

Figure 7. Schematic diagrams describing multiplexing broadband filter-based spectrometers (recon-
structive or computational spectrometers). (a) Arrayed broadband filters; (b) tunable broadband filter
spectrometer.

Given an unknown input spectrum S(λ) and N photodetectors, it is possible to express

the measured photocurrent Ii at each ith photodetector as follows:

(cid:90)

Ii =

Ri Fi(λ)S(λ)dλ ≡

(cid:90)

Di(λ)S(λ)dλ,

i = 1, . . . ,N

(17)

where Ri(λ) is the responsivity of the i-th photodetector and Fi(λ) corresponds to the
transmission function of the adopted broadband filter. For convenience, we define their
product as Di(λ). Discretizing Equation (17), the outputs of the photodetectors can then be
arranged as an N × 1 vector:

I = D · S

(18)

where I is an N × 1 vector, D is an N × P matrix and S is a P × 1 vector, P being the number
of discretized wavelengths. The transmission spectral response matrix D is obtained
via calibration procedures. Typically, a calibration laser source is scanned over a certain
wavelength range and the output intensity I is recorded. The transmission matrix D relates
the spectral domain to the spatial domain in a not-trivial one-to-one way, as it occurs in the
case of classical split-channel spectrometers. In reconstructive spectrometers, each row of
the matrix D contains information on the transmission spectrum at different wavelengths.
Eventually, it is possible to recover the unknown spectrum by inverting the transmission
matrix in Equation (18):

S = D−1 · I

(19)

The matrix inversion is a numerically unstable procedure because of the intrinsic
fluctuation connected to the noise [50]. For this reason, it is usually performed together
with a non-linear optimization procedure. The most commonly used reconstruction algo-
rithm is based on the so-called l1 norm optimization, in the convex or non-convex version,
while other algorithms have been suggested, such as the greedy algorithm and Bayesian
method. The main reference papers for these algorithms have been published during the
first decade of the 2000s. A comparison between several compressive sampling strategies
for integrated spectrometers can in found in [51]. In [52], an interesting framework to
compare different compressive algorithms can be found. This open-source project aims at

<!-- page: 12 -->

Sensors 2024, 24, 6715

12 of 25

providing a standardized tool to develop and perform image compressive sensing. The up-
dated git repository can be found at the link https://github.com/PSCLab-ASU/OpenICS
(accessed on 3 May 2024). This approach can be applied even in the N << P case, i.e., when
the number of broadband filters is smaller than the discretization dimension of the input
spectrum. Such a condition corresponds to undetermined linear systems often prone to
being ill conditioned [51]. To prevent ill-conditioning effects on the spectrum reconstruc-
tion, the resolution of Equation (19) can be performed using reconstructive procedures
that implement regularization algorithms. Together with the usage of such algorithms,
reconstructive spectroscopy can proceed by using compressed sensing. Compressed algo-
rithms for signal processing are based on the idea of measuring a spectrum using a limited
number of measurements and reconstructing it via reconstruction algorithms by using a
compressed version of such measurements [53]. Among the suggested reconstructive algo-
rithms, neural networks have also been adopted [54]. Several approaches have been devel-
oped as reconstruction techniques, namely the so-called speckle-spectroscopy, filter-array
reconstruction spectroscopy and stochastic optical reconstruction spectroscopy (STORS)
techniques [45]. RSs have been fabricated by using multimode optical fibers [55], colloidal
quantum dots [46], structurally engineered silicon nanowires [56], a single nanowire [57],
black phosphorus [58], single-dot perovskite [59], a superconductive nanowire [60] and
parallel cascaded micro-ring resonators [61]. It is worth noting that spectrometers like
the ones described in [59,60,62,63] could be considered as a subset of RSs in which the
spectrometer is externally biased N times in order to fill the responsivity matrix Ri(λ)
and the spectrum is detected at each bias by a single photodetector (rather than having
N distinct photodetectors acquiring the input spectrum filtered by N broadband filters).
Oliver et al. [64,65] showed that it is possible to work both on the reconstructive algorithms
and the transmittances in order to improve the resolution of the spectrometer; in particu-
lar, the resolution of spectrometers increases with hyper-random transmittances. In 2021,
Sharma et al. [20] have developed a photonic crystal-based reconstructive spectrometer
with alternating layers of TiO2 and SiO2. It has been recently suggested [66,67] to use
photonic molecules (specifically, in [66], four microdisk photonic atoms are adopted) in
order to spectrally discriminate light. The spectral resolution is demonstrated to be ∼8 pm,
though keeping the footprint very small (70 × 50 µm2). This approach paves the way
for further miniaturization scales. The application of reconfigurable photonics has been
recently adopted to produce a broadband high resolution (pm) integrated spectrometer,
that uses the reconstructive approach to derive the output spectrum [68,69]. An exotic
spectrometer has been suggested by Kwak et al. [70] that exploits the optical features of
mother of pearl. A recent review on RCs has been published [71].

A comparison of cons and pros for each kind of spectrometer is summarized in Table 1.
According to this information, it can be pointed out that the choice of a specific type of
spectrometer is influenced by the particular application it is supposed to be used for. The
speed of processing the input spectrum, for example, is crucial for the analysis of substances
that might be hazardous for health in medical and real-time applications while a higher
resolution is required to distinguish spectrum fingerprints in chemical compounds, for
example, in environmental and astrophysical applications. The level of integration (hence,
the size of the full spectrometer) and the kind of adopted platforms also influence the
applications they can be used for. This evidence represents an additional reason to have a
referenced database with all this information collected.

<!-- page: 13 -->

Sensors2024,24,6715
13of25
Table1.Summarytableofpros(+)andcons(-)ofthedifferentkindsofintegratedspectrometers.
| WdM/WM | SpectrometerType | Subtype |               | Pros |                       | Cons |
| ------ | ---------------- | ------- | ------------- | ---- | --------------------- | ---- |
|        |                  |         | +Simpledesign |      | -Limitedspectralrange |      |
1D(slab)phaseshift
|     |     |     | +Highmeasuringspeed |     | -Lowresolution |     |
| --- | --- | --- | ------------------- | --- | -------------- | --- |
Dispersive
-Morecomplexfabrication
|     |     | 2Dphaseshift | +Highmeasuringspeed |     | -Lowresolution |     |
| --- | --- | ------------ | ------------------- | --- | -------------- | --- |
-Largerfootprint
| WdM |     |              | +Widespectralrange |     | -Lowerspectralresolution |     |
| --- | --- | ------------ | ------------------ | --- | ------------------------ | --- |
|     |     | Non-resonant | +Highresolution    |     | -Largerfootprint         |     |
|     |     |              | +Tunableoptions    |     | -Powerhungry             |     |
Filter-based
|     |     |          | +Highspectralselectivity |        | -Sensitivetotemperature |     |
| --- | --- | -------- | ------------------------ | ------ | ----------------------- | --- |
|     |     | Resonant | +Compactandintegrable    |        | variations              |     |
|     |     |          |                          | design | -Fabricationcomplexity  |     |
+Highspectralresolution
-Requiresprecisealignment
|     |     | Spatiallymodulated | +Highthroughput(Jacquinot |     |     |     |
| --- | --- | ------------------ | ------------------------- | --- | --- | --- |
-Potentiallycomplexreadout
advantage)
Fourier
| WM  | transform |     |                             |     | -Complexforbroadband |     |
| --- | --------- | --- | --------------------------- | --- | -------------------- | --- |
|     |           |     | +Veryhighspectralresolution |     | spectrometers        |     |
spectrometers
Temporallymodulated
|     |     |     | (dependingondelayrange) |     | -Requiressophisticated |     |
| --- | --- | --- | ----------------------- | --- | ---------------------- | --- |
processing
4. SpectrometerClassificationBasedonMaterialType: Inorganic,Organic
andMetamaterials
Itisusefultoclassifyminiaturized(micro-andnano-)spectrometersandtheirpho-
todetectingopticalcomponentsaccordingtothematerialsthatareadoptedtofabricate
them. Indeed,aninsightintothechemicalcompoundssuggeststheirefficienciesandtheir
potentialusagesinspecificapplications.Moreover,theanalysisofthematerialsisbeneficial
tounderstandthebasicworkingprinciplesand,asaconsequence,theoptimalarchitecture
tobeadopted. Itispossibletogroupthespectrometersintoinorganicmaterial-andorganic
material-baseddevices. Togetherwiththesecategories, itisworthaddingathirdclass,
representedbymetamaterial-basedminiaturizedspectrometers. Inthefirsttwoclasses,the
mainphotodetectivematerialsaresemiconductors.
4.1. InorganicMaterial-BasedSpectrometers
The conventional semiconductor used to fabricate integrated spectrometers is sili-
con, the second more abundant chemical species on Earth. Among other reasons, the
usageofsiliconforintegratedopticalcircuitsispromotedforfullcompatibilitywithma-
tureCMOStechnologies. ThereareseveraltechnologiesinPICsthatimplementsilicon,
namely SOI (an acronym that stands for silicon on insulator) and silica on silicon. The
high refractive index contrast of silicon (n = 3.476) and its oxide SiO (n = 1.444)
|     |     |     |     | Si  |     | 2 Si02 |
| --- | --- | --- | --- | --- | --- | ------ |
at λ = 1550 nm is relatively high; hence, the light can be waveguided with very small
cross-sectionsandreducedbendradii. Asaconsequence,thefootprintassociatedwith
suchdevicesissmall. Spectrometersfabricatedusingsilicon-basedtechnologiescanbe
foundinseveralpapers[15,27,28,72–77]. AnotherIVgroupsemiconductorelementthat
is used in spectrometers is germanium (Ge) [77], whose corresponding technology for
integratedcircuitsisnamedGOS(germaniumonsilicon). ForaGOSplatform,thecontrast
indexisevenhigherthantheSOItechnology, therefractiveindexofgermaniumbeing
n =4.2162forλ=1550nm(thehighestrefractiveindexinthecaseofthiselementisfound
Ge
forinfraredradiation). Inintegratedspectrometers,SiandGecanbeusedbothforoptical
passive components and for photodetectors, according to the absorption of the chosen
materialinacertainoperationalwavelengthregion. Specifically,thetransparencywindows
of silicon and germanium are approximately [1.9–12] µm and [1.2–7] µm, respectively;
hence,intheseregions,theycanbeusedtorealizepassiveopticalcomponents. Instead,in

<!-- page: 14 -->

Sensors 2024, 24, 6715

14 of 25

the absorption wavelength regions, they can be adopted to realize photodetectors (although
the absorption is limited by them being both indirect semiconductors). It is possible to
have composite semiconductors, using elements from the III–V, II–VI and IV–IV groups.
Additional binary semiconductors that are used in photonic devices and give the name to
the corresponding technologies for optical device platforms are indium phosphide (InP)
and silicon nitride (Si3N4). III–V group semiconductors have direct energy gaps: this fea-
ture leads to having high absorption probabilities and tunable energy gaps, hence broader
spectral ranges and higher sensitivities. Moreover, these platforms can be heterogeneously
integrated on chip, as well as monolithically, to have both light sources and photodetectors
on the same chip. III–V group materials can be used as gain materials for lasers and LEDs.
This aspect makes them appealing in order to achieve lower dimensions and highly dense
integrated spectrometers [78]. SiN devices are also compatible with CMOS technologies,
and they have the additional advantages of having a very low propagation loss and broad-
band spectral range, practically not influenced by thermal variations. Several spectrometers
have been recently suggested using Si3N4 [79–82]. Previously, Nie et al. [83] reported the
development of a Fourier transform spectrometer integrated on a silicon nitride platform
with an extremely small footprint (0.1 mm2) and 6 nm resolution. Several materials have
been used to fabricate PCGs and AWGs, such as silica-on-silicon, SOI (silicon-on-insulator),
GOS (germanium-on-silicon) and Si3N4 (silicon nitride) integration technologies [84]. It
is worth introducing and distinguishing the concepts of hybrid and heterogeneous in-
tegration that can be used to realize PICs. The former refers to the integration process
according to which different photonic integrated chips are bonded together to form a single
device. Typically, in hybrid integration, the starting chips are made of different materials
and/or they have been fabricated using different technologies. Heterogeneous integration,
on the contrary, concerns the integration process with which different materials and/or
technologies are integrated on the same photonic chip. This integration option has major
advantages like being very similar to monolithic integration, having lower fabrication costs
than hybrid circuits and allowing for an easier alignment of the optical elements. Because of
this last advantage, optical power losses are moderate at the interface between waveguides,
although implemented using heterogeneous technologies. An interesting description of
the experimental methods used to perform both hybrid and heterogeneous integration
in optical devices can be found in [85]. Heterogeneous integration approaches have been
adopted in fabricating integrated optical spectrometers [86–88].

4.2. Organic Material-Based Spectrometers

Nowadays, in order to overcome the high fabrication costs of inorganic semiconduc-
tors, organic compounds are suggested as a feasible and interesting alternative. In fact, the
usage of some polymers in order to create a planar grating spectrograph dates to several
decades ago [89], where Polymethylmethacrylate (PMMA) was adopted in order to create
the dispersive structure of an infrared spectrometer. More recently, research has been
conducted in the field of polymer based organic photodetectors (OPDs). Narrowband
OPDs can be easily implemented to fabricate an integrated filter-based spectrometer. OPDs’
standard design consists in a heterojunction containing compounds that behave as an
electron acceptor and some other blend behaving as an electron donor. For this behavior,
acceptors and donors resemble the inorganic n- and p-type semiconductors, respectively,
hence the name of organic semiconductors (OSs). It is possible to either deposit a donor
layer followed by an acceptor layer (in this case a planar bilayer heterojunction is created)
or acceptors and donors can be blended together to form bulk heterojunctions (BHJs)
(Figure 8). The region where the acceptor and donor are placed represents the photo-active
part, typically tens of nanometers thick. As in the case of inorganic semiconductors, this
region is put in between the electrodes. In this case, the absorption of the photons occurs
through one of the electrodes that is semi-transparent (for example, based on indium tin
oxide—ITO). In organic semiconductor materials, the absorption of photons induces the
formation of a quasi-particle called an exciton. When an exciton dissociates, free charge

<!-- page: 15 -->

Sensors 2024, 24, 6715

15 of 25

carriers are generated, contributing in principle to the photocurrent when they can reach
the electrodes. However, the mobility of these charge carriers is limited compared to
the inorganic counterparts (up to four orders of magnitude lower) due to the different
interaction between electrons and periodic potentials, the presence of impurities or defects
in the crystals, and amorphous or crystalline nature of the compounds.

Figure 8. Basic types of organic photodetectors (OPDs). (a) Planar bilayer heterojunction configura-
tion. (b) Bulk heterojunction (BHJ) configuration.

The colour discrimination in such devices can be mainly achieved either using a
special kind of effect that can be exploited in organic compounds or via the specific design
of the architecture of the spectrometer itself. For the first category of approaches, the
mainstream consists in using so-called charge collection narrowing (CCN) [90]: in an
optically and electrically thick heterojunction, the transit times for the carriers depend on
the wavelengths of the incoming photons. For this reason, a narrowband response can
be achieved by exploiting the different times. For the second approach, cavity-enhanced
OPDs are usually implemented in order to obtain an integrated spectrometer by tuning the
cavity length [47,91,92]. Xing et al. [91] suggested a spectrometer built using a transmission
cavity-based organic photodetectors with a remarkable specific detectivity of 1014 Jones
and spectral range between 400 nm and 1000 nm. The materials used for the active blend
are DCV5T-Me:C60, BDP-OMe:C60 and QM1:C60 because of their absorption spectra in
the blue, green and red wavelength ranges, respectively. Li et al. [93] recently suggested a
prototype spectrometer based on special organic semiconductors (namely quinoid-capped
OSs) used as photodetectors working between 400 nm and 1250 nm, with a detectivity that
is comparable to InGaAs photodetectors (∼1012 Jones).

4.3. Metamaterial-Based Spectrometers

Metamaterials are defined as structures with artificially produced low-scale patterns
that allow some specific optical properties to be achieved. For this reason, metamaterials
are also referred to as reconfigurable materials, having physical properties that can be
tuned according to their shapes and sizes. Specifically, metamaterials can be designed to be
used in photonics applications [94]. In the case of photodetectors, metamaterials give the
possibility of having a good spectral tunability [95]. Moving to the quantum size domain
(<10 nm), materials show electrical and optical properties that depend on their size. In
particular, for 0D nanostructures like quantum dots, the energy gap increases as the size
of the nanoparticles decreases. For 1D metamaterials like nanowires and nanotubes, the
tunability of the ranges of the physical hallmarks is achieved by changing the radius of
the 1D nanostructures, while for 2D materials the thickness of the layers determines their
peculiar optoelectronic properties [96,97]. A very interesting review on the nanomaterials
adopted to miniaturize spectrometers has been recently published [6]. The metamaterials
typically used as optical integrated components for spectrometers are mainly inorganic,
with some of them compatible with complementary metal oxide semiconductor (CMOS)
technologies. This feature makes them promising materials to realize integrated on-chip
spectrometers. However, organic quantum dots have also been explored as photodetectors
in microspectrometers [98]. Among 0D metamaterials, quantum dots (QDs, both organic

<!-- page: 16 -->

Sensors 2024, 24, 6715

16 of 25

and inorganic [98]), colloidal quantum dots (CQDs) and perovskite quantum dots are used
as optical components in different materials and arrangements [99–101]. QDs are also
used as filters, as in [102], where an array of PbS and PbSe QDs have been used as an
optical filter in a reconstructive spectrometer because of their spectrum tunability. Indeed,
in this case, the band gaps depend on the size, the composition and the ligand of the
QDs. Wen et al. [103] designed microspectrometers based on HgSe CQDs and distributed
Bragg reflectors, working as a resonant cavity. Among 2D metamaterials, hexagonal boron
nitride (hBN) and transition group metal sulfides are used because of their very good
optical detection properties. In particular, a black phosphorus-based spectrometer has been
fabricated, showing a spectral range of 9 µm with a spectral resolution of 90 nm [58]. The
bandgap of black phosphorus is intimately related to the thickness of the sample, hence
making the spectral range vary according to a macroscopic quantity. A spectrometer based
on a MoS2/WSe2 heterojunction in hBN stacked layers has been suggested [62]. Graphene
is also adopted [104,105] in fabricating optical spectrometers. A comprehensive list of 2D
materials beyond graphene used in optoelectronics can be found in [106]. Both dispersive
gratings and narrowband filters can be produced by using anisotropic metamaterials [107].

5. Open-Source Spectrometer Database

So far, an overview of the materials and integration technologies has been presented to
show on one hand the richness and variety of data existing in the scientific literature, on the
other hand to suggest the need for a referenced framework in which important information
could be easily found. The information has been organized according to the diagram
and keywords shown in Figure 9. All the data available in the literature and concerning
integrated and micro-/nanospectrometers have been usefully collected in the database
i-PHAOS: integrated PHotodetectors And Optical Spectrometers, in which the metrics
for each spectrometer are easily accessible for comparison. In fact, given the plethora
of available data, we suggest here a referenced database available on GitHub at the link
(released under the GNU v3.0 license). The database is provided as an Excel file composed
of two sheets named “spectrometers” and “photodetectors for spectroscopy”. A third
sheet is provided with the drop-on entries included in the previous sheets. The entries for
the references are numbered according to the paper bibliography, while each reference is
explicitly mentioned and hyperlinked to the corresponding doi page on the GitHub version.
The data included in the sheet named “spectrometers” are as follows:

1.

Type of spectrometer: it is possible to choose the entry as dispersive (gratings) spec-
trometer, filter-based spectrometer, Fourier transform spectrometer or reconstructive
(computational) spectrometer.
2. Materials/integrated platform.
3.

Spectral range: this is sub-categorized as spectral range (min value), spectral range
(max value), bandwidth and target peak. All data are provided in nm.
Spectral resolution [nm].
Bandwidth-to-resolution ratio.
Dynamic range.
Footprint, area [mm2].
Footprint, volume [mm3].

4.
5.
6.
7.
8.
9. Measuring speed [s].
10. CMOS compatibility.
11. Year.
12. Ref.

Similarly to the best available review table available in the literature on photodetectors
by Wang et al. 2022 [92], the sheet named “photodetectors for spectroscopy” is organized
according to the following metrics:

1. Material.

<!-- page: 17 -->

Sensors 2024, 24, 6715

17 of 25

2.

Spectral range: this is sub-categorized as spectral range (min value), spectral range
(max value) and target peak. All data are provided in nm.
Spectral resolution [nm].
FWHM [nm].
D* [Jones].
EQE. [
R [A W−1].
Bias [V].
LDR [dB].
f−3dB [kHz].
Footprint, area [mm2].
Footprint, volume [mm3].

3.
4.
5.
6.
7.
8.
9.
10.
11.
12.
13. CMOS compatible.
14. Year.
15. Ref.

Figure 9. Materials and integration technologies implemented in miniaturized spectrometers:
an overview.

The database available on the GitHub repository can be analyzed by means of a
Python 3.10.12 script such as the one provided in the same repository with the filename
spectrometers.py. The source file is commented to ease the reader in customizing the
queries to the database according to their needs. In this script, the database is imported as
a dataframe using the Python library Panda, that is also used to perform the analysis of the
entries. In the repository, some examples of plots are provided and produced by using the
matplotlib library. We report here some examples of plots that can be produced to quickly

<!-- page: 18 -->

Sensors 2024, 24, 6715

18 of 25

perform a comparison among metrics of interest. In Figure 10, the case of the bandwidth in
nm for each reference is plotted while in Figure 11 the spectral resolution in nm is reported.

Figure 10. Demonstration of plots that the database analysis can generate: example 1.

In Figure 12, the case of a 3D scatter plot of the spectral resolution and the bandwidth-
to-resolution ratio for each reference is reported. The multidimensional plots are provided
such that, whenever an entry for a specific metric (row) of the database is not available, the
corresponding reference is dropped from the dataframe by using the method “dropna”.
The project is open source and scientists are invited to include their data to increase the
stored information and keep track of the changes and improvements in the field. All the
papers referenced in the database (version tagged as v0 in the github repository) and not
yet cited in this manuscript can be found in references [15,108–161].

Figure 11. Demonstration of plots that the database analysis can generate: example 2.

<!-- page: 19 -->

Sensors 2024, 24, 6715

19 of 25

Figure 12. Example of informative plots that can be produced by analyzing the database: 3D scatter
plot of the spectral resolution in nm and bandwidth-to-resolution ratio for each reference providing
both entries.

6. Conclusions

Optical spectrometers are important and widely used devices for several applications,
including research fields as biomedicine, astronomy, chemistry, physics, communication,
etc. The high demand for portable and miniaturized spectrometers is pushing the recent re-
search towards their on-chip integration, down to the micro- and nano-scale. The challenge
of this miniaturization process lies in the intrinsic trade-off between the size of the spectrom-
eter and its performances (i.e., spectral resolution, spectral range, measuring speed). One
of the exciting possible applications of the integration of spectrometers is the fabrication of
devices able to perform the full spectral analysis of analytes to be characterized (e.g., [76]).
In this paper, an overview of the main approaches that have been recently followed in the
design and development of an on-chip integrated spectrometer has been presented. At the
current state of the art, the latest works on miniaturized spectrometers show integrated
circuits exhibiting footprints that are fractions of mm2 and a bandwidth-to-resolution ratio
on the order of hundreds, in some cases thousands. Several technologies and materials
are implemented, going from the heavily used silicon (e.g., in the SOI, SOS and SiN plat-
forms) to metamaterials of different dimensionality. Because of the availability of numerous
modeled and fabricated devices, a devoted database of the main metrics has been created
with the aim of collecting the existing information and processing it. This project has been
meant to be open source and collaborative meaning that contributors are invited to send
entries to be added to the database via a merge request or email and periodic updates of
the database will be released. The database is provided as a tool for people working in the
field of research and development of on-chip spectrometers; hence, scientists are invited to
update the database on the GitHub repository.

Funding: C.M. Coppola is grateful for financial support under Italian Ministerial Decree no. 351/2022,
investment area “NRRP”.

<!-- page: 20 -->

Sensors 2024, 24, 6715

20 of 25

Data Availability Statement: The database and scripts to investigate it can be found via the link
https://github.com/carlamariacoppola/iPHAOS (accessed on 25 September 2024).

Conflicts of Interest: The authors declare no conflicts of interest.

References

1.

Kulakowski, J.; d’Humières, B. Chip-size spectrometers drive spectroscopy towards consumer and medical applications. In
Proceedings of the Photonic Instrumentation Engineering VIII, Online, 6–12 March 2021; p. 116931A. https://doi.org/10.1117/12
.2591048.

2. Wolffenbuttel, R. State-of-the-art in integrated optical microspectrometers.

IEEE Trans. Instrum. Meas. 2004, 53, 197–202.

3.

4.

5.

6.

https://doi.org/10.1109/TIM.2004.831484.
Goldman, D.; White, P.; Anheier, N. Miniaturized spectrometer employing planar waveguides and grating couplers for chemical
analysis. Appl. Opt. 1990, 29, 4583–4589. https://doi.org/10.1364/AO.29.004583.
Yang, Z.; Albrow-Owen, T.; Cai, W.; Hasan, T. Miniaturization of optical spectrometers. Science 2021, 371, eabe0722. https:
//doi.org/10.1126/science.abe0722.
Li, A.; Yao, C.; Xia, J.; Wang, H.; Cheng, Q.; Penty, R.; Fainman, Y.; Pan, S. Advances in cost-effective integrated spectrometers.
Light Sci. Appl. 2022, 11, 174. https://doi.org/10.1038/s41377-022-00844-w.
Qiu, Y.; Zhou, X.; Tang, X.; Hao, Q.; Chen, M. Micro spectrometers based on materials nanoarchitectonics. Materials 2023, 16, 2253.
https://doi.org/10.3390/ma16062253.

7. Wang, J.; Zheng, B.; Wang, X. Strategies for high performance and scalable on-chip spectrometers.

J. Phys. Photonics 2020,

8.

3, 012006. https://doi.org/10.1088/2515-7647/ab916a.
Jones, R. Phenomenological description of the response and detecting ability of radiation detectors. Proc. IRE 1959, 47, 1495–1502.
https://doi.org/10.1109/JRPROC.1959.287047.
Liu, J. Photonic Devices; Cambridge University Press: Cambridge, UK, 2005.

9.
10. Czerny, M.; Turner, A. Über den Astigmatismus bei Spiegelspektrometern. Z. Für Phys. 1930, 61, 792–797. https://doi.org/10.1

007/BF01397321.

Fastie, W. A Small Plane Grating Monochromator. J. Opt. Soc. Am. 1952, 42, 641–647. https://doi.org/10.1364/JOSA.42.000641.

11. Ebert, H. Zwei Formen von Spectrographen. Ann. Der Phys. 1889, 274, 489–493. https://doi.org/10.1002/andp.18892741113.
12.
13. Rowland, H. On concave gratings for optical purposes. Philos. Mag. Ser. 5 1883, 16, 197–210.
14. Namioka, T., Diffraction gratings. In Vacuum Ultraviolet Spectroscopy; Academic Press: Cambridge, MA, USA, 2000; pp. 347–377.
15. Katsunari, O.; Kenzo, I. Fabrication of silicon reflection-type arrayed-waveguide gratings with distributed Bragg reflectors. Opt.

Lett. 2013, 38, 3530–3533.

16. Pathak, S.; Dumon, P.; Van Thourhout, D.; Bogaerts, W. Comparison of AWGs and Echelle Gratings for Wavelength Division
Multiplexing on Silicon-on-Insulator. IEEE Photonics J. 2014, 6, 4900109. https://doi.org/10.1109/JPHOT.2014.2361658.

17. Carmo, J.; Rocha, R.; Bartek, M.; de Graaf, G.; Wolffenbuttel, R.; Correia, J. A review of visible-range Fabry-Perot microspectrome-

ters in silicon for the industry. Opt. Laser Technol. 2012, 44, 2312–2320. https://doi.org/10.1016/j.optlastec.2012.01.026.

18. Emadi, A.; Wu, H.; de Graaf, G.; Wolffenbuttel, R. Design and implementation of a sub-nm resolution microspectrometer based

on a Linear-Variable Optical Filter. Opt. Express 2012, 20, 489–507. https://doi.org/10.1364/OE.20.000489.

19. Liapis, A.; Gao, B.; Siddiqui, M.; Shi, Z.; Boyd, R. On-chip spectroscopy with thermally tuned high-Q photonic crystal cavities.

20.

Appl. Phys. Lett. 2016, 108, 021105. https://doi.org/10.1063/1.4939986.
Sharma, N.; Kumar, G.; Rakesh, V.; Mote, G.; Gupta, S. Reconstructive spectrometer using a photonic crystal cavity. Opt. Express
2021, 29, 26645–26657. https://doi.org/10.1364/OE.435672.

21. Zheng, S.; Cai, H.; Gu, Y.; Chin, L.; Liu, A. High-resolution On-chip Spectrometer with a Tunable Micro-ring Resonator Filter. In
Proceedings of the Conference on Lasers and Electro-Optics, OSA Technical Digest (Online), San Jose, CA, USA, 5–10 June 2016;
Optica Publishing Group: Washington, DC, USA, 2016. https://doi.org/10.1364/CLEO_AT.2016.AM1J.2.

22. Zheng, S.; Cai, H.; Song, J.; Zou, J.; Liu, P.; Lin, Z.; Kwong, D.; Liu, A. A Single-Chip Integrated Spectrometer via Tunable

Microring Resonator Array. IEEE Photonics J. 2019, 11, 6602809.

23. Chen, X.; Gan, X.; Zhu, Y.; Zhang, J. On-chip micro-ring resonator array spectrum detection system based on convex optimization

algorithm. Nanophotonics 2023, 12, 715–724.

24. Zhu, H.; Zheng, S.; Zou, J.; Cai, H.; Li, Z.; Liu, A. A High-resolution Integrated Spectrometer based on cascaded a ring resonator
and an AWG. In Proceedings of the Conference on Lasers and Electro-Optics, OSA Technical Digest (Online), San Jose, CA,
USA,10–15 May 2020; Optica Publishing Group,Washington, DC, USA, 2020. https://doi.org/10.1364/CLEO_AT.2020.JTu2G.32.
25. Zhang, Z.; Wang, Y.; Wang, J.; Yi, D.; Chan, D.; Yuan, W.; Tsang, H. Integrated scanning spectrometer with a tunable micro-ring

resonator and an arrayed waveguide grating. Photonics Res. 2022, 10, A74–A81.

26. Horie, Y.; Arbabi, A.; Han, S.; Faraon, A. High resolution on-chip optical filter array based on double subwavelength grating

reflectors. Opt. Express 2015, 23, 29848–29854.

27. Alshamrani, N.; Grieco, A.; Hong, B.; Fainman, Y. Miniaturized integrated spectrometer using a silicon ring-grating design. Opt.

Express 2021, 29, 15279–15287.

<!-- page: 21 -->

Sensors 2024, 24, 6715

21 of 25

28. Bogaerts, W.; Pathak, S.; Ruocco, A.; Dwivedi, S. Silicon photonics non-resonant wavelength filters: Comparison between AWGs,
echelle gratings, and cascaded Mach-Zehnder filters. In Proceedings Volume 9365, Integrated Optics: Devices, Materials, and
Technologies XIX, San Francisco, CA, USA, 7–12 February 2015. https://doi.org/10.1117/12.2082785.

29. Bates, J. Fourier transform spectroscopy. Comput. Math. Appl. 1978, 4, 73–84.
30.

Fellgett, P. Theory of Infrared Sensitivities and Its Application to Investigations of Stellar Radiation in the Near Infrared. Ph.D.
Thesis, Cambridge University, UK, 1951.

31. Connes, J.; Connes, P. Near-Infrared Planetary Spectra by Fourier Spectroscopy. I. Instruments and Results. J. Opt. Soc. Am. 1966,

56, 896–910.

32. Zhang, L.; Chen, J.; Ma, C.; Li, W.; Qi, Z.; Xue, N. Research Progress on On-Chip Fourier Transform Spectrometer. Laser Photonics

33.

34.

Rev. 2021, 15, 2100016.
le Coarer, E.; Blaize, S.; Benech, P.; Stefanon, I.; Morand, A.; Lérondel, G.; Leblond, G.; Kern, P.; Fedeli, J.; Royer, P. Wavelength-
scale stationary-wave integrated Fourier-transform spectrometry. Nat. Photon 2007, 1, 473–478.
le Coarer, E.; Venancio, L.; Kern, P.; Ferrand, J.; Puget, P.; Ayraud, M.; Bonneville, C.; Demonte, B.; Morand, A.; Boussey, J.; et al.
SWIFTS: On-chip very high spectral resolution spectrometer. In Proceedings Volume 10565, International Conference on Space
Optics—ICSO 2010, Rhodes Island, Greece, 4–8 October 2010. https://doi.org/10.1117/12.2309259.

35. Cavalier, P.; Villégier, J.; Feautrier, P.; Constancias, C.; Morand, A. Light interference detection on-chip by integrated SNSPD

counters. AIP Adv. 2011, 1, 042120.

36. Pohl, D.; Reig Escalé, M.; Madi, M.; Kaufmann, F.; Brotzer, P.; Sergeyev, A.; Guldimann, B.; Giaccari, P.; Alberti, E.; Meier, U.; et al.

An integrated broadband spectrometer on thin-film lithium niobate. Nat. Photonics 2019, 14, 24–29.

37. Heidari, E.; Xu, X.; Chung, C.; Chen, R. On-chip Fourier transform spectrometer on silicon-on-sapphire. Opt. Lett. 2019,

44, 2883–2886.

38. Zheng, S.; Zou, J.; Cai, H.; Song, J.; Chin, L.; Liu, P.; Lin, Z.; Kwong, D.; Liu, A. Microring resonator-assisted Fourier transform

spectrometer with enhanced resolution and large bandwidth in single chip solution. Nat. Commun. 2019, 10, 2349.

39. Xu, H.; Qin, Y.; Hu, G.; Tsang, H.K. Scalable integrated two-dimensional Fourier-transform spectrometry. Nat. Commun. 2024,

15, 436. https://doi.org/10.1038/s41467-023-44518-y.

40. Li, A.; Wu, Y.; Wang, C.; Bao, F.; Yang, Z.; Pan, S. An inversely designed integrated spectrometer with reconfigurable performance

and ultra-low power consumption. Opto-Electron. Adv. 2024, 7, 240099-1.

41. Wang, Z.; Yu, Z. Spectral analysis based on compressive sensing in nanophotonic structures. Opt. Express 2014, 22, 25608–25614.
42. Cao, H. Perspective on speckle spectrometers. J. Opt. 2017, 19, 060402.
43. Wan, Y.; Fan, X.; He, Z. Review on Speckle-Based Spectrum Analyzer. Photonic Sens. 2021, 11, 187–202.
44. Cao, H.; Eliezer, Y. Harnessing disorder for photonic device applications. Appl. Phys. Rev. 2022, 9, 011309.
45. Boschetti, A.; Pattelli, L.; Torre, R.; Wiersma, D. Perspectives and recent advances in super-resolution spectroscopy: Stochastic

and disordered-based approaches. Appl. Phys. Lett. 2022, 120, 250502.

46. Bao, J.; Bawendi, M. A colloidal quantum dot spectrometer. Nature 2015, 523, 67–70.
47. Wang, Z.; Yi, S.; Chen, A.; Zhou, M.; Luk, T.S.; James, A.; Nogan, J.; Ross, W.; Joe, G.; Shahsafi, A.; Wang, K.X.; et al. Single-shot

on-chip spectral sensors based on photonic crystal slabs. Nat. Commun. 2019, 10, 1020.

48. Liu, Q.; Xuan, Z.; Wang, Z.; Zhao, X.; Yin, Z.; Li, C.; Chen, G.; Wang, S.; Lu, W. Low-cost micro-spectrometer based on a

49.

nano-imprint and spectral-feature reconstruction algorithm. Opt. Lett. 2022, 47, 2923–2926.
Sun, C.; Chen, Z.; Ye, Y.; Weng, Y.; Lei, K.; Ma, H.; Wei, M.; Zhong, C.; Lin, H.; Li, L. Integrated Microring Spectrometer with
In-Hardware Compressed Sensing to Break the Resolution-Bandwidth Limit for General Continuous Spectrum Analysis. Laser
Photonics Rev. 2023, 17, 2300291.

50. Kabanikhin, S. Definitions and examples of inverse and ill-posed problems. J. Inverse Ill-Posed Probl. 2008, 16, 317–357.
51. Brady, D.; Gehm, M.; Pitsianis, N.; Sun, X. Compressive sampling strategies for integrated microspectrometers. In Proceedings of

the SPIE Proceedings, Orlando, FL, USA, 17–21 April 2006. https://doi.org/10.1117/12.666124.

52. Zhao, J.; Lakatos-Tóth, M.; Westerham, M.; Zhang, Z.; Moskoff, A.; Ren, F. OpenICS: Open image compressive sensing toolbox

and benchmark. Softw. Impacts 2021, 9, 100081.

53. Candès, E.; Romberg, J. Sparsity and incoherence in compressive sampling. Inverse Probl. 2007, 23, 969.
54. Mondal, A.; Debnath, K. Design of Resolution-Tunable Neural Network-Based Integrated Reconstructive Spectrometer. Sens. J.

2022, 22, 2630–2636.

55. Redding, B.; Cao, H. Using a multimode fiber as a high-resolution, low-loss spectrometer. Opt. Lett. 2012, 37, 3384–3386.
56. Meng, J.; Cadusch, J.; Crozier, K. Detector-Only Spectrometer Based on Structurally Colored Silicon Nanowires and a Reconstruc-

tion Algorithm. Nano Lett. 2019, 20, 320–328.

57. Yang, Z.; Albrow-Owen, T.; Cui, H.; Alexander-Webber, J.; Gu, F.; Wang, X.; Wu, T.; Zhuge, M.; Williams, C.; Wang, P.; et al.

Single-nanowire spectrometers. Science 2019, 365, 1017–1020.

58. Yuan, S.; Naveh, D.; Watanabe, K.; Taniguchi, T.; Xia, F. A wavelength-scale black phosphorus spectrometer. Nat. Photonics 2021,

15, 601–607.

59. Guo, L.; Sun, H.; Wang, M.; Wang, M.; Min, L.; Cao, F.; Tian, W.; Li, L. A Single-Dot Perovskite Spectrometer. Adv. Mater. 2022, 34,

2200221.

<!-- page: 22 -->

Sensors 2024, 24, 6715

22 of 25

60. Kong, L.; Zhao, Q.; Wang, H.; Guo, J.; Lu, H.; Hao, H.; Guo, S.; Tu, X.; Zhang, L.; Jia, X.; et al. Single-Detector Spectrometer Using

a Superconducting Nanowire. Nano Lett. 2021, 21, 9625–9632.

61. Zhang, Z.; Huang, B.; Zhang, Z.; Chen, H. On-Chip Reconstructive Spectrometer Based on Parallel Cascaded Micro-Ring

Resonators. Appl. Sci. 2024, 14, 4886. https://doi.org/10.3390/app14114886.

62. Yoon, H.; Fernandez, H.; Nigmatulin, F.; Cai, W.; Yang, Z.; Cui, H.; Ahmed, F.; Cui, X.; Uddin, M.G.; Minot, E.D.; et al.

Miniaturized spectrometers with a tunable van der Waals junction. Science 2022, 378, 296–299.

63. Deng, D.; Zheng, Z.; Li, J.; Zhou, R.; Chen, X.; Zhang, D.; Lu, Y.; Wang, C.; You, C.; Li, S.; et al. Electrically tunable two-dimensional

heterojunctions for miniaturized near-infrared spectrometers. Nat. Commun. 2022, 13, 4627.

64. Oliver, J.; Lee, W.; Park, S.; Lee, H. Improving resolution of miniature spectrometers by exploiting sparse nature of signals. Opt.

Express 2012, 20, 2613–2625.

65. Oliver, J.; Lee, W.; Lee, H. Filters with random transmittance for improving resolution in filter-array-based spectrometers. Opt.

Express 2013, 21, 3969–3989.

66. Zhang, Y.; Guo, X.; Albrow-Owen, T.; Zhao, Z.; Zhao, Y.; Hasan, T.; Yang, Z.; Su, Y. Miniaturized Computational Photonic

Molecule Spectrometer. arXiv 2023, arXiv:2308.07764.

67. Xu, H.; Qin, Y.; Hu, G.; Tsang, H.K. Breaking the resolution-bandwidth limit of chip-scale spectrometry by harnessing a

dispersion-engineered photonic molecule. Light Sci. Appl. 2023, 12, 64.

68. Yao, C.; Chen, M.; Yan, T.; Ming, L.; Cheng, Q.; Penty, R. Broadband picometer-scale resolution on-chip spectrometer with

reconfigurable photonics. Light Sci. Appl. 2023, 12, 156.

69. Yao, C.; Xu, K.; Zhang, W.; Chen, M.; Cheng, Q.; Penty, R. Integrated reconstructive spectrometer with programmable photonic

circuits. Nat. Commun. 2023, 14, 6376.

70. Kwak, Y.; Park, S.; Ku, Z.; Urbas, A.; Kim, Y.L. A pearl spectrometer. Nano Lett. 2020, 21, 921–930.
71. Guan, Q.; Lim, Z.; Sun, H.; Chew, J.X.Y.; Zhou, G. Review of Miniaturized Computational Spectrometers. Sensors 2023, 23, 8768.
72. Li, A.; Fainman, Y. Integrated Silicon Fourier Transform Spectrometer with Broad Bandwidth and Ultra-High Resolution. Laser

Photonics Rev. 2021, 15, 2000358.

73. Li, A.; Davis, J.; Grieco, A.; Alshamrani, N.; Fainman, Y. Fabrication-tolerant Fourier transform spectrometer on silicon with

74.

broad bandwidth and high resolution. Photonics Res. 2020, 8, 219.
Souza, M.; Grieco, A.; Frateschi, N.; Fainman, Y. Fourier transform spectrometer on silicon with thermo-optic non-linearity and
dispersion correction. Nat. Commun. 2018, 9, 665.

75. Li, A.; Fainman, Y. On-chip spectrometers using stratified waveguide filters. Nat. Commun. 2021, 12, 2704.
76. Micó, G.; Gargallo, B.; Pastor, D.; Muñoz, P. Integrated Optic Sensing Spectrometer: Concept and Design. Sensors 2019, 19, 1018.
Soref, R.; De Leonardis, F.; Passaro, V.; Fainman, Y. On-Chip Digital Fourier-Transform Spectrometer Using a Thermo-Optical
77.
Michelson Grating Interferometer. J. Light. Technol. 2018, 36, 5160–5167.
Smit, M.; Leijtens, X.; Ambrosius, H.; Bente, E.; van der Tol, J.; Smalbrugge, B.; de Vries, T.; Geluk, E.J.; Bolk, J.; van Veldhoven, R.’
et al. An introduction to InP-based generic integration technology. Semicond. Sci. Technol. 2014, 29, 083001.

78.

79. Cheng, R.; Zou, C.; Guo, X.; Wang, S.; Han, X.; Tang, H.X. Broadband on-chip single-photon spectrometer. Nat. Commun. 2019,

10, 4104.

80. Rahim, A.; Ryckeboer, E.; Subramanian, A.Z.; Clemmen, S.; Kuyken, B.; Dhakal, A.; Raza, A.; Hermans, A.; Muneeb, M.; Dhoore,
S.; et al. Expanding the Silicon Photonics Portfolio With Silicon Nitride Photonic Integrated Circuits. J. Light. Technol. 2017,
35, 639–649.

81. Ghorbani, H.; Tewari, R.; Rad, M.; Bernier, E.; Hall, T. Design and Simulation of a Si3N4 Sub-GHz Resolution Integrated
Micro-Spectrometer. In Proceedings of the 2019 International Conference on Numerical Simulation of Optoelectronic Devices
(NUSOD), Ottawa, ON, Canada , 8–12 July 2019. https://doi.org/10.1109/NUSOD.2019.8806837.

82. Hasan, M.; Hasan, G.; Ghorbani, H.; Rad, M.; Liu, P.; Bernier, E.; Hall, T. Broadband high-resolution integrated spectrometer

architecture & data processing method (Version 1). arXiv 2023, arXiv.2301.06653. https://doi.org/10.48550/arXiv.2301.06653.

83. Nie, X.; Ryckeboer, E.; Roelkens, G.; Baets, R. CMOS-compatible broadband co-propagative stationary Fourier transform

84.

spectrometer integrated on a silicon nitride photonics platform. Opt. Express 2017, 25, A409–A418.
Subramanian, A.; Ryckeboer, E.; Dhakal, A.; Peyskens, F.; Malik, A.; Kuyken, B.; Zhao, H.; Pathak, S.; Ruocco, A.; De Groote, A.;
et al. Silicon and silicon nitride photonic circuits for spectroscopic sensing on-a-chip. Photonics Res. 2015, 3, B47–B59.

85. Kaur, P.; Boes, A.; Ren, G.; Nguyen, T.; Roelkens, G.; Mitchell, A. Hybrid and heterogeneous photonic integration. APL Photonics

2021, 6, 061102.

86. Wang, R.; Vasiliev, A.; Muneeb, M.; Malik, A.; Sprengel, S.; Boehm, G.; Amann, M.C.; Simonyte, I.; Vizbaras, A.; Vizbaras, K.; et al.
III-V-on-Silicon Photonic Integrated Circuits for Spectroscopic Sensing in the 2–4 µm Wavelength Range. Sensors 2017, 17, 1788.
87. Muneeb, M.; Vasiliev, A.; Ruocco, A.; Malik, A.; Chen, H.; Nedeljkovic, M.; Penades, J.; Cerutti, L.; Rodriguez, J.; Mashanovich, G.;

et al. III-V-on-silicon integrated micro-spectrometer for the 3 µm wavelength range. Opt. Express 2016, 24, 9465.

88. Roelkens, G.; Dave, U.; Gassenq, A.; Hattasan, N.; Hu, C.; Kuyken, B.; Leo, F.; Malik, A.; Muneeb, M.; Ryckeboer, E.; et al.
Mid-IR heterogeneous silicon photonics. In Proceedings of the SPIE Proceedings, San Francisco, CA, USA, 1–6 February 2014.
https://doi.org/10.1117/12.2041226.

89. Mohr, J.; Anderer, B.; Ehrfeld, W. Fabrication of a planar grating spectrograph by deep-etch lithography with synchrotron

radiation. Sens. Actuators A 1991, 25, 571–575.

<!-- page: 23 -->

Sensors 2024, 24, 6715

23 of 25

90. Armin, A.; Jansen-van Vuuren, R.; Kopidakis, N.; Burn, P.; Meredith, P. Narrowband light detection via internal quantum

efficiency manipulation of organic photodiodes. Nat. Commun. 2015, 6, 6343.

91. Xing, S.; Nikolis, V.; Kublitski, J.; Guo, E.; Jia, X.; Wang, Y.; Spoltore, D.; Vandewal, K.; Kleemann, H.; Benduhn, J.; et. al
Miniaturized VIS-NIR Spectrometers Based on Narrowband and Tunable Transmission Cavity Organic Photodetectors with
Ultrahigh Specific Detectivity above 1014 Jones. Adv. Mater. 2021, 33, 2102967.

92. Wang, Y.; Kublitski, J.; Xing, S.; Dollinger, F.; Spoltore, D.; Benduhn, J.; Leo, K. Narrowband organic photodetectors–towards

miniaturized, spectroscopic sensing. Mater. Horizons 2022, 9, 220–251.

93. Li, T.; Hu, G.; Tao, L.; Jiang, J.; Xin, J.; Li, Y.; Ma, W.; Shen, L.; Fang, Y.; Lin, Y. Sensitive photodetection below silicon bandgap

using quinoid-capped organic semiconductors. Sci. Adv. 2023, 9, eadf6152.
Fan, K.; Averitt, R.; Padilla, W. Active and tunable nanophotonic metamaterials. Nanophotonics 2022, 11, 3769–3803.

94.
95. Li, Y.; Jiang, X.; Chen, Y.; Wang, Y.; Wu, Y.; Yu, D.; Wang, K.; Bai, S.; Xiao, S.; Song, Q. A platform for integrated spectrometers

based on solution-processable semiconductors. Light Sci. Appl. 2023, 12, 184.

96. Khan, S.; Khan, A.; Azadmanjiri, J.; Kumar, R.; Dˇekanovský, L.; Sofer, Z.; Numan, A. 2D Heterostructures for Highly Efficient
Photodetectors: From Advanced Synthesis to Characterizations, Mechanisms, and Device Applications. Adv. Photonics Res. 2022,
3, 2100342.

97. Chaves, A.; Azadani, J.; Alsalman, H.; da Costa, D.R.; Frisenda, R.; Chaves, A.J.; Song, S.H.; Kim, Y.D.; He, D.; Zhou, J.; et al.

98.

Bandgap engineering of two-dimensional semiconductor materials. NPJ 2D Mater. Appl. 2020, 4, 29.
Shabbir, H.; Wojnicki, M. Recent Progress of Non-Cadmium and Organic Quantum Dots for Optoelectronic Applications with a
Focus on Photodetector Devices. Electronics 2023, 12, 1327.

99. Liu, H.; Gao, M.; McCaffrey, J.; Wasilewski, Z.; Fafard, S. Quantum dot infrared photodetectors. Appl. Phys. Lett. 2001, 78, 79–81.
100. Keuleyan, S.; Lhuillier, E.; Brajuskovic, V.; Guyot-Sionnest, P. Mid-infrared HgTe colloidal quantum dot photodetectors. Nat.

Photonics 2011, 5, 489–493.

101. Grotevent, M.; Yakunin, S.; Bachmann, D.; Romero, C.; Vázquez de Aldana, J.; Madi, M.; Calame, M.; Kovalenko, M.; Shorubalko,

I. Integrated photodetectors for compact Fourier-transform waveguide spectrometers. Nat. Photonics 2023, 17, 59–64.

102. Li, H.; Bian, L.; Gu, K.; Fu, H.; Yang, G.; Zhong, H.; Zhang, J. A Near-Infrared Miniature Quantum Dot Spectrometer. Adv. Opt.

Mater. 2021, 9, 2100376.

103. Wen, C.; Zhao, X.; Mu, G.; Chen, M.; Tang, X. Simulation and Design of HgSe Colloidal Quantum-Dot Microspectrometers.

Coatings 2022, 12, 888.

104. Shrestha, V.; Craig, B.; Meng, J.; Bullock, J.; Javey, A.; Crozier, K.B. Mid- to long-wave infrared computational spectroscopy with a

graphene metasurface modulator. Sci. Rep. 2020, 10, 5377.

105. Pham, P.; Mai, T.; Do, H.; Ponnusamy, V.; Chuang, F. Integrated Graphene Heterostructures in Optical Sensing. Micromachines

2023, 14, 1060.

106. Bhimanapati, G.; Lin, Z.; Meunier, V.; Jung, Y.; Cha, J.; Das, S.; Xiao, D.; Son, Y.; Strano, M.; Cooper, V.; et al. Recent Advances in

Two-Dimensional Materials beyond Graphene. ACS Nano 2015, 9, 11509–11539.

107. Luque-González, J.; Sánchez-Postigo, A.; Hadij-ElHouati, A.; Ortega-Mo ˜nux, A.; Wangüemert-Pérez, J.; Schmid, J.; Cheben, P.;
Molina-Fernández, I.; Halir, R. A review of silicon subwavelength gratings: Building break-through devices with anisotropic
metamaterials. Nanophotonics 2021, 10, 2765–2797.

108. Park, Y.; Kim, U.; Lee, S.; Kim, H.; Kim, J.; Ma, H.; Son, H.; Yoon, Y.Z.; Lee, J-S.; Park, M.; et al. On-chip Raman spectrometers

using narrow band filter array combined with CMOS image sensors. Sens. Actuators B Chem. 2023, 381, 133442.

109. Chang, C.; Lee, H. On the estimation of target spectrum for filter-array based spectrometers. Opt. Express 2008, 16, 1056.
110. Keuleyan, S.; Lhuillier, E.; Guyot-Sionnest, P. Synthesis of Colloidal HgTe Quantum Dots for Narrow Mid-IR Emission and

Detection. J. Am. Chem. Soc. 2011, 133, 16422–16424.

111. Gong, X.; Tong, M.; Xia, Y.; Cai, W.; Moon, J.; Cao, Y.; Yu, G.; Shieh, C.; Nilsson, B.; Heeger, A. High-Detectivity Polymer

Photodetectors with Spectral Response from 300 nm to 1450 nm. Science 2009, 325, 1665–1667.

112. Saracco, E.; Bouthinon, B.; Verilhac, J.; Celle, C.; Chevalier, N.; Mariolle, D.; Dhez, O.; Simonato, J. Work Function Tuning for
High-Performance Solution-Processed Organic Photodetectors with Inverted Structure. Adv. Mater. 2013, 25, 6534–6538.
113. Guo, F.; Xiao, Z.; Huang, J. Fullerene Photodetectors with a Linear Dynamic Range of 90 dB Enabled by a Cross-Linkable Buffer

Layer. Adv. Opt. Mater. 2013, 1, 289–294.

114. Armin, A.; Hambsch, M.; Kim, I.; Burn, P.; Meredith, P.; Namdas, E. Thick junction broadband organic photodiodes. Laser

Photonics Rev. 2014, 8, 924–932.

115. Pierre, A.; Deckman, I.; Lechêne, P.; Arias, A. High Detectivity All-Printed Organic Photodiodes. Adv. Mater. 2015, 27, 6411–6417.
116. Zhou, X.; Yang, D.; Ma, D. Extremely Low Dark Current, High Responsivity, All-Polymer Photodetectors with Spectral Response

from 300 nm to 1000 nm. Adv. Opt. Mater. 2015, 3, 1570–1576.

117. Zhang, H.; Jenatsch, S.; De Jonghe, J.; Nüesch, F.; Steim, R.; Véron, A.; Hany, R. Transparent Organic Photodetector using a

Near-Infrared Absorbing Cyanine Dye. Sci. Rep. 2015, 5, 1.

118. Kielar, M.; Dhez, O.; Pecastaings, G.; Curutchet, A.; Hirsch, L. Long-Term Stable Organic Photodetectors with Ultra Low Dark

Currents for High Detectivity Applications. Sci. Rep. 2016, 6, 1.

119. Shen, L.; Fang, Y.; Wei, H.; Yuan, Y.; Huang, J. A Highly Sensitive Narrowband Nanocomposite Photodetector with Gain. Adv.

Mater. 2016, 28, 2043–2048.

<!-- page: 24 -->

Sensors 2024, 24, 6715

24 of 25

120. Wang, W.; Zhang, F.; Du, M.; Li, L.; Zhang, M.; Wang, K.; Wang, Y.; Hu, B.; Fang, Y.; Huang, J. Highly Narrowband Photomultipli-

cation Type Organic Photodetectors. Nano Lett. 2017, 17, 1995–2002.

121. Tang, Z.; Ma, Z.; Sánchez-Díaz, A.; Ullbrich, S.; Liu, Y.; Siegmund, B.; Mischok, A.; Leo, K.; Campoy-Quiles, M.; Li, W.; et al.

Polymer:Fullerene Bimolecular Crystals for Near-Infrared Spectroscopic Photodetectors. Adv. Mater. 2017, 29, 1702184.

122. Siegmund, B.; Mischok, A.; Benduhn, J.; Zeika, O.; Ullbrich, S.; Nehm, F.; Böhm, M.; Spoltore, D.; Fröb, H.; Körner, C.; et al.
Organic narrowband near-infrared photodetectors based on intermolecular charge-transfer absorption. Nat. Commun. 2017, 8,
15421.

123. Wei, Y.; Ren, Z.; Zhang, A.; Mao, P.; Li, H.; Zhong, X.; Li, W.; Yang, S.; Wang, J. Hybrid Organic/PbS Quantum Dot Bilayer

Photodetector with Low Dark Current and High Detectivity. Adv. Funct. Mater. 2018, 28, 1706690.

124. Xiao, L.; Chen, S.; Chen, X.; Peng, X.; Cao, Y.; Zhu, X. High-detectivity panchromatic photodetectors for the near infrared region

based on a dimeric porphyrin small molecule. J. Mater. Chem. C 2018, 6, 3341–3345.

125. Wang, W.; Du, M.; Zhang, M.; Miao, J.; Fang, Y.; Zhang, F. Organic Photodetectors with Gain and Broadband/Narrowband

Response under Top/Bottom Illumination Conditions. Adv. Opt. Mater. 2018, 6, 1800249.

126. Zhang, X.; Zheng, E.; Esopi, M.; Cai, C.; Yu, Q. Flexible Narrowband Ultraviolet Photodetectors with Photomultiplication Based
on Wide Band Gap Conjugated Polymer and Inorganic Nanoparticles. ACS Appl. Mater. Interfaces 2018, 10, 24064–24074.
127. Zhong, Z.; Li, K.; Zhang, J.; Ying, L.; Xie, R.; Yu, G.; Huang, F.; Cao, Y. High-Performance All-Polymer Photodetectors via a Thick

Photoactive Layer Strategy. ACS Appl. Mater. Interfaces 2019, 11, 14208–14214.

128. Liess, A.; Arjona-Esteban, A.; Kudzus, A.; Albert, J.; Krause, A.; Lv, A.; Stolte, M.; Meerholz, K.; Würthner, F. Ultranarrow
Bandwidth Organic Photodiodes by Exchange Narrowing in Merocyanine H- and J-Aggregate Excitonic Systems. Adv. Funct.
Mater. 2018, 29, 1805058.

129. Wang, J.; Ullbrich, S.; Hou, J.; Spoltore, D.; Wang, Q.; Ma, Z.; Tang, Z.; Vandewal, K. Organic Cavity Photodetectors Based on

Nanometer-Thick Active Layers for Tunable Monochromatic Spectral Response. ACS Photonics 2019, 6, 1393–1399.

130. Kaiser, C.; Schellhammer, K.; Benduhn, J.; Siegmund, B.; Tropiano, M.; Kublitski, J.; Spoltore, D.; Panhans, M.; Zeika, O.; Ortmann,
F.; et al. Manipulating the Charge Transfer Absorption for Narrowband Light Detection in the Near-Infrared. Chem. Mater. 2019,
31, 9325–9330.

131. Lee, C.; Estrada, R.; Li, Y.; Biring, S.; Amin, N.; Li, M.; Liu, S.; Wong, K. Vacuum-Processed Small Molecule Organic Photodetectors

with Low Dark Current Density and Strong Response to Near-Infrared Wavelength. Adv. Opt. Mater. 2020, 8, 2000519.

132. Xing, S.; Wang, X.; Guo, E.; Kleemann, H.; Leo, K. Organic Thin-Film Red-Light Photodiodes with Tunable Spectral Response Via

Selective Exciton Activation. ACS Appl. Mater. Interfaces 2020, 12, 13061–13067.

133. Xie, B.; Xie, R.; Zhang, K.; Yin, Q.; Hu, Z.; Yu, G.; Huang, F.; Cao, Y. Self-filtering narrowband high performance organic

photodetectors enabled by manipulating localized Frenkel exciton dissociation. Nat. Commun. 2020, 11, 2871.

134. Lan, Z.; Lau, Y.; Wang, Y.; Xiao, Z.; Ding, L.; Luo, D.; Zhu, F. Filter-Free Band-Selective Organic Photodetectors. Adv. Opt. Mater.

2020, 8, 2001388.

135. Wang, Y.; Siegmund, B.; Tang, Z.; Ma, Z.; Kublitski, J.; Xing, S.; Nikolis, V.; Ullbrich, S.; Li, Y.; Benduhn, J.; et al. Stacked

Dual-Wavelength Near-Infrared Organic Photodetectors. Adv. Opt. Mater. 2020, 9, 2001784.

136. Huang, Z.; Zhong, Z.; Peng, F.; Ying, L.; Yu, G.; Huang, F.; Cao, Y. Copper Thiocyanate as an Anode Interfacial Layer for Efficient

Near-Infrared Organic Photodetector. ACS Appl. Mater. Interfaces 2020, 13, 1027–1034.

137. Liu, M.; Wang, J.; Zhao, Z.; Yang, K.; Durand, P.; Ceugniet, F.; Ulrich, G.; Niu, L.; Ma, Y.; Leclerc, N.; et al. Ultra-Narrow-Band
NIR Photomultiplication Organic Photodetectors Based on Charge Injection Narrowing. J. Phys. Chem. Lett. 2021, 12, 2937–2943.
138. Yang, J.; Huang, J.; Li, R.; Li, H.; Sun, B.; Lin, Q.; Wang, M.; Ma, Z.; Vandewal, K.; Tang, Z. Cavity-Enhanced Near-Infrared
Organic Photodetectors Based on a Conjugated Polymer Containing [1,2,5]Selenadiazolo[3,4-c]Pyridine. Chem. Mater. 2021,
33, 5147–5155.

139. Kublitski, J.; Fischer, A.; Xing, S.; Baisinger, L.; Bittrich, E.; Spoltore, D.; Benduhn, J.; Vandewal, K.; Leo, K. Enhancing sub-bandgap
external quantum efficiency by photomultiplication for narrowband organic near-infrared photodetectors. Nat. Commun. 2021,
12, 4259.

140. Deng, Z.; Jeong, K.; Guyot-Sionnest, P. Colloidal Quantum Dots Intraband Photodetectors. ACS Nano 2014, 8, 11707–11714.
141. Kim, J.; Kwon, S.; Kang, Y.; Kim, Y.; Lee, M.; Han, K.; Facchetti, A.; Kim, M.; Park, S. A skin-like two-dimensionally pixelized

full-color quantum dot photodetector. Sci. Adv. 2019, 5, eaax8801.

142. Ramiro, I.; Özdemir, O.; Christodoulou, S.; Gupta, S.; Dalmases, M.; Torre, I.; Konstantatos, G. Mid- and Long-Wave Infrared

Optoelectronics via Intraband Transitions in PbS Colloidal Quantum Dots. Nano Lett. 2020, 20, 1003–1008.

143. Jimenez, J.; Fonseca, L.; Brady, D.; Leburton, J.; Wohlert, D.; Cheng, K. The quantum dot spectrometer. Appl. Phys. Lett. 1997,

71, 3558–3560.

144. Zhu, X.; Bian, L.; Fu, H.; Wang, L.; Zou, B.; Dai, Q.; Zhang, J.; Zhong, H. Broadband perovskite quantum dot spectrometer beyond

human visual resolution. Light. Sci. Appl. 2020, 9, 73.

145. Zheng, B.; Wang, J.; Huang, T.; Su, X.; Shi, Y.; Wang, X. Single-detector black phosphorus monolithic spectrometer with high

spectral and temporal resolution. Appl. Phys. Lett. 2022, 120, 251102.

146. Zheng, J.; Xiao, Y.; Hu, M.; Zhao, Y.; Li, H.; You, L.; Feng, X.; Liu, F.; Cui, K.; Huang, Y.; et al. Photon counting reconstructive
spectrometer combining metasurfaces and superconducting nanowire single-photon detectors. Photonics Res. 2023, 11, 234–244.

<!-- page: 25 -->

Sensors 2024, 24, 6715

25 of 25

147. Cheben, P.; Schmid, J.; Delâge, A.; Densmore, A.; Janz, S.; Lamontagne, B.; Lapointe, J.; Post, E.; Waldron, P.; Xu, D. A high-
resolution silicon-on-insulator arrayed waveguide grating microspectrometer with sub-micrometer aperture waveguides. Opt.
Express 2007, 15, 2299–2306.

148. Xia, Z.; Asghar Eftekhar, A.; Soltani, M.; Momeni, B.; Li, Q.; Chamanzar, M.; Yegnanarayanan, S.; Adibi, A. High resolution

on-chip spectroscopy based on miniaturized microdonut resonators. Opt. Express 2011, 19, 12356–12364.

149. Zhang, L.; Zhang, M.; Chen, T.; Liu, D.; Hong, S.; Dai, D. Ultrahigh-resolution on-chip spectrometer with silicon photonic

resonators. Opto-Electron. Adv. 2022, 5, 210100.

150. Velasco, A.; Cheben, B.; Bock, P.; Delâge, A.; Schmid, J.; Lapointe, J.; Janz, S.; Calvo, M.; Xu, D.; Florja ´nczyk, M.; et al. High-
resolution Fourier-transform spectrometer chip with microphotonic silicon spiral waveguides. Opt. Lett. 2013, 38, 706–708.
151. Loridat, J.; Heidmann, S.; Thomas, F.; Ulliac, G.; Courjal, N.; Morand, A.; Martin, G. All Integrated Lithium Niobate Standing

Wave Fourier Transform Electro-Optic Spectrometer. J. Light. Technol. 2018, 36, 4900–4907.

152. Kang, X.; Li, J.; Yang, S.; Chen, H.; Chen, M. High-performance on-chip spectrometer based on micro-rings resonator.

In
Proceedings of the Proceedings Volume 11608, Optics Frontiers Online 2020: Micro and Nanophotonics (OFO-4 2020), Online ,
25–27 September 2020; p. 1160808.

153. Kita, D.; Miranda, B.; Favela, D.; Bono, D.; Michon, J.; Lin, H.; Gu, T.; Hu, J. High-performance and scalable on-chip digital

Fourier transform spectroscopy. Nat. Commun. 2018, 9, 4405.

154. Zheng, Z.; Zhu, S.; Chen, Y.; Chen, H.; Chen, J. Towards integrated mode-division demultiplexing spectrometer by deep learning.

Opto-Electron. Sci. 2022, 1, 220012.

155. Chen, C.; Li, X.; Yang, G.; Chen, X.; Liu, S.; Guo, Y.; Li, H. Computational hyperspectral devices based on quasi-random

metasurface supercells. Nanoscale 2023, 15, 8854–8862.

156. Brouckaert, J.; Bogaerts, W.; Dumon, P.; Van Thourhout, D.; Baets, R. Planar Concave Grating Demultiplexer Fabricated on a

Nanophotonic Silicon-on-Insulator Platform. J. Light. Technol. 2007, 25, 1269–1275.

157. Pottier, P.; Strain, M.; Packirisamy, M. Integrated Microspectrometer with Elliptical Bragg Mirror Enhanced Diffraction Grating

on Silicon on Insulator. ACS Photonics 2014, 1, 430–436.

158. Momeni, B.; Askari, M.; Hosseini, E.S.; Atabaki, A.; Adibi, A. An on-chip silicon grating spectrometer using a photonic crystal

reflector. J. Opt. 2010, 12, 035501.

159. Muneeb, M.; Chen, X.; Verheyen, P.; Lepage, G.; Pathak, S.; Ryckeboer, E.; Malik, A.; Kuyken, B.; Nedeljkovic, M.; Van Campenhout,
J.; et al. Demonstration of Silicon-on-insulator mid-infrared spectrometers operating at 3.8 µm. Opt. Express 2013, 21, 11659–11669.
160. Brouckaert, J.; Bogaerts, W.; Selvaraja, S.; Dumon, P.; Baets, R.; Van Thourhout, D. Planar Concave Grating Demultiplexer with

High Reflective Bragg Reflector Facets. IEEE Photonics Technol. Lett. 2008, 20, 309–311.

161. Tian, M.; Liu, B.; Lu, Z.; Wang, Y.; Zheng, Z.; Song, J.; Zhong, X.; Wang, F. Miniaturized on-chip spectrometer enabled by

electrochromic modulation. Light. Sci. Appl. 2024, 13, 278.

Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
