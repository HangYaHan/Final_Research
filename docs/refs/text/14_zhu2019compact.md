# 14 Compact CMOS spectral sensor for the visible spectrum

- PDF: `docs/refs/papers/14_zhu_2019_compact_cmos_spectral_sensor.pdf`
- Authors: Zhu, Yibo; Lei, Xin; Wang, Ken Xingze; Yu, Zongfu
- Year: 2019
- Venue: Photonics Research
- DOI: 10.1364/PRJ.7.000961

<!-- page: 1 -->

| Research |     | Article |     |     |     |     |     |     |     |     | 961 |
| -------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Vol.7,No.9/September2019/PhotonicsResearch
| Compact |     |     | CMOS | spectral |     |     | sensor |     | for the | visible |     |
| ------- | --- | --- | ---- | -------- | --- | --- | ------ | --- | ------- | ------- | --- |
spectrum
| YIBO ZHU,1,4,† |     | XIN | LEI,1,† KEN | XINGZE | WANG,2,5 |     | ZONGFU |     | YU 3 |     |     |
| -------------- | --- | --- | ----------- | ------ | -------- | --- | ------ | --- | ---- | --- | --- |
AND
1CoherentAILLC,RedwoodCity,California94065,USA
2SchoolofPhysics,HuazhongUniversityofScienceandTechnology,Wuhan430079,China
3DepartmentofElectricalandComputerEngineering,UniversityofWisconsin–Madison,Madison,Wisconsin53705,USA
4e-mail:yibo@coherent.ai
5e-mail:wxz@hust.edu.cn
Received13May2019;revised26June2019;accepted3July2019;posted3July2019(Doc.ID367408);published5August2019
Acompactsingle-shot complementary metal-oxide semiconductor (CMOS) spectral sensor for the visible range
400–700
(wavelength nm) is presented. The sensor consists of two-dimensional silicon nitride-based photonic
crystal(PC)slabsatopCMOSphotodetectors.ThePCslabsarefabricatedusingone-steplithographyandame-
nable to monolithic integration into CMOS image sensors. Featuring a small footprint of 300 μm×350 μm,
400–700
the sensor can successfully measure the spectra over the wavelength range with a best resolution of
1 nm. The footprint of the sensor may be further reduced to enable hyperspectral imaging with high spatial
| resolution. |     | ©2019ChineseLaserPress |     |     |     |     |     |     |     |     |     |
| ----------- | --- | ---------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
https://doi.org/10.1364/PRJ.7.000961
| 1. INTRODUCTION |     |     |     |     |     |     | 2. RESULTS |     |     |     |     |
| --------------- | --- | --- | --- | --- | --- | --- | ---------- | --- | --- | --- | --- |
Hyperspectralsensorsproviderichspectralinformationandare A. Operation Principle
thus applied broadly in object recognition, food inspection, EachPCslabisdesignedtoexhibitauniquetransmissionspec-
mineral identification, and so on [1–17]. Conventional spec- trum. The spectra of all the PC slabs exhibit a diverse range
trometersusingbulkydiffractiveopticsarecostlyandnotame- of spectral features and constitute a sampling basis (T). To
(I),
nable to miniaturization. Integrating microscale optical filters measure an unknown light spectrum the CMOS light-
P
ontophotodetectorscanconvertacomplementarymetal-oxide sensing pixelsmeasure the intensity of the light transmitted
semiconductor (CMOS) image sensor into a compact hyper- through the PC slabs. Unlike the sampling basis used in con-
spectral sensor, and potentially a hyperspectral image sensor. ventional spectrometers, such as narrow bandpass filters, our
Typically, obtaining a high spectral resolution requires a large sampling basis relies on randomness to create uncorrelated
number of narrowband filters; thus, the spatial resolution is features over a wide range, rendering it appropriate to use ad-
deteriorated.Recently,itwasreportedthatbysamplingthein- vanced signal processing methods such as compressed sensing
[18–23]
cidentlightusingtwo-dimensional(2D)photoniccrystal(PC) to recover the incident spectrum. The light intensity
slabs with random transmission spectra, the spectral informa- P isanintegraloftheincominglightintensityi(cid:1)λ(cid:3)multiplied
t(cid:1)λ(cid:3).
tion of the incident light can be well retained and recovered by the transmission of the PC This integral can be ap-
n
[18,19].Limitedbyitsphotonics designandthe highabsorp- proximated discretely as the sum of the products of light
tionofamorphoussiliconusedinPCslabs,thepreviouswork intensity i and PC transmission t [Eq. (1)], with λ from
|     |     |     |     |     |     |     |     | λ   |     | λ   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     | λ   | λ   | n   |     |     |
[19] demonstrated a limited operation bandwidth. For most 1 to n, where is the number of the spectral bands to be
| practicalapplications,thespectralbandwidthmustbeextended |     |               |         |          |     |     | reconstructed: |     |     |     |     |
| -------------------------------------------------------- | --- | ------------- | ------- | -------- | --- | --- | -------------- | --- | --- | --- | --- |
| significantly                                            | and | the footprint | further | reduced. |     |     |                | Z   |     |     |     |
Xλ
|     |     |     |     |     |     |     |     |     | λ   | n   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
In t h i s p ap e r , w e p re se n t a c om p a c t P C -s l a b -ba s e d C M O S P ni(cid:1)λ(cid:3)t(cid:1)λ(cid:3)q(cid:1)λ(cid:3)dλ≈ i t q (cid:4)T I :
|            |                |              |                |                  |              | 0–   |     | (cid:4) |     | λ λ λ     | 1×n n×1 (1) |
| ---------- | -------------- | ------------ | -------------- | ---------------- | ------------ | ---- | --- | ------- | --- | --------- | ----------- |
| spec tra l | s e n so r [ F | i g. 1 (a )] | f o r th e vis | i b le sp ec t r | u m r a n ge | ( 40 |     | λ       |     |           |             |
|            |                |              |                |                  |              |      |     |         | 1   | λ(cid:4)λ |             |
700 nm wavelength) with a best spectral resolution of 1 nm. 1
300 μm×350 μm, Themeasuredsignalisafunctionofthesensitivityq(cid:1)λ(cid:3)ofthe
| Featuring | a small | footprint | of  |     | the | spectral |     |     |     |     |     |
| --------- | ------- | --------- | --- | --- | --- | -------- | --- | --- | --- | --- | --- |
sensor consists of an array of 2D PC slabs atop CMOS photo- photodetectors.Forsimplicity,hereinafter,thetransmissionof
detectorswithoutmechanicallymovingparts[Figs.1(b)and1(c)]. thePCslabsimpliestheaggregatedtransmissionincludingthe
factorofq(cid:1)λ(cid:3).Foratotalmofdifferentsubpixels,anm-element
| Unlike mostof | the | traditional | spectralsensors | that | require | scan- |     |     |     |     |     |
| ------------- | --- | ----------- | --------------- | ---- | ------- | ----- | --- | --- | --- | --- | --- |
P
ning, our sensor can measure a spectrum in a single shot. vector m can be read from the image pixels in a single shot.
2327-9125/19/090961-06Journal©2019ChineseLaserPress

