# 11 A colloidal quantum dot spectrometer

- PDF: `docs/refs/papers/11_bao_2015_colloidal_quantum_dot_spectrometer.pdf`
- Authors: Bao, Jie; Bawendi, Moungi G.
- Year: 2015
- Venue: Nature
- DOI: 10.1038/nature14576

<!-- page: 1 -->

LETTER

doi:10.1038/nature14576

A colloidal quantum dot spectrometer

Jie Bao1,2,3 & Moungi G. Bawendi2

Spectroscopy is carried out in almost every field of science, whenever
light interacts with matter1. Although sophisticated instruments with
impressive performance characteristics are available, much effort
continues to be invested in the development of miniaturized, cheap
and easy-to-use systems1–13. Current microspectrometer designs
mostly use interference filters2–5 and interferometric optics3 that
limit their photon efficiency, resolution and spectral range2,3. Here
we show that many of these limitations can be overcome by replacing
interferometric optics with a two-dimensional absorptive filter array
composed of colloidal quantum dots14–17. Instead of measuring dif-
ferent bands of a spectrum individually after introducing temporal
or spatial separations with gratings or interference-based narrow-
band filters, a colloidal quantum dot spectrometer measures a light
spectrum based on the wavelength multiplexing principle18: multiple
spectral bands are encoded and detected simultaneously with one
filter and one detector9–12, respectively, with the array format allow-
ing the process to be efficiently repeated many times using different
filters with different encoding so that sufficient information is
obtained to enable computational reconstruction of the target spec-
trum. We illustrate the performance of such a quantum dot micro-
spectrometer, made from 195 different types of quantum dots with
absorption features that cover a spectral range of 300 nanometres, by
measuring shifts in spectral peak positions as small as one nano-
metre. Given this performance, demonstrable avenues for further
improvement, the ease with which quantum dots can be processed
and integrated, and their numerous finely tuneable bandgaps that
cover a broad spectral range, we expect that quantum dot micro-
spectrometers will be useful in applications where minimizing size,
weight, cost and complexity of the spectrometer are critical.

Figure 1 illustrates different operating mechanisms that enable spec-
tral analysis. Conventionally, spectral analysis is achieved using dis-
persive optics such as gratings, which separate different light bands
before their intensity is measured. An alternative approach uses a set of
distinct, yet continuously tuneable, broadband absorptive filters and
reconstructs the target spectrum from the set of measured broadband
intensity distributions. In principle, this approach allows for a simpli-
fied and cheaper spectrometer design that is well suited to miniatur-
ization. But suitable broadband filters, with appropriate system
compatibility and photo-stability, have so far not been readily avail-
able. Here we show that colloidal quantum dots (CQDs), with their
continuously tuneable, size-dependent bandgaps, offer a practical
solution to the filter availability problem that has hindered the
development of microspectrometers that use broadband adsorptive
filters.

CQDs are semiconductor nanocrystals with radii smaller than the
bulk exciton Bohr radius, which leads to quantum confinement of
electronic charges, with decreasing crystal size strengthening confine-
ment and hence increasing the effective bandgap, and blue-shifting
both optical absorption and fluorescent emission. Research over the
past few decades has resulted in a vast library of CQDs. We can now
tune absorption spectra continuously and finely over wavelengths
ranging from deep ultraviolet to mid-infrared, simply by changing
the CQD’s size, shape and composition19. CQDs can also be printed

into very fine patterns20,21. They have superior photo-stability than do
dyes22,23. In addition, dyes achieve different absorption profiles by
altering their chemical compositions and structures, which leads to
them having different chemical properties24. In contrast, CQDs can
provide different bandgaps but still share similar chemical properties,
which simplifies synthesis and processing when a large number of
materials are involved. CQDs are thus ideal broadband filter materials
for use in wavelength multiplexing microspectrometers.

Figure 2a illustrates how a basic quantum dot spectrometer oper-
ates. The measurement of an incident-light spectrum by a quantum
dot spectrometer is based on the measurement of the total transmitted
intensity of the spectrum that passes through a given CQD filter. This
intensity measurement is repeated for each CQD filter, resulting in a
set of measured transmitted-light intensities. The original (incident)
light spectrum is computationally reconstructed on the basis of this set
of transmitted-light intensities. Spectral reconstruction is performed
using linear regression, by finding a spectrum (the reconstructed spec-
trum) that minimizes the sum of the squares of the differences between
the set of measured transmitted-light intensities and a set of numer-
ically computed intensities, which are the products of the recon-
structed incident-light spectrum and the transmission spectra that
are measured for each CQD filter, integrated with respect to wave-
length.

To illustrate the above method mathematically, consider an arbit-
rary incident-light spectrum W(l) (where l is the wavelength) that is
transmitted through a set of nF CQD filters, one at a time, resulting in
measured total transmitted-light intensities Ii, (where i 5 1, 2,…, nF is
the filter number). One data point is generated per filter:

Ii~ X

l

W(l)T i(l),

i~1,2,:::,nF

ð1Þ

where Ti(l) is the transmission spectrum of CQD filter i. Because Ti(l)
for each CQD filter is predetermined (by measuring it), the only
unknown is W(l), which is evaluated at nl discrete l values and so
corresponds to a set of nl variables. Although increasing nl for a given
spectral range may increase the spectral resolution, being able to solve
equation (1) limits nl to be at most equal to nF. In the ideal case,
nl 5 nF, which produces a set of linear equations with a unique solu-
tion; in practice, however, measurement errors yield inconsistencies
within the set of equations. Approximate solutions can nevertheless be
obtained using least-squares linear regression. In such a case, a given nF
no longer provides an equal number of accurately reconstructed spec-
tral data points and so nl , nF. The larger the error, the more filters are
required to accurately reconstruct each spectral data point.

The operation of a quantum dot spectrometer can be made more
efficient by measuring the set of intensities simultaneously with a
collection of light detectors, each of which is coupled to a designated
CQD filter (Fig. 2b). If the collection of light detectors is arranged into
a miniaturized, two-dimensional detector array such as a charge-
coupled device (CCD) array detector and the set of CQD filters is
integrated into a CQD filter array and coupled to the detector array,
then a quantum dot spectrometer can perform spectral measurements
in a snapshot fashion, without scanning or switching filters.

