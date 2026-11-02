# 16 Snapshot computational spectroscopy enabled by deep learning

- PDF: `docs/refs/papers/16_zhang_2024_snapshot_computational_spectroscopy.pdf`
- Authors: Zhang, Haomin; Li, Quan; Zhao, Huijuan; Wang, Bowen; Gong, Jiaxing; Gao, Li
- Year: 2024
- Venue: Nanophotonics
- DOI: 10.1515/nanoph-2024-0328

<!-- page: 1 -->

Nanophotonics 2024; 13(22): 4159–4168

Research Article

Haomin Zhang, Quan Li, Huijuan Zhao*, Bowen Wang, Jiaxing Gong and Li Gao*
Snapshot computational spectroscopy enabled
by deep learning

https://doi.org/10.1515/nanoph-2024-0328
Received June 20, 2024; accepted August 14, 2024;
published online August 29, 2024

spectroscopy; deep learning;
Keywords: computational
miniature spectrometer; compressive sensing; metasurface

Abstract: Spectroscopy is a technique that analyzes the
interaction between matter and light as a function of wave-
length. It is the most convenient method for obtaining quali-
tative and quantitative information about an unknown sam-
ple with reasonable accuracy. However, traditional spec-
troscopy is reliant on bulky and expensive spectrome-
ters, while emerging applications of portable, low-cost and
lightweight sensing and imaging necessitate the develop-
ment of miniaturized spectrometers. In this study, we have
developed a computational spectroscopy method that can
provide single-shot operation, sub-nanometer spectral res-
olution, and direct materials characterization. This method
is enabled by a metasurface integrated computational spec-
trometer and deep learning algorithms. The identiﬁca-
tion of critical parameters of optical cavities and chemical
solutions is demonstrated through the application of the
method, with an average spectral reconstruction accuracy
of 0.4 nm and an actual measurement error of 0.32 nm.
The mean square errors for the characterization of cavity
length and solution concentration are 0.53 % and 1.21 %,
respectively. Consequently, computational spectroscopy can
achieve the same level of spectral accuracy as traditional
spectroscopy while providing convenient, rapid material
characterization in a variety of scenarios.

*Corresponding authors: Huijuan Zhao, School of Materials Science
and Engineering, Nanjing University of Posts and Telecommunications, 9
Wenyuan Road, 210023, Nanjing, China, E-mail: iamhjzhao@njupt.edu.cn;
and Li Gao, School of Materials Science and Engineering, Nanjing Univer-
sity of Posts and Telecommunications, 9 Wenyuan Road, 210023, Nanjing,
China; and School of Science, Nanjing University of Posts and Telecommu-
nications, 9 Wenyuan Road, 210023, Nanjing, China,
E-mail: iamlgao@njupt.edu.cn. https://orcid.org/0000-0001-6362-5487
Haomin Zhang, Quan Li and Bowen Wang, School of Materials Science
and Engineering, Nanjing University of Posts and Telecommunications,
9 Wenyuan Road, 210023, Nanjing, China
Jiaxing Gong, School of Materials Science and Engineering, Nanjing
University of Posts and Telecommunications, 9 Wenyuan Road, 210023,
Nanjing, China; and School of Science, Nanjing University of Posts and
Telecommunications, 9 Wenyuan Road, 210023, Nanjing, China

1 Introduction

In numerous scientiﬁc disciplines, spectroscopic analysis
represents a fundamental and powerful tool that utilizes the
absorption, emission, or scattering properties of materials
in response to electromagnetic radiation (light) to reveal
information about their composition and structure [1], [2].
This instrumental technique plays a pivotal role in the
characterization and analysis of materials science, food sci-
ence, nanotechnology, biology and chemistry, among other
ﬁelds. For instance, the refractive index of thin ﬁlm mate-
rials can be quantiﬁed by ellipsometry, while the char-
acteristic absorption peaks of optical ﬁber materials and
their quality can be readily identiﬁed by absorption spec-
troscopy [3]. Fourier transform infrared spectrometers are
frequently employed to identify the chemical composition
and solution concentration of chemical and biological sam-
ples that are commonly encountered in the food, environ-
mental and medical industries, where characteristic absorb-
ing and extinctive spectral features are studied [4]. Surface-
enhanced Raman spectroscopy (SERS) is a highly sensitive
spectroscopic method that enhances the Raman scattering
of molecules and allows for the structural ﬁngerprinting of
low concentration analytes through the plasmon-mediated
ampliﬁcation of electric ﬁelds or chemical enhancement [5].
The extraordinary spectral resonance of plasmonics and the
dielectric metasurface can be readily investigated through
light transmission/reﬂection/scattering measurements [6].
The spectral information encodes a wealth of information
not only about the material composition, but also the critical
parameters of the photonic structure and cavity conﬁgura-
tion, among other things. Consequently, it is of paramount
importance to develop accurate and accessible spectro-
scopic techniques.

The recent rapid development and wide application
of deep learning tools has enabled the direct inverse
design and optimisation of photonic devices using a large
amount of materials (or structures) and their corresponding

Open Access. © 2024 the author(s), published by De Gruyter.

This work is licensed under the Creative Commons Attribution 4.0 International License.

<!-- page: 2 -->

4160 — H. Zhang et al.: Snapshot computational spectroscopy enabled by deep

spectral data [7], [8]. A deep learning approach can analyze
the scattering spectra of silicon nanostructures within the
diffraction-limited region and output digital information,
which breaks the limits of optical information storage and
already surpasses the blu-ray disc technology [9]. Recently,
a deep neural network has also been employed to char-
acterize the critical geometric and material parameters of
unknown plasmonic nanostructures through simple trans-
mission spectra [10], suggesting a simple and intelligent
approach to material characterization using spectroscopic
techniques.

