# 01 Advances in Miniaturized Computational Spectrometers

- PDF: `docs/refs/papers/01_xue_2024_advances_miniaturized_computational_spectrometers.pdf`
- Authors: Xue, Qian; Yang, Yang; Ma, Wenkai; Zhang, Hanqiu; Zhang, Daoli; Lan, Xinzheng; Gao, Liang; Zhang, Jianbing; Tang, Jiang
- Year: 2024
- Venue: Advanced Science
- DOI: 10.1002/advs.202404448

<!-- page: 1 -->

REVIEW
www.advancedscience.com
| Advances | in Miniaturized |     | Computational | Spectrometers |     |     |
| -------- | --------------- | --- | ------------- | ------------- | --- | --- |
Qian Xue, Yang Yang, Wenkai Ma, Hanqiu Zhang, Daoli Zhang, Xinzheng Lan,
| Liang Gao, | Jianbing Zhang,* | and Jiang | Tang |           |                 |            |
| ---------- | ---------------- | --------- | ---- | --------- | --------------- | ---------- |
|            |                  |           |      | examining | the composition | of various |
Miniaturizedcomputationalspectrometershaveemergedasapromising
substances.Instrumentscraftedforthisen-
strategyforminiaturizedspectrometers,whichbreaksthecompromise deavorencompasswavelengthsensors,[1–2]
betweenfootprintandperformanceintraditionalminiaturizedspectrometers multispectral cameras,[3,4] and, notably,
|     |     |     |     | spectrometers.[5] | Spectrometers, | in partic- |
| --- | --- | --- | --- | ----------------- | -------------- | ---------- |
byintroducingcomputationalresources.Theyhaveattractedwidespread
|     |     |     |     | ular, excel | in delineating | the relationship |
| --- | --- | --- | --- | ----------- | -------------- | ---------------- |
attentionandavarietyofmaterials,opticalstructures,andphotodetectorsare
|     |     |     |     | between | photoresponse | and wavelength, |
| --- | --- | --- | --- | ------- | ------------- | --------------- |
adoptedtofabricatecomputationalspectrometerswiththecooperationof
|     |     |     |     | offering | merits such as | improvement |
| --- | --- | --- | --- | -------- | -------------- | ----------- |
reconstructionalgorithms.Here,acomprehensivereviewofminiaturized in analytical accuracy and the capability
computationalspectrometers,focusingontwocrucialcomponents:spectral for non-intrusive detection. Their appli-
|     |     |     |     | cations | span various disciplines, | from |
| --- | --- | --- | --- | ------- | ------------------------- | ---- |
encodingandreconstructionalgorithmsareprovided.Principles,features,
|     |     |     |     | astronomy[6–8] |     | sensing[9,10] |
| --- | --- | --- | --- | -------------- | --- | ------------- |
and biomedical
andrecentprogressofspectralencodingstrategiesaresummarizedindetail,
|     |     |     |     | to material | analysis.[11,12] | Traditional spec- |
| --- | --- | --- | --- | ----------- | ---------------- | ----------------- |
includingspace-modulated,time-modulated,andlight-sourcespectral
|     |     |     |     | trometers | have high performance, | such |
| --- | --- | --- | --- | --------- | ---------------------- | ---- |
encoding.Thereconstructionalgorithmsareclassifiedintotraditionaland as high spectral resolution, sensitivity,
deeplearningalgorithms,andtheyarecarefullyanalyzedbasedonthe and reproducibility, however, their appli-
mathematicalmodelsrequiredforspectralreconstruction.Drawingfromthe cations are significantly limited due to
analysisofthetwocomponents,cooperationsbetweenthemareconsidered, their cumbersome sizes determined by
|     |     |     |     | the intricate | optical configurations. | This |
| --- | --- | --- | --- | ------------- | ----------------------- | ---- |
figuresofmeritsforminiaturizedcomputationalspectrometersare
|     |     |     |     | challenge | has attracted extensive | research |
| --- | --- | --- | --- | --------- | ----------------------- | -------- |
highlighted,optimizationstrategiesforimprovingtheirperformanceare focused on developing more compact
outlined,andconsiderationsinoperatingthesesystemsareprovided.The
|     |     |     |     | spectrometers, | aiming to | achieve reduced |
| --- | --- | --- | --- | -------------- | --------- | --------------- |
applicationofminiaturizedcomputationalspectrometerstoachieve size and power consumption, enhanced
hyperspectralimagingisalsodiscussed.Finally,theinsightsintothepotential adaptability, and stability.[13] Predominant
|     |     |     |     | strategies | in this vein include | the minia- |
| --- | --- | --- | --- | ---------- | -------------------- | ---------- |
futureapplicationsanddevelopmentsofcomputationalspectrometersare
|     |     |     |     | turization | of dispersive | optical compo- |
| --- | --- | --- | --- | ---------- | ------------- | -------------- |
provided.
|                |     |     |     | nents, the   | implementation           | of narrowband |
| -------------- | --- | --- | --- | ------------ | ------------------------ | ------------- |
|                |     |     |     | filter-based | spectral detection       | systems,      |
|                |     |     |     | Fourier      | transform-based          | systems, and  |
| 1.Introduction |     |     |     | systems      | reliant on computational | spectral      |
reconstruction.Theseadvancementsinminiaturizedspectrom-
Spectral sensing technology stands at the forefront of method- etertechnologyarepivotalinenablingrapidandstraightforward
ologiesfordelvingintothecomplexityofthematerialfieldand spectral detection, especially as spectrometer sizes are reduced
Q.Xue,Y.Yang,W.Ma,H.Zhang,D.Zhang,J.Zhang L.Gao,J.Zhang,J.Tang
SchoolofIntegratedCircuits WuhanNationalLaboratoryforOptoelectronics(WNLO)
HuazhongUniversityofScienceandTechnology(HUST)
HuazhongUniversityofScienceandTechnology(HUST)
Wuhan430074,P.R.China Wuhan430074,P.R.China
E-mail:jbzhang@hust.edu.cn
L.Gao,J.Zhang
X.Lan,J.Tang WenzhouAdvancedManufacturingTechnologyResearchInstitute
SchoolofOpticalandElectronicInformation HuazhongUniversityofScienceandTechnology
HuazhongUniversityofScienceandTechnology(HUST) Wenzhou325035,P.R.China
Wuhan430074,P.R.China L.Gao,J.Tang
OpticsValleyLaboratory
TheORCIDidentificationnumber(s)fortheauthor(s)ofthisarticle
1037LuoyuRoad,Wuhan430074,P.R.China
canbefoundunderhttps://doi.org/10.1002/advs.202404448
L.Gao,J.Zhang
©2024TheAuthor(s).AdvancedSciencepublishedbyWiley-VCH
ShenzhenHuazhongUniversityofScienceandTechnologyResearch
GmbH.ThisisanopenaccessarticleunderthetermsoftheCreative
Institute
CommonsAttributionLicense,whichpermitsuse,distributionand Shenzhen,Guangdong518057,P.R.China
reproductioninanymedium,providedtheoriginalworkisproperlycited.
DOI:10.1002/advs.202404448
Adv.Sci.2024,11,2404448 2404448(1of26) ©2024TheAuthor(s).AdvancedSciencepublishedbyWiley-VCHGmbH

<!-- page: 2 -->

www.advancedsciencenews.com

www.advancedscience.com

Figure 1. Timeline of advances in miniaturized computational spectrometers. First row of images, left to right: Reproduced with permission.[19] Copy-
right 2008, Optical Society of America; Reproduced with permission.[20] Copyright 2015, Nature Research; Reproduced with permission.[21] Copyright
2021, Nature Research; Reproduced with permission.[22] Copyright 2023, AAAS; Reproduced with permission.[23] Copyright 2023, Nature Research;
Reproduced with permission.[24] Copyright 2024, Nature Research; Reproduced with permission.[25] Copyright 2024, Nature Research. Second row of
images, left to right: Reproduced with permission.[26] Copyright 2007, Optical Society of America; Reproduced with permission.[27] Copyright 2019,
AAAS; Reproduced with permission.[28] Copyright 2022, AAAS; Reproduced with permission.[29] Copyright 2022, Wiley; Reproduced with permission.[30]
Copyright 2023, Springer; Reproduced with permission.[31] Copyright 2024, Nature Research; Reproduced with permission.[32] Copyright 2024, Nature
Research.

to the millimeter scale, thereby laying the groundwork for inte-
grating spectral detection into everyday applications, including
integration with smartphones, drones, automobiles, etc.[14,15]

In the strategies of miniaturization, the computational spec-
trometer, emerging alongside developments in computational ca-
pability and compressive sensing theory,[16,17] has attracted no-
table attention for its minimal spatial footprint and exceptional
detection capabilities. This approach involves capturing and en-
coding spectral data using a limited number of encoding ele-
ments, followed by algorithmic reconstruction of the incident
light spectrum from these captured signals. Unlike traditional
spectrometers that rely on gratings, prisms, or interference for
dispersion, computational spectrometers employ diverse encod-
ing methods, such as nanophotonic structures, metamaterials,
2D materials, and micro-optical elements, signiﬁcantly reduc-
ing device size. Moreover, these spectrometers eschew the need
for long optical paths, characteristic of traditional spectrome-
ters for achieving high spectral resolutions, by tightly integrat-
ing the encoding structure with the signal detection unit, further
compacting their overall sizes. With the development of micro-
nano manufacturing technology and novel materials, more elab-
orate encoding structures can be produced, facilitating the per-
formance enhancement of computational spectrometers. On the
algorithmic side, the rapidly increasing computing power of in-
tegrated circuit chips accelerates the reconstruction speed and
accuracy.[18] Additionally, computational spectrometers are small
and power eﬃcient enough to be assembled with computers or
smart electronics, taking good use of the robust computing ca-
pacities of these platforms for spectrum reconstruction tasks.
The operational sequence of a computational spectrometer typ-
ically unfolds in three stages: pre-calibration, spectral informa-

tion detection, and spectral reconstruction. Pre-calibration, also
referred to as the learning phase, is pivotal for determining the
spectral response function of the encoder. This stage is frequently
conducted in conjunction with a monochromator or tunable
laser. Following this, the spectral information detection phase
involves the interaction of incident light with specialized optical
structures or directly with the encoded detection elements, result-
ing in the generation of detection signals. The ﬁnal stage, spectral
reconstruction, leverages both the pre-calibrated response func-
tion and the detection signals. This reconstruction is predomi-
nantly executed using compressive sensing algorithms. Never-
theless, with the advent and integration of deep learning algo-
rithms, this workﬂow has evolved, enabling end-to-end neural
networks to reconstruct spectra independently, thereby poten-
tially bypassing the pre-calibration process.

As shown in Figure 1, the development of the computational
spectrometer can be traced back to the 1980s. Prior to the for-
mal articulation of computational spectrometers, elements of
this concept were already applied in the development of mul-
tispectral systems for measuring skylights[33–36] and in spectral
imaging.[37–40] The emergence of computational spectrometers
was inspired by the application of narrowband ﬁlter arrays[26]
and spectral reconstruction methodologies using RGB cameras
paired with light-emitting diode (LED) illumination.[41] Further-
more, the idea of spectral reconstruction was also used in a mul-
tispectral system, comprising a monochrome charge-coupled de-
vice (CCD) camera and a liquid-crystal tunable ﬁlter.[35] The for-
mal introduction of the computational spectrometer as a distinct
ﬁeld occurred in 2008 by the pioneering work of Cheng-Chun
Chang and Heung-No Lee. They explicitly presented the foun-
dational mathematical model for computational spectrometers

Adv. Sci. 2024, 11, 2404448

2404448 (2 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 3 -->

www.advancedsciencenews.com

www.advancedscience.com

and harnessed digital signal processing technology for spectral
reconstruction.[19]

In 2011, Chang et al. discovered the modulating eﬀect of in-
cident light via transmittance,[42,43] which could be utilized for
spectral encoding. Thus, they proposed a spectrometer based on
transmittance modulation, which catalyzed subsequent develop-
ments in computational spectrometers[44–47] which attracted in-
creasing attention. In 2015, Bao and Bawendi adopted colloidal
quantum dots (QDs) as passive ﬁlters and developed a QD spec-
trometer by coupling the QD ﬁlter array with a complementary
metal-oxide-semiconductor (CMOS) imager, demonstrating the
great potential of the computational spectrometer.[20]

From then on, the computational spectrometer has rapidly
evolved, solidifying its status as a groundbreaking paradigm
in spectral instrumentation. One of the most remarkable mile-
stones in this journey is the production of ultra-compact spec-
trometers, with dimensions in the tens of micrometers range,
utilizing a single component gradient nanowire. This advance-
ment is celebrated as a signiﬁcant stride in the ongoing endeavor
to miniaturize spectrometers.[27] Recently, computational spec-
trometers have attracted increasing attention, and some reviews
have focused on this promising miniature strategy.[48–53] While
existing reviews have provided valuable insights, they exhibit sev-
eral limitations that necessitate a more comprehensive perspec-
tive. Firstly, most reviews classify spectral encoding methods pri-
marily based on the materials used, lacking a higher-dimensional
viewpoint like the interaction of information with temporal and
spatial domains during detection. Secondly, the discussions on
spectral decoding are often insuﬃcient, failing to thoroughly ana-
lyze this aspect, let alone explore its connection to the characteris-
tics of encoding structures. Finally, the ﬁeld of miniaturized com-
putational spectrometers is experiencing advancements at an im-
pressive speed, with numerous innovative and inspiring works
emerging even within the past year. Therefore, a comprehensive
review that integrates both historical context and the latest devel-
opments is crucial for summarizing the current state of the ﬁeld
and guiding its future progress.

In this comprehensive review, we summarize the develop-
ment and recent progress, of miniaturized computational spec-
trometers, evaluate their performance, and project their future
developments. The content is organized according to the two
key elements of computational spectrometers: spectral encod-
ing and reconstructive algorithm. The spectral encoding is clas-
siﬁed into spatial encoding and temporal encoding, and their
corresponding optical structures, materials, and photodetectors
are discussed respectively. In the reconstructive algorithm sec-
tion, the necessary mathematical models are established ﬁrst,
and then the algorithms currently utilized in computational spec-
trometers are reviewed. Based on the summary of the two ele-
ments, we discuss how to cooperate with them and propose per-
formance merits of miniaturized computational spectrometers
that are ignored in previous work, outline optimization strategies
for computational spectrometry, suggest matters to be taken into
account when operating computational spectrometry. The ex-
tended applications of miniaturized computational spectroscopy
from spectrometry to hyperspectral imaging are also reviewed.
At last, foresight into the impending applications and develop-
mental prospects of miniaturized computational spectrometers
are presented.

2. Spectral Encoding

As depicted in Figure 2, the dominant spectral encoding method-
ologies in contemporary computational spectrometers predom-
inantly include space-modulated spectral encoding and time-
modulated spectral encoding. These two distinct approaches
reﬂect a fundamental balance in computational spectrometry
between detection duration and spatial requirements. Space-
modulated spectral encoding, speciﬁcally, translates the encod-
ing process into the spatial arrangement of the detector array,
thereby enabling instantaneous, snapshot-like spectral sensing.
In contrast, time-modulated spectral encoding necessitates dy-
namic modulation, utilizing electrical or optical mechanisms, to
dynamically alter the spectral response function of the detector.
While this method conserves physical space, it prolongs the du-
ration required to complete a single detection cycle. Addition-
ally, light source spectral encoding was also proposed as an in-
teresting strategy by modulating the essential component (light
source) when operating spectrometers.

2.1. Space-modulated Spectral Encoding

Spatial modulation in spectral encoding is characterized by
the integration of individual detectors with diﬀerent responses,
aimed at achieving a compact spatial encoding of the spectral
information. This approach essentially concentrates spectral in-
formation into the spatial area occupied by the device. Despite
this spatial concentration limits supreme miniaturization, spa-
tial modulation spectrometers still hold a notable advantage in
terms of their physical dimensions, especially when compared to
traditional, commercially available spectrometers.

Contemporary spatial modulation spectrometers can be gener-
ally classiﬁed into two main categories based on their strategies
for encoding spectral information: speckle-based spectral encod-
ing and other spectral encoding. Within the realm of spectral en-
coding, further subdivision is possible based on the design ap-
proach of the detector arrays, i.e., indirect ﬁlter arrays and direct
response arrays.

2.1.1. Speckle-based Spectral Encoding

As schematically shown in Figure 3a, a typical computational
spectrometer based on speckle encoding typically consists of an
optical structure that generates speckle patterns and detectors
that detect the light signals. The incident spectrum of light pass-
ing through such an optical structure produces one or more
speckle patterns based on pre-designed optical paths. For a sin-
gle speckle pattern, the detector discretely collects a number of
localized or all light intensity signals in the region; for mul-
tiple speckle patterns, the light intensity signal is often col-
lected for the whole pattern. Each wavelength corresponds to a
distinct spatial speckle pattern with a speciﬁc intensity distri-
bution mapping, where the correspondence between the inci-
dent wavelength and the generated speckle pattern ensures the
possibility of reconstructing the incident light spectrum from
the speckle patterns. The principle underlying speckle forma-
tion involves incoherent scattering,[54,56–61] interference,[30,62–64]

Adv. Sci. 2024, 11, 2404448

2404448 (3 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 4 -->

www.advancedsciencenews.com

www.advancedscience.com

Figure 2. Typical workﬂow of a computational spectrometer. A typical computational spectrometer comprises a spectral encoding structure through
which incident light passes, collected by detectors, and reconstructed. The encoding structure can be classiﬁed into spatial and temporal manners.

diﬀraction,[55,65–67] and dispersion.[31,68,69] Besides, there has also
been work to obtain scattered spots through the rainbow trapping
eﬀect.[70]

The utilization of speckle encoding through incoherent scatter-
ing was proposed by Cao, et al. in the year 2013.[54] As depicted in
Figure 3b, they employed an incoherent photonics chip structure.

Through the interaction of incident light with the internal ran-
dom structures of the chip, multiple reﬂections and refractions
produced 25 distinct speckle patterns at the output end. This de-
sign achieved a compact microspectrometer with a small foot-
print (25 μm radius) and sub-nanometer resolution (0.75 nm) at
a wavelength of 1500 nm. However, out-of-plane scattering losses

Figure 3. Principle and representative results of speckle-based encoding. a) The incident light generates diﬀerent speckle patterns after passing through
the optical structure, and the detectors collect signals for spectral reconstruction. b) Speckle generated by scattering from incoherent photonic structures.
Reproduced with permission.[54] Copyright 2013, Nature Research. c) Speckle generated by a ﬁber microtaper. Reproduced with permission.[30] Copyright
2023, Springer. d) An ultra-simpliﬁed spectrometer based on one-to-broadband diﬀraction speckle. Reproduced with permission.[55] Copyright 2024,
Nature Research. e) Dispersion-assisted spectrometer. Reproduced with permission.[31] Copyright 2024, Nature Research.

