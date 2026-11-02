# 04 Computational spectrometers enabled by nanophotonics and deep learning

- PDF: `docs/refs/papers/04_gao_2022_computational_spectrometers_nanophotonics_deep_learning.pdf`
- Authors: Gao, Li; Qu, Yurui; Wang, Lianhui; Yu, Zongfu
- Year: 2022
- Venue: Nanophotonics
- DOI: 10.1515/nanoph-2021-0636

<!-- page: 1 -->

Nanophotonics2022;11(11):2507–2529
Review
| Li Gao*,      | Yurui | Qu, | Lianhui | Wang*         | and | Zongfu | Yu*      |         |     |     |     |     |     |     |
| ------------- | ----- | --- | ------- | ------------- | --- | ------ | -------- | ------- | --- | --- | --- | --- | --- | --- |
| Computational |       |     |         | spectrometers |     |        |          | enabled |     |     | by  |     |     |     |
| nanophotonics |       |     |         | and           |     | deep   | learning |         |     |     |     |     |     |     |
https://doi.org/10.1515/nanoph-2021-0636 chemical analysis [1, 2]. Conventional optical spectrome-
ReceivedOctober27,2021;acceptedJanuary12,2022; terstypicallyconsistofbulkydispersiveelementssuchas
publishedonlineJanuary24,2022 gratings and prisms or interferometric elements. In con-
|           |                                           |     |     |     |     |     | ventional | spectrometers  |     | like | monochromators |             | or      | Fourier- |
| --------- | ----------------------------------------- | --- | --- | --- | --- | --- | --------- | -------------- | --- | ---- | -------------- | ----------- | ------- | -------- |
| Abstract: | Anewtypeofspectrometerthatheavilyrelieson |     |     |     |     |     |           |                |     |      |                |             |         |          |
|           |                                           |     |     |     |     |     | transform | spectrometers, |     |      | light          | only passes | through | the      |
computationaltechniquetorecoverspectralinformationis
|             |      |     |           |      |              |         | instrument |     | once or | twice, | which | means | the optical | path |
| ----------- | ---- | --- | --------- | ---- | ------------ | ------- | ---------- | --- | ------- | ------ | ----- | ----- | ----------- | ---- |
| introduced. | They | are | different | from | conventional | optical |            |     |         |        |       |       |             |      |
needstobelongenoughtoseparatedifferentwavelengths
| spectrometers |     | in many | important     |            | aspects. | Traditional |             |     |      |          |             |     |          |         |
| ------------- | --- | ------- | ------------- | ---------- | -------- | ----------- | ----------- | --- | ---- | -------- | ----------- | --- | -------- | ------- |
|               |     |         |               |            |          |             | and achieve |     | high | spectral | resolution. |     | The long | optical |
| spectrometers |     | offer   | high spectral | resolution |          | and wide    |             |     |      |          |             |     |          |         |
path,whichistypicallyontheorderoftensofcentimeters,
spectralrange,buttheyaresobulkyandexpensiveastobe
difficult to deploy broadly in the field. Emerging applica- limits the size of the instrument. Recent demand for
wearableelectronicsandportableinstrumentshasstimu-
| tions in | machine | sensing | and | imaging | require | low-cost |     |     |     |     |     |     |     |     |
| -------- | ------- | ------- | --- | ------- | ------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
latedenormousinterestinsmaller,cheaperspectrometers
miniaturizedspectrometersthatarespecificallydesignedfor
thatcanalsoprovidereal-time,accuratereadouts[3–10].
certainapplications.Computationalspectrometersarewell
|     |     |     |     |     |     |     | In  | contrast | to  | conventional |     | geometric | optics, | nano- |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | --- | ------------ | --- | --------- | ------- | ----- |
suitedfortheseapplications.Theyaregenerallylowincost
|     |     |     |     |     |     |     | photonic | structures |     | can increase |     | the length | of the | optical |
| --- | --- | --- | --- | --- | --- | --- | -------- | ---------- | --- | ------------ | --- | ---------- | ------ | ------- |
andoffersingle-shotoperation,withadequatespectraland
|     |     |     |     |     |     |     | path | to millions |     | of times | larger | than | their | physical |
| --- | --- | --- | --- | --- | --- | --- | ---- | ----------- | --- | -------- | ------ | ---- | ----- | -------- |
spatialresolution.Thenewtypeofspectrometercombines
recent progress in nanophotonics, advanced signal pro- size [11, 12]. Different materials and geometric designs of
|         |             |     |           |      |           |            | nanophotonic |     | structures |     | can induce | completely |     | different |
| ------- | ----------- | --- | --------- | ---- | --------- | ---------- | ------------ | --- | ---------- | --- | ---------- | ---------- | --- | --------- |
| cessing | and machine |     | learning. | Here | we review | the recent |              |     |            |     |            |            |     |           |
transmission,reflection,scattering,andabsorptioncharac-
| progress | in computational |     |     | spectrometers, |     | identify key |           |     |       |             |     |             |              |     |
| -------- | ---------------- | --- | --- | -------------- | --- | ------------ | --------- | --- | ----- | ----------- | --- | ----------- | ------------ | --- |
|          |                  |     |     |                |     |              | teristics | at  | every | wavelength. |     | Such strong | light–matter |     |
challenges,andnotenewdirectionslikelytodevelopinthe
nearfuture. interaction is referred to as the response function of nano-
responsefunctionofFabry–Perot
|           |             |     |          |      |           |       | photonicstructures. |     |         | The           |     |       |           |       |
| --------- | ----------- | --- | -------- | ---- | --------- | ----- | ------------------- | --- | ------- | ------------- | --- | ----- | --------- | ----- |
| Keywords: | compressive |     | sensing; | deep | learning; | nano- |                     |     |         |               |     |       |           |       |
|           |             |     |          |      |           |       | resonator           | is  | ideally | a narrow-band |     | delta | function, | while |
photonics;spectralimaging;spectralsensing;spectroscopy.
manyperiodicnanophotonicstructuresarebroadband,with
|     |     |     |     |     |     |     | randomly | distributed |     | spectral |     | features. | The | term filter |
| --- | --- | --- | --- | --- | --- | --- | -------- | ----------- | --- | -------- | --- | --------- | --- | ----------- |
1 Introduction and overview responsefunctionsiscommonlyusedsincethetransmission
modeofoperationisadoptedmoreoften.Themicrometer-
|     |     |     |     |     |     |     | sized | nanophotonic |     | filters | can be | integrated | directly | onto |
| --- | --- | --- | --- | --- | --- | --- | ----- | ------------ | --- | ------- | ------ | ---------- | -------- | ---- |
Opticalspectrometersserveasoneofthemostimportant
pixelsofphotodetectorssothatthespectralinformationcan
| instruments | in  | fields | such | as astronomy, |     | biology, and |     |     |     |     |     |     |     |     |
| ----------- | --- | ------ | ---- | ------------- | --- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
beencodedbyprecalibratedresponsefunctionsandrecor-
|     |     |     |     |     |     |     | ded in | a snapshot |     | by detector |     | arrays. | With the | aid of |
| --- | --- | --- | --- | --- | --- | --- | ------ | ---------- | --- | ----------- | --- | ------- | -------- | ------ |
LiGaoandYuruiQuequallycontributed.
|     |     |     |     |     |     |     | appropriate  |     | computational |     | algorithms   | based       | on  | compres- |
| --- | --- | --- | --- | --- | --- | --- | ------------ | --- | ------------- | --- | ------------ | ----------- | --- | -------- |
|     |     |     |     |     |     |     | sive sensing |     | (CS) theory,  |     | the spectral | information |     | can be   |
*Correspondingauthors:LiGaoandLianhuiWang,StateKey accuratelydecodedandreconstructed[13–25].
LaboratoryforOrganicElectronicsandInformationDisplays,Institute
|     |     |     |     |     |     |     | Such | emerging |     | and novel | spectroscopic |     | technique | is  |
| --- | --- | --- | --- | --- | --- | --- | ---- | -------- | --- | --------- | ------------- | --- | --------- | --- |
ofAdvancedMaterials,SchoolofMaterialsScienceandEngineering,
NanjingUniversityofPostsandTelecommunications,Nanjing210023, calledcomputationalspectroscopy.Asnomovingelements
orbulkycomponentsareinvolved,suchspectrometerscan
China,E-mail:iamlgao@njupt.edu.cn(L.Gao),
iamlhwang@njupt.edu.cn(L.Wang).https://orcid.org/0000-0001- beextremelycompactinsize–withafootprintassmallas
| 6362-5487(L.Gao);andZongfuYu,SchoolofElectricalandComputer |     |     |     |     |     |     |                 |     | –   |            |     |        |              |     |
| ---------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --------------- | --- | --- | ---------- | --- | ------ | ------------ | --- |
|                                                            |     |     |     |     |     |     | sub-millimeters |     |     | and robust |     | enough | for portable | or  |
Engineering,UniversityofWisconsin-Madison,Madison,WI53706,
|     |     |     |     |     |     |     | wearable | application. |     | Furthermore, |     | the | data acquisition |     |
| --- | --- | --- | --- | --- | --- | --- | -------- | ------------ | --- | ------------ | --- | --- | ---------------- | --- |
USA,E-mail:zyu54@wisc.edu
YuruiQu,SchoolofElectricalandComputerEngineering,Universityof in a snapshot and the data processing assisted by
|     |     |     |     |     |     |     | computation |     | allows | for | simple, | automated | operations. |     |
| --- | --- | --- | --- | --- | --- | --- | ----------- | --- | ------ | --- | ------- | --------- | ----------- | --- |
Wisconsin-Madison,Madison,WI53706,USA
OpenAccess.©2022LiGaoetal.,publishedbyDeGruyter. ThisworkislicensedundertheCreativeCommonsAttribution4.0International
License.

<!-- page: 2 -->

2508

L. Gao et al.: Computational spectrometers

Exciting innovations in both hardware and software solu-
tions are merged in such systems, which are fundamentally
different from conventional spectroscopy.

The typical workflow of computational spectrometer
consists of three steps: calibration, measurement, and the
spectrum reconstruction process. The calibration process
measures the response function of the optical filter array
using a monochromator or a tunable laser. The measure-
ment process is usually to capture a single-shot image of
the unknown sample. The third step is to reconstruct the
unknown spectrum based on the filter matrix and the
single-shot image data from the first two steps, usually
through CS theory and reconstruction algorithms based on
minimizing regularized squares errors with non-negativity
constraints [26–29]. The typical operation scheme for
spectral sensing and imaging are sketched in Figure 1. A
single spectrometer is often used for a single-point mea-
surement without much spatial resolution. Therefore, for
spectral sensing, a single spectrometer can perform a sin-
gle spectrum I(λ) reconstruction.

In contrast, hyperspectral imaging technology allows
both spectral and spatial information to be obtained
simultaneously. In hyperspectral imaging, a 3D data
cube is generated from a 2D spatial image plus a third
dimension of spectral information, such as an RGB color
image. Hyperspectral data cubes can contain absorption,
reflectance, or fluorescence spectrum data for each
image pixel. Therefore, for spectral imaging, a data cube
I(λ, x, y) with both spectral and spatial information can be
reconstructed.

Although the hardware set-up and data acquisition
operations are straightforward and simple, the decoding

these methods often result

process for interpreting the multiplexed spectral data
is challenging. In the encoding process (the above-
mentioned measurement process), the complex interac-
tion between incident spectrum and nanophotonic ﬁlters
forms the detected multiplexed signal data. For decoding,
we must solve inverse problems using computational al-
gorithms to solve a set of linear equations, provided that
the parameters are carefully chosen and sufﬁcient itera-
tive computation time is available [30–35]. Conventional
reconstruction methods use regularizations based on
smoothness and sparsity to improve the reconstruction
quality, but
in severe
distortions in the reconstructed spectrum due to the
ill-posedness of the problems under very noisy environ-
ments. As this research area evolves, the solution to the
most challenging spectrum reconstruction problems is
ideally found in integration with data-driven deep
learning (DL) techniques [36–39]. With this approach, the
speciﬁc ﬁlter response functions do not need to be pre-
calibrated. Instead, a large, labeled dataset is fed in to the
neural network for training and mapping the relationship
between the spectrum and detected signal. Such a one-
time investment in training procedure would enable
numerous and instantaneous spectrum reconstructions at
the subsequent application stage. The reconstruction
accuracy and efﬁciency are no longer experience-
dependent and can also be greatly enhanced with better
noise tolerance. Therefore, machine learning tools can
potentially dissolve the limitation of computational
techniques and deal with big data problem, which can
enable truly intelligent spectroscopic sensing and imag-
ing systems with unprecedented performance.

Figure 1: The major components and common operation mechanisms of computational spectrometers. Transmitted, reflected, or absorbed
spectra are filtered by multiple nanophotonic structures, each with distinct response functions. The wavelength-dependent light signal is
collected by sensor pixels and used for computational spectrum reconstruction.

 21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 3 -->

In this review, we introduce computational techniques
in spectroscopy where nanophotonics are involved as the
hardware component in the encoding process and relevant
computational algorithms as the software component used
for decoding process. Later, we focus more on the fusion of
DL techniques for spectrum reconstruction tasks. Please
note that DL has been used intensively in nanophotonic
inverse design problems; i.e., with desired resonant spec-
tral features in mind, deep neural networks (DNN) can
output the best set of nanophotonic design to produce the
desired spectrum. This topic has previously been discussed
in multiple comprehensive reviews [40–44] and is signiﬁ-
cantly different from our scope. In our current topic, we
care about the application of computational and DL tech-
niques in spectroscopic reconstructive processes, rather
than using DL to design photonic components. With the
implementation of DL tools, the spectral and spatial data
can be well reconstructed for next-generation sensing and
imaging technologies.

2 The encoding and decoding
process in computational
spectrometers

2.1 Nanophotonic filters as spectral

encoders

Powered by the manufacturing ability to precisely sculpt
the metallic and dielectric nanostructure geometry, light
can easily be controlled to great distance with tailored
light–matter interactions below the optical wavelength. It
is fascinating that an ultra-thin, flat nanophotonic device
composed of arrays of metallic or dielectric resonators can
alter light propagation so effectively [45]. The ﬁeld of
nanophotonics has attracted signiﬁcant attention from
those working with light manipulation and photonic in-
formation technology. Examples include photonic crystal
slabs fabricated with high-refractive index materials
[13, 46–48]; plasmonics that conﬁne light into an extremely
small scale, resulting in huge near-ﬁeld enhancement [49];
and metasurfaces that induce anomalous refraction and
reﬂection by engineering the spatial and spectral response
of the impinging wavefront [50, 51]. Therefore, careful
selection of nanophotonic geometry, materials, and unit
cell arrangements can excite the desired resonance with
incident light, resulting in impactful applications such as
high-quality structural colors [52], ultraﬂat metalens
[53, 54], high-density data storage units [55], etc. Moreover,

L. Gao et al.: Computational spectrometers

2509

nanophotonics have been used as color ﬁlters and polar-
izers in image sensors [56].