Neverthless, high-quality spectroscopic data is typi-
cally obtained using conventional spectrometers. Conven-
tional spectrometers typically comprise monochromators
and Fourier transform spectrometers. Monochromators
typically employ prisms or gratings to divide the light source
into monochromatic light [11]. This process is conducted
sequentially, necessitating a sufficiently long optical path
to separate different wavelengths and achieve high spec-
tral resolutions. Fourier transform spectrometers use the
Michelson interferometer, which generates an interference
pattern by creating a path difference between two light
beams using movable mirrors [12]. The long optical length
and bulky dispersive elements in these conventional spec-
trometers impede the adoption of low-cost, portable, fast
and accurate spectroscopic analysis in everyday scenarios.
In contrast to conventional geometric optics, nanopho-
tonic structures can extend the length of the optical path
to millions of times larger than their physical dimen-
sions. Nanophotonic structures themselves exhibit a dis-
tinctive light–matter interaction, known as the response
function. Recently, with the assistance of appropriate com-
putational algorithms based on compressive sensing theory,
the spectral information can be accurately decoded and
reconstructed by a multitude of miniature spectrometers
[13]–[15]. The integration of photonic crystal structures or
metasurfaces with complementary metal oxide semicon-
ductor (CMOS) or charge-coupled device (CCD) sensors has
led to the development of compact and low-cost spectral
analysis tools [16], [17]. These innovations use interference
patterns generated within photonic structures to encode
and decode spectral information [15], [18]–[21]. Further-
more, computational spectrometers can reconstruct high-
resolution spectral images from low-resolution images or
sparse sampling data through deep learning, which effec-
tively compresses spectral data, removes noise, and uses
parallel computing capabilities to process large amounts
of spectral data in real-time [22]–[25]. These advances
facilitate the development of spectrometers with minimal
signal correlation, which signiﬁcantly improves the accu-
racy of spectral reconstruction and analysis. In addition to

nanophotonic integrated image sensors, research on semi-
conductor nanowires has also achieved dynamic control of
the photon response, making signiﬁcant contributions to
the miniaturization of spectroscopic instruments [26]. If the
spectroscopic data can be collected by computational spec-
trometers, structural and material analysis can be easily
decoded by deep learning algorithms, enabling a snapshot
type of portable, low-cost computational characterization
tool. Meng’s work has demonstrated that machine learning
combined with ﬁlter arrays can be applied to material clas-
siﬁcation in theoretical simulations [27].

This work presents a novel snapshot computational
spectroscopy (SCS) tool consisting of a metasurface inte-
grated computational spectrometer (MICS) and a deep neu-
ral network (DNN), which is capable of rapid material anal-
ysis. The principle of operation is illustrated in Figure 1.
The structural and material information of the sample of
interest is contained in the transmission/reﬂection spec-
tra, which are then captured by a snapshot light intensity
image taken by the metasurface integrated CCD imager. The
spectral information is then decoded by the reconstruction
algorithm and fed into a deep neural network for direct clas-
siﬁcation and regression. All computationally reconstructed
spectra achieve comparable spectral detection accuracies to
those of traditional spectrometers, while the overall size of
the computational spectroscopic tool is only approximately
100 mm × 50 mm × 50 mm, with a spectral sampling speed
of less than 1 s. This approach provides a novel theoretical
framework for the rapid and accurate prediction of material
properties, while simultaneously addressing the need for
portability, miniaturization, accuracy and speed of spectral
acquisition and analysis.

2 Methods

2.1 The design and fabrication
of metasurface filter array

The accuracy of spectral reconstruction is related to the
size and correlation of metasurface arrays as previously
discussed [28]. For better spatial resolution required in
spectral imaging, a small ﬁlter array is desirable; however,
this necessitates a low response function correlation for
accurate spectral reconstruction. Conversely, a large ﬁlter
array encodes spectra with sufficient data points, and the
reconstruction accuracy is almost unaffected by the array
correlation coefficient if the array size is greater than 7 ×
7 structures from previous investigations [28]–[30]. In our
work, in order to achieve a high level of spectral reconstruc-
tion accuracy, we selected a 10 × 10 large array structure

 21928614, 2024, 22, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2024-0328 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 3 -->

H. Zhang et al.: Snapshot computational spectroscopy enabled by deep — 4161

Figure 1: Schematics of snapshot computational spectroscopy enabled (SCS) by metasurface integrated computational spectrometer (MICS) and deep
neural network (DNN). The white light source irradiates the material to be tested to form spectral information, which is then encoded by an encoder
and recorded by CCD image sensor. The spectral information is then decoded by reconstruction algorithm, and finally fed into a DNN for direct
characterization.

as an encoder from the ﬁlter design database based on our
previous inverse design approach. Afterwards, a thin layer
of UV glue is spin coated on the surface of the CCD sensor to
bond the processed metasurface array chip (with sapphire
substrate) to the sensor surface after ultraviolet radiation.
The metasurface array chip can thus be integrated onto the
CCD sensor as illustrated in Figure 2(a) and (b).

In order to optimize the array design, the Lumerical
FDTD Solutions software was employed to obtain the ﬁlter
design database, which contains ﬁve hundred metasurfaces
with different transmittances (response functions) resulting
from different shapes, sizes, orientations and periods of the
meta-atoms. This is illustrated in Figure 2(c). This metasur-
face database is relatively small as we need to consider the
nanofacrication feasibility and effective response in the visi-
ble domain. In order to select the optimized array structure
with the least correlation in this relatively small database,
the parameterized design of the metasurface was fed into a
deep neural network (DNN) along with the corresponding
transmission spectra, as show in Figure S1(a). The loss func-
tion was deﬁned to minimize the discrepency between the
model output and target output, including a regularization
term to assess the correlation of different structural groups.
The transmission spectra of all designs are computed by for-
ward propagation through the network, and an algorithm
is used to adjust the parameters of the metasurface struc-
tures to minimize the loss function. Through this method,
we are able to select 100 ﬁlter designs with the lowest