Adv. Sci. 2024, 11, 2404448

2404448 (4 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 5 -->

www.advancedsciencenews.com

www.advancedscience.com

hindered the enhancement of resolution by increasing the size of
the incoherent chip. To address this issue, the Cao group intro-
duced a novel approach in 2016, i.e., they utilized spiral waveg-
uides to increase the waveguide length while minimizing addi-
tional chip area.[63] Due to the introduction of evanescent cou-
pling between adjacent waveguide arms at this stage and the en-
hancement of non-resonant behavior, both the bandwidth and
resolution of the spectrometer were signiﬁcantly improved. A spi-
ral spectrometer with a radius of 250 μm was capable of resolving
two spectral lines with wavelengths of 1520 nm and a wavelength
separation of 0.01 nm. In 2022, Uriel Levy et al. advanced this
kind of computational spectrometer by enhancing the spectral
resolution to 5 pm.[58] They achieved this improvement through
the integration of a spiral multimode waveguide interacting di-
rectly with guided modes of rubidium vapor and a machine learn-
ing algorithm.

Leakage modes in optical ﬁbers are undesirable in their com-
mon applications, but it occurred to Ma et al. that the scatter gen-
erated by this property could be exploited for spectral encoding
and reconstruction, as portrayed in Figure 3c.[30] By designing
the ﬁber pulling conditions, they maximize leaky mode genera-
tion over a 1 mm taper region and exploit the random interfer-
ence scattering of the leakage. The ﬁnal realized spectrometer
can achieve a spectral resolution of 1.53 pm in the range of 450–
1100 nm with the speckle size shrunk down to an area within
300 μm × 600 μm. This work not only achieves high spectral reso-
lution of the speckle-based spectrometer but also realizes a broad
operating range. With an appropriate image sensor, its working
wavelength could be further extended, highlighting a promising
potential.

For diﬀractive speckle encoding, current approaches primar-
ily rely on pinhole arrays with unique pinhole sizes designed to
generate distinct diﬀraction patterns on the surface of a CCD
chip. Since each wavelength component in the incident beam
corresponds to a unique hole’s diﬀraction angle, the total power
received by each pixel on the CCD, after summing the diﬀrac-
tion signals from all wavelength components in the beam, should
also be unique. For example, a 10 × 10 hole array fabricated by
Ho et al. produces speckles by multiple diﬀraction and acquires
signals through a CCD camera.[65] The spectrometer achieves a
spectral resolution of 3 nm from 400 to 880 nm and is expected
to extend the operating wavelength to the infrared band via the
use of an infrared camera. Recently, Gu and Liu et al. devel-
oped a spectrometer that doesn’t require full-spectrum calibra-
tion, using a simple pinhole as a partial disperser.[55] As shown
in Figure 3d, this method is based on a unique one-to-broadband
diﬀraction decomposition strategy, eliminating the need for com-
plex encoding designs and full spectrum calibration. Through
this approach, they achieved sub-1 nm accuracy in reconstructed
spectral peak locations over a bandwidth exceeding 200 nm and
remarkable resolution for double peaks separated by 3 nm.

Researchers ﬁrst employed dispersion in frosted glass to
encode spectra. For instance, Ho et al. built a spectrometer
based on plain frosted glass and a CCD camera to detect speckle
patterns.[69] This work realized a spectral resolution of 4.25 nm
from 400 to 800 nm. More recently, Jin, Qiu, and Li et al. pro-
posed and demonstrated a miniature photodetector that utilizes
a uniform dispersive thin-ﬁlm structure for spectral encoding,

which is shown in Figure 3e.[31] The ﬁlm is manufactured by
standard coating techniques and can be readily used as an
alignment-free retroﬁt for the existing imaging platforms. By
modulating the spatial dispersion at the frequency-dispersive
interface, the detector is capable of characterizing broadband
spectra (400–900 nm) and polarization information in a single
measurement. Despite the structure is simple, its performance
is really excellent, with a spectral resolution of 0.75 nm and full
Stokes polarization coverage.

The random media used to generate speckle patterns in the
aforementioned contexts are typically artiﬁcially created and re-
quire high-precision nanofabrication. Consequently, large-scale
production could potentially face cost challenges. Kim et al. sug-
gested that natural pearls can also provide random speckle pat-
terns for spectral reconstruction.[71] The low-dimensional irreg-
ular nanostructures discovered within pearls can be used to
create highly uncorrelated spectral resonances through strong
light localization, demonstrating spectral compressed sensing as
diﬀerent regions of the pearl exhibit varying speckle patterns
and transmission spectra. They selected 16 prominent loci from
the speckle patterns originating from the same pearl as their
principal data points and the spectrometer attained a spectral
resolution of 7.4 nm and featured a system bandwidth span-
ning 250 nm. This work indicates that low-dimensional irregular
nanostructures can be employed as eﬃcient photonics systems,
obviating the use of impeccable and ordered nanostructures. It
might be a straightforward and scalable manufacturing strategy
for producing compact, cost-eﬀective, and high-throughput pho-
tonic components.

In summation, present-day speckle-based encoding method-
ologies in spectral sensing exhibit the advantages of high spectral
resolution capabilities and small footprints. Nonetheless, many
of them suﬀer from intricate manufacturing processes and re-
stricted operational bandwidths. Besides, a notable characteristic
of speckle-based encoding is its inherent acquisition of complete
image information during each operational cycle, which leads to
data redundancy, particularly when contrasted with alternative
encoding methods. This redundancy may pose a signiﬁcant con-
straint, particularly in the pursuit of accelerated real-time spectral
measurements and, more ambitiously, in hyperspectral imaging
applications.

2.1.2. Filter Array-based Spectral Encoding

As portrayed in Figure 4a, computational spectrometers based
on ﬁlter array are composed of a set of ﬁlters, each with distinct
spectral transmittance curves. In this condition, the spectral en-
coding is solely determined by the optical characteristics of the
ﬁlters, rather than through optical actions such as scattering in
the speckle encoding process. The incident light, after being en-
coded by the ﬁlter array, is typically captured by CCD or CMOS
cameras for visible light signals, or by InGaAs image sensors
for infrared spectra. Unlike the narrow-band ﬁltering strategy of
miniature spectrometers, the ﬁlters in computational spectrom-
eters do not seek narrower passband widths to enhance spectral
resolution but rather employ an array of ﬁlters with low spec-
tral correlation to each other. Currently, ﬁlter arrays designed

Adv. Sci. 2024, 11, 2404448

2404448 (5 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 6 -->

www.advancedsciencenews.com

www.advancedscience.com

Figure 4. Principle and representative works of ﬁlter array-based spectral encoding. a) The incident light goes through the ﬁlter array with each unit having
a unique spectral transmission, and the underlying image sensor collects signals for spectral reconstruction. b) Quantum dot-based optical ﬁlters.
Reproduced with permission.[20] Copyright 2024, Nature Research. c) Metasurfaces-based optical ﬁlters. Reproduced with permission.[29] Copyright
2024, Wiley. d) Optical resonant cavities-based optical ﬁlters. Reproduced with permission.[72] Copyright 2024, Nature Research. e) Waveguide-based
optical ﬁlters. Reproduced with permission.[73] Copyright 2021, Nature Research.

for computational spectrometers include quantum dots,[20,74–85]
metasurfaces,[3,29,86–106] resonant cavities,[72,107–124] and random
ﬁlters.[44,46,47,73,125–143]

Quantum dot ﬁlter arrays use tiny QD-polymer complex ﬁl-
ter units, whose absorption onset is tuned by dot size (quantum
conﬁnement eﬀect) or composition. Thus, each QD ﬁlter unit
has a unique transmission spectrum, and the onsets of the spec-
tra in an array cover the spectral range of a QD spectrometer,
enabling encoding of the incident light. The QD ﬁlter array is
featured with the advantages of facile synthetic processes, ver-
satile bandgap engineering capabilities, exceptional optical ab-
sorption characteristics, superior photostability relative to con-
ventional dye-based counterparts, and solution processability. As
depicted in Figure 4b, the ﬁrst QD computational spectrometer
was proposed by Bao et al. using 195 distinct CdSe or CdS QD ﬁl-
ter units.[20] Through deliberate control of the dot size and com-
position, they achieved continuous ﬁne-tuning of QD absorption
spectra within the spectral range spanning from 390 to 690 nm.
However, the spectral resolution of this QD spectrometer approx-
imates only 3.2 nm, which remains insuﬃcient for comparison

with the human visual resolution across the majority of the vis-
ible light spectrum.[144] In 2020, Bian and Zhong et al. adopted
MA3Bi2X9 and Cs2SnX6 (MA = CH3NH3; X = Cl, Br, I) perovskite
QDs to fabricate the ﬁlter array, which improves the spectral res-
olution to 1.6 nm and extends the operational bandwidth (250–
1000 nm).[79] Notably, this spectral resolution outperforms both
the discernment capabilities of human visual perception and the
spectral coverage therein. Subsequently, Bian and Zhong et al.
achieved a QD infrared spectrometer with an average spectral
resolution of 6 nm and a spectral range of 900–1700 nm, using
PbS and PbSe QDs.[74] Besides, in 2024, Guo and Cao et al. used
an inkjet-printed HgSe QD array to realize an 8–14 μm quantum
dot spectrometer, whose spectral resolution reaches 5.4 nm.[85]
It is imperative to note that current QD spectrometers still lack
mature methodologies for large-scale integrated manufacturing,
the limitation of which imposes constraints on their potential for
advancement toward quantum dot hyperspectral cameras.

Metasurfaces are optical thin planar arrays of subwavelength
scatterers that can be tailored to manipulate various properties
of light, including phase, amplitude, polarization, and spectrum.

Adv. Sci. 2024, 11, 2404448

2404448 (6 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 7 -->

www.advancedsciencenews.com

www.advancedscience.com

Due to their compact structure, ﬂexible electromagnetic wave
control, and compatibility with CMOS manufacturing processes,
among other advantages, metasurfaces represent a favorable
choice for constructing broadband spatial ﬁlter arrays. In
2022, Huang et al. developed a spectral imaging chip based on
freeform-shaped meta-atoms, thereby breaking the constraints
imposed by traditional metasurface designs characterized by
regular shapes.[29] As portrayed in Figure 4c, they conducted
simulations and carefully curated a collection of 400 freeform-
shaped patterns that displayed diverse spectral features due to
the complex scattering and coupling behaviors inherent to Bloch
modes. Consequently, the chip achieved an impressive spectral
resolution of 0.5 nm across the 450–750 nm wavelength range.
Furthermore, the manufacturing of metasurface ﬁlter arrays can
also be based on other materials. In 2019, Yu et al. introduced
a random spectrometer based on a photonic crystal slab,[89]
which achieved a spectral resolution of 1 nm within the range of
550 to 750 nm. In 2022, Crozier et al. fabricated an amorphous
silicon-based metasurface on glass, achieving a spectral response
range spanning from 4.75 to 10 μm.[92] In 2023, Zheng et al.
prepared superconducting nanowire single-photon detectors
(SNSPDs) on metasurfaces with varying structural parame-
ters. They modulated the spectral response of these SNSPDs,
thus enabling spatial ﬁltering.[87] These works demonstrate
the pronounced adaptability in the design and fabrication of
metasurface spectrometers, promising numerous avenues for
advancing their performance. Moreover, there have been several
works demonstrating that metasurfaces can realize spectral
reconstruction together with polarization detection, which
paves a viable way for high-dimensional detection.[101,102,106]
Nevertheless, metasurfaces are confronted with the challenge
of signal uniformity, largely inﬂuenced by variations in incident
angles. Addressing this issue holds paramount importance for
the further development of metasurface spectrometers.

Optical resonant cavities leverage the eﬀects of multiple reﬂec-
tions and interference of light waves within the cavity, allowing
only speciﬁc wavelengths of light to be ampliﬁed while suppress-
ing light at other wavelengths. This phenomenon facilitates the
realization of spectral encoding through ﬁltering. Early develop-
ments based on this principle gave rise to ﬁlter arrays such as
Fabry-Perot (FP) ﬁlters and plasmonic ﬁlters. However, these res-
onant ﬁlters are typically characterized by simple Lorentzian line
shapes, representing narrowband ﬁltering characteristics and of-
ten lacking in spectral diversity. In order to investigate the inﬂu-
ence of this feature on spectral reconstruction performance, Sun
et al. conducted spectral restoration simulations using FP res-
onant cavity ﬁlter arrays with varying passband widths.[111] The
ﬁndings demonstrated that narrowband ﬁlter arrays excel in re-
constructing narrower input signal spectra, whereas the accu-
rate reconstruction of broad-spectrum inputs is contingent upon
the presence of ﬁlter arrays characterized by a broader pass-
band peak within the spectral range. Building upon this insight,
they engineered ﬁlter arrays composed of unit ﬁlters that exhibit
wider single-passband peaks alongside narrower multi-passband
peaks, which enabled a spectral resolution of 4 nm within the 450
to 750 nm range.

Due to the inherent periodic characteristics of resonant cav-
ity ﬁlters, it is diﬃcult for current optical resonant cavity-based
computational spectrometers to operate over a wide range of

wavelengths. Impressively, Wang et al. employed a grayscale pho-
tolithography process utilizing a UV laser writing system to in-
tegrate 20 FP ﬁlter channels on an InGaAs detector chip.[110] In
the near-infrared range of 900 to 1700 nm, they achieved a spec-
tral resolution of 5 nm, which not only achieved a wide work-
ing range but also broke the Rayleigh criterion in resolution. Lin
and Zhang et al. employed a diﬀerent approach to the broad-
band operating range, as exempliﬁed in Figure 4d.[72] They sig-
niﬁcantly enhanced spectral diversity by directly printing silver
nanoparticles into FP microcavities with varying lengths, lever-
aging the strong coupling between the nanoparticles’ localized
surface plasmon resonance and the cavities to modulate the
transmission spectra. The work realized a spectral resolution of
0.8 nm within 400–900 nm, which is remarkable among similar
strategies.

In addition, micro-ring resonators can form tunable local sam-
plers through add-drop ﬁltering.[114,123] In 2023, Cheng et al.
achieved a computational spectrometer with 256 channels using
a cascade of all-pass micro-ring resonators, which demonstrated
an ultra-broad bandwidth (>115 nm) and an ultra-high resolution
(<30 pm), paving a new path for on-chip spectrometers.[114]

There are two challenges for spectrometers based on resonant
cavity arrays. First, it is a complex and diﬃcult task to fabricate
the cavity array with each cavity having unique structural param-
eters. Secondly, the light intensity is substantially reduced due
to the inherent optical character of a resonant cavity, which de-
creases the signal-to-noise ratio for the detected electrical signal.
This phenomenon becomes particularly pronounced under low-
light conditions, limiting the application scope of this kind of
spectrometer.

In addition to the three ﬁlter fabrication options men-
tioned above, a variety of other materials and optical struc-
tures have been used for ﬁlter encoding, including waveguide
arrays,[73,129,143] photonic integrated networks,[141,142] multilayer
thin ﬁlm structures,[126,127,130] gratings,[131,145] Linear variable
ﬁlter,[128] multi-graph ﬁlter arrays,[132,134] and graded bandgap
ﬁlter[138–140] and so on. For instance, as illustrated in Figure 4e,
a broadband stratiﬁed waveguide ﬁlter array with 32 channels
was fabricated on a silicon photonics platform,[73] whose spectral
ﬁlters exhibit narrow autocorrelation functions, low inter-ﬁlter
cross-correlation, and achieve a spectral resolution of 0.45 nm
over a 180 nm range centered at 1550 nm.

The advantage of spatial ﬁlter array encoding in computational
spectrometry lies in its ability to capture a wide spectrum of light
information simultaneously. This method signiﬁcantly increases
the spectral resolution without the need for narrower passbands.
By using a multitude of ﬁlters with low correlation, a more de-
tailed and nuanced spectral signature can be obtained. This ap-
proach is particularly beneﬁcial for applications requiring high-
throughput analysis and real-time data processing, as it allows
for the rapid acquisition of complex spectral information with a
single snapshot.

2.1.3. Detector Array-based Spectral Encoding

As depicted in Figure 5a, detector array-based spectral encoding
is based on a photodetector (PD) array with each unit having a
unique spectral response. This PD array has the same function

Adv. Sci. 2024, 11, 2404448

2404448 (7 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 8 -->

www.advancedsciencenews.com

www.advancedscience.com

Figure 5. Principle and representative works of spectral encoding based on a detector array. a) The incident light is received by a detector array with each
unit having unique spectral responses, and the detectors collect signals for spectral reconstruction. b) A set of gallium nitride nanowires is employed as
the absorbers, and the response is modulated by the nanowire diameter. Reproduced with permission.[146] Copyright 2022, American Chemical Society.
c) Modulating the optical cavity to tune the response of the InGaAs detector. Reproduced with permission.[147] Copyright 2023, AIP Publishing. d) Using
gradient nanowires to achieve detectors with diﬀerent spectral responses. Reproduced with permission.[27] Copyright 2019, AAAS.