1Department of Electronic Engineering, Tsinghua University, Beijing, 100084, China. 2Department of Chemistry, Massachusetts Institute of Technology, Cambridge, Massachusetts 02139, USA.
3Department of Physics, California Institute of Technology, Pasadena, California 91125, USA.

G2015 Macmillan Publishers Limited. All rights reserved

2 J U L Y 2 0 1 5 | V O L 5 2 3 | N A T U R E | 6 7

<!-- page: 2 -->

RESEARCH LETTER

Dispersive optics,
gratings
Spatial separation

Dispersive optics,
narrowband filters

Spatial or temporal
separation

Broadband filters
Wavelength multiplexing

A spectrum
to be
analysed

Spectral readout

Spectral readout

Spectral reconstruction

Figure 1 | Comparison of spectrometer mechanisms. Using a grating-based
spectrometer (top path), different bands of a light spectrum are first separated.
Then the intensity of each band is measured individually. Using a narrowband-
filter-based spectrometer (middle path), only one band of a light spectrum
passes through one filter at a time, which results in the detection of the intensity
of one band. Different bands of a spectrum are detected with different filters.
These filters and detectors may be either spatially or temporally separated from
each other; a set of spatially separated, discrete interference filters is shown here.
Using a broadband-filter-based spectrometer (bottom path), multiple spectral
bands pass through each broadband filter simultaneously, reaching a single
detector and resulting in the detection of the intensity of multiple bands. This
process is repeated with multiple broadband filters, each of which modifies the
spectrum in a different way. The original spectrum is computationally
reconstructed from the intensities detected from each broadband filter. This
process is known as wavelength multiplexing. The quantum dot spectrometer
presented here is a broadband-filter-based spectrometer that uses CQDs as
broadband filter material.

We demonstrate a quantum dot microspectrometer by fabricating
one that operates over a spectral range of 300 nm (390–690 nm), and
uses 195 different CQD filters (Fig. 3a, Methods subsection ‘Additional
experimental information’). Each filter is unique, as a result of tuning
the quantum dot size or composition (cadmium sulfide, CdS, or
cadmium selenide, CdSe), with the effective bandgaps spread roughly
evenly over the selected spectral range (Fig. 3b, Extended Data Fig. 1).
Figure 3c shows a photograph of a quantum dot spectrometer formed
by coupling a CQD filter array to a CCD, which was integrated into a
digital
experimental
camera (Methods
information’, Extended Data Fig. 2).

subsection ‘Additional

To illustrate the performance of the quantum dot spectrometer,
Fig. 4a–d presents measurements of four arbitrary spectra (but with
varying intensity levels and widths) that were generated using a
white-light source and a set of optical filters. The quantum dot spectro-
meter was able to reproduce all the major features of the spectra.

Deviations between the reconstructed spectra and the reference spectra
measured using a commercial spectrometer (Methods subsection
‘Additional experimental information’) arise largely from subtle fea-
tures, which are due to system measurement errors and the number
of CQD filters used. The quantum dot spectrometer was also used to
measure the emission spectra of five fluorescent CQD samples (Fig. 4e)
with emission peaks ranging from 450 nm to 650 nm. As shown in
Fig. 4f, the emission spectra measured by the quantum dot spectrometer
match those measured with a standard spectrofluorometer (Methods
subsection ‘Additional experimental information’). To demonstrate the
spectral resolution of the quantum dot spectrometer, we used mono-
chromatic light with a bandwidth of 2 nm, centred at different wave-
lengths, and obtained accurate spectra (Fig. 4g); even wavelength shifts
in the peak positions as small as 1 nm are accurately measured (Fig. 4h).
Further analysis shows that the quantum dot spectrometer resolves two
peaks separated by 2–3 nm (Methods subsection ‘Characterization of
spectral resolving capability’, Extended Data Fig. 3).

Spectral resolution and spectral reconstruction accuracy can be
improved by reducing measurement errors, for example, by using a
more stable calibration light source and a higher-performance CCD
detector (Methods subsection ‘Effects of measurement errors on spec-
tral resolving capability’, Extended Data Figs 4–6). Spectral resolution
and spectral range can be improved by using a larger number of CQDs,
which cover a broader spectral range (Methods subsection ‘Effects of
the number of filters on spectral resolving capability’, Extended Data
Fig. 7). Another strategy for improving spectral resolution and recon-
struction accuracy is to use prior knowledge of the spectra (such as the
sparseness of the signals25) and more sophisticated reconstruction
algorithms such as L1-norm minimization26, principal component
regression27, and genetic algorithms28 (Methods subsection ‘Effects
of algorithms on spectral reconstruction accuracy’, Extended Data
Fig. 8). Our simulations have also shown that the dynamic range can
be increased by reducing measurement errors (Methods subsection
‘Effects of measurement errors on dynamic range’, Extended Data
Table 1). Finally, recent work on air-stable quantum dot solar cells29
as well as the present experiments indicate that these quantum dot
devices are sufficiently stable for long-term practical use (Methods
subsection ‘Stability analysis’, Extended Data Fig. 9).

Quantum dot spectrometers are promising high-performance micro-
spectrometers because spectral resolution and spectral range can be
increased simultaneously, simply by increasing the number of different
CQDs used in the filter array. The wavelength multiplexing approach
means that these improvements are achieved without sacrificing total
photon efficiency. Another advantage of the quantum dot spectrometer
is its ability to analyse light from a source with a wide angular distri-
bution while maintaining the spectral resolution, as demonstrated by the
use of an integrating sphere between the light source and the spectro-
meter (Methods subsection ‘Additional experimental Information’); this

a

b

CQD filter set

Detector

Detector

Source of
spectra

Detector

Figure 2 | Operation of quantum dot spectrometers. a, A basic quantum dot
spectrometer is composed of a set of CQD absorptive filters and a light detector.
A spectrum is measured by placing the CQD filters in front of the detector
one at a time and measuring the light intensities passing through each.
b, Instead of measuring the light intensities using one detector and one filter at

a time, a more efficient quantum dot spectrometer (such as the one
demonstrated here and illustrated in Fig. 3c) measures the set of intensities
in parallel by using an array detector, with each detecting element dedicated to
one CQD filter, all of which are integrated into a CQD filter array.

6 8 | N A T U R E | V O L 5 2 3 | 2 J U L Y 2 0 1 5