correlation from the validation results and the ﬁnal array
exhibits an average correlation value of 0.681 which is suffi-
cient for accurate spectrum reconstruction [28]. In addition,
the actual correlation value deviates from the design a bit
due to unavoidable nanofabrication error induced spectral
response discrepancy, our simulation correlation is 0.57.

Following the selection the structural parameters, the
sapphire substrate was coated with a 100 nm thick silicon
ﬁlm through plasma-enhanced chemical vapor deposition
(PECVD), which was identical to the simulated conditions.
Each fabricated metasurface ﬁlter in the array is approx-
imately 15 μm in size, with a 2 μm spacing between each
other, resulting in a total array size of 170 μm × 170 μm.
The metasurface patterns are transferred to the silicon ﬁlm
by electron beam lithography (EBL) followed by reactive
ion etching (RIE) to obtain the ultimate metasurface ﬁlter
array chip. Subsequently, the transmission spectra of each
metasurface in the fabricated encoder chip was measured
by using MStarter ABS with a spot size of 5 μm and a wave-
length range from 400 nm to 900 nm. Figure 2(d) illustrates
the simulated and experimental response functions for six
representative metasurface structures. There is unavoid-
able spectral response discrepancy between the simula-
tion and fabrication due to unavoidable nanofabrication
errors. All the 100 transmissive response functions are con-
verted into a response matrix equation T i(𝜆), and the actual
measured array correlation is calculated and presented in
Figure 2(e).

 21928614, 2024, 22, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2024-0328 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 4 -->

21928614, 2024, 22, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2024-0328 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
4162 —
H.Zhangetal.:Snapshotcomputationalspectroscopyenabledbydeep
Figure2: Themetasurfacearraystructuresandtheirresponsefunctions.(a)PhotographofmetasurfacearraymountedonaCCDimagesensor.
(b)Animageofthe100metasurfacefilterarrayunderamicroscope.(c)Scanningelectronmicroscopeofrepresentativemetasurfaces,including
structureswithdifferentshapesofcrosses,circles,squares,andvarieddiameters,periodicities,andanglesbetweenrows.(d)Thesimulated
transmissionspectracorrespondingtothesixstructuresshowninFigurecandthetransmissionspectrameasuredbyMStarterABSmicroarea
spectrometer.(e)Thecorrelationmatrixoftheoveralltransmissionspectraofthe100metasurfacefilterarray.
2.2 Thecalibrationofcomputational
ofthesamplemayeitherabsorborscatterlight,resulting
spectrometerandspectral inauniquespectralfingerprint.Subsequently,thespectral
reconstruction information is collected by the CCD image and converted
intoanelectricalsignalforsubsequentdecodingprocessing,
In the construction of a miniaturized computational spec- followingitsentryintothemetasurfacearrayencoder.For
| trometer,   | a white LED point          | light | source | is employed | for     |                       |                   |     |          |     |
| ----------- | -------------------------- | ----- | ------ | ----------- | ------- | --------------------- | ----------------- | --- | -------- | --- |
|             |                            |       |        |             |         | calibration purposes, | the monochromator | was | employed |     |
| the purpose | of system miniaturization. |       | In     | order       | to con- |                       |                   |     |          |     |
tosequentiallyscanthewavelengthrangefrom400nmto
vertthescatteredlightfromthepointsourceintouniform,
900nmwitha0.4nmbandwidth.Ateachwavelength,the
| parallel | light, a thin convex | lens | is installed | behind | the |     |     |     |     |     |
| -------- | -------------------- | ---- | ------------ | ------ | --- | --- | --- | --- | --- | --- |
lightintensitysignalswerecollectedusingaCCDandapho-
lightsource.Thethinconvexlensiscapableofshapingthe
tometer.Theincorporationofthelightintensitysensitivity
| light into | parallel beams, | which | are necessary | for | subse- |     |     |     |     |     |
| ---------- | --------------- | ----- | ------------- | --- | ------ | --- | --- | --- | --- | --- |
𝜂 𝜆
|           |                    |       |            |     |        | ( )oftheCCDimagesensor,calculatedandincorporated |     |     |     |     |
| --------- | ------------------ | ----- | ---------- | --- | ------ | ------------------------------------------------ | --- | --- | --- | --- |
| quent CCD | signal collection. | Given | that there | is  | always | a                                                |     |     |     |     |
intothereconstructedspectrum,canresultinamorereal-
| photon | loss during the photosensing |     | process, | it  | is of the |     |     |     |     |     |
| ------ | ---------------------------- | --- | -------- | --- | --------- | --- | --- | --- | --- | --- |
isticandaccuratesignals,therebyimprovingtheaccuracyof
utmostimportancetocalibrateCCDlightintensitysensitiv-
|               |                                             |     |     |     |     | spectralreconstruction.Finally,theincidentspectrumI( |     |     |     | 𝜆   |
| ------------- | ------------------------------------------- | --- | --- | --- | --- | ---------------------------------------------------- | --- | --- | --- | --- |
| ity,denotedby | 𝜂 ( 𝜆 )priortoreconstruction.Thecalibration |     |     |     |     |                                                      |     |     |     | )   |
canbereconstructedusingthecollectedCCDimagesensor’s
ultilizesamonochromatorwithitsopticalpathillustratedin
|                                                     |     |     |     |     |     | electricalsignalsS | ,theresponsematrixequationT |     | ( 𝜆 | ),and |
| --------------------------------------------------- | --- | --- | --- | --- | --- | ------------------ | --------------------------- | --- | --- | ----- |
| FigureS2(a).Theoperationalmodemaybeeitherreflection |     |     |     |     |     |                    | i                           |     | i   |       |
𝜂 𝜆
or transmission, as illustrated in FigureS2(b) and (c). The thespectralsensitivity ( )throughthespectralreconstruc-
CCD industrial camera model we use is MV-CU120-10GM, tionformula(1),aspreviouslydescribedinnumerousworks
withasinglepixelsizeof1.85 μ m × 1.85 μ m.Theresponse [14],[16],[17],[31].Thedetailedprinciplecanbeobtainedin
| curveasshowninFigureS3.Thecompositionorstructure |     |     |     |     |     | FigureS4. |     |     |     |     |
| ------------------------------------------------ | --- | --- | --- | --- | --- | --------- | --- | --- | --- | --- |