as the coupling of the above-mentioned ﬁlter array and an image
sensor. Thus, the incident light is directly encoded by the PD ar-
ray without any ﬁlter. Based on this direct-response spectral en-
coding, the detector array can be primarily categorized into 2D
PD arrays[146–158] and 1D PD arrays.[27,99,159–163]

2D PD arrays use multiple technical routes to fabricate ar-
rays with diﬀerent spectral responses. For instance, as illustrated
in Figure 5b, Gu et al. utilized a set of nanowire gallium ni-
tride nanostructure absorbers as the encoders.[146] By employing
photolithography and etching techniques to modify the diam-
eter of the nanowires, spectral responses can be programmed.
This, combined with the built-in PN junction, facilitates direct
photocurrent measurements, thereby achieving direct spectral
response encoding. M. S. Islam et al. developed a spectrometer
by employing photon-trapping surface textures (PTSTs) to en-
gineer the spectral response.[158] The PTST-equipped photodi-
odes demonstrate high performance with a 27 ps response time,
a multiplication gain of 90, and achieve spectral reconstruction
from 650–1100 nm. Additionally, there are works that combine

ﬁlter structures with PDs, as shown in Figure 5c.[147] In each de-
tector unit, an InGaAs PD was fabricated inside a resonant cav-
ity. Analogous to resonant cavity structures in ﬁlter array-based
encoding, the modulation of cavity length alters the absorption
enhancement for diﬀerent wavelengths across 16 photodetector
pixels, covering a spectral range of 890–1650 nm.

Compared to 2D PD arrays, 1D PD arrays oﬀer even greater
potential for further reducing the size of spectrometers. For in-
stance, the single nanowire spectrometer developed by Yang et al.
in 2019 occupies an area of just 0.5 × 75 μm2.[27] This spectrome-
ter utilized a CdSxSe1−x nanowire with gradient compositions (or
bandgaps). Using electron beam lithography, parallel In/Au elec-
trode arrays were fabricated on the nanowires. This conﬁguration
results in diﬀerent spectral response curves at varying nanowire
segments, as depicted in Figure 5d. Following a similar manner,
Zeng and Xu et al. realized a multispectral sensor operating in
the 450–790 nm range with a spectral resolution of 25 nm using
a 4 mm gradient bandgap MAPbX3 microwire with a diameter of
30 μm.[160]

Adv. Sci. 2024, 11, 2404448

2404448 (8 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 9 -->

www.advancedsciencenews.com

www.advancedscience.com

Given the spatial limitations imposed by the area of CCD or
CMOS image sensors, the development of compact, snapshot-
type computational spectrometers is increasingly favoring re-
sponsive encoding strategies over those reliant on ﬁlter arrays.
However, a crucial consideration for current responsive encoding
strategies is the expansion of their operational wavelength range.
Presently, many such systems are primarily focused on the vis-
ible light spectrum. To fully leverage the potential of responsive
encoding, it is essential to broaden this range to other signiﬁcant
spectral regions, such as the near-infrared and ultraviolet spectra.

2.2. Time-modulated Spectral Encoding

Time-modulated spectral encoding, a distinct approach within
the realm of computational spectrometry, typically employs a lim-
ited number of photoresponse tunable detectors, often just one
or a few. This method represents a strategic departure from spa-
tial modulation techniques, achieving a further reduction in the
physical volume of the spectrometer’s detector component. It ac-
complishes this by eﬀectively compressing the encoding process
along the temporal axis, rather than spatially distributing it.

The modiﬁcation of the detector’s spectral response in time-
modulated encoding is generally realized through the use of tech-
niques such as laser pulsing, voltage pulsing, or the applica-
tion of thermal energy. Each of these methods has its unique
mechanisms and implications for the overall design and func-
tionality of the spectrometer. In parallel with the technological
advancements in encoding techniques, the miniaturization of
these modulating components is also an area of ongoing devel-
opment, seeking to enhance the compactness and performance
of the spectrometers.

Similar

to their spatial modulation counterparts,

time-
modulated computational spectrometers can be categorized
based on the design of their detectors, including those based on
tunable ﬁlters and those employing detectors with tunable pho-
toresponse.

2.2.1. Tunable ﬁlter-based Spectral Encoding

As shown in Figure 6a, a spectral encoding system based on a
tunable ﬁlter generally comprises a single ﬁlter with adjustable
transmittance and a photodetector. During measurement, the
transmittance curve of the tunable ﬁlter used for encoding un-
dergoes signiﬁcant changes by applying laser pulsing, voltage
pulsing, or the application of thermal energy. Consequently, the
measured light intensity signal varies with time, thus accom-
plishing spectral encoding in the time dimension. Presently,
tunable ﬁlters for computational spectrometers primarily uti-
lize resonant cavity structures, including FP cavities,[164,166–168]
phase-change cavities,[25,169] plasmonic resonators,[170] waveg-
uide resonators,[171,172] and integrated photonic network.[173–175]
Besides, liquid crystal and tunable metasurface can also be used
as tunable ﬁlters.[165,176–179]

In 2021, Lee et al. developed a computational spectrometer op-
erating in the mid-wave infrared range. It utilized a textile-based
triboelectric nanogenerator to provide a high open-circuit volt-
age for tuning the resonance wavelength of an electrostatically

driven FP cavity.[164] As shown in Figure 6b, the FP resonance
peak shifted from 5.65 to 5.33 μm, completing the encoding pro-
cess.

Dai et al. achieved a super-high-resolution computational spec-
trometer by cascading a thermally tunable ultra-high-Q resonator
with an N-channel broadband resonator array.[171] The unknown
input spectrum is initially pre-ﬁltered by the ultra-high-Q res-
onator, with its resonance wavelength corresponding to the ap-
plied heating power. Subsequently, it is divided into N sub-spectra
by the N-channel broadband resonator. As the heating power
is scanned, the transmittance of each subsection of the sub-
spectrum can be sequentially retrieved from the output port of
the respective broadband resonator. During the scan, the power
ranges from 0 to 50.4 mW, with ﬁne steps of 0.029 mW, and a
scan time step of ≈1 ms. The total duration is ≈2 s, which still
falls short of the real-time imaging speeds required for human
visual perception.

Using standard integrated circuit processes on silicon sub-
strates, the integrated photonic network-on-chip can be eﬃ-
ciently manufactured.[173] Based on this platform, Cheng et al.
not only created a spectrometer based on spatial encoding[114]
but also further developed a time-encoded spectrometer.[173] This
spectrometer utilizes a 6-stage cascaded Mach-Zehnder Interfer-
ometer (MZI) design. These MZI components are manufactured
on silicon substrates using precise photolithography and etch-
ing techniques and utilize Thermo-Optic Phase Shifters to adjust
the bias voltage for phase control, thus achieving diﬀerent low-
correlation spectral responses. With a bandwidth exceeding 200
nanometers, this spectrometer uses 729 sampling channels to
achieve a single measurement duration of 0.8 seconds and a reso-
lution of <10 picometers. Similarly, Yang and Pan et al. presented
a spectrometer with a 2D array of imbalanced Mach-Zehnder
Interferometers interconnected in a mesh conﬁguration.[174] As
shown in Figure 6c, the spectral transmittance of the system can
be eﬃciently modiﬁed by injecting a random amount of power
into the 11 phase shifters used. By choosing the number of phase
shifters, the spectrometer is capable of switching between a high-
power mode with 10 pm resolution and a low-power mode with
0.3 nm resolution in the 1460–1580 nm range.

Electrically driven phase change materials have enabled signif-
icant breakthroughs in tunable nanophotonics.[180,181] Recently,
He et al. developed a phase-change resonant cavity spectrometer
with high-speed tuning capabilities using VO2, as displayed in
Figure 6d.[25] This system can withstand millions of cycles with-
out signiﬁcant performance degradation at a voltage modulation
rate of 70 kHz, far surpassing other existing methods. Addition-
ally, spectral imaging was achieved in the 400–700 nm range us-
ing four ﬁlters per spectral pixel, with a root mean square error
(RMSE) below 0.05 for narrowband, 0.06 for broadband imaging
and the maximum peak diﬀerence (Δ𝜆) kept under 2.5 nm.

In addition, a tunable graphene plasmonic ﬁlter was also ap-
plied to encode the incident spectrum. By altering the gate voltage
and thus modifying the Fermi energy of the midgap graphene
plasmon, the resonance wavelength can be changed, enabling
tunable ﬁlters.[170] This work achieved a spectral resolution of
<100 nm within the wavelength range of 8 to 14 μm.

Tunable metasurfaces have emerged as important optical
structures,[182] which can be adopted for spectral encoding.
Notably, computational spectrometers based on liquid crystal

Adv. Sci. 2024, 11, 2404448

2404448 (9 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 10 -->

www.advancedsciencenews.com

www.advancedscience.com

Figure 6. Principle and representative works of spectral encoding based on the tunable ﬁlter. a) Incident light passes through a ﬁlter structure with
adjustable spectral transmission, and the detector collects signals for spectral reconstruction. b) Electrostatically driven FP ﬁlter with adjustable reso-
nance wavelength. Reproduced with permission.[164] Copyright 2021, Elsevier. c) Power-tuned photonic integrated circuits. Reproduced with permission.
Copyright 2024, Opto-Electronic Advances. d) Voltage-tuned vanadium dioxide(VO2) cavities.[25] Copyright 2024, Nature Research. e) Voltage-regulated
liquid crystal metasurface. Reproduced with permission.[165] Copyright 2022, Springer.

modulation of metasurface were realized in 2022 by Yang et al.,
as depicted in Figure 6e.[165] In this work, they embedded the
metasurface into the liquid crystal layer and applied alternating
current through Indium tin oxide electrodes. When the inci-
dent light is polarized along the x-axis, a signiﬁcant change in
the liquid crystal’s refractive index occurs, enabling temporal
encoding. This spectrometer exhibits excellent reconstruction
performance for narrowband signals with a minimum Full
Width at Half Maximum (FWHM) of 2 nm in the range of 1400–
1500 nm and requires only 60 ms for a single measurement. In
addition to its combination with metasurfaces, the liquid crystal
can also be used in the manufacture of delay lines to achieve
voltage-tunable ﬁltering.[35,45,183,184] Their work was improved
in 2016,[176,177] and furthermore, they realized a 4D camera that
could eﬃciently capture 3D spatial images together with their
spectral information in 2019.[178]

The spectral encoding method utilizing a tunable ﬁlter pro-
vides a dynamic approach to spectral reconstruction. Compared

to spatial ﬁlter array encoding, this method allows for a more
compact system design. However, it may also introduce chal-
lenges, such as the need for precise control of external stimulus
and potential limitations in the tuning response speed, which
could impact the overall data collection time for spectral detec-
tion.

2.2.2. Tunable Photodetector-based Spectral Encoding

Similar to the tunable ﬁlter, PDs, whose photoelectric re-
sponse can be tuned by heat or electricity, are also employed
for spectral encoding, as shown in Figure 7a. This strategy
is similar to the above-mentioned PD array-based encoding
but changes the spatial encoding to encoding in the time
dimension with a single PD. This contributes to further advance-
ments in system compactness, thereby garnering increasing
attention.[21,24,28,32,185–194]

Adv. Sci. 2024, 11, 2404448

2404448 (10 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 11 -->

www.advancedsciencenews.com

www.advancedscience.com

Figure 7. Principle and representative works of spectral encoding based on tunable photodetector. a) Incident light is received by a detector with an ad-
justable spectral response and the signals are collected at diﬀerent times for spectral reconstruction. b) A spectrometer based on a voltage-tunable black
phosphorus detector. Reproduced with permission.[21] Copyright 2021, Nature Research. c) A spectrometer based on a voltage-tunable perovskite detec-
tor. Reproduced with permission.[185] Copyright 2022, Wiley. d) A spectrometer based on semi-ﬂoating molybdenum disulﬁde homojunction. Reproduced
with permission.[32] Copyright 2024, Nature Research. e) A spectrometer based on a van der Waals heterojunction. Reproduced with permission.[28]
Copyright 2022, AAAS.

As shown in Figure 7b, Xia et al. developed the ﬁrst miniature
computational spectrometer based on a single photodetector.[21]
This work achieved tunable spectral response encoding through
a 13 nm thick black phosphorus (BP) ﬁlm, with this thickness
ensuring that the ﬁlm can absorb light eﬀectively while avoid-
ing hindrance to bandgap adjustment. The BP spectrometer ad-
justed its bandgap by applying a voltage to the source-drain elec-
trodes made of chromium/gold, achieving a spectral resolution
of 0.42 μm with 41 sampling points in the range of 1 to 9.5 μm2.
The active area footprint of this spectrometer is only 9 × 16 μm
and its spectral resolution can be further improved by reducing
scanning range and increasing sampling points.

Organic-inorganic hybrid perovskites are a widely investigated
semiconductor material known for high charge carrier mobility,
suitable bandgaps, and adjustable composition and band struc-
ture, making them ideal materials for spectral response mod-
ulation. Compared to the spatial-spectral encoding using per-
ovskite quantum dots,[79] Li and Sun et al., based on a 5% LiCl-

doped perovskite ﬁlm, have developed a single-detector computa-
tional spectrometer that can achieve spectral reconstruction with
a small footprint, as illustrated in Figure 7c.[185] By applying an
external electric ﬁeld to change the bias, they attained photogain
manipulation controlled by ion redistribution in the perovskite
ﬁlm, thus, modulating the spectral response of the device, and
achieving spectral encoding. This time-modulated spectrometer
demonstrated good response speed, with a stable response time
of <25 μs for each change. Ultimately, it obtained a resolution
of 5.3 nm with 97 sampling points in the range of 350–550 nm.
Similarly, Hao et al. fabricated a perovskite single-phototransistor
spectrometer, which increased the spectral resolution to 1 nm us-
ing 400 sampling points.[188]

Solution-processed organic materials enable the fabrication
of low-cost, large-area optoelectronic devices and have been ex-
plored for image sensor applications.[195,196] However, for the use
of computational spectrometers, an eﬃcient mechanism to dy-
namically tune their spectral response is essential. As displayed

Adv. Sci. 2024, 11, 2404448