G2015 Macmillan Publishers Limited. All rights reserved

<!-- page: 3 -->

|     |     |     |     |     |     |     |     |     |     |     |     | LETTER | RESEARCH |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------ | -------- |
| a   |     |     |     |     | b   |     |     |     |     |     | c   |        |          |
|     |     |     |     |     | 1.0 |     | 1.0 |     | 1.0 |     |     |        |          |
|     |     |     |     |     | 0.5 |     | 0.5 |     | 0.5 |     |     |        |          |
)%001×( noitcarf noissimsnarT
|     |     |     |     |     | 0   |             | 0      |     | 0      |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ----------- | ------ | --- | ------ | --- | --- | --- | --- |
|     |     |     |     |     |     | 400 500 600 | 400500 | 600 | 400500 | 600 |     |     |     |
|     |     |     |     |     | 1.0 |             | 1.0    |     | 1.0    |     |     |     |     |
|     |     |     |     |     | 0.5 |             | 0.5    |     | 0.5    |     |     |     |     |
|     |     |     |     |     | 0   |             | 0      |     | 0      |     |     |     |     |
|     |     |     |     |     |     | 400 500 600 | 400500 | 600 | 400500 | 600 |     |     |     |
|     |     |     |     |     | 1.0 |             | 1.0    |     | 1.0    |     |     |     |     |
|     |     |     |     |     | 0.5 |             | 0.5    |     | 0.5    |     |     |     |     |
|     |     |     |     |     | 0   |             | 0      |     | 0      |     |     |     |     |
|     |     |     |     |     |     | 400 500 600 | 400500 | 600 | 400500 | 600 |     |     |     |
Wavelength (nm)
Figure3|CQDfiltersandanintegratedquantumdotspectrometer. a,195 CQDfilterscanbefoundinExtendedDataFig.1.c,Aquantumdot
CQDmaterialsintheformoffilters.EachdotisaCQDfiltermadeofonetype microspectrometerintheformofadigitalcamerawithelectronicsandcircuits,
ofCQDmaterialembeddedinapolyvinylbutyralthinfilm.b,Transmission madefromthe195CQDfiltersandaCCDarraydetector,whichiscomparable
spectraforsomeoftheCQDfiltersshownina.Transmissionspectraofall195 insizetoaUSquarter.
|     | a         |     |     | b         |     |     | c         |     |     | d         |     |     |     |
| --- | --------- | --- | --- | --------- | --- | --- | --------- | --- | --- | --------- | --- | --- | --- |
|     | 1.0       |     |     | 1.0       |     |     | 1.0       |     |     | 1.0       |     |     |     |
|     | 0.8       |     |     | 0.8       |     |     | 0.8       |     |     | 0.8       |     |     |     |
|     | ytisnetnI |     |     | ytisnetnI |     |     | ytisnetnI |     |     | ytisnetnI |     |     |     |
|     | 0.6       |     |     | 0.6       |     |     | 0.6       |     |     | 0.6       |     |     |     |
|     | 0.4       |     |     | 0.4       |     |     | 0.4       |     |     | 0.4       |     |     |     |
|     | 0.2       |     |     | 0.2       |     |     | 0.2       |     |     | 0.2       |     |     |     |
|     | 0         |     |     | 0         |     |     | 0         |     |     | 0         |     |     |     |
400 450 500 550 600 400 450 500 550 600 400 450 500 550 600 400 450 500 550 600
|     |     | Wavelength (nm) |     |     | Wavelength (nm) |     |     | Wavelength (nm) |     |     | Wavelength (nm) |     |     |
| --- | --- | --------------- | --- | --- | --------------- | --- | --- | --------------- | --- | --- | --------------- | --- | --- |
g
f
|     | e   |     |     |     |     |     | ytisnetnI 1.0 |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ------------- | --- | --- | --- | --- | --- | --- |
|     |     |     |     | 1.0 |     |     | 0.5           |     |     |     |     |     |     |
0.8
|     |     |     |     | ytisnetnI |     |     | 0             |     |     |         |     |     |     |
| --- | --- | --- | --- | --------- | --- | --- | ------------- | --- | --- | ------- | --- | --- | --- |
|     |     |     |     | 0.6       |     |     | h             | 400 | 450 | 500 550 | 600 | 650 |     |
|     |     |     |     | 0.4       |     |     | ytisnetnI 1.0 |     |     |         | 1   |     |     |
|     |     |     |     | 0.2       |     |     | 0.5           |     |     |         |     |     |     |
0
|     |     |     |     |     |                 |         |     |     |         |                 | 495 500 | 505         |     |
| --- | --- | --- | --- | --- | --------------- | ------- | --- | --- | ------- | --------------- | ------- | ----------- | --- |
|     |     |     |     | 0   |                 |         | 0   |     |         |                 |         |             |     |
|     |     |     |     | 400 | 450 500 550     | 600 650 | 480 | 490 | 500 510 | 520 530         | 540 550 | 560 570 580 |     |
|     |     |     |     |     | Wavelength (nm) |         |     |     |         | Wavelength (nm) |         |             |     |
Figure4|Quantumdotspectrometermeasurements.
a–d,Crosses spectrofluorometer).g,h,Measurementsofmonochromaticlightspectra.The
peakpositionsofthesixmonochromaticlightsingare400nm,450nm,
correspondtothequantumdotspectrometermeasurementofbroadband
spectra;solidlinescorrespondtoreferencespectra(measuredusinga 500nm,550nm,600nmand650nm.Thepeakpositionsofthesix
commercialspectrometer).e,FluorescentemissionoffiveCQDsamplesunder monochromaticlightsinhare500nm,501nm,502nm,503nm,504nmand
ultravioletexcitation.f,Markerscorrespondtomeasurements(usingthe 505nm.Theinsetofhcomparesthemeasuredspectrumof500-nm
quantumdotspectrometer)oftheemissionspectraofthefiveCQDsamples monochromaticlight(crosses)andthereferencespectrum(solidline).
shownine;solidlinescorrespondtoreferencespectra(measuredusinga
meansithasalargeretenduethaninterferometric-optics-basedspectro- phide (InP)19, which adds to the appeal of CQDs as a step towards
meters.Lastly,simplifyingthesystembyreplacingdispersiveopticswith producingsingle-chiphigh-performancespectrometersthataresmal-
lerthanamobilephonecameraimagesensor.Suchspectrometersmay
CQDfiltersallowforanotablesizereductionofthedevice.Giventhe
abilitytomakeCCDpixelslessthan10mminsizeandprintedCQD beofbenefittospaceexploration,insurgicalandclinicalsettings,to
features20,21,weexpectthatitispossibletoproducequantumdotspec- personalizedhealthcareandtolab-on-a-chipdiagnostics,forexample,
trometersthatareordersofmagnitudesmallerthanourdemonstration whereverminimizingthesize,weight,costorcomplexityofspectro-
system,withoutcompromisingspectralrangeorresolution. metersiscritical1,30.
PreviousapplicationsofCQDslargelyreliedongeneratingmateri-
OnlineContentMethods,alongwithanyadditionalExtendedDatadisplayitems
als(CQDs)withahighfluorescencequantumyield(ratioofthenum-
andSourceData,areavailableintheonlineversionofthepaper;referencesunique
ber of photons emitted to that absorbed), but such materials are tothesesectionsappearonlyintheonlinepaper.
| difficult to | synthesize | and maintain. | However, | high | fluorescence |     |     |     |     |     |     |     |     |
| ------------ | ---------- | ------------- | -------- | ---- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
Received15August2013;accepted12May2015.
quantumyieldisnotneededinaquantumdotspectrometer,which
isbasedonthemostreliablepropertyofCQDs—theirlightabsorption 1. Bacon,C.P.,Mattley,Y.&DeFrece,R.Miniaturespectroscopicinstrumentation:
characteristics. This makes it feasible to replace the CQD materials applicationstobiologyandchemistry.Rev.Sci.Instrum.75,1–16(2004).
usedinthequantumdotspectrometerdemonstratedherewithmore 2. Wang,S.W.etal.Conceptofahigh-resolutionminiaturespectrometerusingan
integratedfilterarray.Opt.Lett.32,632–634(2007).
| environmentally | friendly, | but relatively | lower | quantum | yield, | cad- |     |                                                                              |     |     |     |     |     |
| --------------- | --------- | -------------- | ----- | ------- | ------ | ---- | --- | ---------------------------------------------------------------------------- | --- | --- | --- | --- | --- |
|                 |           |                |       |         |        |      | 3.  | Wolffenbuttel,R.F.State-of-the-artinintegratedopticalmicrospectrometers.IEEE |     |     |     |     |     |
mium-freematerialssuchaszincselenide(ZnSe)andindiumphos-
Trans.Instrum.Meas.53,197–202(2004).
|     |     |     |     |     |     |     |     |     |     | 2 JULY | 2015 | | VOL 523 | | NATURE | 69 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------ | ---- | --------- | ------------- |
G2015 MacmillanPublishersLimited.Allrightsreserved

<!-- page: 4 -->

RESEARCH LETTER

4.

Emadi, A., Wu, H., de Graaf, G. & Wolffenbuttel, R. Design and implementation of a
sub-nm resolution microspectrometer based on a linear-variable optical filter. Opt.
Express 20, 489–507 (2012).

5. Demro, J. C. et al. Design of a multispectral, wedge filter, remote-sensing

instrument incorporating a multiport, thinned, CCD area array. Proc. SPIE 2480,
280–286 (1995).

6. Gan, X., Pervez, N., Kymissis, I., Hatami, F. & Englund, D. A high-resolution

spectrometer based on a compact planar two dimensional photonic crystal cavity
array. Appl. Phys. Lett. 100, 231104 (2012).
Laux, E., Genet, C., Skauli, T. & Ebbesen, T. W. Plasmonic photon sorters for spectral
and polarimetric imaging. Nature Photon. 2, 161–164 (2008).
Xu, T., Wu, Y.-K., Luo, X. & Guo, L. J. Plasmonic nanoresonators for high-resolution
colour filtering and spectral imaging. Nature Commun. 1, 59 (2010).

7.

8.

9. Knipp, D. et al. Silicon-based micro-fourier spectrometer. IEEE Trans. Electron. Dev.

10.

52, 419–426 (2005).
le Coarer, E. et al. Wavelength-scale stationary-wave integrated Fourier-transform
spectrometry. Nature Photon. 1, 473–478 (2007).

11. Pervez, N. K. et al. Photonic crystal spectrometer. Opt. Express 18, 8277–8285

(2010).

12. Redding, B., Liew, S. F., Sarma, R. & Cao, H. Compact spectrometer based on a

disordered photonic chip. Nature Photon. 7, 746–751 (2013).

13. Garini, Y., Young, I. T. & McNamara, G. Spectral imaging: principles and

applications. Cytometry A 69A, 735–747 (2006).

14. Brus, L. E. A simple model for the ionization potential, electron affinity, and

aqueous redox potentials of small semiconductor crystallites. J. Chem. Phys. 79,
5566–5571 (1983).

15. Efros, A. L. & Efros, A. L. Interband absorption of light in a semiconductor sphere.

Sov. Phys. Semicond. 16, 772–775 (1982).

16. Murray, C. B., Norris, D. J. & Bawendi, M. G. Synthesis and characterization of nearly

monodisperse CdE (E 5 sulfur, selenium, tellurium) semiconductor
nanocrystallites. J. Am. Chem. Soc. 115, 8706–8715 (1993).

17. Alivisatos, A. P. Semiconductor clusters, nanocrystals, and quantum dots. Science

271, 933–937 (1996).

18. James, J. F. & Sternberg, R. S. in The Design of Optical Spectrometers Ch. 8

(Chapman & Hall, 1969).

19. Rogach, A. (ed.) Semiconductor Nanocrystal Quantum Dots: Synthesis, Assembly,

Spectroscopy and Applications 1–72 (Springer, 2008).

20. Kim, L. et al. Contact printing of quantum dot light-emitting devices. Nano Lett. 8,

4513–4517 (2008).

21. Kim, T. et al. Full-colour quantum dot displays fabricated by transfer printing.

Nature Photon. 5, 176–182 (2011).

22. Giepmans, B. N. G., Adams, S. R., Ellisman, M. H. & Tsien, R. Y. The fluorescent

toolbox for assessing protein location and function. Science 312, 217–224
(2006).

23. Resch-Genger, U. et al. Quantum dots versus organic dyes as fluorescent labels.

Nature Methods 5, 763–775 (2008).

24. Waring, D. R. & Hallas, G. (eds) The Chemistry and Application of Dyes Ch. 2 (Plenum,

1990).

25. Oliver, J., Lee, W., Park, S. & Lee, H. N. Improving resolution of miniature

spectrometers by exploiting sparse nature of signals. Opt. Express 20, 2613–2625
(2012).

26. Kurokawa, U., Choi, B. I. & Chang, C. C. Filter-based miniature spectrometers:
spectrum reconstruction using adaptive regularization. IEEE Sens. J. 11,
1556–1563 (2011).

27. Vigneau, E., Devaux, M. F., Qannari, E. M. & Robert, P. Principal component
regression, ridge regression and ridge principal component regression in
spectroscopy calibration. J. Chemometr. 11, 239–249 (1997).

28. Bangalore, A. S., Shaffer, R. E. & Small, G. W. Genetic algorithm-based method for

selecting wavelengths and model size for use with partial least-squares
regression: application to near-infrared spectroscopy. Anal. Chem. 68,
4200–4212 (1996).

29. Chuang, C.-H. M., Brown, P. R., Bulovic´, V. & Bawendi, M. G. Improved performance
and stability in quantum dot solar cells through band alignment engineering.
Nature Mater. 13, 796–801 (2014).

30. Chin, C. D., Linder, V. & Sia, S. K. Lab-on-a-chip devices for global health: past

studies and future opportunities. Lab Chip 7, 41–57 (2007).

Acknowledgements The inception, experiments and initial analysis in this work was
funded by the ARO through the Institute for Soldier Nanotechnologies
(W911NF-07-D-0004). During further analysis and modelling, J.B. was supported by
Tsinghua University and the Division of Physics, Mathematics and Astronomy at the
California Institute of Technology.

Author Contributions J.B. designed the experiments with contributions from M.G.B.
J.B. performed the experiments. Both authors discussed the results. J.B. wrote the
manuscript with contributions from M.G.B.

Author Information Reprints and permissions information is available at
www.nature.com/reprints. The authors declare no competing financial
interests. Readers are welcome to comment on the online version of the paper.
Correspondence and requests for materials should be addressed to J.B.
(bao@tsinghua.edu.cn).

7 0 | N A T U R E | V O L 5 2 3 | 2 J U L Y 2 0 1 5

G2015 Macmillan Publishers Limited. All rights reserved

<!-- page: 5 -->

METHODS
Additional experimental information. The 195 different CQD materials were
taken from approximately 24 CdS and CdSe preparations using procedures from
the literature31–34 and by taking aliquots during CQD growth. These CQD materi-
als were purified according to the procedures reported with their syntheses. The
fluorescent emission of the CQDs was quenched by the addition of a small amount
of p-phenylenediamine35 to prevent artefacts produced by emitted light from the
CQDs. To convert them into CQD filters, the CQDs were concentrated and mixed
with a polyvinyl butyral (PVB) chloroform solution36. By placing a drop of the
CQD/PVB solution onto a substrate and allowing evaporation of the chloroform, a
CQD filter consisting of CQDs dispersed in PVB polymer (as shown in Fig. 3a) is
produced. Transmission spectra for all 195 CQD filters (Fig. 3a, Extended Data
Fig. 1) were measured by using a broadband light source (Deuterium Tungsten
Halogen DH-2000 light source from Ocean Optics) as a reference and a commer-
cial spectrometer (QE65000 spectrometer from Ocean Optics, approximately
0.8 nm spectral bins).

CQD filter arrays were fabricated by tightly printing small drops of CQD/PVB
solutions close together onto a glass cover slip with an automatic pipette. To make
the quantum dot spectrometer shown in Fig. 3c, CQD/PVB solutions were printed
into an array whose dimensions were designed to match the size of a CCD; the size
of each filter is about 0.5 mm across. The CCD is a SONY ICX274AL sensor with a
chip size of 8.5 mm 3 6.8 mm (horizontal times vertical), which was configured to
provide 8-bit image data by Sensor Technologies America. The quantum dot
spectrometer shown in Fig. 3c was formed by coupling the CQD filter array onto
the CCD, with each CQD filter covering multiple CCD pixels. The transmission
spectra of these CQD filters were characterized by comparing monochromatic
light intensities recorded by the CCD with and without the CQD filters. The
monochromatic light source was created by passing the light from an Oriel
Research Xenon Lamp from Newport Corporation through a Triax 320 mono-
chromator from Horiba. The output was then directed into an integrating sphere.
The CCD sensor array was placed at the exit of the integrating sphere. The
monochromatic light had a spectral bandwidth of 2 nm and was tuned to cover
a spectral range from 390 nm to 690 nm in 1 nm steps. The transmission spectra of
all individual CQD filters were measured together, one wavelength at a time.
Specifically, before coupling the CQD filter array to the CCD, a reference was
obtained by scanning the monochromatic light (as described above) and mea-
suring the intensities at each pixel of the CCD. The same procedures were repeated
after coupling the filter array to the CCD, resulting in a pair of intensities for each
pixel for each wavelength. The ratio of each pair of intensities represents the
transmission of one CQD filter at that wavelength. The transmission spectra of
the set of CQD filters can be obtained from the set of ratios. Example transmission
spectra of CQD filters in the array are shown in Extended Data Fig. 2.

Reference spectra in Fig. 4a–d, g, h were measured by an HR2000 spectrometer
from Ocean Optics. Reference spectra of CQD fluorescent emission in Fig. 4f were
measured by a Horiba Fluromax-3 spectrofluorometer.

The standard measurement error s is 0.022, which corresponds to the standard
deviation of the 195 Ii values obtained from the measurements subtracted from the
195 Ii values that were computationally derived from equation (1) on the basis of
reference spectra.

p-Phenylenediamine is sensitive to certain oxidation agents, which could result
in filter transmission changes37. Encapsulation by polymers such as polyvinyl
butyral, polymethyl methacrylate, polystyrene and polylactic acid, may offer a
layer of protection. Further improvements may be made by replacing p-phenyle-
nediamine with agents that are more resistant to oxidation and using CQDs with
intrinsically low luminescent quantum yield such as those with a large amount of
trap states19.
Characterization of spectral resolving capability. To characterize the spectral
resolving capability of the quantum dot spectrometer, the spectrometer was tested
by getting it to attempt to resolve closely positioned doublet peaks, with various
peak separations (from 2 nm to 5 nm). These doublet peaks were also created using
the Xenon Arc Lamp and the Triax 320 monochromator by producing a double
exposure, with the monochromator tuned between two wavelengths and a 2 nm
bandwidth for each monochromatic light generated by this system. The doublet
peaks were characterized by the HR2000 Ocean Optics spectrometer as a reference
(Extended Data Fig. 3, left panels). In this case, the quantum dot spectrometer was
able to resolve two peaks at a separation of 2–3 nm (Extended Data Fig. 3, right
panels).
Effects of measurement errors on spectral resolving capability. In the ideal case,
when there is no measurement error, a quantum dot spectrometer resolves an
unknown spectrum by solving a set of linear equations with a unique solution. The
spectral range of the spectrometer depends on the wavelength coverage of the set of
CQD filters used. The spectral resolution is determined by the number of different
CQD filters and limited by the resolution of the calibrating system.

LETTER RESEARCH

In practice, measurement errors and instrument noise is inevitable, and only
approximate solutions are possible. In such a case, the spectral range is in principle
not affected, but the spectral resolution decreases as the level of measurement error
increases. The following simulation demonstrates this relationship.

For this simulation, a spectral range of 390–620 nm was selected. The trans-
mission spectra of the CQD filters Ti(l) are the same spectra as shown in Extended
Data Fig. 1, and were binned into approximately 1.6 nm intervals (147 data points
over the 230 nm range). Given these bins and the requirement of at least three
points to represent a single peak, the smallest spectral distance between two
distinguishable simulated peaks is 3.2 nm.

The simulations were performed according to the following procedure. An
arbitrary light spectrum W(l) was generated. The spectrum consists of three
resolution-limited peaks (Extended Data Fig. 4a), which are spectrally distinguish-
able from one another. Two of these peaks are separated by 3.2 nm, the smallest
possible spectral distance before the two peaks merge into one broader peak. The
intensities Ii of this light spectrum after passing through each CQD filter were
simulated according to the following equation:

Ii~(1zerand,i)

X

l

W(l)Ti(l)

ð2Þ

where erand,i are random numbers, one for each filter, sampled from a normal
distribution centred at zero, with s 5 0, 0.0001, 0.001, 0.01, 0.1 representing dif-
ferent (measurement) error levels. 147 out of the 195 CQD spectra are used to
generate 147 Ii in the following simulations. These Ii are substituted into equation
(1) to reconstruct the simulated light spectrum using least-squares linear regres-
sion. For each error level, 100 individual simulations were performed and the
reconstructed spectra were averaged.

At the error level of s 5 0, the simulation yields a reconstructed spectrum that
matches the original light spectrum perfectly (Extended Data Fig. 4b) and the two
peaks separated by 3.2 nm are resolved. At the error level of s 5 0.0001, the
simulation shows that the difference between the reconstructed spectrum and
the original is extremely small (Extended Data Fig. 4c) and the two peaks separated
by 3.2 nm are still resolved. As the error level rises to s 5 0.001, the differences
between the reconstructed and the original spectrum increase (Extended Data Fig.
4d). The positions of the three peaks are nevertheless accurately represented.
When the error level reaches s 5 0.01, the simulation no longer resolves the
two peaks that are separated by 3.2 nm, but rather treats them as one broader
peak (Extended Data Fig. 4e). As the error level increases to s 5 0.1, the error
becomes large enough to lose spectral accuracy (Extended Data Fig. 4f).
Nevertheless, major peak information can still be obtained from the simulation.
As the peaks become broader in the reconstructed spectrum, the intensities drop,
keeping the total intensity (summed over the spectral range) consistent within the
tolerance of the level of the error.

To demonstrate the distribution of the 100 simulations that were averaged to
produce the reconstructed spectra in Extended Data Fig. 4 (red dashed lines), we
show the distribution of the 100 simulations for Extended Data Fig. 4d in
Extended Data Fig. 5b. Specifically, we define P 5 (P11P2)/2, where the P1
and P2 are intensity values in each of the 100 simulations averaged to produce
the red spectrum, at the position of the two left-most peaks in the green spec-
trum; we define V as the corresponding intensity value between the two peak
positions and R 5 V/P. If R , 1, then the simulation produces two distinguish-
able peaks at P1 and P2, whereas if R $ 1, then P1 and P2 become indistinguish-
able in the simulation. We calculated R for each of the 100 simulations, and
plotted it in a histogram (Extended Data Fig. 5b). The frequency decays rapidly
with increasing R, as seen from the histogram. Of the 100 simulations, there
were 60 with R , 1 and 40 with R $ 1.

To explore the resolving capability of

the system at error levels of
s 5 0.001, 0.01, 0.1, we generated more spectra (Extended Data Fig. 6a, c, e) that
are similar to the spectrum shown in Extended Data Fig. 4a, but with slightly
broader peaks and larger peak separations (about 4.8 nm, 5.6 nm and 13 nm,
respectively) between the two left-most peaks. When the error level
is at
s 5 0.001,
the simulation produces very accurate reconstructed spectra
(Extended Data Fig. 6b) and the two peaks separated by about 4.8 nm were easily
resolved. At the error level of s 5 0.01, the simulation produces a reconstructed
spectrum in which the two peaks separated by about 5.6 nm separation are just
resolved (Extended Data Fig. 6d). At the error level of s 5 0.1, the simulation
suggests that the spectral resolving capability is notably reduced and only two
peaks separated by more than about 13 nm are resolved (Extended Data Fig. 6f).
Effects of the number of filters on spectral resolving capability. A remedy to the
loss of spectral information and the reduced spectral resolving capability under
conditions with relatively high levels of measurement error and instrument noise
is to increase the number of CQD filters and thus the number of intensities Ii. This
is because when redundant spectral information is provided by the extra filters, the

G2015 Macmillan Publishers Limited. All rights reserved

<!-- page: 6 -->

RESEARCH LETTER

error level is statistically reduced. In addition, the algorithm may be modified to
reject data points with errors larger than some defined level.

In the following simulations, the number of CQD filters is increased from 147 to
195. The same procedures and original (incident) spectra are used as in the above
simulations. The spectra reconstructed with 195 filters demonstrated improve-
ments from those using 147 filters (Extended Data Fig. 7). However, the limited
number of CQD filters produced in the experiments limits our ability to run
further simulations with increased filter numbers, which we expect would dem-
onstrate further improvements in resolution.
Effects of algorithms on spectral reconstruction accuracy. The example shown
below demonstrates the difference that a more sophisticated algorithm can make
to the reconstruction of a spectrum. The red crosses in Extended Data Fig. 8a
correspond to the reconstructed spectrum using the measurements from the
quantum dot spectrometer; the blue line corresponds to the reference spectrum
taken by the Ocean Optics spectrometer. In this case, the spectral reconstruction
was performed using a least-squares linear regression. However, with a more
sophisticated algorithm, based on generalized least squares and regularization,
the same data are reconstructed to give the spectrum that is plotted with the red
markers in Extended Data Fig. 8b (the blue line is the same reference spectrum).
This shows that such algorithms reduce ghost (spurious) lines and therefore
increase the reconstruction accuracy.
Effects of measurement errors on dynamic range. The dynamic range of a
spectrometer is defined as the ratio between the maximum intensity it can measure
and the minimum signal that is distinguishable from the noise. In a grating-based
spectrometer, the maximum intensity is typically equal to the maximum range of
the analogue-to-digital converter (ADC) of the detector. The minimum signal that
is distinguishable from the noise is represented by the standard deviation of the
dark signal (that is, the dark counts of the detector).

In a quantum dot spectrometer, however, the dynamic range should be calcu-
lated on the basis of the maximum intensity and the dark counts from the recon-
structed final spectrum, instead of those read directly from the detector. Therefore,
the dynamic range is not only determined by the range of the ADC and the dark
signal, but also by the reconstruction algorithm and the measurement errors. In
the following simulation, we show how the level of the measurement errors affects
the dynamic range of a quantum dot spectrometer.

We consider a case in which a photodetector with a 16-bit ADC (which can
produce an integer from 0 to 216 2 1 5 65,535) is used. Similar to the above simu-
lations, a spectral range of 390–620 nm is selected, the transmission spectra Ti(l)
of the 195 CQD filters are used and binned to have approximately 1.6 nm intervals
(147 data points over the 230 nm range). For the maximum intensity, we consider
an arbitrary incident-light spectrum W(l) of a solitary point peak with an intensity
of 65,535. The intensities Ii of W(l) after passing through each CQD filter were
computed according to equation (2). These Ii are substituted into equation (1) to
reconstruct the simulated light spectrum using least-squares linear regression. Imax
is the maximum intensity in the reconstructed spectrum. This procedure is
repeated 100 times at each error level. The 100 Imax are averaged to give Imax,mean.
To calculate the standard deviation of the dark signal, we generate a series of
dark counts Id,i 5 j65,535(s 1 erand,d,i)j, where erand,d,i are random numbers, one
for each filter, sampled from a normal distribution, assuming both a standard
deviation of s and a mean of s, with s 5 0.0001, 0.001, 0.01, 0.1 representing
different error levels. The absolute value is taken to avoid any negative detector

counts in this simulation. After generating the dark counts, the spectrum is recon-
structed on the basis of these Id,i. sW,d is the standard deviation of the reconstructed
spectral intensities across the entire wavelength range. This procedure is repeated
100 times at each error level, and the 100 sW,d are averaged to give sW,d,mean.

The dynamic range at each error level is DR 5 Imax,mean/sW,d,mean. Given in
Extended Data Table 1 are the simulated Imax,mean, sW,d,mean and DR for a quantum
dot spectrometer for different levels of measurement errors. This shows that the
dynamic range of a quantum dot spectrometer increases as the level of measure-
ment errors decreases.
When the system is Poisson-noise limited, the dynamic range may be different to
the above simulations because Poisson noise is sampled from a Poisson distri-
bution instead of a normal distribution. However, the normal distribution is a
good approximation of the Poisson distribution when the mean (photon number
in this case) is large enough (. 1,000, for instance). Typically, when looking at the
dynamic range, the signal level (number of photons) is relatively high. Therefore,
we expect that the dynamic range of a Poisson-noise dominated quantum dot
spectrometer follows the same trend as for the above simulations.

For example, consider a system with gain of one electron per analogue-to-digital
unit (ADU) and a quantum efficiency of 1/3. In this system, a 65,535 ADU would
imply 196,605 photons, which corresponds to a standard error of about 443.
Assuming the errors are Poisson distributed, we calculated Imax,mean < 64,500
using the same methods as described above. This result is indistinguishable from
the result for a normal distribution at an error level of s 5 0.0022 < 443/196,605.
Stability analysis. The stability of the quantum dot spectrometer was tested under
typical ambient laboratory conditions. Plotted in Extended Data Fig. 9 are two
spectra measurements taken about six months apart, without recalibration. The
peaks shown in both plots are at 400 nm, 450 nm, 500 nm, 501 nm, 503 nm,
505 nm, 550 nm and 600 nm; both sets of results reproduce the peaks accurately.
In addition, it is known that absorption is one of the most stable properties of
quantum dots. Commercial products based on emission of quantum dots38 and the
recent work on air-stable quantum dot solar cells29 showed that high stability of the
more sensitive properties such as fluorescence emission and charge transportation
can nevertheless be achieved by carefully designing the chemistry of quantum dots
and the conjugating materials.

31.

Chen, O. et al. Synthesis of metal–selenide nanocrystals using selenium dioxide
as the selenium precursor. Angew. Chem. Int. Ed. 47, 8638–8641 (2008).
32. Qu, L., Peng, Z. A. & Peng, X. Alternative routes toward high quality CdSe

33.

34.

35.

nanocrystals. Nano Lett. 1, 333–337 (2001).
Peng, Z. A. & Peng, X. Formation of high-quality CdTe, CdSe, and CdS
nanocrystals using CdO as precursor. J. Am. Chem. Soc. 123, 183–184 (2001).
Cao, Y. C. & Wang, J. One-pot synthesis of high-quality zinc-blende CdS
nanocrystals. J. Am. Chem. Soc. 126, 14336–14337 (2004).
Sharma, S. N., Pillai, Z. S. & Kamat, P. V. Photoinduced charge transfer between
CdSe quantum dots and p-phenylenediamine. J. Phys. Chem. B 107,
10088–10093 (2003).

36. Norris, D. J., Sacra, A., Murray, C. B. & Bawendi, M. G. Measurement of the size

dependent hole spectrum in CdSe quantum dots. Phys. Rev. Lett. 72, 2612–2615
(1994).
C´ iric´-Marjanovic´, G. et al. The oxidative polymerization of p-phenylenediamine
with silver nitrate: toward highly conducting micro/nanostructured silver/
conjugated polymer composites. J. Polym. Sci. A 49, 3387–3403 (2011).
Shirasaki, Y., Supran, G. J., Bawendi, M. G. & Bulovic´, V. Emergence of colloidal
quantum-dot light-emitting technologies. Nature Photon. 7, 13–23 (2013).

37.

38.

G2015 Macmillan Publishers Limited. All rights reserved

<!-- page: 7 -->

LETTER RESEARCH

Extended Data Figure 1 | Transmission spectra for all 195 CQD embedded thin films shown in Fig. 3a. In each subplot, the horizontal axis measures
wavelength (in nanometres) and the vertical axis measures the transmission fraction (3100%).

G2015 Macmillan Publishers Limited. All rights reserved

<!-- page: 8 -->

RESEARCH LETTER

Extended Data Figure 2 | Transmission spectra for selected CQD filters in the CQD filter array. In each subplot, the horizontal axis measures wavelength (in
nanometres) and the vertical axis measures the transmission fraction (3100%).

G2015 Macmillan Publishers Limited. All rights reserved

<!-- page: 9 -->

LETTER RESEARCH
ExtendedDataFigure3|Characterizationofthespectralresolutionofthe rightpanelsarethesamedoubletpeaksmeasuredbythequantumdot
| quantumdotspectrometer. | Theleftpanelsaredoubletpeakswithpeak | spectrometer. |
| ----------------------- | ------------------------------------ | ------------- |
separationsof2–5nmmeasuredbyaHR2000spectrometerasareference.The
G2015 MacmillanPublishersLimited.Allrightsreserved

<!-- page: 10 -->

RESEARCH LETTER

Extended Data Figure 4 | A simulated spectrum and spectral
reconstruction. a, The green crosses represent the data points of a simulated
light spectrum in intervals of 1.6 nm. The separation between the two left-most
peaks is 3.2 nm. b, Spectral reconstruction (s 5 0, nF 5 147). With s 5 0, the
spectral reconstruction process is equivalent to solving a set of linear equations
that has a unique solution. The reconstructed spectrum (the red dotted line
with red circles representing data points) matches the original (incident) light
spectrum perfectly and the two peaks separated by 3.2 nm are resolved.
c–f, Spectral reconstruction (s 5 0.0001, 0.001, 0.01, 0.1, respectively,

nF 5 147) using least-squares linear regression. c, The original light spectrum is
reproduced accurately and the two peaks separated by 3.2 nm are resolved.
d, The original light spectrum is reproduced reasonably well and the peak
positions accurately represented. e, The spectral reconstruction does not
reproduce the original light spectrum very accurately and some spectral
information is lost. f, The spectral reconstruction no longer reproduces the
original light spectrum accurately and a lot of spectral information is lost.
Nevertheless, major peak information can still be obtained from the simulation.

G2015 Macmillan Publishers Limited. All rights reserved

<!-- page: 11 -->

LETTER RESEARCH

Extended Data Figure 5 | Distribution of simulations. a, Same as Extended Data Fig. 4d. b, The frequency (of the given value of R occurring in the 100
simulations averaged to produce a) decay with increasing R.

G2015 Macmillan Publishers Limited. All rights reserved

<!-- page: 12 -->

RESEARCH LETTER

Extended Data Figure 6 | Simulated spectra and spectral reconstructions.
a, c, e, Second, third and fourth simulated light spectra. The green crosses
represent the simulated data points, in intervals of 1.6 nm. The separation
between the two leftmost peaks is about 4.8 nm, 5.6 nm and 13 nm, respectively.
b, d, f, Spectral reconstruction (s 5 0.001, 0.01, 0.1, respectively, nF 5 147)
using least-squares linear regression. b, The original light spectrum is

reproduced very accurately and little spectral information is lost. The two left-
most peaks are resolved. d, Spectral reconstruction does not reproduce the
original light spectrum very accurately and some spectral information is lost.
However, the two left-most peaks are resolved. f, Spectral reconstruction no
longer reproduces the original light spectrum very accurately and some spectral
information is lost. However, the two left-most peaks are resolved.

G2015 Macmillan Publishers Limited. All rights reserved

<!-- page: 13 -->

LETTER RESEARCH

Extended Data Figure 7 | Comparison of spectral reconstructions with
nF 5 147 and nF 5 195. a–c, The separation between the two left-most peaks is
3.2 nm, 4.8 nm and 13 nm, respectively. The spectral reconstruction
(s 5 0.001, 0.01, 0.1, respectively) using both filter sets reproduced the main

features of the original light spectrum. An improvement in the reconstructed
spectrum with 195 filters is observed, compared to that with 147 filters,
where all other conditions are the same. However, due to the small relative
difference between 147 and 195, the improvement is limited.

G2015 Macmillan Publishers Limited. All rights reserved

<!-- page: 14 -->

RESEARCH LETTER

Extended Data Figure 8 | Effects of algorithms on spectral reconstruction
accuracy. a, Plotted with the red markers is a spectrum measured by the
quantum dot spectrometer and reconstructed using least-squares linear
regression. The blue line represents the reference spectrum. b, Plotted with the

red markers is the spectrum based on the same quantum dot spectrometer
measurement data, but reconstructed using a more sophisticated algorithm.
The blue line represents the same reference spectrum.

G2015 Macmillan Publishers Limited. All rights reserved

<!-- page: 15 -->

LETTER RESEARCH

Extended Data Figure 9 | Stability analysis. In both Measurement 1 and Measurement 2 (taken six months apart, without recalibration), the peaks shown are at
400 nm, 450 nm, 500 nm, 501 nm, 503 nm, 505 nm, 550 nm and 600 nm.

G2015 Macmillan Publishers Limited. All rights reserved

<!-- page: 16 -->

RESEARCH LETTER

Extended Data Table 1 | Simulation of the effects of errors on the dynamic range

G2015 Macmillan Publishers Limited. All rights reserved
