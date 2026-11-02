# 13 Single-nanowire spectrometers

- PDF: `docs/refs/papers/13_yang_2019_single_nanowire_spectrometers.pdf`
- Authors: Yang, Zongyin; Albrow-Owen, Tom; Cui, Hanxiao; Alexander-Webber, Jack; Gu, Fuxing; Wang, Xiaomu; Wu, Tien-Chun; Zhuge, Minghua; Williams, Calum; Wang, Pan; Zayats, Anatoly V.; Cai, Weiwei; Dai, Lun; Hofmann, Stephan; Overend, Mauro; Tong, Limin; Yang, Qing; Sun, Zhipei; Hasan, Tawfique
- Year: 2019
- Venue: Science
- DOI: 10.1126/science.aax8814

<!-- page: 1 -->

R ES E A RC H

NANOPHOTONICS

Single-nanowire spectrometers

Zongyin Yang1*, Tom Albrow-Owen1*, Hanxiao Cui2, Jack Alexander-Webber2,
Fuxing Gu3, Xiaomu Wang4, Tien-Chun Wu1, Minghua Zhuge5, Calum Williams2,
Pan Wang6, Anatoly V. Zayats6, Weiwei Cai7, Lun Dai8, Stephan Hofmann2,
Mauro Overend2, Limin Tong5, Qing Yang5, Zhipei Sun9,10, Tawfique Hasan1†

Spectrometers with ever-smaller footprints are sought after for a wide range of
applications in which minimized size and weight are paramount, including emerging in situ
characterization techniques. We report on an ultracompact microspectrometer design
based on a single compositionally engineered nanowire. This platform is independent of the
complex optical components or cavities that tend to constrain further miniaturization of
current systems. We show that incident spectra can be computationally reconstructed
from the different spectral response functions and measured photocurrents along the
length of the nanowire. Our devices are capable of accurate, visible-range monochromatic
and broadband light reconstruction, as well as spectral imaging from centimeter-scale
focal planes down to lensless, single-cell–scale in situ mapping.

O ptical spectroscopy is one of the most

ubiquitous, versatile characterization tech-
niques across industrial processes and fun-
damental scientific research (1). A variety
of miniaturized, portable spectrometers
have been developed for applications in which
reduced footprint and weight take precedence
over high resolution (2). These microspectrom-
eters have typically been inspired by conventional
benchtop spectrometers, centering around inter-
ferometers or gratings, with miniaturized or in-
tegrated optics (3–5). When minimizing physical
dimensions toward submillimeter scales desired
in, for example, lab-on-a-chip systems, such designs
are inherently limited by adverse effects asso-
ciated with scaling their optical components or
path lengths. Microspectrometers that use com-
putational spectral reconstruction circumvent
these constraints by addressing a full range of
spectral components simultaneously at multiple
detectors (6, 7). However, they have thus far been
based on complex millimeter-scale arrays of indi-
vidually prepared filters arranged over charge-
coupled device or complementary metal-oxide

1Cambridge Graphene Centre, University of Cambridge,
Cambridge CB3 0FA, UK. 2Department of Engineering,
University of Cambridge, Cambridge CB3 0FA, UK. 3Shanghai
Key Laboratory of Modern Optical Systems, University of
Shanghai for Science and Technology, Shanghai 200093, China.
4School of Electronic Science and Engineering, Nanjing
University, Nanjing 210023, China. 5State Key Laboratory of
Modern Optical Instrumentation, College of Optical Science and
Engineering, Zhejiang University, Hangzhou 310027, China.
6Department of Physics and London Centre for Nanotechnology,
King’s College London, London WC2R 2LS, UK. 7Key Lab of
Education Ministry for Power Machinery and Engineering, School
of Mechanical Engineering, Shanghai Jiao Tong University,
Shanghai 200240, China. 8State Key Laboratory for Artificial
Microstructure and Mesoscopic Physics, School of Physics,
Peking University, Beijing 100871, China. 9Department of
Electronics and Nanoengineering, Aalto University, Tietotie 3, FI-
00076 Espoo, Finland. 10QTF Centre of Excellence, Department
of Applied Physics, Aalto University, FI-00076 Espoo, Finland.
*These authors contributed equally to this work.
†Corresponding author. Email: th270@cam.ac.uk