<!-- page: 2 -->

962

Vol. 7, No. 9 / September 2019 / Photonics Research

Research Article

Fig. 1.
Sensor operating principle and device images. (a) Sensor operating principle and schematics. The spectral sensor consists of an array of PC
slabs atop a CMOS image sensor. The transmission spectra of the PC slabs differ significantly from each other and form a sampling basis T . For an
incident light, the pixel values of the sensor and the sampling basis T are used to infer the unknown spectrum of the light. (b) Device photograph.
The sensor consists of an array of PC slabs fabricated on a SiNx∕quartz substrate, placed on a CMOS image sensor. (c) Optical micrograph of a PC
slab array.

We can express all the measurements using a set of linear equa-
tions T m×nI n×1 (cid:4) Pm. The PC transmission matrix T m×n is ob-
tained from calibration. Our goal is to solve for the unknown
spectrum I n×1. It is generally an underdetermined problem that
can be solved using many existing techniques [18].

B. Numerical Simulation
To maximize the likelihood of a successful reconstruction of
i(cid:1)λ(cid:3), each row in the matrix T m×n should exhibit minimal cor-
relation. This can be realized by designing the transmission
spectra of the PC structures to exhibit as many random and
uncorrelated features as possible. Hence, we used a high-index
material as the PC slabs because it supports more resonant
modes, and therefore more spectral features. It is noteworthy
that the spectral randomness and total transmitted signal inten-
sity are degraded by light absorption by materials of the PC
slabs. Among typical Si-based dielectrics and semiconductors,
SiNx exhibits both a reasonably large real part and a small
imaginary part of the refractive index. It can be used to create
highly random transmission spectra into the short wavelength
range and encompass the entire visible spectrum of 400–
700-nm wavelength. Furthermore, as SiNx is typically used
as anti-reflection coating on CMOS imaging sensors,
it is
readily available in the CMOS fabrication process.