<!-- page: 5 -->

21928614, 2024, 22, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2024-0328 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
|     |     |     |     |     |     |     |     |     |     |     |     |     | —   | 4163 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |
H.Zhangetal.:Snapshotcomputationalspectroscopyenabledbydeep
|     |     | ( ) | ( ) | ( ) |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
S =T 𝜆 ∗𝜂 𝜆 ∗I 𝜆 (1) reconstructedanarrowspectrumwithapeakshiftdiffer-
|     | i   | i   |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
enceofonly0.4nm,demonstratingthatourspectralrecon-
2.3 Thetrainingofdeepneuralnetwork structionaccuracyreached0.4nm,asshowninFigureS5.
forspectralcharacterization In order to validate the spectral reconstruction accu-
racyandresolutionforactualnanophotonicstructuresand
Furthermore,inordertoperformcomputationalcharacter- chemical solutions, a number of cases have been selected
| ization with | high accuracy |     | and efficiency, |     | a DNN | network |          |                 |     |     |       |       |           |     |
| ------------ | ------------- | --- | --------------- | --- | ----- | ------- | -------- | --------------- | --- | --- | ----- | ----- | --------- | --- |
|              |               |     |                 |     |       |         | for test | and comparison. |     | The | first | group | comprises | two |
×
was constructed. The DNN comprises of a 1 1,251 input metasurfacescomprisingcircularnanopostswithaperiod
| layer for | the reconstructed |     | spectra | from | 400 to | 900nm, | 3   |     |     |     |     |     |     |     |
| --------- | ----------------- | --- | ------- | ---- | ------ | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
of1,300nmandadiameterof700nm.Oneofthesemetasur-
| ×     |                 |        |         |     | ×   |            |     |     |     |     |     |     |     |     |
| ----- | --------------- | ------ | ------- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2,000 | fully connected | hidden | layers, | a   | 1 n | regression |     |     |     |     |     |     |     |     |
faceshasbeenspincoatedwithathinlayerofNOA63with
× m
network output layer, and a 1 classification network arefractiveindexvalueof1.56,situatedabovethemetasur-
outputlayer(wherenisthenumberoflabelsrequiredfor
face(FigureS6(a)).Thetransmissionspectraofeachsample
| the regression | network | output, | and | m   | is the number |     | of            |     |        |       |               |     |     |        |
| -------------- | ------- | ------- | --- | --- | ------------- | --- | ------------- | --- | ------ | ----- | ------------- | --- | --- | ------ |
|                |         |         |     |     |               |     | were measured |     | andare | shown | inFigure3(d). |     | The | dashed |
labelsfortheclassificationnetworkoutput).Theactivation
linerepresentsthemeasurementbytheCary5000,whilethe
| function | of the regression |     | network | is the | rectified | linear |            |            |     |                 |     |     |       |          |
| -------- | ----------------- | --- | ------- | ------ | --------- | ------ | ---------- | ---------- | --- | --------------- | --- | --- | ----- | -------- |
|          |                   |     |         |        |           |        | solid line | represents |     | the measurement |     | by  | MICS. | The sec- |
unit(ReLU),whilethatoftheclassificationnetworkisthe
ondgroupcomprisescircularnanopostmetasurfaceswith
| Softmaxfunction.TheDNNneuralnetworkarchitectureis |     |     |     |     |     |     |               |             |     |        | =   |        |          | =   |
| ------------------------------------------------- | --- | --- | --- | --- | --- | --- | ------------- | ----------- | --- | ------ | --- | ------ | -------- | --- |
|                                                   |     |     |     |     |     |     | the following | parameters: |     | Period |     | 400nm, | Diameter |     |
shown in Figure S1(b). As demonstrated in our previous 300nm,andP= 300nm,D=
200nm(FigureS6(b)).Their
research,experimentalandsimulatedspectraexhibitcom-
|     |     |     |     |     |     |     | transmission | spectra |     | are shown | in  | Figure3(e). | The | third |
| --- | --- | --- | --- | --- | --- | --- | ------------ | ------- | --- | --------- | --- | ----------- | --- | ----- |
monresonancefeatures.Anaccurateexperimentalcharac-
groupiscomposedofmethylbluesolutionswithaconcen-
terizationofthematerialpropertywasdemonstratedusing
trationdifferenceof0.01g/L(FigureS6(c)),anditstransmis-
| DNN training | on mixed | experimental |     | data | and | simulated |     |     |     |     |     |     |     |     |
| ------------ | -------- | ------------ | --- | ---- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
sionspectrumisshowninFigure3(f).Thefourthgroupis
data[10].Learningfromthis,wehaveusedonlysimulated
composedofasimplemetal-dielectric-metalmultilayerfilm
| data for | DNN training | and | the test | dataset | consists | only |     |     |     |     |     |     |     |     |
| -------- | ------------ | --- | -------- | ------- | -------- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
configuration,wherethetopmetallayerisAg,thebottom
ofexperimentaldata.Inthisway,theburdenofcollecting
layerisAu,andtheinsulatorlayerismethylmethacrylate
sufficientexperimentaldataasatrainingdatasetisgreatly
|     |     |     |     |     |     |     | (MMA). | The dielectric |     | thickness | of  | the insulator |     | layer is |
| --- | --- | --- | --- | --- | --- | --- | ------ | -------------- | --- | --------- | --- | ------------- | --- | -------- |
reduced.
280nmand340nm,respectively(FigureS6(d)).Theirtrans-
missionspectraareshowninFigure3(g).Adirectcompari-
3 Results
sonofthereconstructedandmeasuredspectrarevealsthat
|     |     |     |     |     |     |     | the computational |     | spectrometer |                 | is  | capable | of accurately |     |
| --- | --- | --- | --- | --- | --- | --- | ----------------- | --- | ------------ | --------------- | --- | ------- | ------------- | --- |
|     |     |     |     |     |     |     | reproducing       | the | spectral     | characteristics |     | of      | the measured  |     |
3.1 Thespectralreconstructionaccuracy
data.
analysis
Aquantitativeanalysiswasconductedonfouraspects
oftheabovespectra,includingthemeansquareerror(MSE),
Inordertoverifytheprecisionandaccuracyofourminia-
turized computational spectrometer, we collected spectral peakshifterror,amplitudeerrorandfullwidthathalfmax-
imum(FWHM)errorinreconstructedspectra.Theresults
| information | from each | sample | using | both | high-precision |     |     |     |     |     |     |     |     |     |
| ----------- | --------- | ------ | ----- | ---- | -------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
commercial UV–Vis–NIR spectrometer (Agilent Cary5000) presented in Figure 3(h)–(k)Figure 3(h) – (k) demonstrate
|     |     |     |     |     |     |     | that the | average | MSE | for all | spectral | reconstructions |     | was |
| --- | --- | --- | --- | --- | --- | --- | -------- | ------- | --- | ------- | -------- | --------------- | --- | --- |
andourMICSapproach.First,wevalidatedthereconstruc-
× −4,
|               |           |         |      |        |       |       | 1.28 10 | the | average | peak | shift | error | for all | recon- |
| ------------- | --------- | ------- | ---- | ------ | ----- | ----- | ------- | --- | ------- | ---- | ----- | ----- | ------- | ------ |
| tion accuracy | of simple | spectra | from | narrow | pulse | spec- |         |     |         |      |       |       |         |        |
tra in the 400nm–900nm wavelength range. The narrow structedspectrawas0.32nm,andtheaveragepeakampli-
tudeerrorwas0.6%,theFWHMerroris0.437nm.Theanal-
| pulse spectra | were | obtained | over | a wavelength |     | range | of  |     |     |     |     |     |     |     |
| ------------- | ---- | -------- | ---- | ------------ | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
450nm–850nmwitha50nmpulseintervalandaspectral ysisrevealedthatthereconstructionoffseterrorofaminia-
full width at half maximum (FWHM) of 4nm, as shown turised computational spectrometer was 0.32nm, which
inFigure3(a).Thedashedlinesrepresentthetransmission was smaller than its spectral resolution of 0.4nm. Conse-
spectra measured by the Cary5000, while the solid lines quently,thereconstructionaccuracyofMICSis0.4nm,with
|     |     |     |     |     |     |     | a reconstruction |     | accuracy | of  | 99.4%, | closely | matching | the |
| --- | --- | --- | --- | --- | --- | --- | ---------------- | --- | -------- | --- | ------ | ------- | -------- | --- |
representthetransmissionspectrareconstructedbyMICS.
An enlarged spectral peak comparison of a 650nm pulse spectra detected by traditional spectrometers. Within the
signal is shown on the right. The reconstructed spectra of current study range of 400nm–900nm, the MICS can be
incandescentandLEDlightsourceshavehighreconstruc- employed as a substitute for traditional spectrometers for
| tion accuracy, | as shown | in  | Figure3(b) |     | and (c). | We also | spectralanalysis. |     |     |     |     |     |     |     |
| -------------- | -------- | --- | ---------- | --- | -------- | ------- | ----------------- | --- | --- | --- | --- | --- | --- | --- |