semiconductor detectors, which are challenging
to miniaturize.

Here, we demonstrate that a single compo-
sitionally engineered nanowire can form the
basis of an ultracompact computational micro-
spectrometer design, where the previously dis-
tinct elements that separate and detect light have
been combined into an individual, micrometer-
scale component grown in a single bottom-up
process. These semiconductor nanowires are
alloyed such that the composition, and thus the
spectral response, varies along their length, given
that photon absorption can only occur at energies
above the bandgap of the respective nanowire
segment (8–11). By electronically probing the
photocurrent and cross-referencing with a pre-
calibrated response function for each of a series
of points along the nanowire, it is possible to com-
putationally reconstruct incident-light signals.
With a sufficient number of points, and through
careful optimization of the measurement stability,
along with the development of a bespoke algo-
rithm, both monochromatic and broadband spec-
tra can be accurately reconstructed. In this way,
the entire active element of the spectrometer is
scaled down to a footprint of just hundreds of
nanometers in width and tens of micrometers
in length, in a system that functions without the
need for any complex or dispersive optics. The
incorporation of our design into a mapping system
allows spectral imaging from centimeter-scale
image planes down to lensless, single-cell–scale
in situ measurements.

Although epitaxial growth of thin films with
wide spatial compositional gradients is funda-
mentally difficult owing to lattice mismatch with
the substrate, the nanowire growth interface is
independent of the substrate once nucleated (12).
As such, nanowires can afford an almost arbi-
trary number of material systems to be alloyed
into the same nanostructure through adjusting
source vapors during growth (13, 14). This makes
our spectrometer design highly versatile; the
growth of nanowires with different composition
engineering straightforwardly realizes systems

that could operate across any wavelength range
from the infrared to ultraviolet (11, 15, 16).

The active element in our spectrometer is a
compositionally graded semiconducting CdSxSe1-x
nanowire (17, 18), in which one end is composed
mainly of elements Cd and S and the other
mainly of Cd and Se [(19), section MM1]. This
corresponds to a continuous gradient of bandgaps
spanning from 1.74 to 2.42 eV along their length
(Fig. 1A). After transfer to a Si/SiO2 substrate,
electron-beam lithography is used to fabricate an
array of parallel In/Au electrodes on the nano-
wire (Fig. 1B) [(19), section MM2]. To achieve
stable electrical contacts, the nanowires are treated
under nitrogen plasma, followed by immersion
in ammonium sulfide solution immediately prior
to metallization. The device is then encapsulated
in Al2O3 by atomic layer deposition, to further
enhance measurement stability [(19), section ST1].
Typical photodetector units, defined as between
two neighboring electrodes, exhibit photorespon-
sivities of up to ∼1.4 × 104 A W−1 (Fig. 1C and fig.
S10) with a fast response and recovery time (∼1.5
and ∼3.5 ms, respectively; Fig. 1D). After fabrica-
tion, the spectrometer is calibrated by measuring
the photocurrent as a function of wavelength
for each of the n units [(19), section MM3]; these
spectral response functions, Ri(l), where (i = 1, 2,
… n), exhibit cutoff wavelengths that vary along
the length of the nanowire (Fig. 1E).

During operation of the spectrometer (Fig. 1F),
incident light represented by an unknown func-
tion, F(l), illuminates the device. Owing to the
small physical dimensions of the nanowire, we
consider that the flux is spatially uniform across
the device (fig. S6). A data selector scans the
photocurrent generated between each electrode
pair, followed by signal processing. The measured
photocurrent data, together with the precalibrated
response functions, are then processed (Fig. 1, G
to J) to reconstruct F(l) by solving a system of
linear equations:

l2
∫
l1

F ðlÞRiðlÞdl ¼ Iiði ¼ 1; 2; 3…; nÞ

ð1Þ