To obtain more insights on whether SiNx is more appropri-
ate than other Si-based materials for the spectral sensor, we
first theoretically studied the performance of four materials

including amorphous Si (α-Si), silicon carbide (SiC), silicon
dioxide (SiO2), and SiNx. In our simulation, the device from
the top to the bottom consisted of a 400 nm thick SiNx layer,
a 1 μm thick SiO2 layer, and a silicon substrate. The transmis-
sion spectra were measured at the interface of the glass and the
silicon substrate. Figure 2(a) shows the experimentally mea-
sured real parts (n) and imaginary parts (k) of the refractive
indices of these four materials deposited using chemical vapor
deposition. As evident from its large k value (k > 0.4), α-Si
would be strongly absorptive at wavelengths shorter than
550 nm, rendering it ineffective for spectral reconstruction in
that range. More quantitatively, we studied the performances of
SiC, SiO2, and SiNx in spectral sensing. We chose 42 different
PC structures by linearly varying the period of the rectangular
lattice from 0.4 to 1.0 μm. Additionally, square holes or pillars
of lengths ranging from 80 to 700 nm were patterned at the
centers of the PC unit cells. For these three materials, the same
set of 42 PC geometries was used to build the sampling basis
T 42×301 in the 400–700-nm wavelength range with a step of
1 nm. The overall spectral profile was affected mainly by the
lattice periodicity, while it was less sensitive to the center pat-
tern geometry. Thus, slight variation in the center pattern
geometry would not drastically impact the sensing performance
and we did not perform finer tuning of the geometry other than
varying the period size. Figure 2(b) presents the simulated
transmission spectra of the PC slabs. As expected, the SiNx
and SiO2 PC slabs indicated higher transmissions than the

<!-- page: 3 -->

Research Article

Vol. 7, No. 9 / September 2019 / Photonics Research

963

Fig. 2. Transmission of PC slabs fabricated using different materials. (a) The real parts and imaginary parts of refractive indices for α-Si, SiNx,
SiC, and SiO2 deposited using chemical vapor deposition. (b) Representative transmission spectra for SiNx, SiO2, and SiC by numerical simulation.
(c) Mapping of correlation coefficients between each pair of the 42 simulated transmission spectra in different wavelength ranges. Blue indicates weak
or negative correlation; red indicates strong positive correlation. For each mapping plot, the value on the secondary diagonal is the mean value of
this matrix.

SiC PC slabs, particularly at shorter wavelengths, while the SiC
spectra were more random at longer wavelengths.