The origin of intense light–matter interaction in peri-
odic nanophotonics is due to the light bouncing back and
forth with very enhanced optical paths at interfaces that
modify the collective amplitude, phase and polarization
properties of light propagation. The diverse design of
nanophotonic filters, such as cavity and resonator filters,
can theoretically result in a Q factor of ∼109 [12] and an
experimental Q factor of more than 2 × 106 [11] at speciﬁc
resonant frequencies. However, the range of application
wavelengths is limited to narrow bands of resonance. Such
highly resonant nanophotonic designs are desired in
narrow-band ﬁlters, spectrometers and those spectral-
sensing applications which require narrow, sharp reso-
nance peaks with high Q factors; thus precise spectrum
shifts caused by small traces of analytes are easy to detect
[29, 57, 58]. In earlier experiments, high-Q resonance
Fabry–Perot and etalon-array types of structures have also
been used as band-pass spectral ﬁlters for computational
spectrometers [20, 31]. In general, these resonant ﬁlters
have simple Lorentz line shapes and lack the spectral
diversity to provide high-spectral resolution. In order to
pursue high-spectral resolution, a number of ﬁlters with
sharp passing bands are usually required, which is prac-
tically challenging due to the design and fabrication
complexity [32, 47, 59–62]. To resolve this dilemma, re-
searchers turn to arrays of ﬂat nanophotonic ﬁlters that can
induce broadband, wavelength-dependent and diverse
resonant features to encode the unknown spectrum. Such
nanophotonic ﬁlters are advantageous when compared
with conventional narrow-pass band ﬁlters, because they
can expand the operational range with high-spectral res-
olution. The production of these ﬁlters is also compatible
with nearly all photonic materials and structures [63]; some
typical examples are discussed in Figure 2.

As illustrated in Figure 2a, a diverse range of random
spectral features can be created by absorption in colloidal
quantum dots (CQD) ﬁlters [19]. The absorption spectra can
be tuned continuously and ﬁnely over wavelengths
ranging from deep ultraviolet to mid-infrared simply by
changing the CQD’s size, shape and composition. In
contrast to quantum dots, where the fabrication could be
complicated, photonic crystal (PC) slabs can be deﬁned via
single-exposure photolithography and only require stan-
dard CMOS materials [22, 23]. In PC slabs, the light can
bounce in a lateral direction parallel to the slab into the
interfaces of air holes, forming guided resonances with
high-quality factors. The light can also bounce along in-
terfaces in a normal vertical direction to the slab and form
Fabry–Perot resonances with low-quality factors. The

 21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 4 -->

2510

L. Gao et al.: Computational spectrometers

Figure 2: The response functions generated by different nanophotonic structures. (a) 195 colloidal quantum dot materials in the form of filters.
Each dot is a CQD filter made of one type of CQD material embedded in a polyvinyl butyral thin film, with the representative transmission
spectra for some of the CQD filters shown below. (b) Three scanning electron microscopy (SEM) images of selected PC-slab structures marked
by red, orange, and green frames on the left and corresponding measured transmission spectra T(λ) of the three structures on the right. (c)
Brightﬁeld microscope image of the plasmonic encoder chip showing example transmission spectra T(λ) below. (d) Illustration of three
different silicon metasurface units and their response functions, used for reconstructive spectral imaging. (e) Cross-sectional and SEM
illustration of the brick-and-mortar nanostructure of pearls. Crystalline nacre is composed of aragonite platelets bound together with organic
macromolecules (biopolymer). (a) Hyperspectral line-scanning along the vertical direction (middle) is acquired to measure the corresponding
transmission spectra of selected spots (bottom). (f) Fluorescent micrograph (top) of a typical nanowire spectrometer incorporated into a
packaged chip. Normalized spectral responses of each constituent unit in a typical spectrometer (bottom) with cutoff wavelengths varying
continuously along the nanowire. (a) is reprinted with permission from Ref. [19], copyright 2015 Nature Publishing Group; (b) is reprinted with
permission from Ref. [22], copyright 2019 Nature Publishing Group; (c) is reprinted with permission from Ref. [38], copyright 2021 American
Chemical Society; (d) is reprinted with permission from Ref. [27], copyright arXiv.org; (e) is reprinted with permission from Ref. [64], copyright
2021 American Chemical Society; (f) is reprinted with permission from Ref. [65], copyright 2019 AAAS.

combination of multiple resonances can enhance the
diversity of spectral features through Fano interference
[66, 67]. Three representative examples of different PC
slabs and their corresponding spectra are shown in
Figure 2b, where multiple random resonance features are
present. As the spectral response functions are entirely
extrinsic and enabled by structures instead of materials’
properties, the concept can be applied to other wavelength
ranges by scaling the dimension of PC properly. Other than
perfect periodic photonic structures, ﬁlters can also be
made based on the semi-regular Voronoi structure, which
forms multilayered photonic crystals with random wave-
like structures in each of the Voronoi cells. The trans-
mission characteristics of the multilayered photonic crys-
tal can be controlled simply by changing the cell’s
microstructure, and there is no need to change the
manufacturing process and materials. Furthermore, such
Voronoi cells can be randomly distributed, so the ﬁlter can
be positioned at arbitrary positions and angles, followed by
ﬁlter-response characterization after mounting [68].

Other than photonic crystals, metallic plasmonic struc-
tures are another important type of broadband filters. An
array of plasmonic metasurface filters was fabricated by
e-beam lithography and used for short- and long-wave
infrared spectra reconstruction [21]. One can also utilize a ﬂat
spectral encoding chip with an array of nanostructured
plasmonic tiles to ﬁlter the incident light, where each tile has

a speciﬁc transmission spectrum, as shown in Figure 2c. The
broad maxima and resonance features result from the plas-
monic modes supported by the metal nanostructures. Such
ﬁlter chip can be fabricated through a scalable and low-cost
imprint lithography process with metal deposition [38].

During the past few years, dielectric metasurfaces have
been examined intensively. Here, meta-atoms can effec-
tively alter the light phase and polarization with much less
energy loss than metallic structures. Ultrathin and high-
performance metasurfaces are compatible with CMOS
fabrication [69] and can replace bulky geometric optics [51].
The thin, compact form of dielectric metasurfaces is also
ideally suited for transmission ﬁlter responses. Changing the
geometry of dielectric metasurfaces can result in sensitive
optical resonance features. For example, a planar, array-like
geometry of silicon nanostructure shows unique scattering
spectrum depending on whether a silicon block is present.
Such scattered spectrum response can be used for optical
data information storage [55]. A C4 symmetric metasurface
design that is formed on silicon-on-insulator chips and later
transferred onto CMOS image-sensor chips is proposed for
polarization-independent performance with expanded
spectrometer applications. A total of 400 different ﬁlters are
fabricated; three representative examples are shown in
Figure 2d.

On the contrary to manmade devices, where random-
ness and diversity are introduced on purpose, a natural or

 21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 5 -->

cultured pearl has a large number of alternating layers of
crystalline aragonite and organic macromolecules with an
irregular brick-and-mortar structure, as seen in Figure 2e.
The low-dimensional
irregular nanostructures found in
pearls can be ideal for constructing highly uncorrelated
spectral resonance via strong light localization to demon-
strate spectral compressive sampling. Different areas of the
pearl shows distinct intensity speckle maps and trans-
mission spectrum [64]. Pearls thus provide a clue for simple,
scalable, man-made ﬁlter components by carefully intro-
ducing the degree of disorder. With the recent advancement
in materials growth and optoelectronic device design, it has
also been demonstrated that a passive nanophotonic ﬁlter
component and an active photodetector pixel can be inte-
grated into one single nanowire device (Figure 2f), which
means the spectral multiplexing and detection can be
completed simultaneously [65]. In this pioneering work, an
array of single nanowires can be engineered with a
compositionally graded semiconducting CdSxSe1−x nano-
wire, which corresponds to a continuous gradient of
bandgaps spanning from 1.74 to 2.42 eV along their length,
and results in different spectrum response functions. The
photodetector units are deﬁned as units between two
neighboring electrodes, which can measure the photocur-
rents at different wavelengths. Such nanowire schemes
serve both as spectral ﬁlter and photodetector, which allows
further miniaturization of compact spectrometers. Similarly,
a black phosphorous single spectrometer has leveraged the
wavelength and bias-dependent responsivity matrix learned
from the spectra of a tunable blackbody source. Unknown
monochromatic and broadband spectra can be recon-
structed from their corresponding photoresponse vectors in
the mid-infrared range [70].

Reconstructing accurate spectrum by CS theory re-
lies on the randomness of the measuring bases. Therefore,
each ﬁlter response function should have diverse spectral
features with both broad and narrow line shapes, as dis-
cussed. In addition, different response functions in the
same spectrometer should have minimal correlation. To
quantify such effect, a correlation coefﬁcient r value mea-
sures the similarity between each pair of the nanostructure
transmission spectra at different wavelengths. A value
smaller than 0.5 indicates a moderate or weak correlation
between different ﬁlter structures, and thus good designs.
It is calculated by rij = E{[ti – E(ti)]·[tj – E( tj)]}/(δiδj) for
each pair of rows in the transmission matrix in different
wavelength ranges, where ti is the transmission of the i th
ﬁlter, E indicates the average, and δ indicates the standard
deviation [23]. Both material property and nanophotonic
geometry determine the response functions and their

L. Gao et al.: Computational spectrometers

2511

correlation. For example, different PC slab ﬁlter designs
have been investigated for their response function corre-
lation for the entire 400–700 nm spectral range, as shown
in Figure 3a. The mean values of the correlation coefﬁcient
are 0.84, 0.49, and 0.35 for PC slabs fabricated using SiC,
SiO2, and SiNx. These results indicate the transmission
spectra of SiC PC slabs are highly similar over a broad
wavelength band, while SiNx PC slabs show minimum
similarity and most randomness in their spectra features.
The undesirable high correlation in SiC is due to the strong
absorption in the shorter wavelength range, while the
correlation in the SiO2 PC slabs increases signiﬁcantly in
the longer wavelength range because due to a smaller
refractive index, they can support fewer number of optical
modes in the long wavelength range. It is found that the
SiNx PC slabs maintain low mutual correlation values in all
spectral ranges and is most promising for spectral recon-
struction. In the pearl spectrometer case [64], spectral
similarity with high correlation coefﬁcients (>0.5) is also
avoided at adjacent transmission spots that couple to each
other. The pairwise comparison of different transmission
spectra are generally uncorrelated, with an average cor-
relation coefﬁcient of 0.161, which proves such naturally
occurring irregular and random multilayers are desirable
and may inspire similar biomimetic ﬁlter structures.

2.2 Spectral data acquisition

In a computational spectroscopic system, the spectral data
acquisition and processing is mainly based on the concept
of compressive sensing. Compressive sensing is digital-
signal processing that offers the potential of high-
resolution readout of sparse physical signals from fewer
measurements than the Nyquist–Shannon sampling theo-
rem requires [71–74]. The unknown spectrum is measured
by projecting it to a set of random bases. Typically, the
number of the measurements is smaller than the dimension
of the unknown spectrum. The spectrum can be recovered
by ﬁnding solutions to an underdetermined linear system.
It is particularly powerful for recovering sparse signals
using a fewer number of measurements. L1 norm regulari-
zation is used to force the unknown signal to be sparse [75].
In practice, the unknown spectrum signal is projected to
random bases through the broadband nanophotonic ﬁl-
ters. Random response functions are preferred to improve
the spectral resolution, as the correlation between the
functions is minimized. In general, whether a system is
over- or under-sampling is determined by whether the
number of detected signals is higher or lower than the

 21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 6 -->

21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
2512
L.Gaoetal.:Computationalspectrometers
Figure3: Thecorrelationmapbetweendifferentnanophotonicfiltersanddataacquisitionset-upforspectralreconstructionandspectral
imagingbasedonphotoniccrystalslabs.(a)Mappingofcorrelationcoefficientsbetweeneachpairofthe42simulatedtransmissionspectrain
differentwavelengthranges.Blueindicatesweakornegativecorrelation;redindicatesstrongpositivecorrelation.(b)Sensoroperating
principleandschematics(top).ThespectralsensorconsistsofanarrayofPCslabsatopaCMOSimagesensor.Thetransmissionspectraofthe
PCslabsdiffersignificantlyfromeachotherandformasamplingbasis,T.Foranincidentlight,thepixelvaluesofthesensorandthesampling
basisTareusedtoinfertheunknownspectrumofthelight.Devicephotograph(bottom)ofanarrayofPCslabsfabricatedonaSiN/quartz
x
substrateandplacedonaCMOSimagesensor.(c)HyperspectralimagingusingthePCspectrometer.Theimagingtargetisamixofthe
numbers“5”and“9”,withthe“5”comprisinglightincidentonthescreenat610±5nmandthe“9”comprisinglightat670±0.7nm.The
spectralinformationofthistargetisobtainedviaasinglesnapshot.Theopticalandcapturedimagesareshownontheleftandrightofthe
device,respectively.(a)and(b)arereprintedwithpermissionfromRef.[23],copyright2019OpticalSocietyofAmerica;(c)isreprintedwith
permissionfromRef.[22],copyright2019NaturePublishingGroup.
| number                                                 | of data points | in the | reconstructed |     | spectrum, |     | λn         |                       |     |     |     |     |
| ------------------------------------------------------ | -------------- | ------ | ------------- | --- | --------- | --- | ---------- | --------------------- | --- | --- | --- | --- |
|                                                        |                |        |               |     |           |     | S =∫I(λ)Ti | (λ)η(λ)dλ,i=1,2,…, M. |     |     |     | (1) |
| respectively.Asseeninmanypreviousstudies[22,23,27,61], |                |        |               |     |           |     | i          |                       |     |     |     |     |
λ 1
byjustsamplingtensoffiltereddetectorresponses,aband
of a few hundred nanometers can be reconstructed with Theaboveequationdescribesthemathematicaloperation
approximately 1 nm resolution: a compression ratio better I(λ)
|     |     |     |     |     |     | mechanism | of the spectra | encoding |     | process. | Here, |     |
| --- | --- | --- | --- | --- | --- | --------- | -------------- | -------- | --- | -------- | ----- | --- |
than10:1.Thisreducedsamplingisobviouslysuperiortoa is the spectrum of incident light source or the unknown
| monochromator-based |     | conventional |     | spectrometer, | where |          |              |         | η(λ) |        |          |     |
| ------------------- | --- | ------------ | --- | ------------- | ----- | -------- | ------------ | ------- | ---- | ------ | -------- | --- |
|                     |     |              |     |               |       | spectrum | signal to be | probed. |      | is the | spectral | re- |
highspectralresolutionmustrelyonhigh-precisiongratings sponsivityofthephotodetector,whichcanbetakeninto
ortunablenarrow-filterbandsthatsamplehundredsoftimes.
|     |     |     |     |     |     | account | and measured | in experiments. |     | The | signal | S i, is |
| --- | --- | --- | --- | --- | --- | ------- | ------------ | --------------- | --- | --- | ------ | ------- |
In a typical setup of CS-based computational spec- themeasuredsignalbythedetectorsunderneaththeith
trometer(showninFigure1),asetofnanophotonicfilters
|     |     |     |     |     |     | filter, among | the total | M filters. | Since | the | detector | pixel |
| --- | --- | --- | --- | --- | --- | ------------- | --------- | ---------- | ----- | --- | -------- | ----- |
are coupled or integrated onto detector arrays made of sizeisusuallysmallerthanthefiltersize,thesignalsfrom
charge-coupleddevices(CCD)orCMOStechnology.Aftera all the photodetector pixels are summed for each filter
spectrumshinesonthenanophotonicfilters,transmitted, andnormalizedbythepixelsensorsignalwithoutfilter.
absorbed or reflected light intensity is recorded on the The total M filters and all associated detectors form one
|          |                  |      | filter. |     | filters | spectrometerpixeltocollectallnecessarysignalS |     |     |     |     |     |        |
| -------- | ---------------- | ---- | ------- | --- | ------- | --------------------------------------------- | --- | --- | --- | --- | --- | ------ |
| detector | array underneath | each |         | All | these   |                                               |     |     |     |     |     | i.Most |
define the size of a single spectrometer, which may be importantly, before the reconstruction of the unknown
consideredas“spectrometerpixel”or“superpixel.”Onthe
|     |     |     |     |     |     | spectrum, | the spectral | response | functions |     | of the | nano- |
| --- | --- | --- | --- | --- | --- | --------- | ------------ | -------- | --------- | --- | ------ | ----- |
spectrometer pixel, there are multiple filters containing photonicfiltersneedtobecalibratedfirst.Thisisusually
different nanostructures with distinct transmission, donebyusingawavelength-tunablelightsourceincident
absorptionorreflectionresponsefunctions,andthesizeof
|     |     |     |     |     |     | from the | normal direction | with | a spectral |     | resolution | of  |
| --- | --- | --- | --- | --- | --- | -------- | ---------------- | ---- | ---------- | --- | ---------- | --- |
asinglefilterisdefinedas“filterpixel.”Undereachfilter 1 nm or less. Thus T (λ) is the different transmission
i
spectraorresponsefunctionproducedbytheithfilters,
pixel,thereareafewphotodetectorpixelsthatdetectthe
signal; each one of them is called “detector pixel” or where λ is the free-space wavelength with the sampling
| “subpixel.” | In a single | snapshot, | multiple |     | spectral mea- | numberofN. |     |     |     |     |     |     |
| ----------- | ----------- | --------- | -------- | --- | ------------- | ---------- | --- | --- | --- | --- | --- | --- |
surementscanbeacquiredwithoutscanningorswitching To apply the CS algorithm, we need to digitize all
filters,andallspectralintensitydataarerecodedandused continuousspectralfunctionsandtransformEq.(1)toaset
| toreconstructtheincidentspectrum. |     |     |     |     |     | oflinearequations. |     |     |     |     |     |     |
| --------------------------------- | --- | --- | --- | --- | --- | ------------------ | --- | --- | --- | --- | --- | --- |