where l1 and l2 define the spectrometer’s op-
erational wavelength range. Note that the re-
construction is only possible for incident-light
wavelengths within this range. The photocurrent
Ii is the integral of F(l)Ri(l) over the wavelength
range (Fig. 1G, right-hand panels). For a spec-
trometer with n photodetector units, there are n
sets of equations. Solving these equations by or-
dinary noniterative methods is liable to breakdown
because measurement errors in both Ri(l) and Ii
make the equations ill-posed (6, 20, 21). In this
case, the reconstructed target spectrum is fully
distorted at the existing system noise level (fig. S11).
Further to minimizing measurement instabilities
through optimizing fabrication, we introduce
an adaptive Tikhonov regularization scheme to
reduce the influence of these errors during the
reconstruction [(19), section MM4 and fig. S12].
The algorithm uses a linear combination of Gaussian
basis functions with different amplitudes to fit
the target spectrum (Fig. 1J).

Yang et al., Science 365, 1017–1020 (2019)

6 September 2019

1 of 4

Downloaded from https://www.science.org at Huazhong University of Science and Technology on October 19, 2026

<!-- page: 2 -->

RESEARCH | REPORT
Wedemonstratethecapabilitytoreconstruct isequivalenttotheoptimalbandwidthofbasis creasedto10nm(fig.S13).Despiteareductionin
variedincident-lightspectrausingtwodifferent functions,whichare∼8.5nmand7nmforthe footprintofabouttwotothreeordersofmagni-
nanowirespectrometerscontaining30and38 30-unitand38-unitspectrometer,respectively. tude,suchresolutioniscomparabletothatofother
photodetectorunits(Fig.2).Inresolvingmono- Thespectrometerscanresolvetwopeaksaround visible-rangespectralreconstructionmicrospec-
chromatic light (Fig.2A), the minimum recon- 570nmseparatedby15nm(Fig.2B);peaksbe- trometers,andcommerciallyavailablecentimeter-
structedfullwidthathalfmaximum(FWHM) comeindistinguishableoncetheseparationisde- scalesystems(tableS1).Continuousbroadband
Downloaded from https://www.science.org at Huazhong University of Science and Technology on October 19, 2026
Fig.1.Nanowirespectrometerdesign.(A)Real-colorphoto- indicate10and90%ofpeakvalue,asusedforcalculatingtherise
|     |     | (1.5ms)andfalltime(3.5ms).(E)NormalizedspectralresponsesR |     |     | i(l) |
| --- | --- | --------------------------------------------------------- | --- | --- | ---- |
luminescence(PL)imageofatypicalcompositionallygraded
CdSxSe 1-xnanowireandcorrespondingspectracollectedfrom ofeachconstituentunitinatypicalspectrometer,withcutoff
markedrepresentativeregions(spotsize∼5mm).Scalebar:20mm.
wavelengthsvaryingcontinuouslyalongthenanowire.(F)Operational
(B)Fluorescentmicrograph(top)ofatypicalnanowirespectrometer, schematicofthenanowirespectrometer.(G)Simulatedspectral
incorporatedintoapackagedchip.Scalebar:10mm.(C)I-Vcurves responseR i(l)andphotocurrentI
i.Photocurrentisequaltothered
measuredbetweentwotypicalneighboringelectrodesatthered(CdSe) area,whichindicatestheintegralresponsestotheincidentlight.
|     |     | (H)MathematicaldescriptionoftherelationbetweenF(l),R |     |     | i(l),and |
| --- | --- | ---------------------------------------------------- | --- | --- | -------- |
endofthenanowire,illuminatedwithdifferentintensitiesof490-nm
I
light.(D)Timeresponseofthesamephotodetectorunitunderpulsed i.(I)Spectralreconstructionbysolvingtheequationset.(J)Recon-
incidentlight(490nm,0.3mWcm−2)under0.5-Vbias.Dottedlines structedspectrumofthesimulatedincidentlightF(l).
| A   | B   | C   | D   |     |     |
| --- | --- | --- | --- | --- | --- |
0.05
|     |     | R e co n st r u ct io | n  f ro m  3 8  u n its | R e co n st r u ct io | n  f ro m  3 8  u n its |
| --- | --- | --------------------- | ----------------------- | --------------------- | ----------------------- |
0.20 R e c o n s t r u c t i o n   f r o m     3 0   u n i t s 0.20 R e c o n s t r u c t i o n   f r o m     3 0   u n i t s ).u.a( ytisnetni dezilamroN 1.2
R e c o n s t r u c t i o n   f r o m     3 8   u n i t s R e c o n s t r u c t i o n   f r o m     3 8   u n i t s C o n ve n t io n a l  sp e c tro m e te r C o n ve n t io n a l  sp e c tro m e te r
Conventional spectrometer Conventional spectrometer 0.04
1.0
| ).u.a( ytisnetnI 0.15 | ).u.a( ytisnetnI 0.15 | ).u.a( ytisnetnI |     |     |     |
| --------------------- | --------------------- | ---------------- | --- | --- | --- |
15 nm
|      |      | 0.03 | 0.8 |     |     |
| ---- | ---- | ---- | --- | --- | --- |
| 0.10 | 0.10 |      | 0.6 |     |     |
0.02
8.5 nm 7 nm
0.4
| 0.05 3 nm | 0.05 | 0.01 |     |     |     |
| --------- | ---- | ---- | --- | --- | --- |
0.2
| 0.00 | 0.00 | 0.00 | 0.0 |     |     |
| ---- | ---- | ---- | --- | --- | --- |
510 540 570 600 630 510 540 570 600 630 510 540 570 600 630 510 540 570 600 630
Wavelength (nm) Wavelength (nm) Wavelength (nm) Wavelength (nm)
Fig.2.Characterizationofnanowirespectrometers. (B)Twomixednarrow-bandsignals,withpeaksseparatedby15nm,
(A)Measurementandreconstructionofasinglespectralpeak areresolvedbythedevicesfrom(A).(CandD)Spectrumofa
at560nmusinga30-and38-unitdevice,relativetothe broadbandlightsignal(C)andspectraofarangeofmonochromatic
samesignalmeasuredbyaconventionalspectrometer(Thorlabs peaksacrosstheoperationalwavelengthspan(D)asmeasured
CCS100,0.5-nmwavelengthaccuracy).ArrowsindicateFWHM. andreconstructedusingthe38-unitdevice.
Yangetal.,Science365,1017–1020(2019)
|     | 6September2019 |     |     |     | 2of4 |
| --- | -------------- | --- | --- | --- | ---- |

<!-- page: 3 -->

R ES E A RC H | R E PO R T

spectra can also be measured and reconstructed
(Fig. 2C).

A number of routes exist to improve the res-
olution and reconstruction accuracy [(19), section
ST2], through either collecting a greater quantity
of measured data [Ri(l) and Ii] or reducing the
prevalence and impact of measurement errors.
The former can be achieved by increasing n, as
demonstrated through comparison of the 30- and
38-unit devices (Fig. 2, A and B) as well as device
simulations (fig. S14), or by increasing the sam-
pling resolution in Ri(l). Addressing the latter,
photocurrent magnitude and stability could be
enhanced through further optimization of the
nanowire growth or device fabrication and pas-
sivation. Additionally, at the calibration stage, a
light source with a narrower linewidth would
reduce errors arising in Ri(l), while advanc-
ing the algorithm could enable more intelligent
dampening of errors during the reconstruction
process.

Monochromatic reconstruction performance
remains consistent across the spectrometer’s
130-nm bandwidth (Fig. 2D). Note that the spec-
tral range is primarily limited by the material
composition used in our nanowires. This could
be readily increased by choosing other mate-
rial compositions such as ZnxCd1-xSySe1-y (1.74 to
3.54 eV) (15), InxGa1-xN (0.7 to 3.43 eV) (16), and
Si1-xGex (0.66 to 1.12 eV) (11), enabling devices with
spectral responses spanning from ultraviolet
to infrared. Furthermore, in defining a bespoke

set of spectral responses for each spectrometer,
the calibration procedure acts to negate uncon-
trolled nanowire growth defects or minor fabri-
cation variations between devices. This presents
a considerable advantage in the device manu-
facturability, taken alongside the scalability of
all fabrication processes involved [(19), section
ST4]. Correspondingly, reconstruction accuracy
is reproducible across two devices with the same
unit number (fig. S15). Additionally, potential
failure of individual units can be recognized and
mitigated by the algorithm with minimal loss of
reconstruction accuracy (fig. S16). Performance of
the spectrometers remains stable over 2 months,
maintaining peak positional accuracy within 1 nm
without recalibration (fig. S17).

In many fields, such as astronomy (22), pre-
cision agriculture (23), and nanophotonics (24),
spectral imaging [(19), section ST3] is in high
demand to cross-analyze spectral and spatial in-
formation. We demonstrate spectral imaging using
our 38-unit nanowire spectrometer by means
of a spatial point-scanning strategy. An image is
focused by a lens onto the device, which is then
scanned across the focal plane on centimeter scales
(Fig. 3A). In this scheme, the resolution is defined
by the mapping step used, which can be equal to
or larger than the device footprint; here we use
a step of 0.3 mm. Photocurrents measured at each
mapping step are recorded in a three-dimensional
(x, y, Ii) data cube (Fig. 3B). This initial cube is
then converted to a spectral data cube (x, y, l)

Fig. 3. Scanning spectral imaging at the macroscale. (A) Schematic of spectral imaging by our
nanowire spectrometer. A bandpass filter is used to remove signals outside the detectable range of
the spectrometer. Spectral imaging is conducted by scanning the nanowire spectrometer on the
focal plane in a serpentine pattern. (B) Each pixel contains a photocurrent value from each
photodetector unit, forming an initial data cube. (C) A spectral data cube is computationally
reconstructed from the photocurrent data cube. (D) A series of reconstructed images at selected
wavelengths. The intensity range of these images is normalized. (E) Pseudo-colored spectral image
converted from the spectra according to CIE color matching functions. (F) Spectra of points A and B
in (E), measured by a nanowire spectrometer and a conventional spectrometer.

by the reconstruction algorithm (Fig. 3C). Cross
sections of this cube in the x-y plane are equiv-
alent to single-wavelength spatial mapping (Fig.
3D). Applying standardized [International Com-
mission on Illumination (CIE)] color-matching
functions to the spectral cube produces a pseudo-
colored image that is consistent with the original
photograph (Fig. 3E). In addition, the recon-
structed spectra are in good agreement with
conventional spectrometer measurements of the
same points (Fig. 3F).

Furthermore, we demonstrate in situ, micrometer-
scale spectral imaging using our nanowire spec-
trometer, which has long been a great challenge
across fields such as cytobiology and biomedicine
(25, 26). Given that the typical footprint of the
spectrometers is between 50 and 100 mm, the
scanning method above must be adapted to
achieve these resolutions. We adopt a shift reg-
ister strategy, which sequences the measured
photocurrent data with the measurement loca-
tion for each unit (Fig. 4A). The spectral image
data cube is reconstructed from the overlapping
register region of the initial photocurrent data
cube (Fig. 4B). The scanning step can be any in-
teger multiple of the electrode array’s pitch, mean-
ing that the maximum resolution is limited by the
width of one unit (~1 mm for current devices).

A red onion cell membrane, featuring naturally
colored cells surrounded by transparent cells, is
mounted onto the holder and positioned over
the nanowire spectrometer with a gap of several
micrometers (Fig. 4, C and D). During imaging,
the nanowire spectrometer scans across the x-y
plane beneath the membrane surface, under il-
lumination by white light through the aperture,
with a fixed mapping step (Fig. 4E). In this case, a
step size of 10 units is chosen to shorten imaging
time and avoid the cell membrane drying out
during the measurement. Constrained by our
stage setup, imaging time is currently limited by
the movement and adjustment between points.
More sophisticated scanning or imaging tech-
nologies [(19), section ST3] would allow higher-
resolution scans within the same time frame.
High-speed measurement could also be achieved
through the development of a snapshot spectral
imaging system based on a two-dimensional
spectrometer array. The intensity maps at fixed
wavelengths and reconstructed absorption spectra
for different points on the onion cells (Fig. 4, F and
G) illustrate the potential of these spectrometers
to obtain spectral images at the cellular level.

The use of single compositionally engineered
nanowires enables an entire spectroscopy system
to be miniaturized down to a scale of tens of
micrometers, which could open new opportu-
nities for almost any miniaturized spectroscopic
application, including lab-on-a-chip systems, drones,
implants, and wearable devices. Our proof of con-
cept demonstrates a simple, versatile platform
that can be expanded upon through a number of
avenues by altering either the hardware or soft-
ware of the system. Our study offers a practical step
forward for other light-sensitive nanomaterials
to be directly exploited for customized design of
ultraminiaturized spectroscopy systems.

Yang et al., Science 365, 1017–1020 (2019)

6 September 2019

3 of 4

Downloaded from https://www.science.org at Huazhong University of Science and Technology on October 19, 2026

<!-- page: 4 -->

R ES E A RC H | R E PO R T

Fig. 4. Spectral imaging at the micrometer scale. (A) Schematic illustrating the shift
register scanning strategy used when required pixel size is less than the spectrometer length.
(B) Initial photocurrent data cube; each layer is shifted as each pixel is scanned by each unit in
turn. (C) Schematic of the operation of cell mapping. (D) Photograph of the cell-mapping
apparatus. (E) Micrograph of a naturally pigmented red onion cell surrounded by transparent cells.
Scale bar: 50 mm. (F) Absorption spectral images of the onion cell at selected wavelengths.
Pixel intensity range of these images is normalized. (G) Reconstructed absorption spectra from
different parts of the red onion cells.

RE FE RENCES AND N OT ES
1. N. Savage, Nat. Photonics 3, 601–602 (2009).
2. R. F. Wolffenbuttel, IEEE Trans. Instrum. Meas. 53, 197–202

7. U. Kurokawa, B. I. Choi, C.-C. Chang, IEEE Sens. J. 11,

1556–1563 (2011).

8. F. Gu, H. Yu, W. Fang, L. Tong, Appl. Phys. Lett. 99, 181111

(2004).

3. O. Manzardo, H. P. Herzig, C. R. Marxer, N. F. de Rooij, Opt.

Lett. 24, 1705–1707 (1999).

4. H. Y. Zhang, X. L. Wang, J. Soos, J. Crisp, Proc. SPIE 2475,

376–383 (1995).

5. D. Sander, J. Muller, Sens. Actuators A Phys. 88, 1–9 (2001).
6.

J. Bao, M. G. Bawendi, Nature 523, 67–70 (2015).

(2011).

9. P. Ren et al., Adv. Mater. 26, 7444–7449 (2014).
10. X. Hu et al., Adv. Opt. Mater. 6, 1800293 (2018).
11. C. J. Kim et al., Adv. Mater. 23, 1025–1029 (2011).
12. B. Tian, T. J. Kempa, C. M. Lieber, Chem. Soc. Rev. 38, 16–24

14. C.-Z. Ning, L. Dou, P. Yang, Nat. Rev. Mater. 2, 17070

(2017).

15. Z. Yang et al., Nano Lett. 11, 5085–5089 (2011).
16. T. Kuykendall, P. Ulrich, S. Aloni, P. Yang, Nat. Mater. 6,

951–956 (2007).

17. F. Gu et al., J. Am. Chem. Soc. 133, 2037–2039 (2011).
18. Z. Yang et al., Nano Lett. 14, 3153–3159 (2014).
19. See supplementary materials.
20. T. Yang, C. Li, Z. Wang, H. Ho, Optik 124, 1377–1385

(2013).

21. C. C. Chang, H. N. Lee, Opt. Express 16, 1056–1061 (2008).
22. N. Blind, E. Le Coarer, P. Kern, S. Gousset, Opt. Express 25,

27341–27369 (2017).

23. D. J. Mulla, Biosyst. Eng. 114, 358–371 (2013).
24. J. S. Bouillard, S. Vilain, W. Dickson, A. V. Zayats, Opt. Express

18, 16513–16519 (2010).

25. A. S. Stender et al., Chem. Rev. 113, 2469–2527 (2013).
26. A. T. Harris, Cytometry A 69, 872–879 (2006).
27. Z. Yang et al., Data for: Single-nanowire spectrometers,
Apollo - University of Cambridge Repository (2019);
https://doi.org/10.17863/CAM.43168.

AC KNOWLED GME NTS

We thank Y. Ye, H. Jussila, A. Ali, S. Gao, X. Chen, G. Hu, Y. Wang,
G. Gordon, J. Pan, J. Liu, B. Chen, S. Baig, and H. Joyce for
discussion and G. Rughoobur and X. Wu for use of the probe
station. Funding: Z.Y. acknowledges support from Cambridge
Trust; T.A.-O. from EPSRC (EP/L016087/1); J.A.-W. from the Royal
Commission for the Exhibition of 1851; C.W. from the CRUK Pioneer
Award (C55962/A24669); A.V.Z. from EPSRC (EP/M013812/1);
Z.S. from Business Finland (A-Photonics), Academy of Finland, the
ERC (834742), and the EU Horizon 2020 (820423) T.H. from the
Royal Academy of Engineering; and Q.Y. and T.H. from the Royal
Society. Author contributions: Z.Y. and T.A.-O. contributed equally
to this work. Z.Y. conceived the spectrometer concept, performed
experiments, analyzed data, and prepared figures. T.A.-O. fabricated
and characterized devices and analyzed data. H.C. and M.O.
developed the MATLAB program. T.H. supervised the project and
advised on device optimization. F.G., J.A.-W., C.W., P.W., A.V.Z.,
and W.C. provided measurement support. X.W., S.H., M.Z., T.-C.W.,
L.D., Z.S., Q.Y., and L.T. contributed to the interpretation of the
data. Z.Y., T.A.-O., Z.S., and T.H. wrote the manuscript, with
contributions from all other coauthors. Competing interests: The
invention described in this report was the subject of a patent
filing (British Patent Application no. 1911736.5) in August 2019
(inventors: Z.Y., T.A.-O., and T.H.). Data and materials
availability: All data needed to evaluate the conclusions in the paper
are present in the main text or the supplementary materials. The
data used to create the plots in this manuscript are available in (27).

SUPPLEMENTARY MATERIALS

science.sciencemag.org/content/365/6457/1017/suppl/DC1
Materials and Methods
Supplementary Text
Figs. S1 to S18
Table S1
References (28–56)

(2009).

13. X. Zhuang, C. Z. Ning, A. Pan, Adv. Mater. 24, 13–33 (2012).

1 May 2019; accepted 12 August 2019
10.1126/science.aax8814

Yang et al., Science 365, 1017–1020 (2019)

6 September 2019

4 of 4

Downloaded from https://www.science.org at Huazhong University of Science and Technology on October 19, 2026

<!-- page: 5 -->

Single-nanowire spectrometers
Zongyin Yang, Tom Albrow-Owen, Hanxiao Cui, Jack Alexander-Webber, Fuxing Gu, Xiaomu Wang, Tien-Chun Wu,
Minghua Zhuge, Calum Williams, Pan Wang, Anatoly V. Zayats, Weiwei Cai, Lun Dai, Stephan Hofmann, Mauro Overend,
Limin Tong, Qing Yang, Zhipei Sun, and Tawfique Hasan

Science 365 (6457), .  DOI: 10.1126/science.aax8814

Miniaturizing spectrometers
Spectroscopy is a ubiquitous characterization tool spanning most scientific and many industrial disciplines.
Most handheld spectrometers are based on tabletop optical components, which limits the scale to which these
spectrometers can be shrunk. To address the desire for miniaturized spectrometers with a micrometer-scale (and
smaller) footprint, Yang et al. developed such a microspectrometer based on single, compositionally engineered
nanowire. This result is a practical step forward for the use of other light-sensitive nanomaterials for such ultra-
miniaturized spectroscopy platforms.

Science, this issue p. 1017

View the article online
https://www.science.org/doi/10.1126/science.aax8814
Permissions
https://www.science.org/help/reprints-and-permissions

Use of this article is subject to the Terms of service

Science (ISSN 1095-9203) is published by the American Association for the Advancement of Science. 1200 New York Avenue NW,
Washington, DC 20005. The title Science is a registered trademark of AAAS.

Copyright © 2019 The Authors, some rights reserved; exclusive licensee American Association for the Advancement of Science. No claim
to original U.S. Government Works

Downloaded from https://www.science.org at Huazhong University of Science and Technology on October 19, 2026