<!-- page: 6 -->

4164 — H. Zhang et al.: Snapshot computational spectroscopy enabled by deep

Figure 3: Spectral reconstruction accuracy analysis. (a) The left image shows the spectra of pulse light with a full width at half maximum (FWHM) of
4 nm and intervals of 50 nm in the 400 nm–900 nm range, detected by both traditional spectrometers and miniature computational spectrometers.
The dashed lines represent the results from Agilent Cary5000, while the solid lines are the results from MICS. The right image shows the enlarged
spectral detection results for the pulse spectrum centered at 650 nm. (b) And (c) measured and reconstructed spectra of two different light sources.
(d) Transmission spectra of a metasurface before and after spin-coating of an optical adhesive NOA 63, detected by both types of spectrometers.
(e) The reflection spectra of two optical metasurfaces with different periods and diameters. (f) The transmission spectra of the methyl blue solution
concentration with a difference of 0.01 g/L. (g) The transmission spectra of metal-dielectric-metal multilayer film with different dielectric layer
thicknesses. (h)–(k) Mean squared error of spectrum, average peak shift error, average amplitude error and FWHM error in (a), (d)–(g).

3.2 Material and structural computational

characterization

The application of the SCS technique to the characterisation
of a simple optical cavity is demonstrated, based on the
highly accurate spectral information sensed by the MICS
technique. The Fabry–Pérot (FP) cavity is a common optical
cavity employed in a variety of laser, spectrometer, and opti-
cal instrument applications. An FP cavity is composed of two
parallel mirrors and an adjustable cavity length. This phe-
nomenon of wavelength-dependent interference can either
enhance or diminish the transmission spectrum, resulting
in the formation of peaks. The characterisation of the FP cav-
ity length typically relies on sophisticated tools such as scan-
ning or tunneling electron microscopes for cross-sectional
examination. The precise relationship between the cavity
length and the peak wavelength can be expressed as 2nd =
m𝜆, where n is the refractive index within the cavity, d is the
cavity thickness, m is an integer, and 𝜆 is the wavelength of
the transmitted light. If the total path length is an integer
multiple of the wavelength of the light, the reﬂected light