2404448 (11 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 12 -->

www.advancedsciencenews.com

www.advancedscience.com

in Figure 7d, Zhao et al. have proposed a novel solution to this
task.[24] They combined the contact with an organic ternary active
layer and a back-to-back Schottky diode design by integrating an
optical spacer with an additional back-reﬂector, which allowed the
heterojunction to have an optical range diﬀerence of suﬃcient
length to selectively drive carriers to the contact in a wavelength-
dependent manner with the interfacial energy bands bent to dif-
ferent extents at diﬀerent bias voltages. The ﬁnal spectrometer
obtains a spectral resolution of <5 nm within 400–760 nm and
occupies only 0.0004 cm2.

Van der Waals heterostructures formed between diﬀerent 2D
transition metal dichalcogenides exhibit a type II band align-
ment, providing a universal platform to explore interlayer exci-
tons. Due to the fact that the conduction band minimum and
valence band maximum of the heterostructure are distributed in
diﬀerent layers, this typical type II heterostructure opens up a
tunable degree of freedom in the infrared region. It allows for in-
terlayer optical transitions beyond the intrinsic optical bandgaps
of the constituent materials, making it suitable for responsive
and tunable spectral encoding. As shown in Figure 7e, Sun and
Yoon et al. used MoS2/WSe2 heterostructures to create a micro-
spectrometer with photocurrent response varied under diﬀer-
ent gate voltages,[28] where they achieved a spectral resolution of
3 nm within the range of 405–845 nm. In 2024, Sun et al. de-
veloped a high-performance broadband spectrometer based on
a van der Waals heterostructure diode composed of BP/MoS2,
which operates from ≈500 to 1600 nm and has a resolution
of 2 nm.[189] Similarly, Duan and Zhang et al. developed and
demonstrated a micro-spectrometer based on the ReS2/WSe2
heterostructure.[187] They achieved spectral reconstruction with
a resolution of 20 nm within the range of 1150–1470 nm; Wu
et al. utilized a single SnS2/ReSe2 van der Waals heterostruc-
ture and realized a spectral resolution of 5 nm with a band-
width from 400 to 800 nm;[190] Hu et al. utilizes a 2D/3D van
der Waals heterostructure (p-type germanium/n-type molybde-
num disulﬁde/p-type black phosphorus) photodetector to achieve
a miniaturized computational spectrometer covering the range
of 500–2000 nm.[192] These studies demonstrate the feasibil-
ity of micro-spectrometers based on van der Waals heterostruc-
tures for the development of computational spectrometers re-
lying on a single detector. They provide a promising approach
for miniaturizing spectrometers and exploring compact solu-
tions.

Fabricating heterojunctions from 2D materials for miniatur-
ized computational spectrometers is common because of the ease
of tuning their optoelectronic response by adjusting the materi-
als’ bandgaps. Homojunctions, however, are more challenging as
it is more diﬃcult to acquire varied spectral responses. Recently,
Cui, Zhao, and Xiong et al. demonstrated a semi-ﬂoating molyb-
denum disulﬁde homojunction, leveraging its electrostriction ef-
fect to modulate the bandgap and tune the spectral response.[32]
They further enhanced spectral reconstruction by introducing
a nonlinear encoding route, i.e., response time. They achieved
this by chopping the incident light at a ﬁxed frequency, scanning
the in-plane gate voltage, and extracting the photocurrent signal
through a transconductance ampliﬁer. This approach of employ-
ing two dimensions of coded information yields a spectral reso-
lution of 1.2 nm in the 450–800 nm range, with a device footprint
of only 20 × 25 μm2.

In addition to the above strategies, Yu and Chen, et al. devel-
oped a miniaturized spectrometer using a p-graded-n junction
with voltage modulation.[194] Unlike the three-terminal device
structure commonly used in heterostructures of 2D-based ma-
terials, their design employs a two-terminal conﬁguration com-
prising a gradient bandgap AlxGa1−xAs n-layer with diﬀerent Al
composition, meaning the physical lateral size of the device does
not aﬀect its functionality, thus oﬀering better integration poten-
tial. This work achieves wavelength peak accuracy of up to 0.3 nm
and a spectral resolution of 10 nm within 480–820 nm, with de-
tector diameter varying from 20μm to 2 mm.

Spectral encoding strategies based on response-tunable PDs
are expected to result in the smallest size of the spectrometer
compared to all other spectral encoding strategies because only
a single detector is used. In addition, there is no issue related
to incident angle existing in ﬁlter-based strategies. However, this
strategy has a high requirement for the repeatability of the tun-
able PD.

2.3. Light Source Spectral Encoding

Light source is essential during the spectral measurement, there-
fore, in addition to the previous spectral encoding based on mod-
ulation of ﬁlters or detectors, the modulation of light source
emerges as a new spectral encoding strategy, recently. This design
allows the light source to emit a variety of known spectra, eﬀec-
tively completing the encoding process, as depicted in Figure 8a.
Each light source unit emitting a spectrum with diﬀerent peaks
is recorded by a ﬁxed detector in the pre-calibration process, and
the sample is placed between the light source and the detectors to
measure the spectrum in a transmission manner. Similar to the
previous spectral encoding methods, the light source encoding
can employ both spatially coded array emission and temporally
coded tunable emission strategies, as shown in Figure 8a.

The encoding work in light source-based systems has tradi-
tionally utilized LED illumination methods.[200,201] A signiﬁcant
challenge associated with this approach, however, is the limited
diversity of the spectra that these LEDs can generate, often result-
ing in suboptimal spectral reconstruction outcomes. Recently, a
variety of other materials were employed to improve the light
source encoding. For instance, Wang et al. employed a QD array
composed of QDs of diﬀerent sizes as the light source. Due to the
conﬁnement eﬀect, these QDs emitted narrowband light within
speciﬁc wavelength ranges.[197] Here, as shown in Figure 8b, the
QD array inherently fulﬁlls the dual roles of serving as both the
light source and the wavelength-splitting structure, thereby obvi-
ating the necessity for supplementary wavelength-splitting com-
ponents. This technological advancement holds the promise of
substantially diminishing the volume of spectrometers equipped
with integrated light sources. The spectrometer, operating within
the 580–720 nm range, attained a spectral resolution of 9.7 nm.
Besides QDs, other emissive materials, such as organic
small molecules, and conjugated polymers are used for spectral
encoding.[22] In this way, a dense library of emission spectra is
prepared by depositing emissive materials atop a capacitor and
exciting luminescence with voltage pulses across the visible light
range. As depicted in Figure 8c, the generated large-scale multi-
color electroluminescent array not only exhibited diverse spectral

Adv. Sci. 2024, 11, 2404448

2404448 (12 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 13 -->

www.advancedsciencenews.com

www.advancedscience.com

Figure 8. Principle and representative works of light source spectral encoding. a) Incident light is generated by a light-emitting array or adjustable light
emitter, which passes through the sample and is subsequently collected by an image sensor or a detector for spectral reconstruction. b) QD array
composed of QDs with diﬀerent sizes to emit light with diﬀerent peaks. Reproduced with permission.[197] Copyright 2023, Optica Publishing Group. c)
Multiple light emitters and pulse modulation are employed to obtain diverse emission spectra. Reproduced with permission.[22] Copyright 2023, AAAS.
d) A bandgap-graded semiconductor nanoﬁlm. Reproduced with permission.[198] Copyright 2024, IOP Publishing. e) The use of thermally tunable VO2
material via phase change to generate varied emission spectra. Reproduced with permission.[199] Copyright 2024, Optica Publishing Group.

for each unit but also enabled each light-emitting unit to tune the
intensity by applying voltage pulses of varying frequencies. The
authors show the potential of producing light spectra covering
the range of 400–1400 nm.

Bandgap-graded ﬁlm can be employed for ﬁlter array-based
spectral encoding when placed on the detection side,[138–140] and
it can also be used to modulate the light source when placed on
the light-emitting side. Yang et al. followed this route and real-
ized a spectral detect system in a chip, which integrates a linearly
tunable light source, sample chamber, and detector.[198] By stimu-
lating diﬀerent regions of a ZnCdSeS bandgap-graded semicon-
ductor nanoﬁlm with UV light, a linearly tunable light source is
generated, covering a wavelength range from 480 nm to 600 nm.
In addition to modulating the light source spatially, temporal
encoding is also applied. As illustrated in Figure 8e, Wu et al. fab-
ricated a tunable mid-infrared (MIR) light source based on the
phase transition of VO2 by controlling the temperature.[199] Then
the authors demonstrated a single-pixel reconstructive MIR spec-

trometer and measured the transmission spectrum of a magne-
sium ﬂuoride sample.

The light source modulation provides a new idea for spectral
encoding, however, it faces some challenges. First, the spectrom-
eters based on light source spectral encoding usually operate in a
transmission manner, requiring samples without scattering and
limiting their applications. Second, it is diﬃcult to achieve eﬃ-
cient emissions for all the materials or micro-devices. Third, the
stability of the emissive materials and devices is another chal-
lenge.

Based on the above analysis, the characters of the mentioned
spectral encoding structures and the performance of their spec-
trometers are summarized in Table 1 for comparison.

3. Reconstruction Algorithms

In the previous sections, we focus on how computational spec-
trometers compress and encode spectral information through

Adv. Sci. 2024, 11, 2404448

2404448 (13 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 14 -->

21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
| www.advancedsciencenews.com |     |     |     |     |     |     |     |     |     |     | www.advancedscience.com |     |     |
| --------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----------------------- | --- | --- |
Table1.Typicalworksofcomputationalspectrometersandtheirperformance.
Encodingstrategy Structure Spectralrange/ Resolution Footprint Modulating
|     |     |     |     |     |     |     |     | bandwidths |     |     |     |     | speed |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------- | --- | --- | --- | --- | ----- |
Space-modulated Speckleencoding Disorderedphotonicschip.[54] 1500–1525nm 0.75nm 25μmradius
spectralencoding
|     |     |     |     |     | Fibermicrotaper[30] |     |     | 450–1100nm |     | 1.53pm |     | N/A |     |
| --- | --- | --- | --- | --- | ------------------- | --- | --- | ---------- | --- | ------ | --- | --- | --- |
|     |     |     |     |     | Apinhole[55]        |     |     | 200nm      |     | 3nm    |     | N/A |     |
Dispersivethin-film[31]
|     |     |     |     |     |     |     |     | 400–900nm |     | 0.75nm |     | N/A |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- | ------ | --- | --- | --- |
Filterarray-basedspectral Quantumdots[20] 390–690nm 3.2nm N/A
|     |     | encoding |     |     | Metasurfaces[29]             |     |     | 450–750nm  |     | 0.5nm |     | N/A |     |
| --- | --- | -------- | --- | --- | ---------------------------- | --- | --- | ---------- | --- | ----- | --- | --- | --- |
|     |     |          |     |     | Opticalresonantcavities[111] |     |     | 450to750nm |     | 4nm   |     | N/A |     |
Detectorarray-based Galliumnitridenanowires[146] 400–645nm N/A 0.16mm2
|     |     | spectralencoding |     |     | Opticalresonantcavities[147] |     |     |            |     |      |     | 1.4×1.4mm2 |     |
| --- | --- | ---------------- | --- | --- | ---------------------------- | --- | --- | ---------- | --- | ---- | --- | ---------- | --- |
|     |     |                  |     |     |                              |     |     | 890–1650nm |     | N/A  |     |            |     |
|     |     |                  |     |     | Gradientnanowires[27]        |     |     | 500–630nm  |     | 15nm |     | 0.5×75μm2  |     |
Time-modulated Tunablefilter-based Power-tunedphotonicintegratedcircuits[174] 1460–1580nm 10pm N/A N/A
| spectralencoding |     | spectralencoding |     |     |                               |              |     |           |     |     |     |         |       |
| ---------------- | --- | ---------------- | --- | --- | ----------------------------- | ------------ | --- | --------- | --- | --- | --- | ------- | ----- |
|                  |     |                  |     |     | Thermaltunableresonators[171] |              |     | 10nm      |     | 5pm |     | 0.35mm2 | 2s    |
|                  |     |                  |     |     | Voltage-tunedVO               | cavities[25] |     | 400–700nm |     | N/A |     | N/A     | 70kHz |
2
Voltage-regulatedliquidcrystalmetasurface[165] 1400–1500nm N/A N/A 60ms
Tunable Voltage-tunableblackphosphorus[21] 1–9.5μm 0.42μm 9×16μm2 N/A
photodetector-based Voltage-tunableorganicphotodetector[24] 400–760nm sub-5nm 0.0004cm2 197μs
spectralencoding Molybdenumdisulfidehomojunction[32] 20×25μm2
|     |     |     |     |     |                               |     |     | 450–800nm |     | 1.2nm |     |     | N/A |
| --- | --- | --- | --- | --- | ----------------------------- | --- | --- | --------- | --- | ----- | --- | --- | --- |
|     |     |     |     |     | VanderWaalsheterojunction[28] |     |     | 405–845nm |     | 3nm   |     | N/A | N/A |
Lightsourcespectralencoding Quantumdots[197] 580–720nm 9.7nm 4×7.5mm2
|     |     |     |     |     | Multicolorelectroluminescentarray[22] |     |     | 550–750nm |     | N/A |     | N/A |     |
| --- | --- | --- | --- | --- | ------------------------------------- | --- | --- | --------- | --- | --- | --- | --- | --- |
|     |     |     |     |     | PhasetransitionofVO[199]              |     |     | 8–12μm    |     | N/A |     | N/A | N/A |
2
√
variousmethods.Efficientcodingmethodsareessentialforthe Theparameter𝜎=(2 −1 𝛿 ,with𝛿
|     |     |     |     |     |     |     | light.[202,203] |     |     |     | ln2) |     | represent- |
| --- | --- | --- | --- | --- | --- | --- | --------------- | --- | --- | --- | ---- | --- | ---------- |
implementation of computational spectrometers. The perfor- d ht,𝜆̂ d
|                                                         |     |     |     |     |     |     | ingFWHMoftheactualmonochromaticlig              |     |     |     |     |     | ind icatingthe |
| ------------------------------------------------------- | --- | --- | --- | --- | --- | --- | ----------------------------------------------- | --- | --- | --- | --- | --- | -------------- |
| manceceilingisdeterminedbyboththeefficiencyofindividual |     |     |     |     |     |     |                                                 |     |     |     |     |     | j              |
|                                                         |     |     |     |     |     |     | centralwavelengthofthemonochromaticlightforthej |     |     |     |     |     | scan,          |
| codingunitsandthetotalnumberofunitsemployed.Highercod-  |     |     |     |     |     |     |                                                 |     |     |     |     |     | th             |
andjsignifiesthenumberofmonochromaticlightsinthescan-
ingefficiencyallowsforfewerunits,minimizingtimeandspatial
ningprocess.Therefore,theproblemtobeaddressedcanbere-
| resources. | On  | the other | hand, the | capability | of the | reconstruc- |     |     |     |     |     |     |     |
| ---------- | --- | --------- | --------- | ---------- | ------ | ----------- | --- | --- | --- | --- | --- | --- | --- |
formulatedas:
| tion algorithm |     | to accurately | retrieve | spectral | information | from |     |     |     |     |     |     |     |
| -------------- | --- | ------------- | -------- | -------- | ----------- | ---- | --- | --- | --- | --- | --- | --- | --- |
theencodedsignaldictatesthespectrometer’sabilitytoreachits ∑m ( )
performance limits. Typically, the problems to be addressed by ∫𝜆 maxR (𝜆)𝜙 (𝜆)d𝜆 x =b (i=1,2,3,…n) (3)
|                                              |     |     |     |     |     |     | 𝜆   | i j |     | j i |     |     |     |
| -------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| thereconstructionalgorithmcanbeformulatedas: |     |     |     |     |     |     | min |     |     |     |     |     |     |
j=1
𝜆
| ∫ maxF(𝜆)R | (𝜆)d𝜆=b |     | (i=1,2,3,…n) |     |     | (1) |       |        |            |     |             |     |          |
| ---------- | ------- | --- | ------------ | --- | --- | --- | ----- | ------ | ---------- | --- | ----------- | --- | -------- |
| 𝜆          | i       |     | i            |     |     |     | which | can be | succinctly |     | represented | as  | a matrix |
min
|           |          |         |           |     |          |              | equation:Ax      | = b, | where | A is | a known | n ×                 | m matrix, and |
| --------- | -------- | ------- | --------- | --- | -------- | ------------ | ---------------- | ---- | ----- | ---- | ------- | ------------------- | ------------- |
| where the | integral | process | signifies | the | encoding | procedure of | =∫𝜆              |      |       |      |         |                     |               |
|           |          |         |           |     |          |              | A maxR(𝜆)𝜙(𝜆)d𝜆, |      | b=[b  | ,b   | , …,b   | ]T.Thedecomposition |               |
th e s p ec t r u m , R (𝜆 ) re pr e s en t s t h e e n co d i n g f u n c t io n o f e a chen - ij 𝜆 i j 1 2 n
i of incid e mi n n tli ghtin thismodel isn otappli cabletoallalgorithms,
| c o di n g e | l e m e n t | w i th in | t h e o p e r | a tio n a l w | a v e le n g t h | r a n g e 𝜆 ∼ |     |     |     |     |     |     |     |
| ------------ | ----------- | --------- | ------------- | ------------- | ---------------- | ------------- | --- | --- | --- | --- | --- | --- | --- |
m in
𝜆 ,F(𝜆)denotesthespectrumoftheincidentlighttobere especially end-to-end neural networks, which do not require
| max        |                                                 |     |     |     |     | c on- |                                                         |              |          |           |     |        |                 |
| ---------- | ----------------------------------------------- | --- | --- | --- | --- | ----- | ------------------------------------------------------- | ------------ | -------- | --------- | --- | ------ | --------------- |
|            |                                                 |     |     |     |     |       | access to                                               | the spectral | encoding | structure |     | itself | for reconstruc- |
| structed,b | correspondstothesignalreceivedbythedetector,and |     |     |     |     |       |                                                         |              |          |           |     |        |                 |
|            | i                                               |     |     |     |     |       | tion,butrathertheencodedsignalsanditscorrespondinginput |              |          |           |     |        |                 |
nindicatesthenumberofobtainedcodings.
|             |                                             |     |     |     |     |     | spectrum. | The adoption |     | of a compression |     | encoding | strategy |
| ----------- | ------------------------------------------- | --- | --- | --- | --- | --- | --------- | ------------ | --- | ---------------- | --- | -------- | -------- |
| Typically,b | isdirectlyreadoutbythedetector,whileR(𝜆)ne- |     |     |     |     |     |           |              |     |                  |     |          |          |
i i in computational spectrometers invariably leads to a result
cessitatesscanningwithmonochromaticlightwithintheopera-
|     |     |     |     |     |     |     | that n ≪ | m, leading | to the | matrix | A being | underdetermined. |     |
| --- | --- | --- | --- | --- | --- | --- | -------- | ---------- | ------ | ------ | ------- | ---------------- | --- |
tionalrange.Duringthisscanningprocess,monochromaticlight
|     |     |     |     |     |     |     | This underdetermined |     | nature | of  | the equation | poses | a unique |
| --- | --- | --- | --- | --- | --- | --- | -------------------- | --- | ------ | --- | ------------ | ----- | -------- |
oftenexhibitsaGaussiandistributionratherthananidealsingle
beam,thusallowingF(𝜆)tobeapproximatedas challenge in the field of spectral reconstruction, necessitating
specializedalgorithmscapableofderivingreliableandeffective
| ∑m    |        |     |     |     |     |     | solutions. |     |     |     |     |     |     |
| ----- | ------ | --- | --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- |
| F(𝜆)≈ | 𝜙 (𝜆)x |     |     |     |     |     |            |     |     |     |     |     |     |
(2)
j j Presently, the algorithms used for spectral reconstruction in
j=1
spectrometerscanbegenerallyclassifiedintotwocategories:tra-
𝜆̂ 2 d it i o n a l re c o n s t r u c t i on a lg or i t h m s a nd d e e p le a r n in g a lg or i t h m s .
| 𝜙 (𝜆)= | √1  | exp[−1 | 𝜆− j) |     |     |     |     |     |     |     |     |     |     |
| ------ | --- | ------ | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
here j ( ], where a Gaussian function Tr a d i ti o n a l r e c o n s t r u ct io n a l g o ri th m s h a v e b e e n t h e m a i n s ta y
|     | 𝜎   | 2𝜋  | 2 𝜎 |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ϕ(𝜆)isemployedtodescribethedistributionofmonochromatic for some time and include methods like sparse coding, basis
j
Adv.Sci.2024,11,2404448 2404448(14of26) ©2024TheAuthor(s).AdvancedSciencepublishedbyWiley-VCHGmbH

<!-- page: 15 -->

www.advancedsciencenews.com

www.advancedscience.com

Figure 9. Procedure of reconstruction strategy based on traditional algorithms.

pursuit, and compressive sensing techniques. These algorithms
have been empirically validated for their eﬀectiveness in dealing
with underdetermined equations, especially in the context of
spectral data reconstruction. On the other hand, deep learning
algorithms, which leverage extensive datasets for training, have
emerged as a powerful alternative. These algorithms harness the
capabilities of neural networks to model complex relationships
and patterns within data, oﬀering signiﬁcant advantages in terms
of reconstruction accuracy and eﬃciency. Moreover, deep learn-
ing techniques are not only used for the reconstruction process
but have also been increasingly applied in reverse engineering
the encoding structure of the spectrometer. This application
allows for a synergistic optimization of both the software (al-
gorithmic) and hardware components of the computational
spectrometers, leading to enhanced overall performance.

3.1. Traditional Reconstruction are Construction Algorithms

The traditional algorithms have undergone thorough investiga-
tion and found applications in diverse domains, including com-
putational spectrometers image denoising, etc. Basically, com-
putational reconstruction and applications such as image de-
noising share a common objective, i.e., reconstructing the orig-
inal signal from its sparse representation. Consequently, since
the emergence of computational spectrometry, researchers rec-
ognized the potential of seamlessly transitioning the classical al-
gorithms from image denoising to this emerging ﬁeld. Actually,
the long-established algorithms have demonstrated excellent per-
formance in the task of computational reconstruction for spec-
trometers, substantially accelerating their development.

As illustrated in Figure 9, traditional reconstruction algo-
rithms proceed through a four-step sequence: input preparation,
iterative computation, convergence assessment, and parameter
update. The process begins with the preparation of input parame-
ters, which typically include detected signals, processed encoding
information, and algorithm-speciﬁc iteration parameters. Subse-
quently, the algorithm engages in iterative computation, execut-
ing the necessary calculations as prescribed by the model. Follow-
ing this, the results are subjected to a convergence assessment,
where they are evaluated against predeﬁned criteria, such as a
threshold or convergence condition, to determine if further iter-
ations are warranted. Should additional iterations be necessary,
the parameters are updated and integrated with the initial inputs,
preparing the system for the next cycle. Upon meeting the con-
vergence criteria, the ﬁnal task involves reconstructing the spec-

tral information using basis functions, such as ϕ in Equation 2,
with the corresponding basis weights obtained from the iterative
process.

As summarized in Table 2, the traditional algorithms applied
in computational spectrometry are analyzed. These algorithms
are classiﬁed into the least squares algorithm and its improved
algorithms, regularization techniques, as well as some other op-
timized computation strategies.

3.1.1. Least Squares and Improved Algorithms

For the least squares algorithm and its improved algorithms,
the most common one is the generalized least squares (GLS)
algorithm,[20,94,118,150,199] which employs gradient descent as the
iterative criterion. This algorithm transforms the original under-
determined equations using the l2 norm, turning it into a con-
vex optimization problem for resolution, as indicated in Table 2.
However, the drawback of GLS lies in its high sensitivity to
noise.[79] When the noise level reaches a certain threshold during
the hardware encoding process, the reconstruction performance
of this algorithm experiences a notable deterioration.

Diﬀering from GLS,

the Levenberg–Marquardt algorithm
(LMA) primarily enhances the iterative approach.[185] Derived
from the Gauss-newton method, LMA introduces a coeﬃcient
𝜆 and adjusts the descent rate according to the trust-region
principles, thereby reducing the number of iterations. However,
there is no conspicuous improvement in its noise tolerance
performance.

Recursive least squares (RLS) are designed speciﬁcally to ad-
dress situations where the vector b in the matrix equation cannot
be obtained at once, resulting in the problem that the iteration
can’t be handled in one single batch.[86,92,99,125,187] In the RLS algo-
rithm, the model can adaptively update itself upon acquiring new
data, reducing computational complexity. This pipeline-style pro-
cessing approach is particularly suitable for time-modulated en-
coding strategies[187] and scenarios involving a substantial quan-
tity of encoding.

3.1.2. Regularization Techniques

Compared to the least squares algorithm, regularization tech-
niques have shown signiﬁcant improvement in noise toler-
ance, which is associated with their constraining eﬀect on the
results.[204,205] So far, three common regularization techniques

Adv. Sci. 2024, 11, 2404448

2404448 (15 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 16 -->

www.advancedsciencenews.com

www.advancedscience.com

Table 2. Traditional reconstruction algorithms in current computational spectrometers.

Traditional Reconstruction Algorithms

Mathematical Feature

Least Squares and Improved

Generalized Least Squares Algorithm[ 20,94,118,150,199]

Algorithms

Levenberg-Marquardt Algorithm[ 185]

Recursive Least Squares Algorithm[ 86,92,99,125,187]

Regularization Techniques

Lasso Regularization[ 21,63,71,93,99,127,145,169,190]

Tikhonov Regularization[ 21,24,27–28,55,73,102,108,119,124,138–139,154–155,160,164,166–167,189,190]

Total Variation Regularization[ 45,74,79,83,104,122,146,152]

Other Traditional Algorithms

Accelerated Proximal Gradient Algorithm[ 108,110]

Heuristic Algorithms[ 54,96,133,142]

Preﬁltering Algorithms[ 57,132,134,179]

1
2

−1

‖Ax − b‖2
minx
xk + 1 = xk − tAT(Axk − b)
xk + 1 = xk + Δ
Δ = −(JT
yk+1 = 1
Ak + 1 = Ak − 𝜂k + 1(xkTAk − bk + 1)
‖Ax − b‖2 + 𝜆‖x‖
minx
xk+1 = xk − t[AT (Axk − b) + 𝜆 x

f Jf + 𝜆I)
𝜆 yk − 1

JT
f f
𝜂kxkT yk

1
2

𝜆

‖x‖ ]

𝜆

2

1
2

1
2

‖x‖2

‖Ax − b‖2 +

minx
xk + 1 = xk − t[AT(Axk − b) + 𝜆xk]
‖Ax − b‖2 + 𝜆‖∇x‖

minx
xk + 1 = xk − t[AT(Axk − b) + 𝜆∇(∇x)]
yk + 1 = xk + 𝜔k(xk − xk − 1)
xk+1 = prox𝜆k g(yk+1 − tk∇f (yk+1))
Simple Heuristic Algorithms
Meta-Heuristic Algorithms
‖Ax − C‖2

1
minx
2
C = b*gﬁlter

have been extensively employed, as listed in Table 2. The ﬁrst
one is the l1 regularization, often referred to as Lasso regres-
sion, which adds an l1 norm penalty term for the target variable
to the least squares model.[21,63,71,93,99,127] As the penalty term in-
volves absolute values, the optimization objective is not continu-
ously diﬀerentiable, leading to the frequent use of hard thresh-
old iterations during the iterative process. Similar to the use
of the l1 norm, Tikhonov regularization, also known as ridge
regression, adds an l2 norm penalty term for the target vari-
able to the least squares model.[21,27,28,73,108,119,154,155,160,164,166,167]
The objective function, in this case, is continuously diﬀeren-
tiable, thereby further reducing the computational complexity of
Tikhonov regularization. In contrast to the above two regulariza-
tion techniques that directly impose norm regularization on the
target values to form penalty terms, total variation (TV) regular-
ization utilizes the l2 norm of the ﬁrst derivative of the target val-
ues as the penalty term, which is based on the assumption that
the incident spectrum is smooth, thus achieving noise tolerance
objectives.[45,74,79,146,152]

In regularization algorithms, the selection of the regulariza-
tion term coeﬃcient is equally crucial to the form of the regu-
larization term. Currently, the main methods for choosing the
penalty term include the l-curve criterion and generalized cross-
validation (GCV). However, both methods have limitations: the
coeﬃcients obtained by the l-curve are not optimal; when the
GCV function is monotonically decreasing, only boundary val-
ues can be obtained, making it impossible to acquire the optimal
parameters.

3.1.3. Other Traditional Algorithms

As summarized in Table 2, several other algorithms have also
achieved commendable reconstruction results. For instance,
the accelerate proximal gradient algorithm exhibits rapid
convergence.[108,110] Heuristic algorithms, such as greedy algo-

rithms and simulated annealing, accomplish problem-solving
with relatively less computational resource utilization.[54,96,133,142]
Pre-ﬁltering algorithms, primarily through means like wiener
ﬁltering, enhance noise tolerance by preprocessing acquired
data.[57,132,134] There are also algorithms such as dictionary learn-
ing that have achieved good reconstruction results. Meanwhile,
existing algorithms are improved to attain superior reconstruc-
tion outcomes. For example, Bian and Zhong et al. introduced an
augmented LaGrangian term to the original TV regularization
model,
iteratively addressing challenges associated with the
selection of regularization coeﬃcients.[79] Besides, combining
multiple tricks to polish the performance of the algorithm is be-
coming common.[72,83,122,145,190] For instance, Mei et al. Mei et al.
proposed a bilevel optimization algorithm for a self-adaptive
spectrometer.[122] This algorithm operates by encoding the
spectrum into data for analysis while also providing a coarse
self-reference spectrum. The optimization occurs across both
the spectrum parameter space and the algorithm parameter
space, enabling a higher-dimensional search for the global
minimum cost function. This approach ensures accurate and
stable spectrum reconstruction by automatically selecting the
most optimal parameters.

In summary, traditional reconstruction algorithms, rooted in
optimization and compressive sensing theories, have undergone
extensive and sustained development, and have achieved re-
construction results at satisfactory levels. However, enhancing
spectral resolution without reducing the operational wavelength
range poses a challenging task for these algorithms. Fortunately,
the evolution of deep learning has introduced new possibilities
in this regard.

3.2. Deep Learning Algorithms

Deep learning, as a branch of machine learning, has its roots
traceable back to the 1980s. During the nascent stages, the

Adv. Sci. 2024, 11, 2404448

2404448 (16 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 17 -->

www.advancedsciencenews.com

www.advancedscience.com

Figure 10. Procedures of three types of reconstruction strategies based on deep learning. a) End-to-end direct reconstruction networks. b) Denoising
networks. c) Reverse joint optimization networks.