<!-- page: 7 -->

21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
2513
L.Gaoetal.:Computationalspectrometers
λn b e tt er t h a n 10 μ m if th e fi l te r s iz e is re du c e d t o a fe w m i -
|     | S ≈ ∑ | I λTi,λ η | =I T      |     | (2) |     |     |     |     |     |     |     |
| --- | ----- | --------- | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | i     |           | λ 1×n m×n |     |     |     |     | fi  |     |     |     |     |
λ = λ cr o m et e r s an d o nly 9 lte r s a r e u se d. A m o r e r ec en t w or k
1
|     |     |     |     |     |     | reported | that the | metasurface-based |     |     | spectrometer | can |
| --- | --- | --- | --- | --- | --- | -------- | -------- | ----------------- | --- | --- | ------------ | --- |
T (M
| The transmission | matrix | m×n | different | nanophotonic |     |             |          |      |     |              |      |           |
| ---------------- | ------ | --- | --------- | ------------ | --- | ----------- | -------- | ---- | --- | ------------ | ---- | --------- |
|                  |        |     |           |              |     | reconstruct | spectrum | with | 25  | filter units | with | a size of |
filtersatNdifferentwavelengths)isacollectionofdifferent
80 μm ×80 μm,coveringa300nmbroadvisiblespectrum
responsefunctionsofopticalfiltersincludingthefactorof
|       |           |        |        |     |               | with an  | ultra-high |          | center-wavelength |     | accuracy | of         |
| ----- | --------- | ------ | ------ | --- | ------------- | -------- | ---------- | -------- | ----------------- | --- | -------- | ---------- |
| η(λ). | i         | filter |        | T   |               |          |            |          |                   |     |          |            |
| The   | th row of | the    | matrix | m×n | is the trans- |          |            |          |                   |     |          |            |
|       |           |        |        |     |               | 0.004 nm | and        | spectral | resolution        | of  | 0.8 nm   | [27]. Most |
missionspectrumoftheithfilter.Thefiltermatrixneedsto
importantly,inthisstudy,aone-shotultraspectralimaging
be calibrated first, and is then used in the spectrum devicefitting6336pixelsofmicro-spectrometersonachip
|     |     |     | TI =S, |     | S   |     |     |     |     |     |     |     |
| --- | --- | --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
reconstruction process in formula where is the nolargerthan0.5cm2hasbeendemonstrated.
| measurement     | and I                                | is the target | spectrum |     | signal. The |                   |     |     |            |     |             |     |
| --------------- | ------------------------------------ | ------------- | -------- | --- | ----------- | ----------------- | --- | --- | ---------- | --- | ----------- | --- |
| measuredsignalS | iiscollectedbythephotodetectorarray. |               |          |     |             |                   |     |     |            |     |             |     |
| TheunknownI     |                                      |               |          |     |             | 2.3 Computational |     |     | algorithms |     | as spectral |     |
1×n canbesolvednumerically.Itisalways
| desirabletodigitalizetheunknownsignalwithalargeN |     |     |     |     |     | decoder |     |     |     |     |     |     |
| ------------------------------------------------ | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- |
forfineresolution.Therefore,CSfocusesonthecaseN>M,
and the linear equations are underdetermined. The un- The nanophotonic filters encode the input spectrum I(λ)
| knownI(λ)canberecoveredbymultiplecomputational- |     |     |     |     |     |                | filter |           |       |                |     |       |
| ----------------------------------------------- | --- | --- | --- | --- | --- | -------------- | ------ | --------- | ----- | -------------- | --- | ----- |
|                                                 |     |     |     |     |     | using distinct |        | functions | while | reconstruction |     | algo- |
gorithms(discussedinthenextsection). rithms are then tasked to recover the incident spectrum
As shown in Figure 1, if spatio-spectral information from the raw data sampled by detectors. As discussed in
suchasthe“T”letteristobeprobed,multiplespectrometer theprevioussection,themostcommonapproachtoalgo-
pixelssuchas3×3spectrometerarraycanbeintegratedon rithmicreconstructionistouseaprioriinformationonthe
T (λ)
the photodetector surface so the signal captured in a encoding operation (or the response function) i and
snapshotcanreconstructthespectralinformationatmul- spectralsensitivityof thephotodetectorsη(λ)todefinea
transformationbetweenthetargetspectrumI(λ)andraw
| tiple locations | that forms | a spatial | image. | Therefore, | the |     |     |     |     |     |     |     |
| --------------- | ---------- | --------- | ------ | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
snapshothyperspectralimagingapplicationsarerealized measurements S i, that is, S =T (λ)η(λ)I(λ) for each i th
|     |     |     |     |     |     |     |     |     | i   | i   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ifmultiplespectrometersareplacedonthedetectorsurface encoding operation. The reconstructed spectrum should
to record spatio-spectral signal S (λ,x,y). Hyperspectral minimizethesumofthesquaresofthedifferencesbetween
i
imaging is more challenging due to the large data cube measured light intensities and numerically computed in-
sampled and processed with both spectral and spatial tensities, which are the products of the reconstructed
variation.Thesizeofeachsuperpixeldefinesthespatial incidentspectrumandthefilterresponsefunction,which
aremeasuredforeachfilterandintegratedwithrespectto
| resolution | of the hyperspectral |     | imaging. | A high | spectral |     |     |     |     |     |     |     |
| ---------- | -------------------- | --- | -------- | ------ | -------- | --- | --- | --- | --- | --- | --- | --- |
resolutionrequiresmorefiltersinasinglesuperpixel,but wavelength. By expressing this transformation operation
increasing filter numbers means a large super pixel size over all the encoding elements, a least squares linear
regressionproblemcanbedefined,andasolutionforI(λ)
andlowspatialimagingresolution.
Let’slookatatypicalexampleofsuchaspectrometer canbeobtainedbyminimizing∥S −TηI∥2.
system[22].InthePCslabworkshowninFigure3bandc, However,theinversionproblemspresentedaboveare
thesignallightofinterestisinthespectralrangefrom550 typically ill-posed with associated measurement error
to750nm.Thespectrumisdigitalizedwith1nmresolution, and noise. Standard least squares solutions are limited
| representedbyN | =201unknownstobedetermined.Each |     |     |     |     | insufficient |     |          |                     |     |     |          |
| -------------- | ------------------------------- | --- | --- | --- | --- | ------------ | --- | -------- | ------------------- | --- | --- | -------- |
|                |                                 |     |     |     |     | and          |     | to solve | the underdetermined |     |     | problem. |
photonic crystal slab forms a single-filter pixel size of Therefore, regularization techniques and constrained
| ×32μm.M | =36differentPCslabfiltersdefiningasuper |     |     |     |     |              |         |     |               |     |             |     |
| ------- | --------------------------------------- | --- | --- | --- | --- | ------------ | ------- | --- | ------------- | --- | ----------- | --- |
| 32      |                                         |     |     |     |     | optimization | methods |     | are necessary |     | to overcome | the |
pixelsizeof210 ×210μm.Asimilarworkcompletedbythe limitations and solve the inverse problem properly.
samegroup[23]hasalsodemonstratedthatasuperpixel Some more popular reconstruction algorithms are
| defined |     | ×3  | filters |     |     |     |     |     |     |     |     |     |
| ------- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
can be by just 3 and successfully re- regularization-based algorithms, such as non-negative
covers 301 spectral bands from 400 to 700 nm. The least squares [30], Tikhonov regularization (TR) [32], and
|     |     |     |     |     | ×10 |     |     |     |     |     | 33–35]. |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- |
demonstratedPCslabhyperspectralimaginguses10 sparse recovery based algorithm [15, There are
superpixels,eachcomposedof36filterswith∼200μmsize several widely used regularization terms in CS spectrom-
on a side, which successfully identifies the spectral and eters.OneregularizationtermisL norm∥I∥ ofthesignalI.
|     |     |     |     |     |     |     |     |     |     | 1   | 1   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
spatial information of simple digits at different wave- Minimizing L norm forces the signal I to be sparse
1
lengths. Although this spatial resolution is very coarse andiswell-suitedtosignalsthat canbeefficiently repre-
(∼200 μm),
they could be improved theoretically to be sented in a relatively small number of measurements in

<!-- page: 8 -->

2514

L. Gao et al.: Computational spectrometers

spectrometers. It is also a convex optimization problem
that can be reduced to a linear program known as basis
pursuit [16, 20, 74]. The other is the second-order derivative
of the spectrum signal ∥DI∥2, where D is the second-order
derivative of the spectrum signal I. Minimizing ∥DI∥2 forces
the spectrum signal I to be smooth. The method of TR based
on L2 norm minimization was also introduced to solve the
spectrum reconstruction problem by careful regularization
parameter selection. Different regularization parameters,
such as the L-curve criterion and generalized cross vali-
dation criterion, have been examined [26]. This method can
be used across different spectrometric devices of different
ﬁltering characteristics without any manual calibration of
parameters. It was also reported that TR is able to account
for experimental noise by suppressing divergences in the
singular values below a critical noise parameter. CS based
on L1 norm minimization produces relatively low compu-
tational reconstruction noise and also allows the recovery
of a more complex spectrum than TR reconstruction due to
its ability to suppress background computational noise.

The reconstruction of spectral snapshot compressive
imaging can be more complex, as it involves large spatio-
spectral data cubes. Generally used regularizers or priors
for spectral snapshot compressive imaging include the
sparsity [76], total variation [77], patch-based methods
such as dictionary learning [78, 79] and Gaussian mixture
models [80]. By utilizing the nonlocal similarity in the
spectral data cube, group sparsity [81], and low-rank
models [82] have also been developed to achieve state-of-
the-art results in snapshot compressive imaging. Recently,
a new encoding and decoding scheme has taken advantage
of both spectral ﬁlters and lensless imaging to achieve
spatio-spectral high-resolution snapshot hyperspectral
imaging [28]. This system consists of a tiled spectral ﬁlter
array placed directly onto the sensor and a diffuser placed a
small distance away from the sensor, which is termed the
DiffuserCam architecture [83] shown in Figure 4a. The
system consists of a diffuser and spectral ﬁlter array
bonded to an image sensor. A one-time calibration pro-
cedure measures the point spread function (PSF) and ﬁlter
function. The diffuser spatially multiplexes the incoming
light, and each spatial point maps to corresponding pixels
on the camera. The spectral ﬁlter array then spectrally
encodes the incoming light such that the exposure on each
pixel is the sum of point-wise multiplications with the
discrete ﬁlter function. The multiplexing effect of the
diffuser allows recovery of scene information from a subset
of sensor pixels. Figure 4b shows the image formation
model for a scene with two point sources of different colors,
each with narrow-band irradiance centered at y (yellow)
and r (red). The ﬁnal measurement is the sum of the

contributions from each individual spectral ﬁlter band in
the array. Due to the spatial multiplexing of the lensless
architecture, all scenes project information to multiple
spectral ﬁlters; that is why a high-resolution hyperspectral
cube can be recovered from a single image after solving an
inverse problem. To recover the hyperspectral data cube
from the 2D measurement, the authors also use L1 mini-
mization within the framework of CS to solve an under-
determined inverse problem with a prior to sparsity
[84, 85]. The result is a 3D hyperspectral cube with
64 channels of spectral information for each of 448,320
spatial points, generated from a 2D sensor measurement
that is 448,320 pixels. In the experiment, the authors built a
prototype and demonstrated reconstructions of complex
spatio-spectral scenes, achieving up to 0.19 super pixel
spatial resolution across 64 spectral bands, which per-
forms better compared to previous studies based on only
spectral CS.

3 Spectrum reconstruction enabled

by deep learning

3.1 Introduction of deep neural networks

The successful adoption of computational algorithms to
reconstruct spectrum requires a priori calibration of ﬁlter
response functions and careful selection of algorithm op-
erations. Thus, the reconstruction process is generally
iterative and time consuming. DL algorithms are part of
artiﬁcial intelligence (AI), which can perform supervised
learning tasks through data-driven approaches. With the
invention of new training and regularization techniques,
such as activation and loss functions, dropout and batch
normalization, DL can now exploit large and complex
datasets with unprecedented capability [86–88]. In gen-
eral, DNN consists of a large series of interconnected pro-
cessing nodes or neurons that connect the inputs to the
outputs through a series of intermediate layers. The large
number of internal parameters that can be optimized dur-
ing the training offers high plasticity to learn complex and
nonlinear relationships within the training data. Another
distinct advantage of DNN is that a wide variety of archi-
tectures can be employed to model the speciﬁc data more
efﬁciently and accurately [89–92].

The rise of DL tools has reformed multiple interdisci-
plinary research topics and enabled manifold applications
which formerly seemed strictly impossible. A prominent
example is a data-driven approach to solve various
inverse problems, whereas conventional methods are

 21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 9 -->

L. Gao et al.: Computational spectrometers

2515

Figure 4: The working mechanism of combining a diffuser and spectral filter array to improve the spatial resolution in spectral imaging.
(a) Overview of the Spectral DiffuserCam imaging pipeline, which reconstructs a hyperspectral data cube from a single-shot 2D measurement.
(b) Image formation model for a scene with two point sources of different colors, each with narrow-band irradiance centered at y (yellow) and
r (red). The ﬁnal measurement is the sum of the contributions from each individual spectral ﬁlter band in the array. (a) and (b) are reprinted with
permission from Ref. [28], copyright 2019 Optical Society of America.

computationally expensive and slow. The photonics com-
munity benefited from such rapid advances in DL techniques,
especially in nanophotonic inverse designs [93–95]. Unlike
conventional optimization that explores the design space
iteratively and consumes lots of computing resources and
time, DNN can produce fast and accurate forward predictions
that can replace numerical simulations and realize direct
inverse design of photonic devices. For example, by
leveraging inverse design capability of DL techniques, sensor
hardware can be fundamentally redesigned to obtain the
optimal sensing data with respect to a user-deﬁned cost
function or design constraint. Thus a new generation of
computational sensing systems with improved sensing ca-
pabilities are also emerging [96]. Well-trained DNN models
can directly map the complex structure-response relation-
ships in various scenarios so that the cost of one-time
training can allow orders-of-magnitude efﬁciency improve-
ment for problem solving. DL technique has previously
proved promising in decoding complex data, as it enables
rapid and accurate analysis of optical spectra and images
[97]. Moreover, it has also become evident that DL architec-
tures can be effective for computational image formation

from as well as interpretation. The DL-based imaging
approach has proven to be especially useful when the image
measurement is noisy and the measurement operator is ill-
posed or uncertain [98].

There is growing interests in applying DNN to
computational spectrometers. Since DNNs can operate
based on data-driven and “black box” learning processes,
they do not require priori knowledge of the filter response
functions to reconstruct the spectrum. Instead, they can
learn the response functions from large spectra-signal
datasets and directly map the relationship between spec-
trum and measured signal. Although the early work shown
in Figure 5 was not targeted for spectrum reconstruction, it
demonstrated that DNN can effectively learn spectrum data
features and map the complex resonant spectrum to cor-
responding bit sequence readouts. In this work, a 1D con-
volutional neural network followed by a fully connected
network is used. The spectra are fed into the network input
layer, which consists of one or two parallel channels
depending on whether one or both polarization cases are
used. At the output layer, each neuron with the highest
activation indicates the encoded bit sequence. Therefore,

 21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 10 -->

2516

L. Gao et al.: Computational spectrometers

Figure 5: The application of DNN to decode nanophotonic spectral encoded optical information. (a) Geometry of a silicon nanostructure
encoding 3 × 3 = 9 bits. Each silicon block occupies an area of 105 × 105 nm2. The L-shaped sidewall is 45 nm wide, and the height is 90 nm. An
SEM image of a fabricated structure is shown in the inset. The example shown represents the decimal number ‘321.’ (b) Selected examples
illustrating training data generation by a numerical expansion of the experimental spectra. SEM images show areas of 550 × 550 nm2. A large
set of spectra is generated via random superposition of the experimental scattering spectra of these four copies to allow training and testing
the performance of the binary information readout ANN. (c) Sketch of the 1D convolutional neural network used for the classiﬁcation task,
measured spectra and corresponding digital information are fed into the network. The error is back-propagated using a variant of the
stochastic gradient descent (SGD) algorithm. (d) Scheme of the fully connected ANN used for the RGB classiﬁcation task. (a–d) are reprinted
with permission from Ref. [55], copyright 2019 Nature Publishing Group.

DL algorithms can read far-ﬁeld spectrum encoded infor-
Intuitively, by feeding sufﬁcient
mation accurately.
training data to DNN with proper training, we can also
directly map the relationship between incident spectrum
and ﬁltered snapshot signals without knowing the exact
ﬁlter response functions. After a one-time training, the
unknown spectra can be reconstructed instantly by
inputting the measured photodetector signal. The perfor-
mance of the DNN-based computational spectrometer is
often evaluated by the mean square error (MSE) between
the predicted spectra and the ground-truth. Since the
spectral intensity value is in the range of 0–1, an MSE value
on the order of 10−4 to 10−5 indicates a good reconstruction
performance [35, 99–105].

3.2 DNN-assisted algorithm for spectrum

reconstruction

DNN opens up new opportunities for designing accurate
and robust algorithms for spectrum reconstruction and

hyperspectral imaging. A natural and intuitive idea to
utilize DL for spectrum reconstruction is to train a multi-
layer perceptron just like those in Figure 5, which takes
pairs of raw measurements and the true spectrum as its
input and output. Unlike the regularized reconstruction
methods in which an explicit mathematical formulation of
the underlying model is needed, DNN uses a black box to
map the relationship between the raw measurements
and the true spectrum. The application and training of
CNN can predict spectra from the feature extracted by
applying a direct inversion operator for CS computational
spectrometers [104]. A residual CNN is proposed to deliver
better reconstruction performance than CNN and sparse
recovery [105]. These research ﬁndings demonstrate the
potential of DL to facilitate spectrum reconstruction in
ultracompact spectral imaging and sensing systems.

Instead of using the direct inversion operator, Bao et al.
[36] employed an existing spectrum reconstruction solver to
extract spectral features from the raw measurements of CQD
ﬁlters and then use the extracted features to train the DNN to
learn a map from the features to the ground-truth spectrum

 21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 11 -->

L. Gao et al.: Computational spectrometers

2517

Figure 6: The proposed solver-informed NN and denoising autoencoder architecture used for spectrum reconstruction. (a) The architecture of
the plain NN (top): taking pairs of raw measurements and the true spectrum as input and output, the flowchart of the solver-informed NN
(bottom) includes applying a specific spectrum reconstruction solver to extract spectral features from the raw measurements and using the
spectral features as an input of the NN to learn a map from the features to the true spectrum. (b) The denoising autoencoder architecture with
one pair of input and output. The input and output layers match the corrupted and ideal measurements of the CQD spectrometer. (a) is
reprinted with permission from Ref. [36], copyright 2021 Optical Society of America; (b) is reprinted with permission from Ref. [37], copyright
2021 IEEE.

(which is referred as solver informed NN). The architecture is
compared with the plain NN based on raw measurements, as
shown in Figure 6. The plain NN is a typical architecture
composed of an input layer, several hidden layers and an
output layer together with a nonlinear activation function.
An appropriate loss function such as MSE is chosen to train a
NN model. Such standard DNN training method is straight-
forward, and the speciﬁc training instructions can be found
in relevant works [36, 93–95]. The plain NN outperforms the
regularized non-negative least squares (Reg NNLS) and the
sparse recovery-based solver with roughly 80% fewer
average reconstruction errors and 50% fewer errors in the
standard deviation.

The solver-informed NN applies an existing spectrum
reconstruction solver, such as the Reg NNLS solver, to the
raw measurements to extract relevant features by training
an NN to map the extracted features to the true spectrum.
When compared with the plain NN, the average recon-
struction error can be further reduced by leveraging the
merits of the existing reconstruction solver and the neural
network. The combined approach of solver-informed NN
can significantly improve the reconstruction performance
to achieve higher reconstruction accuracy and stability on
synthetic dataset and real datasets collected by the CQD
spectrometer. Qualitatively, the average reconstruction
error of both Reg NNLS and sparse-recovery-based solver-
informed NNs is further reduced by 40% as compared with
the plain NN.

The same group also proposed to utilize a denoising
autoencoder (originally developed for imaging processing)
as one pre-processing technique to the corrupted measure-
ments, and then reconstruct the spectra with the denoised
data via a sparse-recovery algorithm [37]. The experiments
demonstrate that compared with its non-denoised counter-
part, the reconstruction quality can be greatly enhanced by
the proposed approach when the raw measurement is noisy
under different levels. The results demonstrate that the
proposed combination of DNN and reconstruction algo-
rithms holds great promise to deliver a more accurate and
stable reconstruction performance for ﬁlter-based miniature
spectrometers under noisy measurements.

3.3 All data-driven spectrum reconstruction

The working principle of a pure data-driven computa-
tional spectrometer based on plasmonic encoders is
shown in Figure 7 [38]. A trained DNN is used to recon-
struct the unknown input spectra from the lens-free
diffraction images in a feed-forward manner without the
need for a priori information on the encoding operation or
the input illumination. The training data set consisted of
50,352 spectra, whereas the validation data set consisted
of 8824 spectra. When blindly tested on new input spectra
of varying complexity captured after the training phase,
the DL based spectrometer correctly identiﬁed 96.86% of

 21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 12 -->

2518

L. Gao et al.: Computational spectrometers

Figure 7: The application of a plasmonic encoder chip enabled on chip spectroscopy. (a) Workflow of spectral reconstructions. Regions of the
HDR image corresponding to each tile are used as inputs to the spectral reconstruction neural network. (b) Spectra reconstructed during blind
testing. Error is shown above each plot on the same y-scale. The network was trained only on spectra with up to eight peaks, yet it successfully
reconstructs a spectrum with 14 peaks. (a) and (b) are reprinted with permission from Ref. [38], copyright 2021 American Chemical Society.

the spectral peaks with a peak localization error of
0.19 nm, a peak height error of 7.60%, and a peak band-
width error of 0.18 nm. When compared to a linear
regression model with L2-norm regularization trained on
the same data set, the trained neural network achieved a
reduction in average MSE from 3.85 × 10−4 to 7.77 × 10−5.
These results prove that pure data-driven DNN can be
used for highly accurate spectrum reconstruction. How-
ever,
the authors also discovered that new spectra
captured ∼5.8 days after the last training/validation
spectrum degraded in performance. To tackle this issue,
the authors implemented a transfer learning approach,
where the weights of
the previously trained neural
network were adjusted through further training on a small
fraction of the spectra captured at the start of the new
measurement period. All performance metrics were
signiﬁcantly improved after the transfer learning step. In
addition to these considerable improvements in spectral
inference metrics, background spectral noise and

erroneous peaks were also suppressed well after the
transfer learning step. Therefore, transfer learning can be
an effective software-based calibration tool for future
data-driven computational on-chip spectrometer. By
leveraging such batch computation, the network gener-
ates spectral reconstructions in ∼28 μs per spectrum,
which is orders-of-magnitude faster than other compu-
tational spectroscopy methods. These performance met-
rics demonstrate signiﬁcant improvements compared to
spectrometers
earlier generations of computational
despite visible fabrication defects in the plasmonic
encoder
the
DNN-based spectral reconstruction method.

illustrating the

robustness of

chip,

3.4 DNN co-design of encoder and decoder

So far, nanophotonic encoding filters in computational
spectrometers discussed here are built on a conventional

 21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 13 -->

21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
2519
L.Gaoetal.:Computationalspectrometers
filterdesignandselectionstrategy,wheresufficientfilters to the encoder [99]. After training the SED, the trained
areproducedtoensurerandomness.Afiltersetisselected target spectral responses are fed into an inverse DNN to
viapermutationandcombinationtoensurearelativelylow derivethestructuresofmetasurfacefilters.Thiscompari-
correlation coefficient and allow efficient encoding oper- son shows the co-designed DNN framework can provide
ation.Theencodingpotentialofoptimallydesignedfilters more effective spectral responsivity for each random
havenotbeenexplored.Itwouldbeidealiffewerspectral spectral filter than decomposed sequential-design
filters are used to improve spatial resolution for hyper- methods. Spectral cameras that use metasurface- and
spectral imaging while ensuring the diversity and low interference-thin-film-based filters present higher recon-
correlationoffiltersforgoodspectralresolution.Thepro- structionaccuracywithupto30timesenhancementand
foundinverse-designcapabilityofDLtoolsshouldeffort- protectagainstfabricationserrorsmoreeffectively.
lessly empower better intelligent filter design. A novel Based on this strategy, a simplified schematic of the
DNN-basedco-designofnanophotonicfiltersanddecoders
|     |     |     |     |     |     | proposed | spectral | camera |     | was built | using 16 | random |
| --- | --- | --- | --- | --- | --- | -------- | -------- | ------ | --- | --------- | -------- | ------ |
incomputationalspectrometerswasproposed[106]andis spectral filters to use in reconstructive hyperspectral im-
| shown in | Figure | 8. Through | the innovative | algorithm, |     |              |     |           |        |     |            |         |
| -------- | ------ | ---------- | -------------- | ---------- | --- | ------------ | --- | --------- | ------ | --- | ---------- | ------- |
|          |        |            |                |            |     | aging tasks. | The | operation | scheme | of  | this novel | camera, |
metasurfaceandthin-filmtypesoffiltersformanencoding
whichhasbothactiveandpassivemodes,isillustratedin
| network | that contains | a single | fully connected | layer. | By  |     |     |     |     |     |     |     |
| ------- | ------------- | -------- | --------------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
Figure9.Thepassivemodeisthemorecommonmodeof
attachingadecoderbehideit,thewholenetworkisnamed
operation:thespectrumreflectedbythesampleisencoded
| ‘spectral |         |     | decoder’ |             |     |     |     |     |     |     |     |     |
| --------- | ------- | --- | -------- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
| the       | encoder | and | (SED)    | it captures | and |     |     |     |     |     |     |     |
bythefiltersandthedevicedetectsthespectralradianceof
| reconstructs | the input | spectrum. | Trainingthe | SED | grants |     |     |     |     |     |     |     |
| ------------ | --------- | --------- | ----------- | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
thereflectedlight.Inthepassivemode,theauthorsused
| access to | the optimized | spectral | response | functions. | By  |     |     |     |     |     |     |     |
| --------- | ------------- | -------- | -------- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
thecameratoacquireahyperspectralimagefromastan-
addingregularizationstolimitthedesiredfilterparameter
|     |     |     |     |     |     | dard color | calibration |     | card. | The MSE | between | the |
| --- | --- | --- | --- | --- | --- | ---------- | ----------- | --- | ----- | ------- | ------- | --- |
range,thedesigncanalsobetoleranttofabricationerrors.
measuredandgroundtruthspectrarangedfrom5×10−6to
Thecompletealgorithmisreferredtoasaparametercon-
|     |     |     |     |     |     | 0.0032, | with an | average | value | of 0.0008 | for different |     |
| --- | --- | --- | --- | --- | --- | ------- | ------- | ------- | ----- | --------- | ------------- | --- |
strainingthespectralencoderanddecoder(PCSED)neural
|     |     |     |     |     |     | colors. | For natural | objects |     | such as | plants, the | hyper- |
| --- | --- | --- | --- | --- | --- | ------- | ----------- | ------- | --- | ------- | ----------- | ------ |
network.
spectralcameracouldalsoreconstructthespatio-spectral
| This       | co-design  | framework | allows           | the structure |     |             |             |     |            |            |                  |     |
| ---------- | ---------- | --------- | ---------------- | ------------- | --- | ----------- | ----------- | --- | ---------- | ---------- | ---------------- | --- |
|            |            |           |                  |               |     | information | accurately, |     | with       | an average | reconstruction   |     |
| parameters | of filters | to be     | directly trained | and leverages |     |             |             |     |            |            |                  |     |
|            |            |           |                  |               |     | MSE of      | 0.0016.     | In  | the active | mode,      | the illumination |     |
back-propagationtoobtainthelearnedstructureparame-
|     |     |     |     |     |     | spectrum | is filtered |     | first and | then encodes | the | sample; |
| --- | --- | --- | --- | --- | --- | -------- | ----------- | --- | --------- | ------------ | --- | ------- |
ters.Thusitismoreconvergentthanthesequential-inverse thus, the device detects the spectral reflectance of the
| design methods | for | the same | task. To | compare | it with | a       |          |      |         |       |             |     |
| -------------- | --- | -------- | -------- | ------- | ------- | ------- | -------- | ---- | ------- | ----- | ----------- | --- |
|                |     |          |          |         |         | sample. | Compared | with | passive | mode, | active mode | ex- |
sequential-designparadigmusedforthesametask,anSED cels at measuring spectral reflectance regardless of
|                |     |                                     |     |     |     | the ambient |     | illumination. |     | The active | hyperspectral |     |
| -------------- | --- | ----------------------------------- | --- | --- | --- | ----------- | --- | ------------- | --- | ---------- | ------------- | --- |
| isbuiltwithanL |     | -norm-basedsmoothnessregularization |     |     |     |             |     |               |     |            |               |     |
2
Figure8: Schematicofparameter-constrainedspectralencoderanddecoderdesignframework.Therandomopticalfiltersactasanencoding
neuralnetworkwhoseconnectionweightsandfilterresponsesareconstrainedbythefilters’structureparametersthroughapre-trained
forward-modelingnetwork.Duringeachtrainingepoch,abatchofspectrumsisfedintotheencoderandthedecodergivesthecorresponding
output,suchasthereconstructedspectrums.Thelossfunction,suchasthemeansquareerrorforthereconstructedspectrum,isevaluated,
andtheerrorsarepropagatedbacktothestructureparameters.Underthisframework,theencodingfiltersandthedecoderneuralnetworkare
jointlydesigned.FigureisreprintedwithpermissionfromRef.[106],copyright2021WILEY-VCHVerlagGmbH&Co.KGaA,Weinheim.

<!-- page: 14 -->

21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
2520
L.Gaoetal.:Computationalspectrometers
Figure9: Principleandperformanceofbroadbandencodingstochasticcamera.(a)Simplifiedschematic.Dependingonwherethelight
spectrumisencoded,thecameracanworkeitherintheactive(upper)orpassive(lower)modes.(b)PrincipleofDNN-basedspectral
reconstructionalgorithm.TheinitialdatacapturedbythemonochromecameraisfedintotheDNNandoutputsthereconstructed3D
hyperspectraldatacube.(c)and(d)Spectralprofilesoflaserbeamswithnarrowbandwidth.In(c),theDNNistrainedbythe“precise”dataset,
whereas(d)isfortheresultsfromtheDNNtrainedby“general”datasets.(e)Spectralprofileoftwopeakscorrespondingto598.0and
603.2nm.Thepeak-to-peakdistanceishighlightedinblack.In(c–e),thegroundtruthsandtheDNN-reconstructedresultsarerepresentedby
dashed(groundtruth)andsolid(reconstructed)curves,respectively.Thegraphsarenormalizedtotheirpeakintensity.(a–e)arereprinted
withpermissionfromRef.[39],copyright2021NaturePublishingGroup.
filter
camera is set up by placing a random spectral usuallylarge-scale,requiringhourstoreconstructfroma
array in front of white light-emitting-diodes to modulate snapshot measurement. To address the low efficiency of
theilluminationlight.Byfeedingallcapturedimagesinto
|     |     |     |     | reconstructive |     | algorithms, | CNN | approaches |     | have been |
| --- | --- | --- | --- | -------------- | --- | ----------- | --- | ---------- | --- | --------- |
–
the pretrained DNN, its hyperspectral image a usedtoimprovethereconstructionspeed[107–111].These
640×480×3013Dmatrix–iscaptured.Theresultscover
|     |     |     |     | networks | can | lead to better |     | results | than their | computa- |
| --- | --- | --- | --- | -------- | --- | -------------- | --- | ------- | ---------- | -------- |
theentirevisiblerange(400–700nm)atastepsizeof1nm.
tionalcounterpartsifsufficienttrainingdataandtimeare
TheMSEbetweenthemeasuredandground-truthspectra
given.Ingeneral,thesenetworksareusuallytrainedand
| was quantified | at an average             | MSE of 0.0010. | As a com-    |          |          |           |      |           |     |           |
| -------------- | ------------------------- | -------------- | ------------ | -------- | -------- | --------- | ---- | --------- | --- | --------- |
|                |                           |                |              | used for | specific | problems. | More | recently, | the | plug-and- |
| parison,       | the spectra reconstructed | by the         | CS algorithm |          |          |           |      |           |     |           |
have an average MSE of 0.0061, which is worse than the play (PnP) framework [112, 113] has been proposed for
|     |     |     |     | inverse | problems | [114, | 115], | employing | advanced | deep |
| --- | --- | --- | --- | ------- | -------- | ----- | ----- | --------- | -------- | ---- |
DNNresults.
denoisers[116–118]intheiterativeoptimizationalgorithm
|     |     |     |     | to speed | up the | reconstruction |     | process. | In such | a frame- |
| --- | --- | --- | --- | -------- | ------ | -------------- | --- | -------- | ------- | -------- |
3.5 Deep plug-and-play priors for spectral work, no training is required for different tasks, and the
|          |             |         |     | samedenoisingnetwork |     |     | canbeuseddirectlyindifferent |     |     |     |
| -------- | ----------- | ------- | --- | -------------------- | --- | --- | ---------------------------- | --- | --- | --- |
| snapshot | compressive | imaging |     |                      |     |     |                              |     |     |     |
systems.ThisstrategyinspiredanewPnPmethodthatuses
|     |     |     |     | DL-based | denoisers | as  | regularization |     | priors | for recon- |
| --- | --- | --- | --- | -------- | --------- | --- | -------------- | --- | ------ | ---------- |
Asdiscussedearlier,thereconstructionalgorithmplaysa
structivespectralimaging,asshowninFigure10[119].This
criticalroleinreconstructionspectralimagingasitoutputs work proposed a CNN-based deep spectral denoising
thedesireddatacube.Themainbottleneckofpreviously
|     |     |     |     | network | as the | spatio-spectral |     | prior, | which | is flexible in |
| --- | --- | --- | --- | ------- | ------ | --------------- | --- | ------ | ----- | -------------- |
developed iterative optimization-based algorithms is the terms of data size and input noise levels. The proposed
slow reconstruction speed. The spectral data cube is denoising network is trained on the CAVE data set, and

<!-- page: 15 -->

21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
2521
L.Gaoetal.:Computationalspectrometers
Figure10: Imageformationprocessofatypicalspectralsnapshotcompressiveimagingsystem,i.e.,singledispersercodedaperture
snapshotspectralimagingandthereconstructionprocessusingtheproposeddeepPnPprioralgorithm.Figureisreprintedwithpermission
fromRef.[119],copyright2021OpticalSocietyofAmerica.
PyTorh andAdam areused for implementation andopti- collectivelyprocesstheinformationcontainedatmultiple
mizer, respectively. Different spectral imaging systems wavelengths [120]. Such systems can perform optical
have different settings and parameters for CNN methods, classificationofobjectsandimagereconstructionusinga
suchasλ-net.Adifferentnetworkneedstobetrainedfor
single-pixeldetector,asshowninFigure11.Abroadband
| each system | with | large | training | data and | computing | re- |     |     |     |     |     |
| ----------- | ---- | ----- | -------- | -------- | --------- | --- | --- | --- | --- | --- | --- |
diffractivenetworkcomposedoflayersistrainedtotrans-
| sources. | However, | the PnP | method | offers | flexibility | here |     |     |     |     |     |
| -------- | -------- | ------- | ------ | ------ | ----------- | ---- | --- | --- | --- | --- | --- |
formthespatialinformationoftheobjectsintothespectral
andcaneasilybeappliedtodifferentsystems.Theactual
|             |     |               |     |          |       |          | domain | through | a preselected | set of class-specific | wave- |
| ----------- | --- | ------------- | --- | -------- | ----- | -------- | ------ | ------- | ------------- | --------------------- | ----- |
| application | of  | PnP algorithm |     | in three | coded | aperture |        |         |               |                       |       |
snapshot spectral imaging systems, one multispectral lengthsmeasuredbyasingle-pixelspectroscopicdetector
endomicroscopy,andaghostspectralcompressiveimag- attheoutputplane.Theresultingspectralclassscoresare
ing system, shows finer detail and a clean background denotedbythevectors=[s0,s1,…,s9].Afteritstraining
comparedtootheralgorithms. anddesignphaseforagiveninput/testimage,itlearnsto
channelrelativelymorepowertothespectralcomponent
assignedtothecorrectclass,e.g.,digit“8”inFigure11a;
| 3.6 Optical |     | diffractive | network |     | for spectral |     |            |        |         |             |                |
| ----------- | --- | ----------- | ------- | --- | ------------ | --- | ---------- | ------ | ------- | ----------- | -------------- |
|             |     |             |         |     |              |     | therefore, | max(s) | reveals | the correct | data class. As |
encoding
demonstratedinFigure11b,thesameclassscorevector,s,
|     |     |     |     |     |     |     | can also | be used | as an input | to an NN with | two hidden |
| --- | --- | --- | --- | --- | --- | --- | -------- | ------- | ----------- | ------------- | ---------- |
There is growing interest in optical computing to benefit layerstoreconstructanimageoftheinputobject,decoding
fromthelowpower,lowlatency,andscalabilityofpassive the spectral encoding performed by the broadband dif-
| optical systems. |     | Specially | designed | light–matter |     | interac- |                  |     |         |                   |                 |
| ---------------- | --- | --------- | -------- | ------------ | --- | -------- | ---------------- | --- | ------- | ----------------- | --------------- |
|                  |     |           |          |              |     |          | fractivenetwork. |     | Even if | the input objects | are incorrectly |
tioncanleadtoall-opticalprocessersandperformspecific classified by the trained diffractive network, by feeding
computationtasksthroughwavepropagation.Theoptical
|     |     |     |     |     |     |     | back the | incorrectly | reconstructed | images | into the same |
| --- | --- | --- | --- | --- | --- | --- | -------- | ----------- | ------------- | ------ | ------------- |
diffractivelayersarecomposedofpassivepixels,wherethe classification
|     |     |     |     |     |     |     | network | as new | inputs, their | optical | is cor- |
| --- | --- | --- | --- | --- | --- | --- | ------- | ------ | ------------- | ------- | ------- |
complex-values transmission or reflection coefficients of rectedwithsignificantlyimprovedinferenceaccuracy.This
eachpixelareoptimizedthoughDLalgorithms.Ithasbeen framework demonstrates broadband diffractive optical
demonstrated that DL-based diffractive networks can networksthatoperatewithpulsedilluminationatterahertz
encode the spatial information of objects into the optical wavelengths to achieve >96% blind testing accuracy for
classification
spectrum through learnable diffractive layers that optical of handwritten digits based on the

<!-- page: 16 -->

2522

L. Gao et al.: Computational spectrometers

Figure 11: Schematics of spectral encoding of spatial information for object classification and image reconstruction. (a) Optical layout of the
single-detector machine vision concept for spectrally encoded classification of objects. As an example, a handwritten digit eight is illuminated
with a broadband pulsed light, and the subsequent diffractive optical network transforms the object information into the power spectrum of
the diffracted light collected by a single detector. The object class is determined by the maximum of the spectral class scores, s, defined over a
set of discrete wavelengths, each representing a data class. (b) Schematic of task-specific image reconstruction using the diffractive network’s
spectral class scores as input. A separately trained shallow artificial neural network recovers the images of handwritten digits from the
spectral information encoded in s. Each reconstructed image is composed of >780 pixels, whereas the input vector, s, has 10 values. (a) and
(b) are reprinted with permission from Ref. [120], copyright 2021 AAAS.

spectral power at 10 distinct wavelengths, each assigned to
one digit. The authors also experimentally veriﬁed the re-
sults by using a terahertz time domain spectroscopy system
and 3D-printed diffractive models. These results empha-
sized the vital role of collaboration between a trainable
optical front end and an all-electronic NN-based back end.

4 Discussion

4.1 Spectrum reconstruction quality

Previous iterative reconstruction methods rely on precise
measurements of the encoding operation and the spectral
response of the underlying photodetectors, which are both

reconstruction.

used as a priori information. This presents additional
challenges, as the reconstruction performance relies on
how precisely one can characterize the underlying hard-
ware when system noises are present. In addition, the
number of ﬁlters also plays a critical role in successful
In earlier FB-resonator-based
spectral
works [20, 61], M = 23 or 100 ﬁlter response functions are
used. The total number of ﬁlters sets a limit on the spectra
that can be successfully reconstructed, and this limit is
related to the sparsity of the measured spectrum. Laser
spectrum that is sparse in wavelength is well-suited for
compressive sensing, while a larger number of ﬁlters are
needed to reconstruct spectra that are less sparse. The
adoption of ﬁlter response functions with broadband and
random resonance features have indicated that an array of
42 PC ﬁlters can reconstruct more accurately than an array

 21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 17 -->

21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
2523
L.Gaoetal.:Computationalspectrometers
of 9 PC filters [23]. The investigation on the effect of the One major weakness of utilizing such spectrometers for
number of metasurface units M in a single spectrometer hyperspectral imaging is that the spatial imaging resolu-
alsorevealsthatincreasingMcandecreasereconstruction tionislimitedbythespectrometerpixelsize.However,this
error,asitreducestherandomnessofthesolutiontothe issue can be continuously improved with better filter
matrix equation. Based on the noise level, M can be designwithfewernumbersoffiltersandbyscalingdown
dynamically adjusted based on the reconfigurable meta- thesinglefiltersizetomatchthesingledetectorpixelsize.
surfacesupercelltoachieveanoptimaltrade-offbetween A recent study of snapshot ultraspectral imaging has
densityandreconstructionquality.Inotherwords,asmall provedthat6336microspectrometerscontainingatotalof
M and large spectral pixel density could be used at low 154,800 metasurface units can be integrated with CMOS
noise levels, whereas a large M, with degraded spectral imagesensors[27].Theadoptionofdiffusercanspatially
pixeldensitycouldbeusedathighnoiselevels[27]. multiplex the information and thus improve the spatial
| In addition,      | some                    | earlier iterative | reconstruction       | al- | resolutionaswell[83]. |     |     |
| ----------------- | ----------------------- | ----------------- | -------------------- | --- | --------------------- | --- | --- |
| gorithmsemploy    | thesmoothnessconstraint |                   | intheiropti-         |     |                       |     |     |
| mization process. | The                     | selection of      | a singular weighting |     |                       |     |     |
parameteronthisconstraintusuallyintroducesatrade-off 4.2 Spectrum reconstruction speed
| in performance | between | narrow-band | and broad-band |     |     |     |     |
| -------------- | ------- | ----------- | -------------- | --- | --- | --- | --- |
spectralreconstructions.However,thisisnotachallengeif Thekeyadvantageofthedata-drivenapproachisitsspeed
oneusesDL-basedspectroscopyapproach.Therefore,the compared to common spectral reconstruction algorithms
reconstructive spectrum can obtain ultrahigh spectral based on least-squares minimization. Previous study
resolution,asseeninsummarizedTable1.Theresolution observesthatalthoughsolver-informedNNrequiresaddi-
ofspectralreconstructionnetworksisprimarilylimitedby tionalcomputationalcosttorunexistingspectrumrecon-
thespectralresolutionoftheinstrumentusedforground struction solvers for each spectrum to generate training
truthmeasurementsofthetrainingdata.Thebestresolu- input,itisstilladvantageousintermsofoverallspeed,as
tion a computational spectrometer can achieve is below the time-consuming fine selection process for regulariza-
1nm.Thereconstructedspectralresolutioniscomparable tionparametersiseliminated[36].Themajorburdenforall
for both CS computational algorithms and DL based ap- data-driven reconstruction processes is the training data
proaches.Indirectcomparisons,allmethodsofTR,CS,and collection. Although the DNN training process requires a
DLperformwellintheoversamplingregime,whileinthe large number of measured data sets, this is a one-time
undersampling case, DL yields a very good performance effort.Afterthetrainingiscomplete,thetrainedmodelcan
and even clearly outperforms CS for dense spectra [103]. blindlyrecoverunknownspectrafromrawsensingsignals
Table: Theperformancecomparisonofsomerecentcomputationalspectrometers.
Filterstructure Reconstruction Detectortype Spectral Spectral Spatial Ref.
|                      |     |            |                |     | range(μm)      | resolution(μm) |          |
| -------------------- | --- | ---------- | -------------- | --- | -------------- | -------------- | -------- |
|                      |     | method     |                |     | resolution(nm) |                |          |
| Plasmonicstructure   |     | TR         | CMOS           |     | .–.     |              | – []   |
| Randomphotonicchip   |     | CS         | –              |     | .–.      | .           | – []   |
| Colloidalquantumdot  |     | CS         | CCD            |     | .–.      | .            | – []   |
|                      |     |            |                |     | .–.       |               | – []   |
| Elatonarray          |     | CS         | CCD            |     |                |                |          |
| Fabry–Perotmirror    |     | CS         | –              |     | .–.        |               | – []   |
| Nanowiremat          |     | TRandCS    | CMOS           |     | .–.      |               | . [] |
| Plasmonicmetasurface |     | RLS        | IRmicroscope   |     | .–.        | –              | – []   |
| Photoniccrystalslab  |     | CS         | CMOS           |     | .–.      |               |  [] |
|                      |     |            |                |     | .–.        |               | – []   |
| Photoniccrystalslab  |     | CS         | CMOS           |     |                |                |          |
| Singlenanowire       |     | AdaptiveTR | Pairednanowire |     | .–.       |              |  []  |
Voronoiphotoniccrystal Demosaicking – .–.  . []
| Colloidalquantumdot    |     | NN  | CCD             |     | .–.   |      | – []   |
| ---------------------- | --- | --- | --------------- | --- | ---------- | ----- | -------- |
| Metasurface            |     | CS  | CMOS            |     | .–.  | .   |  []  |
|                        |     |     | –               |     | .–.   | .   | – []   |
| Pearl                  |     | CS  |                 |     |            |       |          |
|                        |     |     |                 |     | .–. | . |  [] |
| Plasmonicnanoholearray |     | NN  | CMOS            |     |            |       |          |
| Colloidalquantumdot    |     | NN  | CCD             |     | .–.   |      | – []   |
| Multilayerfilm         |     | NN  | CCD             |     | .–.    | .   | – []   |
| Blackphosphorus        |     | TR  | Blackphosphorus |     | –        |    | – []   |

<!-- page: 18 -->

21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
2524
L.Gaoetal.:Computationalspectrometers
inmicroseconds–severalordersofmagnitudeshorterthan algorithm with optimal parameter settings. In a real-life
thetimerequiredtosolveiterativeminimizationproblems scenario for spectrum reconstruction, there isshot noise,
employedinearlierspectralreconstructionmethods[38]. electroniccameranoiseorothernon-specificbackgrounds
ThisefficiencyleapisconsequentialbecauseDNNoperates present.Animagingsystemmayalsoexperiencesomedrift
matrix multiplexing and parallel computing while the caused by environmental effects such as vibrations and
iterative algorithm solves optimization problem sequen- thermal variations [103]. On the other hand, the use of a
denoisingautodecodershowstheflexibilityofDNNtodeal
| tially for each | pixel. | This | is especially |     | true for | computa- |     |     |     |     |     |     |     |     |
| --------------- | ------ | ---- | ------------- | --- | -------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
tionalalgorithms,asthereconstructiontimeofaspectral with spectrum data measured under noisy environments
imageincreaseswithincreasingnumbersofpixels.How- [37, 117, 118]. More importantly, well-trained DNN has
ever, the reconstruction speed of the DL is almost pixel- betterdenoisingabilities,whichcanbereadilyobtainedby
independent, and is more advantageous for images with addingmoresampleswithnoiseatdifferentlevelsduring
higherresolution. training.Moreover,addingnoisehasaregularizationeffect
Forapplicationssuchashyperspectralimaging,which and further improves the robustness of the model. To
maydemandaspectralrecoveryacrossalargesequenceof assesstherobustnessofthedifferentapproachesagainst
|     |     |     |     |     |     |     | typical perturbations, |     | performance |     | robustness |     | of DL, | CS, |
| --- | --- | --- | --- | --- | --- | --- | ---------------------- | --- | ----------- | --- | ---------- | --- | ------ | --- |
images,eachwithalargenumberofindividualpixels,DL
could be the only viable choice. In general, the speed of andTRiscomparedinspecklereconstruction.AsCSand
DNNisalmostirrelativetothespatialresolution,whilethe TR are based on analytic methods that are intrinsically
inflexibletovariation,DLhastheadvantageinadaptingto
consumptiontimeoftheCSalgorithmandthenumberof
pixelsfollowaroughlylinearrelationship.Runningitera- perturbed data and noise through the choice of proper
|     |     |     |     |     |     |     | training | data. Noise-adapted |     | DL  | shows | a distinct | perfor- |     |
| --- | --- | --- | --- | --- | --- | --- | -------- | ------------------- | --- | --- | ----- | ---------- | ------- | --- |
tiveCSalgorithmsisinefficientonGPUbecausefrequent
|               |     |        |                |     |     |            | mance boost | at reconstruction |     |     | from | non-perfect | speckle |     |
| ------------- | --- | ------ | -------------- | --- | --- | ---------- | ----------- | ----------------- | --- | --- | ---- | ----------- | ------- | --- |
| data exchange | is  | needed | for iteration. |     | The | comparison |             |                   |     |     |      |             |         |     |
studybetweenDLandCSalgorithminRef[39]showsthat images. The training set might not only contain data ac-
countingforshiftsoftheCCD,butalsoforshiftsoffiberor
| to reconstruct | a   | hyperspectral |     | image (480 | ×   | 640 pixels, |     |     |     |     |     |     |     |     |
| -------------- | --- | ------------- | --- | ---------- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
1nmspectralstepsize,400–700nmspectralscale)onan variations in the incident angle of light. All these effects
affectthespecklepatternsinadeterministicwayandcould
| Intel Core | i9-10900x | CPU, | Nvidia | GeForce | 2080Ti | GPU |              |      |          |         |     |            |      |     |
| ---------- | --------- | ---- | ------ | ------- | ------ | --- | ------------ | ---- | -------- | ------- | --- | ---------- | ---- | --- |
|            |           |      |        |         |        |     | be corrected | with | properly | trained |     | DNN, while | this | is  |
platform,theDNNcouldgeneratesuchanimagein0.48s.
impossiblewithananalyticalmethod[103].
| Reconstructing | the       | same     | image  | using | the basis | pursuit   |     |     |     |     |     |     |     |     |
| -------------- | --------- | -------- | ------ | ----- | --------- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
| denoising      | algorithm | requires | 3307.3 | s     | on the    | same com- |     |     |     |     |     |     |     |     |
puterplatform–nearly7000timesslowerthanthatofthe 4.4 Potential applications for
proposedDNN.Althoughfurtheroptimizationispossible, computational sensing
thecurrentspeedofDNNissufficienttoperformreal-time
datareconstruction,astheproposedrecordingframerate
Sincethecomputationalspectrometercancapturespectral
| is below 2 | fps. DL-based |     | hyperspectral |     | reconstruction |     | is          |             |     |        |             |     |      |      |
| ---------- | ------------- | --- | ------------- | --- | -------------- | --- | ----------- | ----------- | --- | ------ | ----------- | --- | ---- | ---- |
|            |               |     |               |     |                |     | information | accurately, |     | it can | potentially | be  | used | as a |
suitableforreal-timeimageprocessing.DLreconstruction
|     |     |     |     |     |     |     | novel computational |     | sensor |     | [121–128]. | Figure | 12a | in- |
| --- | --- | --- | --- | --- | --- | --- | ------------------- | --- | ------ | --- | ---------- | ------ | --- | --- |
speedmaystillbeincreasedviaperformanceoptimization
|     |     |     |     |     |     |     | troduces | a metasurface-based |     |     | multi-resonance |     | sensor |     |
| --- | --- | --- | --- | --- | --- | --- | -------- | ------------------- | --- | --- | --------------- | --- | ------ | --- |
of the code, the implementation of multi-GPU platforms, design and a new concept: a hyperspectral decoder that
andtrainingnetworksthatreconstructspecklesinparallel.
associatesspectralinformationfromeachCMOSpixeltoits
|              |     |                |     |           |     |     | spatial index  | [58].        | By employing |           | a         | pixel-based | thresh-  |      |
| ------------ | --- | -------------- | --- | --------- | --- | --- | -------------- | ------------ | ------------ | --------- | --------- | ----------- | -------- | ---- |
|              |     |                |     |           |     |     | olding method, | the          | detection    |           | limit can | be improved |          | by   |
| 4.3 Spectrum |     | reconstruction |     | denoising |     |     |                |              |              |           |           |             |          |      |
|              |     |                |     |           |     |     | three orders   | of magnitude |              | when      | compared  | to          | ensemble |      |
|              |     |                |     |           |     |     | averaging      | (∼3 versus   | 1500         | molecules |           | per         | μm2).    | This |
InCSalgorithms,however,denoisingismoreexperience- encoder-decoderschemeeliminatestheneedforbulkyand
expensiveinstrumentationandcanbeusedtorealizefield-
dependent,astheselectionofthenon-negativeparameter
influences the reconstruction accuracy under noisy con- deployable sensors. Similarly, a mid-IR nanophotonic
ditions. In general, a variable parameter is manually set sensorbasedonall-dielectrichigh-Qmetasurfaceelements
duringtheiterationtocancelthenoise-inducedbias.This demonstratesitscapabilityforenhancing,detecting,and
operation works to some extent, but does not provide differentiatingtheabsorptionfingerprintsofvariousmol-
convincing results when the noise level changes. As ecules[57].Thehigh-Qresonancedesignisspectrallyclean
examined,theDNNenhancesnoisetoleranceby8.14times without additional resonance background, which
underdifferentnoiselevels[39],evencomparedtotheCS allows for highly spectral-selective enhancement of

<!-- page: 19 -->

21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
2525
L.Gaoetal.:Computationalspectrometers
Figure12: Hyperspectralimaging-basedbiomoleculedetectionusingall-dielectricmetasurfacesandmolecularfingerprintretrievalbasedon
spatialabsorptionmapping.(a)Sketchofthehyperspectralimagingprincipleshowingarepresentativedielectricmetasurfacesensorarray
illuminatedwithanarrow-bandtunablelasersource.Ateachwavelengthillumination,imagesarerecordedbyaCMOScameratocreatea
hyperspectraldatacubewhereeachCMOSpixelcaptureshigh-resolutionspectralinformation.Thehyperspectraldatacubeisprocessedto
extract[57]spatialresonancemapsofeachindividualsensor.Forbiomoleculedetection,thesensingandreferenceresonancemapsare
combinedtocreatetheresonanceshiftmap,whichconveysspectralshiftinformationacrossthewholesensor.(b)Normalizedmetapixel
reflectancespectrabeforeandafterphysisorptionofaproteinA/Gmonolayer.R0indicatestheenvelopeofpeakreflectanceamplitudesand
RSisreflectanceenvelopeRS.ProteinabsorptionfingerprintcalculatedfromthereflectanceenvelopesR0andRScomparedtoaninde-
pendentIRRASmeasurement.Broadbandspectrometerlessoperationofthemetasurfacecanbeemulatedbyintegratingthereflectance
signalofallpixels.Spectralintegrationtranslatestheabsorptionsignatureintoa2Dspatialabsorptionmapthatrepresentsthemolecular
barcodeoftheprotein.(a)isreprintedwithpermissionfromRef.[58],copyright2019NaturePublishingGroup;(b)isreprintedwithpermission
fromRef.[57],copyright2018AAAS.
fingerprint
spectroscopically rich molecular information. reconstructionapplicationswherebroadbandandrandom
As the resonance positions of individual metapixels are resonantstructuresaredesired.
fingerprint
| linearly varied  | over a target | mid-IR                    | range, so   |           |             |     |
| ---------------- | ------------- | ------------------------- | ----------- | --------- | ----------- | --- |
| each resonance   | position      | is assigned to a specific | pixel       | of        |             |     |
| the metasurface, | establishing  | one-to-one                | mapping be- |           |             |     |
|                  |               |                           |             | 5 Summary | and outlook |     |
tweenspectralandspatialinformation.Bycomparingthe
| imaging-based | readout | of this spatially encoded | vibra- |     |     |     |
| ------------- | ------- | ------------------------- | ------ | --- | --- | --- |
tional information before and after the coating of target Although conventional spectrometers can be further
analytemolecules,chemicallyspecificmolecularbarcodes miniaturized by scaling down the dispersive optical
are proved to be suitable for chemical identification components through advanced fabrication, computa-
|                   |           |             |             | tional spectrometer | may be | a novel and revolutionary |
| ----------------- | --------- | ----------- | ----------- | ------------------- | ------ | ------------------------- |
| and compositional | analysis, | as shown in | Figure 12b. |                     |        |                           |
Although the abovementioned cases are not meant for technology shift. It has rapidly developed proof-of-
spectrumreconstruction,theysharesimilarhardwareset- conceptapplicationsoverthepastdecade.Itshowsnew
up and potential decoding algorithms. In conventional possibilities of ultra-compact, low-cost spectrometers,
biologicalorchemicalspectralsensingsystems,thesmall andspectralimagerswithpotentialtobeintegratedwith
|           |               |                               |     | smartphones | and lab-on-a-chip | systems. Computational |
| --------- | ------------- | ----------------------------- | --- | ----------- | ----------------- | ---------------------- |
| resonance | shifts caused | by analytes are characterized | by  |             |                   |                        |
conventional spectrometers. Computational spectrometer techniques possess great advantages compared with
systems have the potential to be used for computational conventional optical spectroscopy technology, but
sensing as well, since the system can decode spectral are still in their infancy, with significant space for
changeswithhighresolutionandthusprobetinyspectral improvement and application expansion. The imple-
signalshiftscausedbyanalytesonnanophotonicfilters.In mentation of various random, broadband nanophotonic
this case, high Q- and narrow-band nanophotonic filters filtersandDLalgorithmshaveexpediateddevelopment.
maybestillpreferredforsensingasopposedtospectrum DL-based computational spectrometersshow prominent

<!-- page: 20 -->

2526

L. Gao et al.: Computational spectrometers

advantages compared to CS methods in terms of opera-
tion speed, denoising capability, and lack of required
precalibration. However, emerging technology like
DL-based spectroscopy also has inherent drawbacks and
challenges. Copious well-characterized and well-labeled
training data needs to be collected, and this could be a
great burden for experimental data generation. The data
can be easily biased or noised due to system instability
over a period of time, and this problem may require better
network architecture and training methods.

Nonetheless, efforts will continue as the co-design of
hardware and computational algorithm will lead to wider
use of spectral information. Maturation of DL algorithms
could ease the burden for denoising and speed up the
reconstructive process. Moreover, with flexible fabrication
and packaging of filters and detectors, the miniature
computational spectrometer could be made suitable for
wearable devices, as proved in related flexible electronic
technologies. Furthermore, bandgap engineering of semi-
conductor nanowires and two-dimensional materials
could offer a route toward printable, conformable nano-
scale spectrometers that combine filter and detector func-
tions in a single device. The simultaneous capture of
spectral and spatial information in large data cubes for
reconstructive spectral imaging could potentially revolu-
tionize existing hyperspectral imaging applications, and
most importantly reduce the cost of spectral image cam-
eras. Beyond smartphones and lab-on-a-chip sensing and
imaging applications, such high-performance computa-
tional spectrometers may also find applications in a vast
range of research fields and industrial
technologies,
including satellites and drones, the food industry, chemi-
cal and biological imaging, etc.

Author contribution: All
the authors have accepted
responsibility for the entire content of this submitted
manuscript and approved submission.
Research funding: The authors acknowledge support from
National Natural Science Foundation of China (62022043,
61974069); National Key Research and Development Program
of China (2017YFA0205302); Natural Science Foundation of
Jiangsu Province (BK20191379); Leading-edge Technology
Program of Jiangsu Natural Science Foundation (BK20212012);
Jiangsu Provincial Key Research and Development Program
(BE2018732); NUPTSF NY219008, NY221044, 1311 Talent
Program.
Conﬂict of interest statement: The authors declare no
conﬂicts of interest regarding this article.

References

[1] C. P. Bacon, Y. Mattley, and R. DeFrece, “Miniature

spectroscopic instrumentation: applications to biology and
chemistry,” Rev. Sci. Instrum., vol. 75, pp. 1–16, 2004.
[2] D. L. Pavia, G. M. Lampman, G. S. Kriz, and J. A. Vyvyan,

[3]

Introduction to Spectroscopy, Belmont, Cengage Learning,
2014.
J. Malinen, A. Rissanen, H. Saari, et al., “Advances in miniature
spectrometer and sensor development,” in Conference on Next-
Generation Spectroscopic Technologies VII, Baltimore, MD,
SPIE, 2014, p. 91010C.

[4] R. A. Crocombe, “Portable spectroscopy,” Appl. Spectrosc.,

vol. 72, pp. 1701–1751, 2018.

[5] A. J. S. McGonigle, T. C. Wilkes, T. D. Pering, et al., “Smartphone

spectrometers,” Sensors, vol. 18, p. 233, 2018.

[6] M. Faraji-Dana, E. Arbabi, A. Arbabi, S. M. Kamali, H. Kwon, and
A. Faraon, “Compact folded metasurface spectrometer,” Nat.
Commun., vol. 9, p. 4196, 2018.

[7] R. Cheng, C.-L. Zou, X. Guo, S. Wang, X. Han, and H. X. Tang,
“Broadband on-chip single-photon spectrometer,” Nat.
Commun., vol. 10, p. 4104, 2019.

[8] S. Nezhadbadeh, A. Neumann, P. Zarkesh-Ha, and

S. R. J. Brueck, “Chirped-grating spectrometer-on-a-chip,” Opt
Express, vol. 28, pp. 24501–24510, 2020.

[9] A. Li and Y. Fainman, “On-chip spectrometers using stratiﬁed
waveguide ﬁlters,” Nat. Commun., vol. 12, p. 2704, 2021.
[10] Z. Yang, T. Albrow-Owen, W. Cai, and T. Hasan, “Miniaturization
of optical spectrometers,” Science, vol. 371, p. 480, 2021.
[11] S. Noda, M. Fujita, and T. Asano, “Spontaneous-emission

control by photonic crystals and nanocavities,” Nat. Photonics,
vol. 1, pp. 449–458, 2007.

[12] Y. Tanaka, T. Asano, and S. Noda, “Design of photonic crystal
nanocavity with Q-factor of ∼109,” J. Lightwave Technol., vol. 26,
pp. 1532–1539, 2008.

[13] B. Redding, S. F. Liew, R. Sarma, and H. Cao, “Compact

spectrometer based on a disordered photonic chip,” Nat.
Photonics, vol. 7, pp. 746–751, 2013.

[14] Y. August and A. Stern, “Compressive sensing spectrometry

[15]

based on liquid crystal devices,” Opt Lett., vol. 38,
pp. 4996–4999, 2013.
J. Oliver, W.-B. Lee, and H.-N. Lee, “Filters with
random transmittance for improving resolution in ﬁlter-
array-based spectrometers,” Opt. Express, vol. 21,
pp. 3969–3989, 2013.

[16] Z. Wang and Z. Yu, “Spectral analysis based on compressive

sensing in nanophotonic structures,” Opt. Express, vol. 22,
pp. 25608–25614, 2014.

[17] P. Wang and R. Menon, “Computational spectrometer based on

a broadband diffractive optic,” Opt. Express, vol. 22,
pp. 14575–14587, 2014.

[18] T. Yang, C. Xu, H.-p. Ho, et al., “Miniature spectrometer based
on diffraction in a dispersive hole array,” Opt Lett., vol. 40,
pp. 3217–3220, 2015.

[19] J. Bao and M. G. Bawendi, “A colloidal quantum dot

spectrometer,” Nature, vol. 523, pp. 67–70, 2015.

 21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 21 -->

[20] E. Huang, Q. Ma, and Z. Liu, “Etalon array reconstructive

spectrometry,” Sci. Rep., vol. 7, p. 40693, 2017.

[21] B. Craig, V. R. Shrestha, J. Meng, J. J. Cadusch, and K. B. Crozier,

“Experimental demonstration of infrared spectral
reconstruction using plasmonic metasurfaces,” Opt. Lett.,
vol. 43, pp. 4481–4484, 2018.

[22] Z. Wang, S. Yi, A. Chen, et al., “Single-shot on-chip spectral

sensors based on photonic crystal slabs,” Nat. Commun.,
vol. 10, p. 1020, 2019.

[23] Y. Zhu, X. Lei, K. X. Wang, and Z. Yu, “Compact CMOS spectral

sensor for the visible spectrum,” Photon. Res., vol. 7,
pp. 961–966, 2019.

[24] W. Hartmann, P. Varytis, H. Gehring, et al., “Waveguide-

integrated broadband spectrometer based on tailored
disorder,” Adv. Opt. Mater., vol. 8, p. 1901602, 2020.
[25] X. Zhu, L. Bian, H. Fu, et al., “Broadband perovskite quantum
dot spectrometer beyond human visual resolution,” Light Sci.
Appl., vol. 9, p. 73, 2020.

[26] R. French, S. Gigan, and O. L. Muskens, “Speckle-based

hyperspectral imaging combining multiple scattering and
compressive sensing in nanowire mats,” Opt. Lett., vol. 42,
pp. 1820–1823, 2017.

[27] X. Cai, J. Xiong, K. Cui, et al., One-shot Ultraspectral Imaging
with Reconﬁgurable Metasurfaces, 2020, preprint arXiv:
2005.02689.

[28] K. Monakhova, K. Yanny, N. Aggarwal, and L. Waller, “Spectral
DiffuserCam: lensless snapshot hyperspectral imaging with a
spectral ﬁlter array,” Optica, vol. 7, pp. 1298–1307, 2020.
[29] A. McClung, S. Samudrala, M. Torfeh, M. Mansouree, and
A. Arbabi, “Snapshot spectral imaging with parallel
metasystems,” Sci. Adv., vol. 6, 2020, Art no. eabc7646.

[30] C.-C. Chang and H.-N. Lee, “On the estimation of target

[31]

spectrum for ﬁlter-array based spectrometers,” Opt. Express,
vol. 16, pp. 1056–1061, 2008.
J. P. Carmo, R. P. Rocha, M. Bartek, G. de Graaf,
R. F. Wolffenbuttel, and J. H. Correia, “A review of visible-range
Fabry-Perot microspectrometers in silicon for the industry,”
Opt. Laser. Technol., vol. 44, pp. 2312–2320, 2012.
[32] U. Kurokawa, B. I. Choi, and C.-C. Chang, “Filter-based

miniature spectrometers: spectrum reconstruction using
adaptive regularization,” IEEE Sensor. J., vol. 11, pp. 1556–1563,
2011.

[33] C.-C. Chang, N.-T. Lin, U. Kurokawa, and B. I. Choi, “Spectrum
reconstruction for ﬁlter-array spectrum sensor from sparse
template selection,” Opt. Eng., vol. 50, p. 114402, 2011.
J. Oliver, W. Lee, S. Park, and H.-N. Lee, “Improving resolution of
miniature spectrometers by exploiting sparse nature of
signals,” Opt. Express, vol. 20, pp. 2613–2625, 2012.

[34]

[35] S. Zhang, Y. Dong, H. Fu, S.-L. Huang, and L. Zhang, “A spectral
reconstruction algorithm of miniature spectrometer based on
sparse optimization and dictionary learning,” Sensors, vol. 18,
p. 644, 2018.

[36] J. Zhang, X. Zhu, and J. Bao, “Solver-informed neural networks

for spectrum reconstruction of colloidal quantum dot
spectrometers,” Opt. Express, vol. 28, pp. 33656–33672, 2020.

[37] J. Zhang, X. Zhu, and J. Bao, “Denoising autoencoder aided

spectrum reconstruction for colloidal quantum dot
spectrometers,” IEEE Sensor. J., vol. 21, pp. 6450–6458, 2021.

L. Gao et al.: Computational spectrometers

2527

[38] C. Brown, A. Goncharov, Z. S. Ballard, et al., “Neural network-
based on-chip spectroscopy using a scalable plasmonic
encoder,” ACS Nano, vol. 15, pp. 6305–6315, 2021.

[39] W. Zhang, H. Song, X. He, et al., “Deeply learned broadband
encoding stochastic hyperspectral imaging,” Light Sci. Appl.,
vol. 10, p. 108, 2021.

[40] S. So, T. Badloe, J. Noh, J. Rho, and J. Bravo-Abad, “Deep
learning enabled inverse design in nanophotonics,”
Nanophotonics, vol. 9, pp. 1041–1057, 2020.

[41] J. Jiang, M. Chen, and J. A. Fan, “Deep neural networks for the
evaluation and design of photonic devices,” Nat. Rev. Mater.,
vol. 6, pp. 679–700, 2021.

[42] P. R. Wiecha, A. Arbouet, C. Girard, and O. L. Muskens, “Deep
learning in nano-photonics: inverse design and beyond,”
Photon. Res., vol. 9, pp. B182–B200, 2021.

[43] Y. Xu, X. Zhang, Y. Fu, and Y. Liu, “Interfacing photonics
with artiﬁcial intelligence: an innovative design strategy
for photonic structures and devices based on artiﬁcial
neural networks,” Photon. Res., vol. 9, pp. B135–B52,
2021.

[44] W. Ma, Z. Liu, Z. A. Kudyshev, A. Boltasseva, W. Cai, and Y. Liu,
“Deep learning for the design of photonic structures,” Nat.
Photonics, vol. 15, pp. 77–90, 2021.

[45] A. F. Koenderink, A. Alu, and A. Polman, “Nanophotonics:
shrinking light-based technology,” Science, vol. 348,
pp. 516–521, 2015.

[46] J. D. Joannopoulos, P. R. Villeneuve, and S. H. Fan, “Photonic
crystals: putting a new twist on light,” Nature, vol. 386,
pp. 143–149, 1997.

[47] N. K. Pervez, W. Cheng, Z. Jia, M. P. Cox, H. M. Edrees, and
I. Kymissis, “Photonic crystal spectrometer,” Opt. Express,
vol. 18, pp. 8277–8285, 2010.

[48] X. Gan, N. Pervez, I. Kymissis, F. Hatami, and D. Englund, “A
high-resolution spectrometer based on a compact planar two
dimensional photonic crystal cavity array,” Appl. Phys. Lett.,
vol. 100, p. 231104, 2012.

[49] K. Yang, X. Yao, B. Liu, and B. Ren, “Metallic plasmonic array

structures: principles, fabrications, properties, and
applications,” Adv. Mater., p. 2007988, 2021, https://doi.org/
10.1002/adma.202007988.

[50] N. Yu, P. Genevet, M. A. Kats, et al., “Light propagation with
phase discontinuities: generalized laws of reﬂection and
refraction,” Science, vol. 334, pp. 333–337, 2011.
[51] W. T. Chen, A. Y. Zhu, and F. Capasso, “Flat optics with

dispersion-engineered metasurfaces,” Nat. Rev. Mater., vol. 5,
pp. 604–620, 2020.

[52] S. D. Rezaei, Z. Dong, J. Y. E. Chan, et al., “Nanophotonic
structural colors,” ACS Photonics, vol. 8, pp. 18–33, 2021.

[53] W. T. Chen, A. Y. Zhu, V. Sanjeev, et al., “A broadband

achromatic metalens for focusing and imaging in the visible,”
Nat. Nanotechnol., vol. 13, p. 220, 2018.

[54] W. T. Chen, A. Y. Zhu, J. Sisler, Z. Bharwani, and F. Capasso, “A
broadband achromatic polarization-insensitive metalens
consisting of anisotropic nanostructures,” Nat. Commun.,
vol. 10, 2019, https://doi.org/10.1038/s41467-019-08305-y.

[55] P. R. Wiecha, A. Lecestre, N. Mallet, and G. Larrieu, “Pushing the
limits of optical information storage using deep learning,” Nat.
Nanotechnol., vol. 14, pp. 237–244, 2019.

 21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 22 -->

2528

L. Gao et al.: Computational spectrometers

[56] Q. Chen, X. Hu, L. Wen, Y. Yu, and D. R. S. Cumming,

[76] M. A. T. Figueiredo, R. D. Nowak, and S. J. Wright, “Gradient

“Nanophotonic image sensors,” Small, vol. 12, pp. 4922–4935,
2016.

[57] A. Tittl, A. Leitis, M. Liu, et al., “Imaging-based molecular

barcoding with pixelated dielectric metasurfaces,” Science,
vol. 360, pp. 1105–1109, 2018.

[58] F. Yesilkoy, E. R. Arvelo, Y. Jahani, et al., “Ultrasensitive

hyperspectral imaging and biodetection enabled by dielectric
metasurfaces,” Nat. Photonics, vol. 13, pp. 390–396, 2019.
[59] A. Emadi, H. Wu, G. de Graaf, and R. Wolffenbuttel, “Design and
implementation of a sub-nm resolution microspectrometer
based on a Linear-Variable Optical Filter,” Opt. Express, vol. 20,
pp. 489–507, 2012.

[60] S.-W. Wang, C. Xia, X. Chen, et al., “Concept of a high-resolution

miniature spectrometer using an integrated ﬁlter array,” Opt
Lett., vol. 32, pp. 632–634, 2007.

[61] Y. Oiknine, I. August, D. G. Blumberg, and A. Stern,

“Compressive sensing resonator spectroscopy,” Opt Lett.,
vol. 42, pp. 25–28, 2017.

[62] K. Degraux, V. Cambareri, B. Geelen, L. Jacques, and G. Lafruit,
“Multispectral compressive imaging strategies using fabry-
perot ﬁltered sensors,” IEEE Trans. Comput. Imag., vol. 4,
pp. 661–673, 2018.

[63] W. Deng, C. You, and Y. Zhang, “Spectral discrimination sensors

based on nanomaterials and nanostructures: a review,” IEEE
Sensor. J., vol. 21, pp. 4044–4060, 2021.

[64] Y. Kwak, S. M. Park, Z. Ku, A. Urbas, and Y. L. Kim, “A pearl
spectrometer,” Nano Lett., vol. 21, pp. 921–930, 2021.
[65] Z. Yang, T. Albrow-Owen, H. Cui, et al., “Single-nanowire
spectrometers,” Science, vol. 365, pp. 1017–1020, 2019.

[66] S. H. Fan and J. D. Joannopoulos, “Analysis of guided

resonances in photonic crystal slabs,” Phys. Rev. B, vol. 65,
p. 235112, 2002.

[67] S. H. Fan, W. Suh, and J. D. Joannopoulos, “Temporal coupled-
mode theory for the Fano resonance in optical resonators,”
J. Opt. Soc. Am. A, vol. 20, pp. 569–572, 2003.

[68] K. Shinoda and Y. Ohtera, “Alignment-free ﬁlter array: snapshot
multispectral polarization imaging based on a Voronoi-like
random photonic crystal ﬁlter,” Opt Express, vol. 28,
pp. 38867–38882, 2020.

projection for sparse reconstruction: application to
compressed sensing and other inverse problems,” IEEE J. Sel.
Topics Sig. Proc., vol. 1, pp. 586–597, 2007.

[77] J. M. Bioucas-Dias and M. A. T. Figueiredo, “A new TwIST: two-
step iterative shrinkage/thresholding algorithms for image
restoration,” IEEE Trans. Image Process., vol. 16,
pp. 2992–3004, 2007.

[78] M. Aharon, M. Elad, and A. K.-S. V. D. Bruckstein, “An algorithm

for designing overcomplete dictionaries for sparse
representation,” IEEE Trans. Signal Process., vol. 54,
pp. 4311–4322, 2006.

[79] X. Yuan, T.-H. Tsai, R. Zhu, P. Llull, D. Brady, and L. Carin,

“Compressive hyperspectral imaging with side information,”
IEEE J. Sel. Topics Sig. Proc., vol. 9, pp. 964–976, 2015.
[80] J. Yang, X. Liao, X. Yuan, et al., “Compressive sensing by

learning a Gaussian mixture model from measurements,” IEEE
Trans. Image Process., vol. 24, pp. 106–119, 2015.
[81] L. Wang, Z. Xiong, G. Shi, F. Wu, and W. Zeng, “Adaptive

nonlocal sparse representation for dual-camera compressive
hyperspectral imaging,” IEEE Trans. Pattern Anal. Mach. Intell.,
vol. 39, pp. 2104–2111, 2017.

[82] Y. Liu, X. Yuan, J. Suo, D. J. Brady, and Q. Dai, “Rank minimization
for snapshot compressive imaging,” IEEE Trans. Pattern Anal.
Mach. Intell., vol. 41, pp. 2990–3006, 2019.

[83] N. Antipa, G. Kuo, R. Heckel, et al., “DiffuserCam: lensless
single-exposure 3D imaging,” Optica, vol. 5, pp. 1–9, 2018.

[84] A. Beck and M. Teboulle, “A fast iterative shrinkage-

thresholding algorithm for linear inverse problems,” SIAM
J. Imag. Sci., vol. 2, pp. 183–202, 2009.

[85] U. S. Kamilov, “A parallel proximal algorithm for anisotropic
total variation minimization,” IEEE Trans. Image Process.,
vol. 26, pp. 539–548, 2017.

[86] V. Nair and G. E. Hinton, “Rectiﬁed linear units improve

restricted Boltzmann machines,” Proc. 27th Int. Conf. Machine
Learning, pp. 807–814, 2010.

[87] N. Srivastava, G. Hinton, A. Krizhevsky, I. Sutskever, and

R. Salakhutdinov, “Dropout: a simple way to prevent neural
networks from overﬁtting,” J. Mach. Learn. Res., vol. 15,
pp. 1929–1958, 2014.

[69] N. Li, Z. Xu, Y. Dong, et al., “Large-area metasurface on

[88] S. Ioffe and C. Szegedy, “Batch normalization: accelerating

CMOS-compatible fabrication platform: driving ﬂat optics from
lab to fab,” Nanophotonics, vol. 9, pp. 3071–3087, 2020.
[70] S. Yuan, D. Naveh, K. Watanabe, T. Taniguchi, and F. Xia, “A
wavelength-scale black phosphorus spectrometer,” Nat.
Photonics, vol. 15, pp. 601–607, 2021.

[71] D. L. Donoho, “Compressed sensing,” IEEE Trans. Inf. Theor.,

vol. 52, pp. 1289–1306, 2006.

deep network training by reducing internal covariate shift,” in
32nd International Conference on Machine Learning, France,
Lille, 2015, pp. 448–456.

[89] A. Krizhevsky, I. Sutskever, and G. E. Hinton, “ImageNet

classiﬁcation with deep convolutional neural networks,” in 25th
International Conference on Neural Information Processing
Systems, 2012, pp. 1097–1105.

[72] R. G. Baraniuk, “Compressive sensing,” IEEE Signal Process.

[90] S. Hochreiter and J. Schmidhuber, “Long short-term memory,”

Mag., vol. 24, p. 118, 2007.

Neural Comput., vol. 9, pp. 1735–1780, 1997.

[73] E. Candes and J. Romberg, “Sparsity and incoherence in

compressive sampling,” Inverse Probl., vol. 23, pp. 969–985,
2007.

[74] G. Peyre, “Best basis compressed sensing,” IEEE Trans. Signal

[91] I. J. Goodfellow, J. Pouget-Abadie, M. Mirza, et al., “Generative
adversarial nets,” in 28th Conference on Neural Information
Processing Systems (NIPS), Montreal, Canada, 2014,
pp. 2672–2680.

Process., vol. 58, pp. 2613–2622, 2010.

[75] E. J. Candes and T. Tao, “Decoding by linear programming,” IEEE

Trans. Inf. Theor., vol. 51, pp. 4203–4215, 2005.

[92] D. P. Kingma and M. Welling, “Auto-encoding variational
bayes,” in Proc. 2nd Int. Conf. Learning Representations,
preprint at https://arxiv.org/abs/1312.6114.

 21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 23 -->

[93] D. Liu, Y. Tan, E. Khoram, and Z. Yu, “Training deep neural

networks for the inverse design of nanophotonic structures,”
ACS Photonics, vol. 5, pp. 1365–1369, 2018.

[94] J. Peurifoy, Y. Shen, L. Jing, et al., “Nanophotonic particle

simulation and inverse design using artiﬁcial neural networks,”
Sci. Adv., vol. 4, p. eaar4206, 2018.

[95] L. Gao, X. Li, D. Liu, L. Wang, and Z. Yu, “A bidirectional deep
neural network for accurate silicon color design,” Adv. Mater.,
vol. 31, p. 1905467, 2019.

[96] Z. Ballard, C. Brown, A. M. Madni, and A. Ozcan, “Machine

[97]

learning and computation-enabled intelligent sensor design,”
Nat. Mac. Intell., vol. 3, pp. 556–565, 2021.
J. Fang, A. Swain, R. Unni, and Y. Zheng, “Decoding optical data
with machine learning,” Laser Photon. Rev., vol. 15, p. 2000422,
2021.

[98] G. Barbastathis, A. Ozcan, and G. Situ, “On the use of deep
learning for computational imaging,” Optica, vol. 6,
pp. 921–943, 2019.

[99] S. Nie, L. Gu, Y. Zheng, et al., “Deeply learned ﬁlter response
functions for hyperspectral reconstruction,” in 31st IEEE/CVF
Conference on Computer Vision and Pattern Recognition (CVPR),
Salt Lake City, UT, I. C. I. C. Soc, 2018, pp. 4767–4776.

[100] D. Gedalin, Y. Oiknine, and A. Stern, “DeepCubeNet:

reconstruction of spectrally compressive sensed hyperspectral
images with deep neural networks,” Opt. Express, vol. 27,
pp. 35811–35822, 2019.

[101] S. Li, X. Zhu, Y. Liu, and J. Bao, “Adaptive spatial-spectral feature

learning for hyperspectral image classiﬁcation,” IEEE Access,
vol. 7, pp. 61534–61547, 2019.

[102] S. Li, X. Zhu, and J. Bao, “Hierarchical multi-scale convolutional
neural networks for hyperspectral image classiﬁcation,”
Sensors, vol. 19, p. 1714, 2019.

[103] U. Kurum, P. R. Wiecha, R. French, and O. L. Muskens, “Deep

learning enabled real time speckle recognition and
hyperspectral imaging using a multimode ﬁber array,” Opt.
Express, vol. 27, pp. 20965–20979, 2019.

[104] C. Kim, D. Park, and H.-N. Lee, “Convolutional neural networks
for the reconstruction of spectra in compressive sensing
spectrometers,” in Conference on Optical Data Science II, San
Francisco, CA, Spie, 2019, p. 109370L.

[105] C. Kim, D. Park, and H.-N. Lee, “Compressive sensing

spectroscopy using a residual convolutional neural network,”
Sensors, vol. 20, p. 594, 2020.

[106] H. Song, Y. Ma, Y. Han, et al., “Deep-learned broadband

encoding stochastic ﬁlters for computational spectroscopic
instruments,” Adv. Theory Simul., vol. 4, p. 2000299,
2021.

[107] I. Choi, D. S. Jeon, G. Nam, D. Gutierrez, and M. H. Kim, “High-

quality hyperspectral reconstruction using a spectral prior,”
ACM Trans. Graph., vol. 36, p. 218, 2017.

[108] Z. Meng, M. Qiao, J. Ma, Z. Yu, K. Xu, and X. Yuan, “Snapshot

multispectral endomicroscopy,” Opt. Lett., vol. 45,
pp. 3893–3900, 2020.

[109] X. Miao, X. Yuan, Y. Pu, and V. Athitsos, “Lambda-net: reconstruct
hyperspectral images from a snapshot measurement,” in IEEE/
CVF International Conference on Computer Vision (ICCV), Seoul,
South Korea, I. I. C. S. CVF, 2019, pp. 4058–4068.
[110] L. Wang, C. Sun, Y. Fu, M. H. Kim, H. Huang, and I. C. Soc,
“Hyperspectral image reconstruction using a deep spatial-
spectral prior,” in 32nd IEEE/CVF Conference on Computer Vision
and Pattern Recognition (CVPR), Long Beach, CA, I. C. I. C. Soc,
2019, pp. 8024–8033.

L. Gao et al.: Computational spectrometers

2529

[111] Z. Meng, J. Ma, and X. Yuan, “End-to-end low cost compressive
spectral imaging with spatial-spectral self-attention,” in
European Conference on Computer Vision, 2020, pp. 187–204.
[112] S. Venkatakrishnan, C. A. Bouman, and B. Wohlberg, “Plug-and-
Play priors for model based reconstruction,” in 1st IEEE Global
Conference on Signal and Information Processing (GlobalSIP),
Austin, TX, Elect Engineers, 2013, pp. 945–948.

[113] S. Sreehari, S. V. Venkatakrishnan, B. Wohlberg, et al., “Plug-
and-Play priors for bright ﬁeld electron tomography and sparse
interpolation,” IEEE Trans. Comput. Imag., vol. 2, pp. 408–423,
2016.

[114] S. H. Chan, X. Wang, and O. A. Elgendy, “Plug-and-Play ADMM for

image restoration: ﬁxed-point convergence and applications,”
IEEE Trans. Comput. Imag., vol. 3, pp. 84–98, 2017.

[115] E. Ryu, J. Liu, S. Wang, X. Chen, Z. Wang, and W. Yin, “Plug-

andplay methods provably converge with properly trained
denoisers,” in International Conference on Machine Learning,
2019, pp. 5546–5557.

[116] L. Zhang and W. Zuo, “Image restoration: from sparse and low-
rank priors to deep priors,” IEEE Signal Process. Mag., vol. 34,
pp. 172–179, 2017.

[117] K. Zhang, W. Zuo, Y. Chen, D. Meng, and L. Zhang, “Beyond a
Gaussian denoiser: residual learning of deep CNN for image
denoising,” IEEE Trans. Image Process., vol. 26, pp. 3142–3155,
2017.

[118] K. Zhang, W. Zuo, and L. Zhang, “FFDNet: toward a fast and

ﬂexible solution for CNN-based image denoising,” IEEE Trans.
Image Process., vol. 27, pp. 4608–4622, 2018.

[119] S. Zheng, Y. Liu, Z. Meng, et al., “Deep plug-and-play priors for
spectral snapshot compressive imaging,” Photon. Res., vol. 9,
pp. B18–B29, 2021.

[120] J. Li, D. Mengu, N. T. Yardimci, et al., “Spectrally encoded single-
pixel machine vision using diffractive networks,” Sci. Adv.,
vol. 7, 2021, https://doi.org/10.1126/sciadv.abd7690.

[121] Z. S. Ballard, D. Shir, A. Bhardwaj, S. Bazargan,

S. Sathianathan, and A. Ozcan, “Computational sensing using
low-cost and mobile plasmonic readers designed by machine
learning,” ACS Nano, vol. 11, pp. 2266–2274, 2017.

[122] C.-S. Ho, N. Jean, C. A. Hogan, et al., “Rapid identiﬁcation of

pathogenic bacteria using Raman spectroscopy and deep
learning,” Nat. Commun., vol. 10, p. 4927, 2019.

[123] S.-Y. Cho, Y. Lee, S. Lee, et al., “Finding hidden signals in

chemical sensors using deep learning,” Anal. Chem., vol. 92,
pp. 6529–6537, 2020.

[124] C. Brown, D. Tseng, P. M. K. Larkin, et al., “Automated, cost-
effective optical system for accelerated antimicrobial
susceptibility testing (AST) using deep learning,” ACS
Photonics, vol. 7, pp. 2527–2538, 2020.

[125] J. Meng, J. J. Cadusch, and K. B. Crozier, “Plasmonic mid-

infrared ﬁlter array-detector array chemical classiﬁer based on
machine learning,” ACS Photonics, vol. 8, pp. 648–657, 2021.

[126] A. John-Herpin, D. Kavungal, L. von Mucke, and H. Altug,

“Infrared metasurface augmented by deep learning for
monitoring dynamics between all major classes of
biomolecules,” Adv. Mater., vol. 33, 2021, Art no. e2006054.

[127] M. K. Song, S. X. Chen, P. P. Hu, C. Z. Huang, and J. Zhou,

“Automated plasmonic resonance scattering imaging analysis
via deep learning,” Anal. Chem., vol. 93, pp. 2619–2626, 2021.

[128] J. D. Smith, M. A. Reza, N. L. Smith, et al., “Plasmonic

anticounterfeit tags with high encoding capacity rapidly
authenticated with deep machine learning,” ACS Nano, vol. 15,
pp. 2901–2910, 2021.

 21928614, 2022, 11, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2021-0636 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