waves will constructively interfere, forming interference
peaks.

In accordance with the constructive interference condi-
tion, as the cavity length of the FP cavity increases, the wave-
length supporting constructive interference shifts to longer
wavelengths, as illustrated in Figure 4(b). Consequently, the
identiﬁcation of the peak positions of the transmission spec-
tra allows for the characterisation of the cavity length. As
deep neural networks (DNNs) can map the physical rela-
tionship between structure and spectra with high accuracy,
we have incorporated a DNN to analyse the reconstructed
spectra, with the aim of predicting the material type, cav-
ity length and cavity conﬁguration, among other things, in
an intelligent manner. The initial training set comprised
three-layer FP cavities simulated using Lumerical FDTD
Solutions, with varying thicknesses and materials. The train-
ing set included two metals (Au, Ag) and three dielectrics
(PMMA, MMA, Al2O3) with dielectric layer thicknesses rang-
ing from 300 nm to 900 nm, at 10 nm intervals, totalling
26,000 datasets. The degree of ﬁt between the simulated

 21928614, 2024, 22, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2024-0328 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 7 -->

H. Zhang et al.: Snapshot computational spectroscopy enabled by deep — 4165

Figure 4: The application of snapshot computational spectroscopy. (a) Schematic diagram of the Fabry–Pérot (FP) cavity. (b) Transmission spectra of
FP cavities with different dielectric cavity lengths measured by Carry5000. (c) Transmission spectra of FP cavities with different dielectric cavity lengths
measured by MICS. (d) Schematic diagram of the solution samples with different concentrations. (e) Transmission spectra of methyl blue solutions
with different concentrations measured by Carry5000. (f) Transmission spectra of methyl blue solutions with different concentrations measured by
MICS. (g) Loss curve after the DNN network training is complete. (h) Changes in the success rate of prediction for the regression and classification
networks during the hyperparameter optimization process. (i) Statistics of the mean squared error between the predictions from data obtained from
Cary5000 and MICS. (j) Confusion matrix for predicting solute types using classification networks.

and experimental spectra was found to be between 91.2 %
and 98.0 % after data normalization and preprocessing, as
illustrated in Figure S7–S9. The entire set of simulated data
was employed as the training set for the DNN network, with
the trained DNN subsequently used for the prediction of
experimental spectra.

Subsequently, 100 sets of FP cavities with different met-
als, dielectrics, and thicknesses were measured using MICS
and Cary 5000, which served as the test set for the pre-
trained DNN network to analyze its prediction success rate.
The DNN network has two outputs: one is the classiﬁca-
tion network output, which is designed to predict the type
of metal and dielectric material present in the FP cavity,
and the other is the regression network output, which is
intended to predict the thickness of the FP cavity dielectric
layer. The prediction performance for different dielectric
layer thicknesses is illustrated in Figure S10(g) and (h). The
dielectric layer of aluminum oxide exhibited the highest
MSE, with a prediction error of 0.76 nm by Cary 5000 and
0.81 nm for MICS. The lowest mean square error (MSE) was
observed for MMA, with a prediction error of 0.23 nm for
Cary 5000 and 0.25 nm for MICS, respectively. Both types of
spectrometers achieved a 100 % success rate in predicting

the type of materials, as demonstrated in Figure S10(a)–(f),
which present the confusion matrices for the predictions
made by the two spectroscopic data sets.

Another typical application example is the spectro-
scopic analysis of chemical solutions. When light passes
through a solution, a portion of the light is absorbed by
the solute present within the solution. The quantity of light
absorbed is contingent upon the nature and concentra-
tion of the solute, and this relationship is elucidated by
Beer’s Law. The law states that the absorption of light at
a speciﬁc wavelength is directly proportional to the con-
centration of the solute, with the formula A = 𝜖 × c × l,
where A is the absorbance, 𝜖 is the molar absorptivity, c
is the molar concentration of the solute, and l is the path
length of the light through the solution. Transmission spec-
tra demonstrate the intensity of light that has traversed the
solution, reﬂecting the quantity of light that has not been
absorbed. Figure 4(e) illustrates the manner in which the
transmission spectrum of a methylene blue solution varies
with concentration. Given that different solutions exhibit
varying absorption coefficients, transmission spectra can
be employed to ascertain the nature and concentration
of solutions. In the absence of knowledge regarding the

 21928614, 2024, 22, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2024-0328 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 8 -->

4166 — H. Zhang et al.: Snapshot computational spectroscopy enabled by deep

concentration of the solution, it is necessary to characterise
the solution’s properties using a range of common methods,
including spectrophotometry, titration, conductivity deter-
mination and nuclear magnetic resonance spectroscopy,
among others.

In order to illustrate the SCS technique in chemical solu-
tion characterisation, four types of solutions were selected,
each containing a different chemical: methylene blue (Bs),
rhodamine (AR), Cu2+ ions and Fe3+ ions. The concentra-
tions of Bs and AR ranged from 0.01 g/L to 1 g/L, while those
of Cu2+ and Fe3+ ranged from 1 g/L to 100 g/L, resulting in a
total of 80 datasets. All the measured experimental spectra
were used for training purposes. In order to expand the
dataset size, random errors were added for data augmen-
tation, resulting in a total of 720 datasets. Of these, 80 %
were selected for training, while the remaining 20 % were
used for testing. As the selection of hyperparameters can
directly impact the performance and efficiency of models in
deep learning and cannot be automatically updated during
training, we also incorporated hyperparameter optimisa-
tion. The hyperparameters that were optimized included
the number of neurons, the activation function, the number
of epochs, the batch size, and the number of optimization
rounds, which were set at 10. Hyperparameter optimization
can markedly enhance model performance, prevent over-
ﬁtting, accelerate training, and accommodate diverse data
characteristics.