To further characterize the performance of these materials,
we performed spectral sensing in 400–500 nm, 500–600 nm,
and 600–700 nm wavelength ranges, corresponding to the
blue, green, and red tinges, respectively. Figure 2(c) presents the
mapping of the correlation coefficients rij (cid:4) Ef(cid:5)t i − E(cid:1)t i(cid:3)(cid:6) ·
(cid:5)t j − E(cid:1)t j(cid:3)(cid:6)g∕(cid:1)δiδj(cid:3) for each pair of two rows in the T matrix
in different wavelength ranges, where t i is the transmission of
the ith PC slab, E indicates the average, and δ indicates the
standard deviation. Statistically, an r value smaller than 0.5 in-
dicates a moderate or weak correlation; therefore, in Fig. 2(c),
the blue corresponds to r values smaller than 0.5 and indicates
good designs. For the entire 400–700-nm spectral range, the
mean values of the correlation coefficient are 0.84, 0.49, and
0.35 for PC slabs fabricated using SiC, SiO2, and SiNx, respec-
tively. Specifically, for the SiC PC slabs, the undesirable high
correlation is due to the strong absorption in the shorter wave-
length range. For the SiO2 PC slabs, the correlation increases
significantly in the longer wavelength range because, for a given

film thickness, a small refractive index can support fewer num-
ber of optical modes in the long wavelength range than in the
short one. Overall, the T matrix of the SiNx PC slabs maintains
low mutual correlation values in all spectral ranges and is most
promising for spectral recovery.

Next, we reconstructed the simulated optical spectra using
these T matrices. Figure 3(a) plots the reconstruction results of
simple spectra in the 400–500 nm, 500–600 nm, and 600–
700 nm wavelength ranges. The T matrices (T 42×301) included
the spectra of all of the 42 PC structures in the wavelength
range of 400–700 nm with a step of 1 nm. Furthermore,
we included measurement noise in our simulation. We added
random noises of relative amplitude within (cid:7)1.5% to both the
calibration and measurement processes. The underdetermined
equations were solved subject to regularizations as detailed in
Refs. [18,19], exploiting the mathematical properties of the
spectra (e.g., the smoothness) as prior knowledge. For both
the SiNx and SiO2 PC slabs, their T matrices reconstructed
the spectra in all of the three wavelength ranges excellently,
with errors ∼2%. The SiC PC slabs could recover the spectra

<!-- page: 4 -->