applications of deep learning were limited due to constrained
computational resources and limited datasets. As the signiﬁcant
improvements in the availability of large-scale datasets and
computational power in the last decade, deep learning experi-
enced rapid advancement. The resurgence of deep learning has
been notably characterized by the introduction and reﬁnement
of sophisticated models, among which convolutional neural
networks (CNN)[206] and the transformer[207] architectures stand
out prominently. These models, with their intricate architectures
and sophisticated learning mechanisms, have become pivotal
in addressing complex tasks spanning diverse domains. In the
past decade, deep learning has revolutionized various interdis-
ciplinary ﬁelds, achieving remarkable success in many areas,
especially image classiﬁcation.[206,208] The advances in image

classiﬁcation techniques have laid the groundwork for more
complex applications like spectral imaging,[209,210] where similar
neural network architectures are employed to analyze multi-
dimensional data and reconstruct detailed spectral information.
Deep learning has already found applications in the ﬁeld
is anticipated that
of computational spectrometers, and it
these algorithms will give rise to high spectral resolutions and
improved reconstruction accuracy. Additionally, owing to the
capability of providing results without the iterative process, there
is a reasonable expectation that deep learning algorithms will
contribute to advancements in computational speed, especially
in parallel processing of multiple signals. As illustrated in
Figure 10, based on the application methods and roles within
the reconstruction procedure, we classify deep-learning-based

Adv. Sci. 2024, 11, 2404448

2404448 (17 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 18 -->

www.advancedsciencenews.com

www.advancedscience.com

reconstruction algorithms into three categories: end-to-end
direct reconstruction networks, denoising networks, and reverse
joint design optimization networks.

3.2.1. End-to-End Direct Reconstruction Networks

As the most common type of deep learning network, end-to-end
direct reconstruction networks take the detector’s readout signal
as input and produce the reconstructed signal as output, which is
depicted in Figure 10a. Typically, deep neural networks networks
consist of a plain net or connection layer containing encoding in-
formation that links the input signals to subsequent layers. Fol-
lowing several layers of networks for data ﬁtting calculations, the
net directly outputs the reconstructed spectrum with no need for
information on the encoding structure.[31,80,95,100,116,126,135,188,194]

It is noteworthy that the most signiﬁcant diﬀerence between
end-to-end structured deep learning networks and other recon-
struction algorithms lies in their ability to train directly with-
out the pre-calibration process, and instead, being directly driven
by data of spectral input and signals detected.[30,70,112,131,149] This
mode is particularly meaningful when the detector’s spectral en-
coding strategy is challenging to quantify accurately or when
there is a vast number of encodings. For instance, Ma et al.
developed the MobileViT model for a micro-nano ﬁber optic
spectrometer.[30] The training network, based on the Transformer
architecture, establishes a direct connection between spectral in-
formation and detection images without the collection of fea-
ture speckle patterns for each wavelength, which substantially
reduces engineering complexity.

In the context of end-to-end networks, key aspects include
the collection of high-quality training datasets, the architectural
design of the network, and the selection of a loss function. In
the context of computational spectral reconstruction, obtaining a
well-designed training dataset stands out as a serious challenge,
primarily involving the utilization of detected data and spectra
obtained from commercial spectrometers. This strategy may re-
quire a substantial amount of eﬀort, as exempliﬁed by Gan et al.,
who meticulously captured 10000 images for training within the
600–650 nm range.[70] This approach necessitates a signiﬁcant
amount of real-world data to train the model and ensure its per-
formance and accuracy. Addressing the challenge of eﬃciently
obtaining datasets tailored to the detector structure demands fur-
ther scrutiny and exploration by researchers.

Even in the presence of a SNR of 30 dB, this approach accu-
rately captured the essential details of the spectrum before the
implementation of traditional reconstruction algorithms. How-
ever, since denoising networks still require spectral reconstruc-
tion using traditional algorithms, they still require a complete
pre-calibration process compared to end-to-end networks.

The advantage of denoising networks lies mainly in their rela-
tive universality, i.e., when the number of output channels is the
same, especially for coding strategies that use CMOS/CCD cam-
eras for signal detection, the same trained denoising network can
be deployed directly without secondary training. A case in point
is the application of the plug-and-play framework, originally de-
signed for solving inverse problems, which has been eﬀectively
utilized in spectral image reconstruction.[67]

3.2.3. Reverse Joint Design Optimization Networks

In traditional encoding strategies, a strategy to reduce the num-
ber of detected signals while preserving encoding performance
involves obtaining as many signals as possible and subsequently
screening out structures with low correlation in their output re-
sults. A more advanced approach employs numerical simulations
to acquire ideal parameters for encoding systems, optimizing the
encoding performance, and minimizing the number of detected
signals.[136,142] However, as the factors involved in the encoding
structure are boosted, the practical diﬃculty and workload asso-
ciated with conventional numerical simulation methods signiﬁ-
cantly increase. In contrast, as indicated in Figure 10c, deep learn-
ing, with its ability to simultaneously consider multiple factors in
parallel, is more suitable for the inverse design of complex encod-
ing structures.[211,212]

The current strategy employing deep learning for inverse de-
sign to optimize encoding consists of two steps: initially utiliz-
ing a network to explore the high-diversity signals generated by
an ideal encoding structure, followed by using a reverse design
network to guide the practical encoding system fabrication. For
example, Hao and Peng et al. proposed a network architecture,
spectral encoder and decoder (SED), to achieve the optimal spec-
tral response by extracting the weights of a single fully connected
encoder.[98] Subsequently, the obtained ideal spectral response is
input into a reverse design network to obtain the manufacturing
parameters for the corresponding ﬁlters.

3.2.2. Denoising Networks

4. Discussion

4.1. Cooperating Coding Structure with Algorithms

End-to-end direct reconstruction networks typically employ a pre-
trained network to accomplish spectral reconstruction in a single
step, whereas denoising networks rely on traditional algorithms
to complete the entire computational reconstruction process. As
illustrated in Figure 10b, denoising networks are usually used
before conventional reconstruction algorithms, achieving noise
suppression on the signal measurement. For instance, Bao et al.
designed a denoising network based on a denoising autoencoder
prior to the operation of the l1 regularization-based least squares
method.[76] As a result, this approach still recovers the essential
details of spectra even at a signal-to-noise ratio (SNR) of 30 dB.

The performance ceiling of a miniaturized computational spec-
trometer is determined by both the quality of spectral coding and
the reconstruction capability of the algorithm.

Eﬀective spectral coding should maximize coding eﬃciency
and robustness. Before conducting spectral measurements, ap-
propriate metrics must be selected to evaluate these aspects. For
coding eﬃciency, the RIC criterion from compressed sensing
theory is ideal, but its NP-hard nature makes the correlation coef-
ﬁcient a more practical choice. For coding robustness, the closer
the coding units are to orthogonality in Hilbert space, the better

Adv. Sci. 2024, 11, 2404448

2404448 (18 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 19 -->

www.advancedsciencenews.com

www.advancedscience.com

the robustness. This can be assessed using the condition num-
ber; a lower condition number indicates less pathological behav-
ior and greater stability. Overall, low correlation coeﬃcients and
small condition numbers of the coding matrix signify higher ef-
ﬁciency and better robustness.

Algorithm ability signiﬁcantly impacts spectral reconstruction
quality. High-performance algorithms will enhance recon-
struction accuracy, but they should also align with the signal
characteristics of the coding structure and the exploitation stage.
For instance, in scattering-based spectral coding, where the scat-
tering pattern is 2D, using CNN is more eﬃcient for information
extraction than traditional algorithms. Similarly, when dealing
with nonlinear coded data, traditional iterative algorithms may
fail to take eﬀect, making deep learning essential for accurate
reconstruction. For preliminary veriﬁcation of design func-
tionality, iterative algorithms can still be employed with lower
computational requirements. However, when coding structures
can be manufactured with high consistency, deep learning oﬀers
additional advantages for its one-time training and multiple
deployment features, along with optimized performance and
eﬃciency.

4.2. Figure of Merits for Computational Spectrometer

In current research, ﬁgures of merits for evaluating compu-
tational spectrometers typically include the spectral detection
range and spectral resolution. Some studies also measure the
FWHM to evaluate the spectral resolution performance. These
metrics are typical parameters for all kinds of spectrometers,
but they are inadequate to comprehensively evaluate the per-
formance of computational spectrometers. Therefore, other
speciﬁc metrics for the evaluation of spectrometers employing
the novel approach of computational reconstruction are needed,
such as encoding eﬃciency and reconstruction eﬃciency,
etc.

Encoding eﬃciency: In terms of encoding eﬃciency, a spe-
cialized performance metric might be needed for computational
spectrometers:

Pencoding =

Operational range
Nsignals × Spectral resolution

(4)

Here, Nsignals is n in Equation 1, indicating the number of sig-
nals detected or encoding states during one spectral detection.
This metric oﬀers a comprehensive evaluation by considering
the operational wavelength range, the number of detected sig-
nals, and the average spectral resolution. The detected signals are
the signals obtained directly from a single spectral probe of the
spectrometer, which is used for subsequent reconstruction us-
ing algorithms. This holistic consideration is imperative because
expanding the operational wavelength range inevitably requires
balancing a high average spectral resolution with a reduced num-
ber of spectral encoding points utilized. Therefore, a nuanced bal-
ance among these three factors provides a more objective and in-
sightful measure of encoding eﬃciency. For example, the NIR
QD spectrometer manufactured by Bian and Zhong et al. dis-
played the resolution improvement with the increase of QDs.[74]
However, once calculated by Equation 4, Pencoding exhibits a trend

of a very slow decline followed by a relatively sharp decline. The
value of Pencoding is generally stable, proving its ability to evaluate
the eﬃciency of the spectrometer ignoring encoder counts.

Reconstruction eﬃciency: To assess the algorithmic recon-
struction eﬃciency, consideration must be given to resource
utilization, including computation time and resource consump-
tion. For traditional algorithms, as the encoding scale increases,
the corresponding increase in resource consumption leads to
a proportional elongation of computation time. Hence, compu-
tation time serves as a direct indicator of algorithmic resource
utilization. In contrast to traditional algorithms, deep learning
necessitates substantial labeled data for training and employs
signiﬁcant computational resources during the training process.
However, upon completion of training, the direct reconstruction
through a single-layer computation, without parameter adjust-
ments as in traditional algorithms, results in more advantageous
computation resource usage and reconstruction times. There-
fore, computation time might be a suitable metric to evaluate
reconstruction eﬃciency, which is applicable to both the tradi-
tional algorithms and the deep learning method. For instance,
Bian et al. introduced a meta-attention network that signiﬁcantly
reduces spectral reconstruction time compared to traditional
algorithms.[100] Although the network achieves improved ﬁdelity,
it requires slightly more time than other deep learning meth-
ods, suggesting that reconstruction performance should also
considered when talking about reconstruction eﬃciency.

Spectral ﬁdelity and noise tolerance: In assessing spectral
reconstruction performance, metrics such as spectral resolu-
tion or the minimum restored FWHM do not comprehen-
sively characterize the performance of computational spectrom-
eters. This is because when the measured signal exhibits strong
sparsity, especially in the case of a single-peaked spectrum,
the reconstruction is less diﬃcult for compressive sensing-
based computational spectrometers, compared to wide-spectrum
reconstruction. Therefore, metrics addressing wide-spectrum
reconstruction should be considered, such as mean squared
error,[190] RMSE,[59] or ﬁdelity,[90] which are common in many
works.[25,31,102,192]

The noise tolerance of the spectrometer is another crucial
consideration.[213] In practical scenarios, micro-vibrations, tem-
perature variations, or other unpredictable conditions may sig-
niﬁcantly impact spectral reconstruction. Fortunately, in many
cases, noise follows a Gaussian distribution, such as white noise.
Therefore, evaluating noise robustness through digital domain
noise simulation remains a valuable assessment method, such
as using metrics like minimum SNR for noise tolerance per-
formance. For example, the spectrometer developed by Zhao
et al. demonstrates the ability to reconstruct spectral informa-
tion even under conditions with 5% random noise, highlight-
ing the robustness and resilience of their design against external
perturbations.[24]

4.3. Considerations in Operating Computational Spectrometers

As one of the most promising routes to spectrometer minia-
turization, computational spectrometers display many exciting
advantages, including small size, low cost, relatively low system
complexity, and high performance. However, there are some

Adv. Sci. 2024, 11, 2404448

2404448 (19 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 20 -->

www.advancedsciencenews.com

www.advancedscience.com

considerations that should be paid attention to for optimizing
the capability of computational spectrometers.

1) Spike eﬀect: According to the principle of computational spec-
trometers, every signal from each unit in the detector array or
from each state of the tunable detectors (ﬁlters) should be in-
volved in the reconstruction process. If there is a strong peak
in the incident spectrum, some detecting units will be sat-
urated, resulting in errors in the whole reconstructed spec-
trum. The impact of this situation is limited in traditional
spectrometers due to their nature of light splitting, i.e., sat-
uration only occurs at the strong peak while other spectral re-
gions will not be aﬀected. Therefore, it is advisable to choose
light sources with suitable intensity and/or increase the linear
dynamic ranges of the detectors (image sensors) for compu-
tational spectrometers.

2) Spatial uniformity of the incident light: For space-modulated
encoding strategy, it is a basic requirement that the incident
light is spatially uniform and covers the entire detecting area,
ensuring every unit encodes the same incident light. Other-
wise, there will be a destructive impact on the reconstructed
results. Appropriate optical design or reducing the area of
each encoding unit is suﬃcient to address this issue.

3) Pre-calibration (training): Due to the nonideal reproducibil-
ity of fabricating the encoding structures and the detectors,
the pre-calibration or training results for a given spectrome-
ter cannot be applicable to other counterparts. Any tiny de-
viation in the components will lead to a substantial impact
on the reconstruction results. Therefore, every computational
spectrometer needs to be pre-calibrated or trained. For scale-
up production, dedicated and automatic apparatuses might be
needed for the pre-calibration and training process.