Figure 4(i) illustrates the efficacy of the classiﬁcation
and regression networks during hyperparameter optimiza-
tion. A regression network for the FP cavity is considered
successful if the predicted thickness error is less than 1 nm
from the actual thickness error. For solutions, a success is
deﬁned when the concentration error is less than 2 %. The
DNN network loss curve is depicted in Figure 4(h). Upon
inputting the test dataset of solutions into the trained DNN
network, the prediction results for varying solution concen-
trations are presented in Figure S11(c) and (d), with an over-
all concentration mean square error of 1.8 %. The results of
solution type predictions by both the Cary 5000 and MICS
are shown in Figure S11(a) and (b), respectively, with 100 %
accuracy. The overall mean squared error (MSE) for the
FP cavities and solutions is displayed in Figure 4(j), which
demonstrates that the chemical solution characterisation
by both spectrometers exhibits negligible differences in the
predicted errors.

4 Discussion

The operational scope of
traditional spectrometers is
contingent upon the spectral range of gratings and

photodetectors, whereas computational spectrometers are
also constrained by the dynamic range of encoders and
image sensors. The operational range of the computational
spectrometer described in this article extends from 400 nm
to 900 nm, corresponding to the photosensitive range of the
CCD image sensor and the design of the metasurface array
encoder. However, this does not preclude the potential
applications of this MICS technology in the ultraviolet
and infrared bands. Furthermore, in order to expand the
application of the SCS technique in reality, it is necessary
to collect sufficient spectral data for various materials in
order to form pretrained DNN tools. This necessitates the
acquisition of a considerable quantity of experimental
spectral data and the subsequent training of DNNs.

5 Conclusion

The combination of a MICS hardware and a DNN software
tool can form a snapshot computational spectroscopic tech-
nique, which can rapidly and accurately identify a sample’s
critical properties such as the DNN network and chemi-
cal solution concentration. This represents an innovative
alternative to traditional spectrometers and provides a new
theoretical foundation for the rapid and precise charac-
terisation of materials. In the future, by optimising the
design and fabrication of encoders and photodetectors, the
sampling range of miniature computational spectrometers
can be broadened to the ultraviolet and infrared regions,
with the potential for further miniaturisation. The integra-
tion of a metasurface with two-dimensional photodetectors
enables the realization of an ultraminiature conﬁguration
with micrometer dimensions. The technology is compatible
with the CMOS technology, which facilitates the integration
of MICS within a smartphone. This integration enables the
development of truly portable SCS applications for spec-
tral detection and material characterization in a range of
biomedical, food and environmental test scenarios.

Supporting Information

Supporting information includes spectral reconstruction
algorithm, spectral detection of different substances, feasi-
bility analysis of FP cavity prediction and analysis of predic-
tion results of the DNN networks.

Research funding: The work at Nanjing University of
Posts and Telecommunications was supported by the
National Key Research and Development Program of China
(2021YFA1202904); the National Natural Science Foundation

 21928614, 2024, 22, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2024-0328 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 9 -->

H. Zhang et al.: Snapshot computational spectroscopy enabled by deep — 4167

of China (62375139, 62288102); the Project of State Key Lab-
oratory of Organic Electronics and Information Displays
(GDX2022010007); and Jiangsu Province Key R&D Program
(No. BK20232044).
Author contributions: All authors have accepted responsi-
bility for the entire content of this manuscript and approved
its submission.
Conflict of interest: Authors state no conﬂicts of interest.
Data availability: The data that support the ﬁndings of
this study are available from the authors upon reasonable
request.

References

[1] X. L. Chu, H. F. Yuan, and W. Z. Lu, “Progress and application of

spectral data pretreatment and wavelength selection methods in
NIR analytical technique,” Prog. Chem., vol. 16, no. 4, pp. 528−542,
2004.

[2] X. C. Shen, H. Liang, X. W. He, and X. S. Wang, “Recent trends and

spectroscopic methods for analysis of the protein conformation
with circular dichroism,” Chin. J. Anal. Chem., vol. 32, no. 3,
pp. 388−394, 2004.

[3] R. Rodríguez-López, N. Abundiz-Cisneros, R. Sanginés, J.
Aguila-Muñoz, and R. Machorro-Mejía, “Plasma emission
spectroscopy and optical properties of reactive-sputtered silicon
oxynitride films,” J. Phys. D: Appl. Phys., vol. 57, no. 28, 2024. https://
doi.org/10.1088/1361-6463/ad3d6a.

[4] H. Deviren and E. Çilgin, “Spectroscopic verification of biodiesel
synthesis from turpentine tree oil through two-step chemical
reactions: investigation of the use of synthesized biodiesel and
acetone as fuel additives in diesel engines,” Energy Sources, Part A,
vol. 46, no. 1, pp. 35−53, 2024..

[5] X. X. Han, R. S. Rodriguez, C. L. Haynes, Y. Ozaki, and B. Zhao,
“Surface-enhanced Raman spectroscopy,” Nat. Rev. Methods
Primers, vol. 1, no. 1, p. 87, 2022..

[6] Y. Huang, H. Xu, Y. Lu, and Y. Chen, “All-dielectric metasurface for
achieving perfect reflection at visible wavelengths,” J. Phys. Chem.
C, vol. 122, no. 5, pp. 2990−2996, 2018..

[7] Y. Li, et al., “Inverse-designed linear coherent photonic networks

for high-resolution spectral reconstruction,” ACS Photonics, vol. 10,
no. 4, pp. 1012−1018, 2023..

[8] P. R. Wiecha, A. Arbouet, C. Girard, and O. L. Muskens, “Deep

learning in nano-photonics: inverse design and beyond,” Photon.
Res., vol. 9, no. 5, p. B182, 2021. https://doi.org/10.1364/PRJ.415960.