964 Vol.7,No.9/September2019/PhotonicsResearch Research Article
Fig. 3. Simulated spectra reconstruction results. (a) Reconstruction of a three-peak spectrum in different spectral ranges using three different
materials.SiC-basedPCexhibitslargeerrorinthe400–500-nmrange.(b)and(c)ReconstructionofamorecomplexspectrumusingfewerPCslabs.
The SiN PC slab achieves significantly higher reconstruction accuracy than SiO and SiC when the PC number is reduced to 12. The
|     | x   |     |     |     |     |     |     | 2   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
reconstructionerrorpresentedhereiscalculatedusingkI −I Rk1 ∕kI 0k1,whereI isthesimulatedspectrum,I isthereconstructedspectrum,
|     |     |     |     |     | 0   |     | 0   |     |     | R   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
andkxk1 indicatestheL-1normofx.In(a)and(b),thesolidlinesindicateoriginalsimulatedspectra,whilecirclesrepresentrecoveredspectra.
with high accuracy in the 600–700 nm range but the error lithographically and transferred onto the SiN layer using
x
increased significantly for the shorter wavelengths, which was reactive ion etching. The fabricated PC slabs were then at-
respectively 4.2% and 35% for the 500–600 nm and 400– tached to the CMOS sensor for measurements. Figure 4(a)
500nmranges.ItisexpectedthattheSiCPCslabswouldpro- shows an image captured at the wavelength of 450 nm using
|     |     |     | SiN | SiO |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
duce less accurate results than the x and 2, because in thePCslab-mountedsensor.FourPCarrayswerefabricatedon
general the smaller correlation should benefit reconstruction. thischip,witheacharraycontaining42PCstructures.Within
It is counterintuitive that although the correlation of the SiC each array, small squares with different gray-scale values indi-
| T   | 400–500-nm |     |     |     |     |     |     |     |     |     |     |     |
| --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
matrix in the range was significantly smaller catethedifferenttransmissionratesofthePCstructuresatthis
than in the 500–600-nm range, the reconstruction error in wavelength.Figure4(b)isascanningelectronmicroscopyim-
the 400–500-nm range was much larger. Such a large error ageshowingthedetailedgeometryofarepresentativePCstruc-
should be attributed to the high absorption of SiC in the ture, while Fig. 4(c) is the transmission spectrum of this PC
shortwavelengthrange,wherethesignalismuchmoresuscep- structuremeasuredusingourCMOSimagesensor.Thetrans-
tible to noise, resulting in a severely degraded reconstruction. mission spectra of thePC slabswere calibratedusingamono-
|            |                   |     |         |        |       |        | chromator, | which | output | monochromatic | light of | wavelength |
| ---------- | ----------------- | --- | ------- | ------ | ----- | ------ | ---------- | ----- | ------ | ------------- | -------- | ---------- |
| Therefore, | an ideal material | to  | develop | the PC | slabs | should |            |       |        |               |          |            |
exhibitbothalargerealpartandasmallimaginarypartofthe from 400 to 700nm at a step of 1nm. The exposure time of
refractive index. At short wavelengths, the optical absorption theCMOSimagesensor(8bits)wasaconstantandsettoen-
|         |                      |     |          |          |     |          | sure that | the highest | pixelreading | in  | all of the images | didnot |
| ------- | -------------------- | --- | -------- | -------- | --- | -------- | --------- | ----------- | ------------ | --- | ----------------- | ------ |
| becomes | the limiting factor. | In  | addition | to using | 42  | PC slabs |           |             |              |     |                   |        |
for reconstruction, we also studied the effect of reducing the exceed255,sothatthepixelreadingsreflectedtheintensityof
number of PCs. It is highly desirable to use as few PC slabs the light received at different wavelengths. As the intensity
|              |             |          |     |         |            |      | of the monochromatic |     | light | output from | the monochromator |     |
| ------------ | ----------- | -------- | --- | ------- | ---------- | ---- | -------------------- | --- | ----- | ----------- | ----------------- | --- |
| as possible, | which would | maximize | the | spatial | resolution | that |                      |     |       |             |                   |     |
the sensor could offer for hyperspectral imaging. Figures 3(b) differedateachwavelength,thepixelvaluesdirectlyreadfrom
and 3(c) indicate that when the number of PCs was reduced CMOS sensor images were corrected by dividing the light
SiN intensities measured using a calibrated powermeter such that
| from 42 | to 12, the | x-based | structure | maintained |     | a much |     |     |     |     |     |     |
| ------- | ---------- | ------- | --------- | ---------- | --- | ------ | --- | --- | --- | --- | --- | --- |
higherreconstructionaccuracythanSiO
|     |     |     |     | 2andSiC,thusismore |     |     | the previous | equations | would | still be | valid. |     |
| --- | --- | --- | --- | ------------------ | --- | --- | ------------ | --------- | ----- | -------- | ------ | --- |
appropriate for developing hyperspectral sensing and imaging Thespectralresolutionofthesensorwascharacterizedusing
devices. monochromatic light [Fig. 4(d)]. The recovered spectra cor-
|                 |         |     |     |     |     |     | rectly identified | the        | center     | wavelengths, | and small     | shifts of |
| --------------- | ------- | --- | --- | --- | --- | --- | ----------------- | ---------- | ---------- | ------------ | ------------- | --------- |
| C. Experimental | Results |     |     |     |     |     |                   |            |            |              |               |           |
|                 |         |     |     |     |     |     | 1 nm in           | the center | wavelength | were         | unambiguously | resolved  |
SiN
Experimentally, we fabricated PC slabs using x and recon- fromthereconstructedspectra.Thisbenchmarkstheresolution
structed both narrowband and broadband spectra in different against the previous device employing Si PC slabs [19].
wavelengthranges.A400-nm-thickSiN
xwasfirstdepositedon Figures 4(e) and 4(f) present the narrow spectral peaks mea-
substrate.ThepatternontheSiN
afusedquartz x wasdefined suredbythepowermeterandrecoveredusingourminiaturized