4.4. Directions for Improvement of Computational Spectrometers

As shown in Figure 11, currently, the development of compu-
tational spectrometers mainly encompasses the exploration of
encoding structures and the optimization of reconstruction al-
gorithms. Undoubtedly, the improvement of both aspects can
enhance the overall performance of the spectrometer, but this
approach of separating encoding from reconstruction for indi-
vidual optimization has gradually reached a bottleneck. There-
fore, an increasing number of researchers are beginning to pur-
sue the collaborative optimization of encoding and algorithms.
As illustrated in Figure 11, this primarily includes two path-
ways: algorithm-optimized encoding and encoding-optimized al-
gorithms.

For algorithm-optimized encoding techniques, algorithms are
used to guide the design of encoding structures. Speciﬁcally, re-
searchers simulate the spectral response and optimize the pa-
rameters and structures of the detectors used for coding based
on criteria such as the autocorrelation coeﬃcient, in order to re-
duce the number of detectors without sacriﬁcing performance.
For instance, Pan et al. used a multi-point self-coupled waveguide
for spectral encoding.[214] By simulating spectral responses under
various parameters, they obtained encoding structural parame-
ters with low autocorrelation coeﬃcients, achieving a spectral res-
olution of 0.1 nm over a 100 nm bandwidth with 64 encoding

channels. Similarly, Yang and Shen et al. applied the parameter-
constrained spectral encoder and decoder algorithm to adjust the
thickness of their thin ﬁlms, thereby achieving low correlation in
encoded data.[126]

In encoding-optimized algorithm techniques, the encoding
characters are used to guide the optimization of algorithms. In
this case, the algorithm is inﬂuenced not only by the spectral en-
coded data but also has a closer connection with the encoding
structure. For instance, in the work of Dun et al., a transfer ma-
trix method (TMM) was introduced into the end-to-end network
design.[117] The structure of the network includes not only the
spectral encoded data but also the structural information of the
detectors and the incident angle information. This signiﬁcantly
improved the performance of their network and spectrometer,
making it considerably less sensitive to angles compared to typi-
cal FP cavity arrays and metasurface arrays.

following

Moreover,

In addition to the eﬀectiveness of collaborative optimization,
deep learning has brought forth new possibilities for computa-
tional spectrometers. As discussed in,[215] as long as additional
light ﬁeld information is considered during the training process,
computational spectrometers can reconstruct corresponding in-
formation. For example, Tua et al. proposed a plasmonic rainbow
chip-based spectrometer. With the assistance of deep learning,
this work was able to accurately achieve polarimetric analyses and
perform the detection and quantiﬁcation of chiral substances.[70]
thinking, material
classiﬁcation-related data can be incorporated into the train-
ing network. This allows the obtained algorithm to inherently
possess the capability to recognize and analyze speciﬁc scenes,
yielding output results directly associated with the identiﬁed
materials. For instance, Kenneth and Meng et al. realized a gas
sensor with a metasurface ﬁlter array integrated with a commer-
cial IR camera, which employs deep learning to directly get gas
composition and concentration, skipping the reconstruction of
their spectra.[216] Achievements of such “more than spectrom-
etry” can further broaden the applications of computational
spectrometers without signiﬁcant sacriﬁces or alterations in the
original encoding strategies.

line

this

of

4.5. From Miniatured Computational Spectrometers to
Hyperspectral Imaging

Traditional hyperspectral imaging techniques mainly rely on spa-
tial scanning or wavelength scanning and are characterized by
large system volumes and slow image acquisition speeds. Re-
cently, computational spectral imaging has signiﬁcantly changed
the traditional routes by incorporating computation. The im-
plementation methods mainly include amplitude encoding via
coded apertures, phase encoding, and the reverse derivation of
spectral information from RGB images.[48,217–219]

With the rapid development of miniaturized computational
spectrometers, they provide an alternative strategy for spectral
imaging. The computational spectrometers can be assembled in
an array with each spectrometer acting as a spectral pixel to collect
the data cube for hyperspectral imaging. For example, Ishikawa
et al. have achieved snapshot hyperspectral imaging through the
implementation of 64 FP cavity arrays,[120] and their integration
of deep learning techniques demonstrates operational eﬃciency

Adv. Sci. 2024, 11, 2404448