[9] P. R. Wiecha, A. Lecestre, N. Mallet, and G. Larrieu, “Pushing the
limits of optical information storage using deep learning,” Nat.
Nanotechnol., vol. 14, no. 3, p. 237-+, 2019..

[10] Q. A. Dong, et al., “Plasmonic nanostructure characterized by

deep-neural-network-assisted spectroscopy [Invited],” Chin. Opt.
Lett., vol. 21, no. 1, pp. 1671−7694, 2023..

[11] S. Zhao, N. Liao, and B. Tan, “Overall design and data acquisition

system of miniature color measuring spectrometer,” Opt. Technol.,
vol. 36, no. 6, pp. 848−851, 2010.

[12] L. Zhang, M. Yang, Y. Zou, and C. Han, “Instrument line shape of
infrared Fourier transform spectrometer and its engineer
applications,” Opt. Precis. Eng., vol. 23, no. 12, pp. 3322−3328,
2015..

[13] W. He, et al., “Non-local meets global: an iterative paradigm for
hyperspectral image restoration,” IEEE Trans. Pattern Anal. Mach.
Intell., vol. 44, no. 4, pp. 2089−2107, 2022..

[14] Y. Jahani, et al., “Imaging-based spectrometer-less optofluidic
biosensors based on dielectric metasurfaces for detecting
extracellular vesicles,” Nat. Commun., vol. 12, no. 1, p. 3246,
2021..

[15] Z. Wang, et al., “Single-shot on-chip spectral sensors based on

photonic crystal slabs,” Nat. Commun., vol. 10, no. 1, p. 1020,
2019..

[16] L. Gao, Y. Qu, L. Wang, and Z. Yu, “Computational spectrometers

enabled by nanophotonics and deep learning,” Nanophotonics,
vol. 11, no. 11, pp. 2507−2529, 2022..

[17] Y. Zhu, X. Lei, K. X. Wang, and Z. Yu, “Compact CMOS spectral

sensor for the visible spectrum,” Photonics Res., vol. 7, no. 9,
pp. 2327−9125, 2019..

[18] S. Wen, X. Xue, S. Wang, Y. Ni, L. Sun, and Y. Yang, “Metasurface
array for single-shot spectroscopic ellipsometry,” Light: Sci. Appl.,
vol. 13, no. 1, p. 88, 2024..

[19] G. Cai, et al., “Compact angle-resolved metasurface spectrometer,”

Nat. Mater., vol. 23, no. 1, pp. 71−78, 2024..

[20] B. Cerjan and N. J. Halas, “Toward a nanophotonic nose: a

compressive sensing-enhanced, optoelectronic mid-infrared
spectrometer,” ACS Photonics, vol. 6, no. 1, pp. 79−86, 2018..
[21] Y. Xiao, et al., “Superconducting single-photon spectrometer with

[22]

3D-printed photonic-crystal filters,” ACS Photonics, vol. 9, no. 10,
pp. 3450−3456, 2022..
J. Wen, et al., “Deep learning-based miniaturized all-dielectric
ultracompact film spectrometer,” ACS Photonics, vol. 10, no. 1,
pp. 225−233, 2022..

[23] C. Brown, et al., “Neural network-based on-chip spectroscopy
using a scalable plasmonic encoder,” ACS Nano, vol. 15, no. 4,
pp. 6305−6315, 2021..

[24] Conor C. Horgan, Magnus Jensen, Anika Nagelkerke, Jean-Philippe

St-Pierre, Tom Vercauteren, Molly M. Stevens, Mads S. Bergholt,
et al., “High-Throughput Molecular Imaging via
Deep-Learning-Enabled Raman Spectroscopy,” Anal. Chem., vol. 93,
no. 48, pp. 15850−15860, 2021..

[25] Zimeng Zhang, Yingjie Liu, Zi Wang, Yao Zhang, Xiaoyuan Guo,

Shumin Xiao, Ke Xu, and Qinghai Song, “Folded Digital
Meta-Lenses for on-Chip Spectrometer,” Nano Lett., vol. 23, no. 8,
pp. 3459−3466, 2023..

[26] Z. Yang, et al., “Single-nanowire spectrometers,” Science, vol. 365,

[27]

no. 6457, p. 1017-+, 2019..
J. J. Meng, J. J. Cadusch, and K. B. Crozier, “Plasmonic mid-
infrared filter array-detector array chemical classifier based on
machine learning,” ACS Photonics, vol. 8, no. 2, pp. 648−657,
2021..

[28] W. Wang, Q. Dong, Z. Zhang, H. Cao, J. Xiang, and L. Gao, “Inverse
design of photonic crystal filters with arbitrary correlation and size
for accurate spectrum reconstruction,” Appl. Opt., vol. 62, no. 8,
pp. 1907−1914, 2023..

 21928614, 2024, 22, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2024-0328 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

<!-- page: 10 -->

4168 — H. Zhang et al.: Snapshot computational spectroscopy enabled by deep

[29] M. Zhou, et al., “Inverse design of metasurfaces based on

coupled-mode theory and adjoint optimization,” ACS Photonics,
vol. 8, no. 8, pp. 2265−2273, 2021..

[30] E. Khoram, Z. Wu, Y. Qu, M. Zhou, and Z. Yu, “Graph neural

[31] M. Yako, et al., “Video-rate hyperspectral camera based on a
CMOS-compatible random array of Fabry−Pérot filters,” Nat.
Photonics, vol. 17, no. 3, pp. 218−223, 2023..

networks for metasurface modeling,” ACS Photonics, vol. 10, no. 4,
pp. 2330−4022, 2022..

Supplementary Material: This article contains supplementary material
(https://doi.org/10.1515/nanoph-2024-0328).

 21928614, 2024, 22, Downloaded from https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2024-0328 by Huazhong University Of Science, Wiley Online Library on [19/10/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