<!-- page: 5 -->

Research Article

Vol. 7, No. 9 / September 2019 / Photonics Research

965

Fig. 4. Experimental results. (a) Image captured by the PC-slab-mounted CMOS image sensor at an illuminating wavelength of 450 nm.
(b) Scanning electron microscopy image of a PC slab. (c) Normalized transmission spectrum of the PC in (b) as measured using the CMOS image
sensor. The as-measured data are divided by the measured light power at each wavelength to achieve the corrected data for spectral reconstruction.
(d) Sensing of monochromatic light using the single-shot sensor. (e)–(h) Spectral sensing using 42 and 9 PC slabs. (e) and (f) Sensing of narrowband
(bandwidth ≈10 nm) spectra at 450 and 600 nm, respectively. (g) and (h) Sensing of broader band (bandwidth ≈40 nm) spectra at 500 nm. The
spectrum of (g) is achieved using a bandpass filter, while the spectrum of (h) is from a stack of colorful plastic films.

spectral sensor. The spectra were produced using bandpass fil-
ters with a full width at half-maximum (FWHM) of 10 nm,
centered at 450 and 600 nm, separately. As suggested by the
simulation, significantly less than 42 PC slabs can be used for
spectral sensing. Indeed, we demonstrated that the spectra re-
covered using as few as nine PC structures excellently matched
the ground truth. This was further corroborated by measuring
a bandpass spectrum centered at 500 nm with a broader
FWHM of 40 nm [Fig. 4(g)].

Finally, we tested our spectral sensor on a sample fabricated
using a stack of colorful plastic films. As shown in Fig. 4(h), the
spectrum of the plastic film stack primarily comprises a peak

centered at 500 nm with an FWHM of 40 nm; however,
the profile was different from that of the 500 nm bandpass
filter. In addition, unlike the bandpass filters above that sup-
pressed the transmission to below 0.01% outside the transmis-
sion band, the plastic films could not block the optical waves
well. Weak but legible signals spanning the entire 400–700-nm
range existed, except for the major peak centered at 500 nm.
In fact, most materials and objects around us can reflect or
transmit light waves in spectral ranges other than those corre-
sponding to our eye colors. Both spectra recovered using 42
and 9 subpixels reproduced the features of the spectra measured
using a powermeter, including the weak signals outside of the

<!-- page: 6 -->