2404448 (20 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 21 -->

www.advancedsciencenews.com

www.advancedscience.com

Figure 11. Overview of miniaturized computational spectrometers.

at a noteworthy full resolution of 34.4 frames per second. In
2023, Xiao, Yu, Kivshar, and Song et al. demonstrated a 10 ×
10 scale hyperspectral imaging chip utilizing liquid crystal meta-
surfaces. This compact chip, with a footprint of only 50 × 50
μm2, achieves a spectral resolution of 0.4 nm and can distin-
guish angle-dependent spectra, thanks to the integration of deep
learning.[95]

Given the many similarities between computational spectral
imaging and miniature computational spectrometers, such as in
terms of time and spatial modulation, it’s simple to associate
proven technologies from computational spectral imaging with

miniature computational spectrometers, as this provides a reli-
able route to achieve hyperspectral imaging using a single spec-
tral detection unit. For instance, Sun, Gao, et al. achieved single-
detector hyperspectral imaging based on DMD with quantum
dots, attaining a spectral resolution of 8.59 nm and an imaging
scale of 128 × 128 within a 1050–1630 nm bandwidth, though
the process is time-intensive.[220] More recently, Zheng, Li, et al.
developed a hyperspectral imaging system by integrating tun-
able liquid crystals with diﬀractive lenses, achieving 96.3% spec-
tral ﬁdelity at a 500 × 500 pixel scale within the 550–700 nm
range.[179] Notably, this system is highly compact, with a size of

Adv. Sci. 2024, 11, 2404448

2404448 (21 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 22 -->

www.advancedsciencenews.com

www.advancedscience.com

only 2.12 mm × 2.12 mm, oﬀering a promising approach for
miniaturized hyperspectral imaging.

5. Conclusion and Outlook

In this review, we oﬀer a comprehensive overview of computa-
tional spectrometers. Starting from the operational framework
and development history, two crucial components of computa-
tional spectrometers, spectral encoding structures, and recon-
struction algorithms, are summarized and analyzed in detail re-
spectively. The advances in spectral encoding structures are pre-
sented in light of space-modulated, time-modulated, and light-
source spectral encoding, while the reconstruction algorithms
are reviewed according to traditional and deep learning algo-
rithms. Cooperations between the two components are consid-
ered, aiming to match the most compatible algorithm with the
encoding structure. As a unique type of spectrometer, some pa-
rameters were ignored when evaluating the performance, thus
ﬁgures of merits are listed and analyzed, facilitating accurate
comparison between diﬀerent computational spectrometers. Op-
timizing strategies for the computational spectrometers are sum-
marized, pointing out that collaborative optimizing spectral en-
coding and reconstruction algorithms are preferred, and deep
learning will be a powerful tool. Considerations that should be
paid attention to when operating computational spectrometers
are proposed. Additionally, extending the application of computa-
tional spectroscopy from spectrometer to hyperspectral imaging
is reviewed.

Computational spectrometers simplify and reduce the sizes of
the optical components at the price of introducing computational
resources, which breaks the compromise between footprint and
performance in traditional spectrometers and is a promising
strategy for miniaturizing spectrometers. Thus, these new types
of spectrometers can be used as general spectrometers or inte-
grated with a variety of systems for widespread applications of
spectral sensing.

Acknowledgements

This work was supported by the National Key Research and Develop-
ment Program of China (2021YFA0715502), the National Natural Sci-
ence Foundation of China (62475084, U22A2083, 62204091, 62374068,
62304085), Scientiﬁc Research Project of Wenzhou (G2023025), the In-
novation Project of Optics Valley Laboratory (OVL2023ZD002), the Ex-
ploration Project of Natural Science Foundation of Zhejiang Province
(LY23F040005), and the Fund from Science, Technology and Innova-
tion Commission of Shenzhen Municipality (GJHZ20210705142540010,
GJHZ20220913143403007).

Conﬂict of Interest

The authors declare that they have no conﬂict of interest.

Keywords

compressive sensings, miniaturized computational spectrometers, recon-
struction algorithms, spectral encoding

Received: April 25, 2024
Revised: October 2, 2024
Published online: October 30, 2024

[1] C. Y. Li, Y. T. Xiao, C. Fu, F. X. Liang, L. M. Chen, D. Wu, L. B. Luo,

Adv. Opt. Mater. 2022, 10, 2101735.

[2] Y. Xing, J. X. Yang, G. Y. Zou, C. Fu, Y. Pan, Y. T. Xiao, J. Wang, Y.

[3]

Wang, L. B. Luo, Adv. Opt. Mater. 2023, 2300407.
J. W. Stewart, G. M. Akselrod, D. R. Smith, M. H. Mikkelsen, Adv.
Mater. 2017, 29, 1602971.

[4] X. Tang, M. M. Ackerman, P. Guyot-Sionnest, Laser Photonics Rev.

2019, 13, 1900165.

[5] C. P. Bacon, Y. Mattley, R. DeFrece, Rev. Sci. Instrum. 2004, 75, 1.
[6] Y. Khan, E. L. Gibb, N. X. Roth, M. A. DiSanti, N. D. Russo, B. P.
Bonev, C. T. Ejeta, M. Saki, R. J. Vervack, A. J. McKay, The Astronom-
ical Journal. 2023, 165, 231.

[7] H. Diamond-Lowe,

J. M. Mendonça, D. Charbonneau, L. A.

Buchhave, Astronom. J. 2023, 165, 169.

[8] C. Yan, Y. Chen, H. Yang, E. Ahokas, Rev. Sci. Instrum. 2023, 94.
[9] Q. Liang, Y. C. Chan, J. Toscano, K. K. Bjorkman, L. A. Leinwand,
R. Parker, E. S. Nozik, D. J. Nesbitt, J. Ye, J. Breath Res. 2023, 17,
036001.

[10] S. Zeghoud, B. B. Seghir, I. Kouadri, H. Hemmami, I. B. Amor, A.
Tliba, S. Nani, C. G. Awuchi, M. Messaoudi, A. Rebiai, Malaysian J.
Chem. 2023, 25, 126.

[11] D. J. Butcher, Appl. Spectrosc. Rev. 2023, 58, 65.
[12] X. Li, D. Wang, F. Ma, L. Yu, J. Mao, W. Zhang, J. Jiang, L. Zhang, P.

Li, Food Chem. 2023, 405, 134884.

[13] Z. Yang, T. Albrow-Owen, W. Cai, T. Hasan, Sci. Sci. 2021, 371,

eabe0722.

[14] H. Tan, B. Li, K. B. Crozier, Sci. Rep. 2023, 13, 12958.
[15] U. J. Kim, S. Lee, H. Kim, Y. Roh, S. Han, H. Kim, Y. Park, S. Kim, M.

J. Chung, H. Son, Nat. Commun. 2023, 14, 5262.

[16] E. J. Candès, J. Romberg, T. Tao, IEEE Trans. Inf. Theory. 2006, 52,

489.

[17] D. L. Donoho, IEEE Trans. Inf. Theory. 2006, 52, 1289.
[18] R. R. Schaller, IEEE Spectrum. 1997, 34, 52.
[19] C. C. Chang, H. N. Lee, Opt. Express. 2008, 16, 1056.
J. Bao, M. G. Bawendi, Nature. 2015, 523, 67.
[20]
[21] S. Yuan, D. Naveh, K. Watanabe, T. Taniguchi, F. Xia, Nat. Photonics.

2021, 15, 601.

[22] V. Wang, S. Z. Uddin, J. Park, A. Javey, Sci. Adv. 2023, 9, eadg1607.
[23] G. Cai, Y. Li, Y. Zhang, X. Jiang, Y. Chen, G. Qu, X. Zhang, S. Xiao, J.

Han, S. Yu, Y. Kivshar, Q. Song, Nat. Mater. 2024, 23, 71.

[24] X. He, Y. Li, H. Yu, G. Zhou, L. Ke, H. L. Yip, N. Zhao, Nat. Electron.

2024, 7, 694.

[25] T. Guo, Z. Zhang, Z. Lin, J. Tian, Y. Jin, J. Evans, Y. Xu, S. He, Nat.

Nanotechnol. 2024, https://doi.org/10.1038/s41565-024-01756-5.

[26] S. W. Wang, C. Xia, X. Chen, W. Lu, M. Li, H. Wang, W. Zheng, T.

Zhang, Opt. Lett. 2007, 32, 632.

[27] Z. Yang, T. Albrow-Owen, H. Cui, J. Alexander-Webber, F. Gu, X.
Wang, T. C. Wu, M. Zhuge, C. Williams, P. Wang, A. V. Zayats, W.
Cai, L. Dai, S. Hofmann, M. Overend, L. Tong, Q. Yang, Z. Sun, T.
Hasan, Sci. Sci. 2019, 365, 1017.

[28] H. H. Yoon, H. A. Fernandez, F. Nigmatulin, W. Cai, Z. Yang, H. Cui,
F. Ahmed, X. Cui, M. G. Uddin, E. D. Minot, H. Lipsanen, K. Kim, P.
Hakonen, T. Hasan, Z. Sun, Sci. Sci. 2022, 378, 296.
J. Yang, K. Cui, X. Cai, J. Xiong, H. Zhu, S. Rao, S. Xu, Y. Huang, F.
Liu, X. Feng, W. Zhang, Laser Photonics Rev. 2022, 16, 2100663.
[30] Q. Cen, S. Pian, X. Liu, Y. Tang, X. He, Y. Ma, eLight 2023, 3, 9.
[31] Y. Fan, W. Huang, F. Zhu, X. Liu, C. Jin, C. Guo, Y. An, Y. Kivshar, C.

[29]

W. Qiu, W. Li, Nature. 2024, 630, 77.

[32] X. Du, Y. Wang, Y. Cui, G. Rao, J. Huang, X. Chen, T. Zhou, C. Wu, Z.
Yang, H. Cui, Y. Zhao, J. Xiong, Nat. Electron. 2024, https://doi.org/
10.1038/s41928-024-01242-9.
J. J. Michalsky, E. W. Kleckner, Sol. Energy. 1984, 33, 57.
J. Hernández-Andrés, J. L. Nieves, E. M. Valero, J. Romero, J. Opt.
Soc. Am. A. 2004, 21, 13.

[33]
[34]

Adv. Sci. 2024, 11, 2404448

2404448 (22 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 23 -->

www.advancedsciencenews.com

www.advancedscience.com

[35] M. A. López-Álvarez, J. Hernández-Andrés, J. Romero, Appl. Opt.

[72] Y. Zhang, S. Zhang, H. Wu, J. Wang, G. Lin, A. P. Zhang, Nat. Com-

2008, 47, 4381.

mun. 2024, 15, 3807.

[36] M. A. López-Álvarez, J. Hernández-Andrés, E. M. Valero, J. Romero,

J. Opt. Soc. Am. A. 2007, 24, 942.

[37] N. Gat, Wavelet Applications VII. 2000, 4056, 50.
[38] M. A. López-Álvarez, J. Hernández-Andrés, J. Romero, R. L. Lee,

Appl. Opt. 2005, 44, 5688.

[39] H. M. G. Stokman, T. Gevers, J. J. Koenderink, Comp. Vis. Image Un-

derst. 2000, 79, 236.

[73] A. Li, Y. Fainman, Nat. Commun. 2021, 12, 2704.
[74] H. Li, L. Bian, K. Gu, H. Fu, G. Yang, H. Zhong, J. Zhang, Adv. Opt.

Mater. 2021, 9, 2100376.

[75] M. J. Wang, Y. C. Chen, Y. P. Feng, Q. L. Qin, Y. G. Li, H. H. Qin,

Integr. Ferroelectr. 2020, 207, 166.
J. Zhang, X. Zhu, J. Bao, IEEE Sens. J. 2021, 21, 6450.

[76]
[77] C. Venettacci, A. De Iacovo, C. Giansante, L. Colace, Photon. Nanos-

[40] Y. Y. Schechner, S. K. Nayar, IEEE Transact. Pattern Analysis Mach.

truct. – Fundament. App. 2021, 43, 100861.

[41]

Intell. 2002, 24, 1334.
J. I. Park, M. H. Lee, M. D. Grossberg, S. K. Nayar, presented at 2007
IEEE 11th Int. Conf. Comp. Vision 2007.

[42] U. Kurokawa, B. I. Choi, C. C. Chang, IEEE Sens. J. 2011, 11, 1556.
[43] C. C. Chang, N. T. Lin, U. Kurokawa, B. I. Choi, Opt. Engin. 2011, 50,

114402.
J. Oliver, W. B. Lee, H. N. Lee, Opt. Express. 2013, 21, 3969.

[44]
[45] Y. August, A. Stern, Opt. Lett. 2013, 38, 4996.
[46] Z. Wang, Z. Yu, Opt. Express. 2014, 22, 25608.
[47]
[48] L. Huang, R. Luo, X. Liu, X. Hao, Light Sci Appl. 2022, 11, 61.
[49] K. Ding, M. Wang, M. Chen, X. Wang, K. Ni, Q. Zhou, B. Bai,

J. Oliver, W. Lee, S. Park, H. N. Lee, Opt. Express. 2012, 20, 2613.

[78] A. De Iacovo, C. Venettacci, C. Giansante, L. Colace, Nanoscale.

2020, 12, 10044.

[79] X. Zhu, L. Bian, H. Fu, L. Wang, B. Zou, Q. Dai, J. Zhang, H. Zhong,

Light Sci Appl. 2020, 9, 73.
J. Zhang, X. Zhu, J. Bao, Opt. Express. 2020, 28, 33656.

[80]
[81] C. Venettacci, A. De Iacovo, F. Mitri, C. Giansante, L. Colace, pre-

sented at 2021 IEEE Sensors 2021.

[82] X. Zhao, H. Hou, L. Bai, X. Zhang, Q. Lv, J. Yang, J. Liu, G. Liu, G.

Qiao, ACS Appl. Nano Mater. 2024, 7, 17029.

[83] W. Ma, Q. Xue, Y. Yang, H. Zhang, D. Zhang, X. Lan, L. Gao, J. Zhang,

J. Tang, Adv. Photon. Nexus. 2024, 3.

[84] S. Wang, X. Zhang, T. Guo, S. Cao, ACS Appl. Mater. Interf. 2024, 16,

Nanophotonics. 2024, 13, 1303.

29402.

[50] Y. Zhou, H. Sun, L. Guo, L. Min, M. Wang, L. Li, Small Methods.

2023, 7, e2300479.

[51] A. Li, C. Yao, J. Xia, H. Wang, Q. Cheng, R. Penty, Y. Fainman, S. Pan,

Light Sci Appl. 2022, 11, 174.

[52] L. Gao, Y. Qu, L. Wang, Z. Yu, Nanophotonics. 2022, 11, 2507.
[53] Q. Guan, Z. H. Lim, H. Sun, J. X. Y. Chew, G. Zhou, Sensors. (Basel).

2023, 23.

[54] B. Redding, S. F. Liew, R. Sarma, H. Cao, Nat. Photonics. 2013, 7,

746.

[55] C. Chen, H. Gu, S. Liu, Light Sci Appl. 2024, 13, 9.
[56] W. Hartmann, P. Varytis, H. Gehring, N. Walter, F. Beutel, K. Busch,

W. Pernice, Adv. Opt. Mater. 2020, 8, 1901602.

[57] X. Wang, Q. Sun, Y. Chu, G. Brambilla, P. Wang, M. Beresna, Opt.

Lett. 2023, 48, 1466.

[85] S. Wang, Y. Wang, T. Guo, S. Cao, Anal. Chem. 2024, 96, 14090.
[86] B. Craig, V. R. Shrestha, J. Meng, J. J. Cadusch, K. B. Crozier, Opt.

[87]

[88]

Lett. 2018, 43, 4481.
J. Zheng, Y. Xiao, M. Hu, Y. Zhao, H. Li, L. You, X. Feng, F. Liu, K.
Cui, Y. Huang, W. Zhang, Photon. Res. 2023, 11, 234.
J. Lee, Y. Park, H. Kim, Y. Z. Yoon, W. Ko, K. Bae, J. Y. Lee, H. Choo,
Y. G. Roh, Nanophotonics. 2022, 11, 2563.

[89] Z. Wang, S. Yi, A. Chen, M. Zhou, T. S. Luk, A. James, J. Nogan,
W. Ross, G. Joe, A. Shahsaﬁ, K. X. Wang, M. A. Kats, Z. Yu, Nat.
Commun. 2019, 10, 1020.
J. Xiong, X. Cai, K. Cui, Y. Huang, J. Yang, H. Zhu, W. Li, B. Hong, S.
Rao, Z. Zheng, S. Xu, Y. He, F. Liu, X. Feng, W. Zhang, Optica Optica.
2022, 9, 461.

[90]

[91] C. Chen, X. Li, G. Yang, X. Chen, S. Liu, Y. Guo, H. Li, Nanoscale.

[58] E. Edrei, N. Cohen, E. Gerstel, S. Gamzu-Letova, N. Mazurski, U.

2023, 15, 8854.

[59]

Levy, Sci. Adv. 2022, 8, eabn3391.
J. E. Froch, S. Colburn, A. Zhan, Z. Han, Z. Fang, A. Saxena, L.
Huang, K. F. Bohringer, A. Majumdar, ACS Photonics. 2023, 10,
986.
J. Xiang, Q. Zhou, S. Yi, Y. Qu, Phys. Rev. Appl. 2023, 19, 024022.
[60]
[61] B. Kumar, Y. Zhu, L. Dal Negro, S. A. Schulz, Opt. Mater. Express.

2024, 14, 944.

[92] B. J. Russell, J. J. Cadusch, J. Meng, D. Wen, K. B. Crozier, Opt. Lett.

2022, 47, 2490.

[93] Y. Zhu, X. Lei, K. X. Wang, Z. Yu, Photonics Res. 2019, 7, 961.
[94] D. Liu, Z. Li, Opt. Commun. 2022, 502, 127419.
[95] G. Cai, Y. Li, Y. Zhang, X. Jiang, Y. Chen, G. Qu, X. Zhang, S. Xiao, J.

Han, S. Yu, Y. Kivshar, Q. Song, Nat. Mater. 2024, 23, 71.

[96] Y. Gang, G. Yinghui, P. Mingbo, L. Xiong, L. Xiangang, Opto-Electron.

[62] S. F. Liew, B. Redding, M. A. Choma, H. D. Tagare, H. Cao, Opt. Lett.

Engin. 2022, 49, 220130.

2016, 41, 2029.

[97] P. S. Dizaji, H. Habibiyan, H. Arabalibeik, Photon. Nanostruct.-

[63] B. Redding, S. F. Liew, Y. Bromberg, R. Sarma, H. Cao, Optica Optica.

Fundament. App. 2022, 52, 101057.

2016, 3, 956.

[64] S. Zhu, P. Wu, Z. Lu, J. Dong, J. Feng, Laser Optoelectron. Prog. 2023,

60, 0912003.

[65] T. Yang, C. Xu, H. P. Ho, Y. Y. Zhu, X. H. Hong, Q. J. Wang, Y. C. Chen,
X. A. Li, X. H. Zhou, M. D. Yi, W. Huang, Opt. Lett. 2015, 40, 3217.

[66] P. Wang, R. Menon, Opt. Express. 2014, 22, 14575.
[67] S. Zheng, Y. Liu, Z. Meng, M. Qiao, Z. Tong, X. Yang, S. Han, X. Yuan,

[68]

Photonics Res. 2021, 9, B18.
J. Wang, F. Zhang, X. Zhou, X. Shen, Q. Niu, T. Yang, Opt. Express.
2024, 32, 30632.

[69] T. Yang, X. L. Huang, H. P. Ho, C. Xu, Y. Y. Zhu, M. D. Yi, X. H. Zhou,
X. A. Li, W. Huang, IEEE Photonics Technol. Lett. 2017, 29, 217.
[70] D. Tua, R. Liu, W. Yang, L. Zhou, H. Song, L. Ying, Q. Gan, Nat.

[98] H. Song, Y. Ma, Y. Han, W. Shen, W. Zhang, Y. Li, X. Liu, Y. Peng, X.

Hao, Adv. Theory Simul. 2021, 4, 2000299.
J. Meng, J. J. Cadusch, K. B. Crozier, Nano Lett. 2020, 20, 320.
[100] H. He, Y. Zhang, Y. Shao, Y. Zhang, G. Geng, J. Li, X. Li, Y. Wang, L.

[99]

Bian, J. Zhang, L. Huang, Adv. Mater. 2024, 36, 2313357.

[101] L. Zhang, C. Zhou, B. Liu, Y. Ding, H. J. Ahn, S. Chang, Y. Duan, M.

T. Rahman, T. Xia, X. J. S. A. Chen, 2024, 10, eadp5192.

[102] S. Wen, X. Xue, S. Wang, Y. Ni, L. Sun, Y. Yang, Light Sci Appl. 2024,

[103]

13, 88.
J. Yang, K. Cui, Y. Huang, W. Zhang, X. Feng, F. Liu, Laser Photonics
Rev. 2024, 18, 2400255.

[104] Y. Shao, Z. Su, H. He, X. Jing, Y. Liu, G. Geng, J. Li, Y. Wang, L. Huang,

Opt. Express. 2024, 32, 23268.

Commun. 2023, 14, 1902.

[105] H. Zhang, Q. Li, H. Zhao, B. Wang, J. Gong, L. Gao, Nanophotonics.

[71] Y. Kwak, S. M. Park, Z. Ku, A. Urbas, Y. L. Kim, Nano Lett. 2021, 21,

2024, 13, 4159.

921.

[106] L. Chen, Y. Yu, X. Zhang, Nano Lett. 2024, 24, 12634.

Adv. Sci. 2024, 11, 2404448

2404448 (23 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 24 -->

www.advancedsciencenews.com

www.advancedscience.com

[107] H. A. Lin, H. Y. Hsu, C. W. Chang, C. S. Huang, Opt. Express. 2016,

[141] Z. Zhang, Y. Li, Y. Wang, Z. Yu, X. Sun, H. K. Tsang, Laser Photonics

24, 10972.

Rev. 2021, 15, 2100039.

[108] Q. Liu, Z. Xuan, Z. Wang, X. Zhao, Z. Yin, C. Li, G. Chen, S. Wang,

[142] Y. Li, Z. Zhang, Y. Wang, Y. Yu, X. Zhou, H. K. Tsang, X. Sun, ACS

W. Lu, Opt. Lett. 2022, 47, 2923.

Photonics. 2023, 10, 1012.

[109] E. Huang, Q. Ma, Z. Liu, Sci. Rep. 2017, 7, 40693.
[110] Z. Xuan, Z. Wang, Q. Liu, S. Huang, B. Yang, L. Yang, Z. Yin, M. Xie,

C. Li, J. Yu, Adv. Opt. Mater. 2022, 10, 2200284.

[111] C. Liu, Z. Sun, Appl. Opt. 2021, 60, 4948.
[112] C. Brown, A. Goncharov, Z. S. Ballard, M. Fordham, A. Clemens, Y.

[143] M. Piels, D. Zibar, Sci. Rep. 2017, 7, 43454.
[144] W. D. Wright, F. Pitt, Proceed. Phys. Soc. 1934, 46, 459.
[145] Y. Zheng, L. Zhang, Y. Song, J. K. Zhang, Y. N. Lu, iScience. 2024, 27,

109700.

[146] T. Sarwar, C. Yaras, X. Li, Q. Qu, P. C. Ku, Nano Lett. 2022, 22,

Qiu, Y. Rivenson, A. Ozcan, ACS Nano. 2021, 15, 6305.

8174.

[113] A. Kobylinskiy, B. Laue, E. Forster, B. Hofer, Y. Shen, H. Hillmer, R.

Brunner, Appl. Opt. 2020, 59, 2443.

[114] C. Yao, M. Chen, T. Yan, L. Ming, Q. Cheng, R. Penty, Light Sci Appl.

2023, 12, 156.

[115] L. Duempelmann, B. Gallinet, L. Novotny, ACS Photonics. 2017, 4,

236.

[116] Q. Zheng, X. Nan, B. Chen, H. Wang, H. Nie, M. Gao, Z. Liu, L. Wen,

D. R. Cumming, Q. Chen, Laser Photonics Rev. 2023, 17, 2300475.

[117] S. Feng, Z. Wang, X. Cheng, X. Dun, Opt. Lett. 2023, 48, 1156.
[118] N. Sharma, G. Kumar, V. Garg, R. G. Mote, S. Gupta, Opt. Express.

[152]

[147] A. van Klinken, D. M. J. van Elst, C. Li, M. Petruzzella, K. D. Hakkel,
F. Ou, F. Pagliano, R. van Veldhoven, A. Fiore, APL Photonics. 2023,
8, 4.

[148] T. Sarwar, P. C. Ku, Micromachines. 2022, 13, 382.
[149] A. Mondal, K. Debnath, IEEE Sens. J. 2022, 22, 2630.
[150] B. Cerjan, N. J. Halas, ACS Photonics. 2018, 6, 79.
[151] K. D. Hakkel, M. Petruzzella, F. Ou, A. van Klinken, F. Pagliano, T.

Liu, R. P. J. van Veldhoven, A. Fiore, Nat. Commun. 2022, 13, 103.
J. J. Cadusch, J. Meng, D. Wen, V. R. Shrestha, K. B. Crozier, ACS
Photonics. 2022, 9, 474.

2021, 29, 26645.

[153] L. Liang, Q. Zheng, L. Wen, D. R. S. Cumming, Q. Chen, Opt. Lett.

[119] Z. Cheng, Y. Zhao, J. Zhang, H. Zhou, D. Gao, J. Dong, X. Zhang,

2021, 46, 4264.

ACS Photonics. 2021, 9, 74.

[154] Z. Han, X. Liao, Y. Zou, Y. He, J. Li, Y. Gu, D. Hu, J. Liu, L. Zuo, Y.

[120] M. Yako, Y. Yamaoka, T. Kiyohara, C. Hosokawa, A. Noda, K. Tack,
N. Spooren, T. Hirasawa, A. Ishikawa, Nat. Photonics. 2023, 17, 218.
[121] Y. Oiknine, I. August, D. G. Blumberg, A. Stern, Opt. Lett. 2017, 42,

Liu, X. Xu, ACS Nano. 2022, 16, 21036.

[155] S. Yasunaga, T. Kan, Opt. Express. 2022, 30, 20820.
[156] T. Sarwar, J. Kim, P. C. Ku, presented at CLEO: Applications and Tech-

25.

nology, 2022.

[122] C. You, X. Li, Y. Hu, N. Huang, Y. Wang, B. Wu, G. Jiang, J. Huang,
Z. Zhang, B. Chen, Y. Wu, J. Liu, X. Chen, E. Song, J. Cui, P. Zhou,
Z. Di, Z. An, G. Huang, Y. Mei, Proc Natl Acad Sci U S A. 2024, 121,
e2403950121.

[157] A. Ahamed, C. Bartolo-Perez, A. S. Mayet, S. Ghandiparsi, L.
McPhillips, S. Y. Wang, M. S. Islam, presented at High-Speed
Biomedical Imaging and Spectroscopy VII, 2022.

[158] A. Ahamed, A. Rawat, L. N. McPhillips, A. S. Mayet, M. S. Islam, ACS

[123] Y. Zhao, X. Guo, J. Xiang, Z. Zhao, Y. Zhang, X. Xiao, J. Liu, D. Chen,

Photonics. 2024, 11, 2497.

Y. Su, Optica Optica. 2024, 11, 399.

[159] B. Zheng, L. Li, J. Wang, M. Zhuge, X. Su, Y. Xu, Q. Yang, Y. Shi, X.

[124] C. Yao, K. Xu, T. Lin, J. Ma, C. Yao, P. Bao, Z. Shi, R. Penty, Q. Cheng,

Wang, Adv. Opt. Mater. 2020, 8, 2000191.

ACS Photonics. 2024, 11, 3730.

[160] X. Xu, Z. Han, Y. Zou, J. Li, Y. Gu, D. Hu, Y. He, J. Liu, D. Yu, F. Cao,

[125] B. J. Craig, J. Meng, V. R. Shrestha, J. J. Cadusch, K. B. Crozier, Sci.

H. Zeng, Adv. Mater. 2022, 34, 2108408.

[126]

Rep. 2019, 9, 13537.
J. Wen, L. Hao, C. Gao, H. Wang, K. Mo, W. Yuan, X. Chen, Y. Wang,
Y. Zhang, Y. Shao, C. Yang, W. Shen, ACS Photonics. 2022, 10, 225.

[161] C. Zuo, L. Zhang, X. Pan, H. Tian, K. Yan, Y. Cheng, Z. Jin, C. Yi,
X. Zhang, W. Q. Wu, Q. Bao, L. Han, L. Ding, Nano Res. 2023, 16,
10256.

[127] C. Kim, P. Ni, K. R. Lee, H. N. Lee, Sci. Rep. 2022, 12, 4053.
[128] X. Wang, S. Dong, S. Huang, Q. Wu, J. Fang, Z. Wang, X. Cheng, Adv.

[129]

Photonics Res. 2023, 4, 2300043.
J. J. Cadusch, J. Meng, B. Craig, K. B. Crozier, Optica Optica. 2019,
6, 1171.

[162] Z. Li, S. Trendaﬁlov, F. Zhang, M. S. Allen, J. W. Allen, S. U. Dev, W.
Pan, Y. Yu, Q. Gao, X. Yuan, I. Yang, Y. Zhu, A. Bhat, S. X. Peng, W.
Lei, H. H. Tan, C. Jagadish, L. Fu, Nano Lett. 2021, 21, 7388.
[163] Y. Fu, M. Yuan, Y. Zhao, M. Dong, Y. Guo, K. Wang, C. Jin, J. Feng, Y.

Wu, L. Jiang, Adv. Funct. Mater. 2023, 33, 2214094.

[130] C. Kim, D. Park, J. Lee, H. N. Lee, arXiv preprint arXiv:2204.02669,

[164] Y. Chang, S. Xu, B. Dong, J. Wei, X. Le, Y. Ma, G. Zhou, C. Lee, Nano

[131]

2022.
J. Zhu, J. Liu, H. Zhu, C. Zeng, M. Yang, Y. Wang, C. Cai, C. Yang, M.
Pan, H. Wu, M. Pan, N. Dai, Opt. Express. 2023, 31, 16974.

[132] Y. Ohtera, K. Shinoda, Appl. Opt. 2019, 58, 3166.
[133] G. E. Kemp, M. S. Rubery, C. D. Harris, M. J. May, K. Widmann, R.
F. Heeter, S. B. Libby, M. B. Schneider, B. E. Blue, Rev. Sci. Instrum.
2020, 91, 083507.

[134] Y. Ohtera, N. Ikeda, T. Takaya, K. Shinoda, Appl. Opt. 2020, 59, 5216.
[135] W. Zhang, H. Song, X. He, L. Huang, X. Zhang, J. Zheng, W. Shen,

[136]

X. Hao, X. Liu, Light Sci Appl. 2021, 10, 108.
J. Zhang, L. Zhang, Y. Song, Y. Zheng, IEEE Photonics Journal. 2023,
15, 2500110.

[137] W. Zhang, J. Suo, K. Dong, L. Li, X. Yuan, C. Pei, Q. Dai, Nat. Com-

mun. 2023, 14, 5043.

[138] T. Yang, M. Aizaz Ahmed, G. Zhang, Y. Shi, Y. Chen, H. Cui, Y. Sun,
H. Yu, Y. Zhang, Z. Lv, B. Hu, Z. Yang, L. Che, Opt. Express. 2024, 32.
[139] Q. Tan, P. Zeng, Z. Yang, Laser Optoelectron. Prog. 2024, 61, 0504002.
[140] P. Sun, X. Hu, S. Yuan, Y. Peng, T. Xu, H. Zhong, Nanophotonics.

Energy. 2021, 89, 106446.

[165] Y. Ni, C. Chen, S. Wen, X. Xue, L. Sun, Y. Yang, eLight. 2022, 2, 23.
[166] Y. Chang, S. Xu, B. Dong, J. Wei, X. Le, Y. Ma, G. Zhou, C. Lee, pre-
sented at 2021 21st Int. Conf. Solid-State Sensors, Actuat. Microsyst.
(Transducers) 2021.
J. Zhang, Z. Cheng, J. Dong, X. Zhang, Optica Optica. 2022, 9,
517.

[167]

[168] X. Deng, G. Li, Y. Xu, C. Chen, J. Liu, Z. Y. Li, Opt. Lasers Engin. 2024,

178, 1082444.

[169] T. Guo, Z. Lin, Z. Zhang, X. Chen, Y. Zhang, Z. Hu, R. Zhang, S. He,

[170]

Nano Lett. 2024, 24, 11156.
J. Dong, L. Tang, B. Wei, X. Bai, Q. Zang, H. Zhang, C. Liu, H. Shi,
Y. Liu, Y. Lu, Opt. Express. 2023, 31, 1615.

[171] L. Zhang, M. Zhang, T. Chen, D. Liu, S. Hong, D. Dai, Opto-Electron.

Adv. 2022, 5, 210100.

[172] M. Hasan, G. M. Hasan, H. Ghorbani, M. Rad, P. Liu, E. Bernier, T.

Hall, Opt. Express. 2024, 32, 8697.

[173] C. Yao, K. Xu, W. Zhang, M. Chen, Q. Cheng, R. Penty, Nat. Commun.

2024, 13, 3599.

2023, 14, 6376.

Adv. Sci. 2024, 11, 2404448

2404448 (24 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 25 -->

www.advancedsciencenews.com

www.advancedscience.com

[174] A. Li, Y. Wu, C. Wang, F. Bao, Z. Yang, S. Pan, Opto-Electron. Adv.

[196]

2024, 7, 240099.

[175] Z. Ding, L. Zhang, D. Liu, L. Song, D. Dai, Laser Photonics Rev. 2024,

[176]

https://doi.org/10.1002/lpor.202400671.
I. August, Y. Oiknine, M. AbuLeil, I. Abdulhalim, A. Stern, Sci. Rep.
2016, 6, 23524.

[177] Y. Oiknine, I. August, A. Stern, Opt. Express. 2016, 24, 8446.
[178] Y. Oiknine, I. August, V. Farber, D. Gedalin, A. Stern, J. Imag. 2019,

5, 3.

J. Lee, E. Georgitzikis, Y. Hermans, N. Papadopoulos, N.
Chandrasekaran, M. Jin, A. B. Siddik, F. De Roose, G. Uytterhoeven,
J. H. Kim, R. Puybaret, Y. Li, V. Pejovic, G. Karve, D. Cheyns, J. Genoe,
P. E. Malinowski, P. Heremans, K. Myny, Nat. Electron. 2023, 6,
590.

[197] Z. Yin, Q. Liu, X. Guan, M. Xie, W. Lu, S. Wang, Opt. Lett. 2023, 48,

3371.

[198] Z. Zhou, Z. Ma, M. A. Ahmed, X. Guo, L. Tong, Z. Yang, J. Phys.:

Conf. Ser. 2024, 2809, 012041.

[179] Z. Zhou, Y. Zhang, Y. Xie, T. Huang, Z. Li, P. Chen, Y. Q. Lu, S. Yu, S.

[199] K. Dong, J. Li, T. Zhang, F. Gu, Y. Cai, N. Gupta, K. Tang, A. Javey, J.

Zhang, G. Zheng, Light Sci Appl. 2024, 13, 242.

Yao, J. Wu, Opt. Express. 2023, 31, 14367.

[180] Y. Zhang, C. Fowler, J. Liang, B. Azhar, M. Y. Shalaginov, S. Deckoﬀ-
Jones, S. An, J. B. Chou, C. M. Roberts, V. Liberman, M. Kang, C.
Ríos, K. A. Richardson, C. Rivero-Baleine, T. Gu, H. Zhang, J. Hu,
Nat. Nanotech. 2021, 16, 661.

[181] Y. Wang, P. Landreman, D. Schoen, K. Okabe, A. Marshall, U. Celano,
H. P. Wong, J. Park, M. L. Brongersma, Nat. Nanotechnol. 2021, 16,
667.

[200] Y. Fu, Y. Zou, Y. Zheng, H. Huang, Opt. Express. 2019, 27, 30502.
[201] F. Zhang, H. Xu, Z. Wang, Appl. Opt. 2016, 55, 7771.
[202]

J. Verrelst, J. P. Rivera, A. Gitelson, J. Delegido, J. Moreno, G. Camps-
Valls, Int. J. App. Earth Obs. Geoinform. 2016, 52, 554.
[203] D. Maric, J. Burrows, J. Phys. Chem. 1996, 100, 8645.
[204] S. P. Boyd, L. Vandenberghe, Convex Optimization, Cambridge Uni-

versity Press, USA 2004.

[182] O. A. M. Abdelraouf, Z. Wang, H. Liu, Z. Dong, Q. Wang, M. Ye, X.

[205] M. Hanke,

in Surveys on solution methods for inverse problems,

R. Wang, Q. J. Wang, H. Liu, ACS Nano. 2022, 16, 13339.

Springer, USA 2000, 35.

[183] X. Wang, Y. Zhang, X. Ma, T. Xu, G. R. Arce, Opt. Express. 2018, 26,

[206] A. Krizhevsky, I. Sutskever, G. E. Hinton, Adv. Neural Inform. Process.

25226.

Syst. 2012.

[184] A. Jullien, R. Pascal, U. Bortolozzo, N. Forget, S. Residori, Optica.

2017, 4, 400.

[185] L. Guo, H. Sun, M. Wang, M. Wang, L. Min, F. Cao, W. Tian, L. Li,

Adv. Mater. 2022, 34, 2200221.

[186] S. Wang, K. Li, X. Han, Z. Wang, Appl. Sci. 2022, 12, 12097.
[187] W. Deng, Z. Zheng, J. Li, R. Zhou, X. Chen, D. Zhang, Y. Lu, C. Wang,
C. You, S. Li, L. Sun, Y. Wu, X. Li, B. An, Z. Liu, Q. J. Wang, X. Duan,
Y. Zhang, Nat. Commun. 2022, 13, 4627.
J. Wang, X. Hao, B. Pan, X. Huang, H. Sun, P. Pei, Opt. Lett. 2023,
48, 399.

[188]

[189] M. G. Uddin, S. Das, A. M. Shaﬁ, L. Wang, X. Cui, F. Nigmatulin, F.
Ahmed, A. C. Liapis, W. Cai, Z. Yang, H. Lipsanen, T. Hasan, H. H.
Yoon, Z. Sun, Nat. Commun. 2024, 15, 571.

[190] G. Wu, M. Abid, M. Zerara, J. Cho, M. Choi, O. C. Coileain, K. M.
Hung, C. R. Chang, I. V. Shvets, H. C. Wu, Nat. Commun. 2024, 15,
676.

[191] X. Liu, Q. Guo, H. Xu, X. Xue, H. Wang, B. Xv, Z. Tao, J. Chang,
H. Hu, Adv. Funct. Mater. 2024, 34, https://doi.org/10.1002/adfm.
202404000.
J. Wang, X. Fu, X. Chen, G. Liu, Q. Zhao, H. Xu, F. Chen, J. Xu, S. H.
Bae, J. Zhou, L. Dong, W. Bao, Z. Di, J. Miao, W. Hu, Optica. 2024,
11, 791.

[192]

[193] X. He, M. Yao, C. Qian, L. Meng, X. Liu, W. Tang, X. Shen, P. Beckett,

[194]

D. Xiao, X. Liu, R. Yin, Chin. Opt. Lett. 2024, 22, 073601.
J. Wang, B. Pan, Z. Wang, J. Zhang, Z. Zhou, L. Yao, Y. Wu, W. Ren,
J. Wang, H. Ji, J. Yu, B. Chen, Nat. Commun. 2024, 15, 1773.

[207] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N.
Gomez, Ł. Kaiser, I. Polosukhin, Adv. Neural Inform. Process. Syst.
2017.

[208] K. He, X. Zhang, S. Ren, J. Sun, presented at Proceed. IEEE Conf.

Comp. Vision Pattern Recogn. 2016.

[209] T. Zhang, Y. Fu, L. Wang, H. Huang, presented at Proceed. IEEE/CVF

Int. Conf. Comp. Vision 2019.

[210] L. Wang, T. Zhang, Y. Fu, H. Huang, IEEE Transact. Image Process.

2018, 28, 2257.

[211] Y. Xu, B. Xiong, W. Ma, Y. Liu, Prog. Quantum Electron. 2023, 89,

100469.

[212] S. Xiao, C. Hu, L. Gao, K. Yan, C. Yang, H. Li, Chinese Optics. 2022,

15, 1045.

[213] Y. Ye, J. Zhang, D. Liu, Y. Yang, Curr. Opt. Photon. 2021, 5, 562.
[214] A. Li, C. Wang, F. Bao, W. Fang, Y. Liang, R. Cheng, S. Pan, PhotoniX.

2023, 4, 29.

[215] S. Yuan, C. Ma, E. Fetaya, T. Mueller, D. Naveh, F. Zhang, F. Xia,

[216]

Science. 2023, 379, 1103.
J. Meng, S. Balendhran, Y. Sabri, S. K. Bhargava, K. B. Crozier, Mi-
crosyst. Nanoeng. 2024, 10, 74.

[217] G. R. Arce, D. J. Brady, L. Carin, H. Arguello, D. S. Kittle, IEEE Signal

Process. Mag. 2014, 31, 105.

[218] Y. Wu, I. O. Mirza, G. R. Arce, D. W. J. O. l. Prather. 2011, 36, 2692.
[219] X. Ma, X. Yuan, G. R. Arce, IEEE Transact. Comput. Imaging. 2023, 9,

869.

[220] H. Meng, Y. Gao, X. Wang, X. Li, L. Wang, X. Zhao, B. Sun, Light Sci.

[195] A. Pierre, A. Gaikwad, A. C. Arias, Nat. Photonics. 2017, 11, 193.

Appl. 2024, 13, 121.

Adv. Sci. 2024, 11, 2404448

2404448 (25 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 26 -->

www.advancedsciencenews.com

www.advancedscience.com

Qian Xue obtained his B.S. degree in Integrated Circuit Design and Integrated Systems from
Huazhong University of Science and Technology (HUST) in 2024. He is currently pursuing his Ph.D.
degree at HUST under the supervision of Associate Prof. Jianbing Zhang and Prof. Jiang Tang. His
current research interest focuses on computational spectrometers and integrated circuit design.

Jianbing Zhang obtained his Ph.D. degree in Electrical Science and Technology from Huazhong Uni-
versity of Science and Technology (HUST) in 2010 and now holds the position of Associate Professor
at HUST. His research interest focuses on computational spectrometers, spectral imaging, and opto-
electronic applications of colloidal quantum dots.

Adv. Sci. 2024, 11, 2404448

2404448 (26 of 26)

© 2024 The Author(s). Advanced Science published by Wiley-VCH GmbH

 21983844, 2024, 47, Downloaded from https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202404448 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