966 Vol.7,No.9/September2019/PhotonicsResearch Research Article
“Review
range of the 500 nm peak. This also implies that in practical 6. N. A. Hagen and M. W. Kudenov, of snapshot spectral
imagingtechnologies,”Opt.Eng.52,090901(2013).
| applications, | prior | knowledge |     | about the | spectrum |     | to be mea- |     |     |     |     |     |     |     |     |
| ------------- | ----- | --------- | --- | --------- | -------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
7. N.A.Hagen,L.S.Gao,T.S.Tkaczyk,andR.T.Kester,“Snapshot
suredmayberequiredtosolvetheunderdeterminedproblem.
|               |     |             |      |             |       |          |        | advantage:       | a review  | of the      | light collection       |       | improvement | for        | parallel |
| ------------- | --- | ----------- | ---- | ----------- | ----- | -------- | ------ | ---------------- | --------- | ----------- | ---------------------- | ----- | ----------- | ---------- | -------- |
|               |     |             |      |             |       |          |        | high-dimensional |           | measurement | systems,”              |       | Opt. Eng.   | 51,        | 111702   |
| 3. SUMMARY    |     |             |      |             |       |          |        | (2012).          |           |             |                        |       |             |            |          |
|               |     |             |      |             |       |          |        | 8. N. K. Pervez, | W.        | Cheng,      | Z. Jia,                | M. P. | Cox, H.     | M. Edrees, | and      |
| To summarize, |     | our compact |      | CMOS-based  |       | spectral | sensor |                  |           |             |                        |       |             |            |          |
|               |     |             |      |             |       |          |        | I. Kymissis,     | “Photonic |             | crystal spectrometer,” |       | Opt.        | Express    | 18,      |
| could recover |     | the spectra | over | the visible | light | range    | (wave- |                  |           |             |                        |       |             |            |          |
8277–8285(2010).
length400–700nm)forbothnarrowbandandbroadbandsig-
9. B.Redding,S.F.Liew,R.Sarma,andH.Cao,“Compactspectrom-
nals.Furthermore,wedemonstratedtheuseofa3×3PCslab eterbasedonadisorderedphotonicchip,”Nat.Photonics7,746–751
| array to | recover | 301 spectral |     | bands | by exploiting |     | the math- | (2013). |     |     |     |     |     |     |     |
| -------- | ------- | ------------ | --- | ----- | ------------- | --- | --------- | ------- | --- | --- | --- | --- | --- | --- | --- |
10. D.M.Kita,B.Miranda,D.Favela,D.Bono,J.Michon,H.Lin,T.Gu,
| ematical    | properties | of the | incident | spectral | signal, |           | such as the |        |                       |     |     |          |         |         |         |
| ----------- | ---------- | ------ | -------- | -------- | ------- | --------- | ----------- | ------ | --------------------- | --- | --- | -------- | ------- | ------- | ------- |
|             |            |        |          |          |         |           |             | and J. | Hu, “High-performance |     | and | scalable | on-chip | digital | Fourier |
| smoothness. | Although   | each   | of       | the PC   | slabs   | presented | in this     |        |                       |     |     |          |         |         |         |
transformspectroscopy,”Nat.Commun.9,4405(2018).
| work is | still larger | than | a single | pixel, | the PC | structure | geom- |                |     |         |        |         |                |     |         |
| ------- | ------------ | ---- | -------- | ------ | ------ | --------- | ----- | -------------- | --- | ------- | ------ | ------- | -------------- | --- | ------- |
|         |              |      |          |        |        |           |       | 11. T. Pügner, | J.  | Knobbe, | and H. | Grüger, | “Near-infrared |     | grating |
etriescanbefurtherrefinedtoshrinktheareaofthenanostruc- spectrometer for mobile phone applications,” Appl. Spectrosc. 70,
tureswithoutdrasticallychangingtheoverallprofileofthePC 734–745(2016).
spectra.Also,theperiodsizes(400–1000nm)usedinthiswork 12. E.D.NelsonandM.L.Fredman,“Hadamardspectroscopy,”J.Opt.
maybefurtherreducedasallowedbymoreadvanced,industrial Soc.Am.60,1664–1669(1970).
A.Nitkowski,L.Chen,andM.Lipson,“Cavity-enhancedon-chipab-
13.
fabrication tools. Thus, it is possible to eventually scale the sorptionspectroscopyusingmicroringresonators,”Opt.Express16,
footprintofaPCslabtoasinglepixellevel(2–5μm).Assuch, 11930–11936(2008).
the PC-slab-based CMOS image sensors would enable hyper- Y.Chen,H.Lin,J.Hu,andM.Li,“Heterogeneouslyintegratedsilicon
14.
photonicsforthemid-infraredandspectroscopicsensing,”ACSNano
| spectral | imaging | without | exaggeratedly |     | sacrificing |     | the spatial |     |     |     |     |     |     |     |     |
| -------- | ------- | ------- | ------------- | --- | ----------- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
8,6955–6961(2014).
| resolution.Ontheotherhand,PCnanostructures |     |     |     |     |     |     | can befab- |     |     |     |     |     |     |     |     |
| ------------------------------------------ | --- | --- | --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
R.F.Wolffenbuttel,“State-of-the-artinintegratedopticalmicrospec-
| ricated monolithically |     | on  | photodetectors, |     | making | inexpensive |     | 15. |     |     |     |     |     |     |     |
| ---------------------- | --- | --- | --------------- | --- | ------ | ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
trometers,”IEEETrans.Instrum.Meas.53,197–202(2004).
manufacture possible. Therefore, our device provides a low 16. M.Florjan´czyk,P.Cheben,S.Janz,A.Scott,B.Solheim,andD.-X.
cost, compact, and portable solution to spectral sensing needs Xu,“Multiapertureplanarwaveguidespectrometerformedbyarrayed
in a wide range of applications, such as in remote sensing, Mach-Zehnder interferometers,” Opt. Express 15, 18176–18189
| pattern | recognition, | and | industry | inspection. |     |     |     | (2007). |     |     |     |     |     |     |     |
| ------- | ------------ | --- | -------- | ----------- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
17. S.-W.Wang,C.Xia,X.Chen,W.Lu,M.Li,H.Wang,W.Zheng,and
T.Zhang,“Conceptofahigh-resolutionminiaturespectrometerusing
| †These authors |     | contributed | equally | to  | this work. |     |     |     |     |     |     |     |     |     |     |
| -------------- | --- | ----------- | ------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
anintegratedfilterarray,”Opt.Lett.32,632–634(2007).
|     |     |     |     |     |     |     |     | 18. Z. Wang | and | Z. Yu, “Spectral |     | analysis | based | on compressive |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------- | --- | ---------------- | --- | -------- | ----- | -------------- | --- |
REFERENCES sensinginnanophotonicstructures,”Opt.Express22,25608–25614
(2014).
1. Z.Xia,A.A.Eftekhar,M.Soltani,B.Momeni,Q.Li,M.Chamanzar,S.
19. Z.Wang,S.Yi,A.Chen,M.Zhou,T.S.Luk,A.James,J.Nogan,W.
Yegnanarayanan,andA.Adibi,“Highresolutionon-chipspectroscopy
Ross,G.Joe,A.Shahsafi,K.X.Wang,M.A.Kats,andZ.Yu,“Single-
| based | on miniaturized |     | microdonut | resonators,” |     | Opt. | Express 19, |     |     |     |     |     |     |     |     |
| ----- | --------------- | --- | ---------- | ------------ | --- | ---- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
12356–12364(2011). shoton-chipspectralsensorsbasedonphotoniccrystalslabs,”Nat.
X.Gan,N.Pervez,I.Kymissis,F.Hatami,andD.Englund,“Ahigh- Commun.10,1020(2019).
2.
|     |     |     |     |     |     |     |     | 20. D. L. Donoho, | “Compressed |     | sensing,” | IEEE | Trans. | Inf. Theory | 52, |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------------- | ----------- | --- | --------- | ---- | ------ | ----------- | --- |
resolutionspectrometerbasedonacompactplanartwo-dimensional
photoniccrystalcavityarray,”Appl.Phys.Lett.100,231104(2012). 1289–1306(2006).
3. J.BaoandM.G.Bawendi,“Acolloidalquantumdotspectrometer,” 21. M.F.Duarte,M.A.Davenport,D.Takhar,J.N.Laska,T.Sun,K.F.
Nature523,67–70(2015). Kelly, and R. G. Baraniuk, “Single-pixel imaging via compressive
4. J. Oliver, W. Lee, S. Park, and H.-N. Lee, “Improving resolution of sampling,”IEEESignalProcess.Mag.25,83–91(2008).
U.Kurokawa,B.I.Choi,andC.Chang,“Filter-basedminiaturespec-
| miniature | spectrometers |     | by exploiting |     | sparse | nature | of signals,” | 22. |     |     |     |     |     |     |     |
| --------- | ------------- | --- | ------------- | --- | ------ | ------ | ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
regularization,”
Opt.Express20,2613–2625(2012). trometers: spectrum reconstruction using adaptive
IEEESens.J.11,1556–1563(2011).
5. J.Oliver,W.-B.Lee,andH.-N.Lee,“Filterswithrandomtransmittance
spectrometers,” Y.AugustandA.Stern,“Compressivesensingspectrometrybased
| for improving |     | resolution | in filter-array-based |     |     |     | Opt. | 23. |     |     |     |     |     |     |     |
| ------------- | --- | ---------- | --------------------- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
Express21,3969–3989(2013). onliquidcrystaldevices,”Opt.Lett.38,4996–4999(2013).
