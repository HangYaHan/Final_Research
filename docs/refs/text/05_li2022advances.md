# 05 Advances in cost-effective integrated spectrometers

- PDF: `docs/refs/papers/05_li_2022_advances_cost_effective_integrated_spectrometers.pdf`
- Authors: Li, Ang; Yao, Chunhui; Xia, Junfei; Wang, Huijie; Cheng, Qixiang; Penty, Richard; Fainman, Yeshaiahu; Pan, Shilong
- Year: 2022
- Venue: Light: Science & Applications
- DOI: 10.1038/s41377-022-00853-1

<!-- page: 1 -->

Li et al. Light: Science & Applications
https://doi.org/10.1038/s41377-022-00853-1

 (2022) 11:174

Ofﬁcial journal of the CIOMP 2047-7538
www.nature.com/lsa

R E V I E W A R T I C L E

O p e n A c c e s s

Advances in cost-effective integrated
spectrometers

1,2, Chunhui Yao3, Junfei Xia3, Huijie Wang4, Qixiang Cheng 3✉

, Richard Penty3, Yeshaiahu Fainman5✉

Ang Li
Shilong Pan 1✉

and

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

Abstract
The proliferation of Internet-of-Things has promoted a wide variety of emerging applications that require compact,
lightweight, and low-cost optical spectrometers. While substantial progresses have been made in the miniaturization
of spectrometers, most of them are with a major focus on the technical side but tend to feature a lower technology
readiness level for manufacturability. More importantly, in spite of the advancement in miniaturized spectrometers,
their performance and the metrics of real-life applications have seldomly been connected but are highly important.
This review paper shows the market trend for chip-scale spectrometers and analyzes the key metrics that are required
to adopt miniaturized spectrometers in real-life applications. Recent progress addressing the challenges of
miniaturization of spectrometers is summarized, paying a special attention to the CMOS-compatible fabrication
platform that shows a clear pathway to massive production. Insights for ways forward are also presented.

Introduction

the most essential
Optical spectrometer is one of
in numerous ﬁelds,
including chemical
instruments
science,
engineering, materials analysis, astronomical
medical diagnosis and biological sensing1–3. Conventional
high-performance spectrometers are typically based on
bulky and costly systems with large dispersive compo-
nents, long optical path length, and movable mechanisms.
To meet the requirements of various application scenarios
where the portability, cost, robustness, and power con-
sumption are paramount metrics, such as portable or
wearable sensing devices for healthcare,
food safety
monitoring4,5, smartphone-based spectrometers, drone-
based remote sensing6 and space exploration7,8, sub-
stantial progresses have been made in miniaturizing
spectrometers while maintaining adequate performance
during the past decades. The projected market for mini-

Correspondence: Qixiang Cheng (qc223@cam.ac.uk) or
Yeshaiahu Fainman (fainman@ucsd.edu) or Shilong Pan (pans@nuaa.edu.cn)
1Key Laboratory of Radar Imaging and Microwave Photonics, Ministry of
Education, Nanjing University of Aeronautics and Astronautics, Nanjing 210016,
China
2Litin Technology, Xuzhou, Jiangsu, China
Full list of author information is available at the end of the article

and micro- spectrometers has gone up to about 900
million dollars9, which stimulates considerable research
efforts from both academia and industry. To name a few,
Fraunhofer ENAS announced its goal of batch producing
“one gram spectrometer” for smartphone integration at
the cost of around one dollar10, whilst Rockley Photonics
released a whitepaper aiming to realize high-yield man-
ufacturable on-chip spectrometers for “clinic on the wrist”
health monitoring11. Clearly, efforts are driven toward
exploring miniaturized spectrometers that are mass-
manufacturable for the consumer market.
spectrometers
the miniaturization of
inevitably leads to performance trade-offs in size, oper-
ating bandwidth, measuring speed, spectral resolution,
dynamic range (or insertion loss), etc. Thus, to achieve
commercial products, it is vital to tailor the spectrometer
design to suit speciﬁc application scenarios. By now, a
wide variety of miniaturized spectrometers have been
demonstrated,
involving diverse architectures, working
principles and material platforms, as well as varying
technology readiness levels for large-scale manufactur-
ing12–20. While some work has indeed advanced the state-
of-the-art in miniaturized spectrometers, they may suffer

In principle,

© The Author(s) 2022

Open Access This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction
in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons license, and indicate if
changes were made. The images or other third party material in this article are included in the article’s Creative Commons license, unless indicated otherwise in a credit line to the material. If
material is not included in the article’s Creative Commons license and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain
permission directly from the copyright holder. To view a copy of this license, visit http://creativecommons.org/licenses/by/4.0/.

<!-- page: 2 -->

Lietal.Light:Science&Applications         (2022) 11:174
Page2of18
insufficient
| from |     | performance |     | and low | technology |     | readi- |     |     |     |
| ---- | --- | ----------- | --- | ------- | ---------- | --- | ------ | --- | --- | --- |
Market penetration rates for compact spectrometers - 2019
| ness levels | in  | connection | with | commercialization. |     |     | For |     |     |     |
| ----------- | --- | ---------- | ---- | ------------------ | --- | --- | --- | --- | --- | --- |
Research
| instance, | ultra-compact |     | spectrometers |     | at  | the scale | of  |     |     |     |
| --------- | ------------- | --- | ------------- | --- | --- | --------- | --- | --- | --- | --- |
Optical characterization
| dozens | of microns | based | on single | compositionally |     |     | engi- |     |     |     |
| ------ | ---------- | ----- | --------- | --------------- | --- | --- | ----- | --- | --- | --- |
YRTSUDNI Pharmaceutics and biotechnology
| neered | nanowires | have | been demonstrated, |     |     | representing |     |     |     |     |
| ------ | --------- | ---- | ------------------ | --- | --- | ------------ | --- | --- | --- | --- |
Chemistry
record14,
the smallest footprint on which for sure, is Food and beverages
recognizedasamilestoneforminiaturizedspectrometers. Industry – others
| However, | a resolution |     | of 5~10nm | is  | far away | from | being |     |     |     |
| -------- | ------------ | --- | --------- | --- | -------- | ---- | ----- | --- | --- | --- |
ASD (incl. forensics)
adequate for applications like glucose monitoring, not to Geology, mining and oil and gas
| mentiongasanalysis.Moreover,suchtechnologyrequires |     |     |     |     |     |     | Environment |     |     |     |
| -------------------------------------------------- | --- | --- | --- | --- | --- | --- | ----------- | --- | --- | --- |
Agriculture
| customized | epitaxial |     | growth | and electron-beam |     |     | litho- |     |     |     |
| ---------- | --------- | --- | ------ | ----------------- | --- | --- | ------ | --- | --- | --- |
Consumer
| graphy | based | post-processing, |     | which | inevitably | results | in  |     |     |     |
| ------ | ----- | ---------------- | --- | ----- | ---------- | ------- | --- | --- | --- | --- |
Biomedical and medical POC
| low yields     | and | high cost | at current |     | technology | readiness |                    |     |            | C                                |
| -------------- | --- | --------- | ---------- | --- | ---------- | --------- | ------------------ | --- | ---------- | -------------------------------- |
|                |     |           |            |     |            |           | Other applications |     |            | Exploration of photonics markets |
| level. Similar |     | concerns  | also apply | to  | those      | designs   | based              |     |            |                                  |
|                |     |           |            |     |            |           |                    |     | Low Medium | High                             |
oncolloidalquantumdot18andperovskitequantumdot19
Fig.1Marketpenetrationratesforcompactspectrometers;
| given the | complexities |     | of their | fabrication | processes. |     |     |     |     |     |
| --------- | ------------ | --- | -------- | ----------- | ---------- | --- | --- | --- | --- | --- |
yellowandredbarsrepresenttheratesin2019and2024,
| To ensure | low | cost, | miniaturized |     | spectrometers |     | must |     |     |     |
| --------- | --- | ----- | ------------ | --- | ------------- | --- | ---- | --- | --- | --- |
respectively.Reprintedfromref.9withpermissionfromTematys
| demonstrate    | a   | path toward | high-volume       |     | manufacturing. |     |     |     |     |     |
| -------------- | --- | ----------- | ----------------- | --- | -------------- | --- | --- | --- | --- | --- |
| This generally |     | means       | lithography-based |     | fabrication    |     | and |     |     |     |
high-level integration. Being compatible with the mature materials, gases, biological tissues, food, etc. The appli-
CMOS technologies, silicon photonics provides a pro- cations of spectrometers were predominantly limited to
mising solution21. Besides, the silicon photonics platform labs, tests, and metrology, whilst they are now sharply
featuresanultra-highrefractiveindexcontrast,facilitating penetrating to consumer market in healthcare monitor-
the realization of small device footprints. These advan- ing,andfoodsafety.Thistrendislargelyattributedtothe
tagescanbefurtherextendedbyintroducingotherCMOS developmentofminiaturizedspectrometers,asevidentby
compatible materials, such as, silicon nitride for its ultra- the rapid growth of the market volume of micro- and
low propagation loss, broadband transparent spectral nano-spectrometers which arises from 655 million US
window, and insensitivity to temperature variations22. dollarsto922millioninjustthreeyearsbetween2016and
20199,25,26.
Furthermore, by means of heterogeneous integration The predicted penetration rates and market
approaches, III-V gain materials can be heterogeneously values of compact spectrometers in different applications
ormonolithicallyintegratedwithinthesamechippackage andsegmentsareshowninFig.19.Theresearchfieldhas
to implement high-performance light sources and pho- thelargestvaluein2019whereastherapidgrowthoccurs
todetectors23,24,enablingdenselyintegratedspectrometer at consumer and biomedical markets almost from 300 to
five
| on-chip | systems. |     |     |     |     |     | 400% within | years. |     |     |
| ------- | -------- | --- | --- | --- | --- | --- | ----------- | ------ | --- | --- |
Different to other review articles summarizing the Among those micro- and nano-spectrometers, chip-
general trends on miniaturized spectrometers, this paper scalespectrometersareshowntoplayadominantrolein
paysspecialattentiontotheintegratedspectrometersthat the rapid market growth in coming years, due to their
hold great promises for massive fabrication at low cost superior integrability into portable devices such as
specifies
and their application perspectives. In the fol- smartphones,wearabledevicesanddrones,which,onthe
lowingchapter,wewillfirstgiveabriefmarketanalysisof other hand, is the main driving force behind the devel-
miniaturized spectrometers and in the chapter after that, opment of compact spectrometers. A recent report
application-oriented analysis of miniaturized spectro- foresees that chip-scale spectrometers will have a dis-
meters will be provided, including bio-medical monitor- ruptive increase in market volume from less than 2
ing and industrial sensing. In chapter 4, an in-depth million US dollars in 2019 to over 1.6 billion US dollars
technological analysis of miniaturized spectrometers that in 2024, as shown in Fig. 227. The rapidly expanding
can be potentially massively manufactured will be per- market imposes strong stimulations for both academia
field.
formed. The outlook toward developing next-generation and industry players to join this Hamamatsu
integratedspectrometerwillbegiveninchapter5.Finally, launched a mini spectrometer with a size comparable to
fingertip
we draw the conclusions in chapter 6. and a weight of only 0.3g. The device works
|     |     |     |     |     |     |     | between 650nm | and 1050nm | with a spectral | resolution |
| --- | --- | --- | --- | --- | --- | --- | ------------- | ---------- | --------------- | ---------- |
Market trends of miniaturized spectrometers of about 15nm, which is suitable for food inspection,
analysis28.
Due to the unique light-matter interaction, optical light-level measurement and component
spectroscopy has proven to be an efficient technique NeoSpectra-Microdevelopedanintegratednearinfrared
to non-invasively analyze compositions of chemical spectral sensor (1250–2500nm) with 16nm resolution

<!-- page: 3 -->

Lietal.Light:Science&Applications         (2022) 11:174
Page3of18
resolution,measuringspeed,dynamicrange,orsignal-to-
Forecasts for spectrometers modules of various size
|     |     |     |     |              |           | noise | ratio, | making | it        | crucial | to customize |            | the spectro- |
| --- | --- | --- | --- | ------------ | --------- | ----- | ------ | ------ | --------- | ------- | ------------ | ---------- | ------------ |
|     |     |     |     | M IN I  an d | CHIP-SIZE |       |        |        | specified |         |              |            |              |
|     | C   |     |     | M IC R O     |           | meter | design | for    |           |         | application  | scenarios. | For          |
Exploration of photonics markets
|     |     |     |     |     |     | example, |     | in some      | cases    | such | as the       | portable | spectro-     |
| --- | --- | --- | --- | --- | --- | -------- | --- | ------------ | -------- | ---- | ------------ | -------- | ------------ |
|     |     |     |     |     |     | scopies  |     | for chemical | sensing, |      | a resolution | on       | the scale of |
)$M( euneveR
|     | MINI and |       |     |     |     |      |     |     |            |     | acceptable4, |       |         |
| --- | -------- | ----- | --- | --- | --- | ---- | --- | --- | ---------- | --- | ------------ | ----- | ------- |
|     |          | MICRO |     |     |     | 10nm | can | be  | considered |     |              | while | for the |
detectionofbiomarkers,suchasbloodglucoseorlactate,
|     |     |     |     |     |     | a           | sub-nanometer |                | resolution |       | is desired | to identify | their       |
| --- | --- | --- | --- | --- | --- | ----------- | ------------- | -------------- | ---------- | ----- | ---------- | ----------- | ----------- |
|     |     |     |     |     |     | wide        | signature     | absorption     |            | peaks | (~30nm)    | to          | ensure the  |
|     |     |     |     |     |     | measurement |               | accuracy30,31. |            |       | Therefore, | it is       | critical to |
CHIP-SIZE
establishasetofkeyfiguresandspecifytheirapplication-
|     |                    |      |     |                                 |     | oriented |             | metrics. | In this    | chapter, | we discuss    |        | the applica- |
| --- | ------------------ | ---- | --- | ------------------------------- | --- | -------- | ----------- | -------- | ---------- | -------- | ------------- | ------ | ------------ |
|     |                    | 2019 |     | 2024                            |     |          |             |          |            |          |               |        |              |
|     |                    |      |     |                                 |     | tion     | prospects   | for      | integrated |          | spectrometers |        | in different |
|     | Other applications |      |     | Biomedical and medical POC      |     |          |             |          |            |          |               |        |              |
|     | Consumer           |      |     | Agriculture                     |     | fields,  |             |          |            | figures  |               |        |              |
|     |                    |      |     |                                 |     |          | elaborating |          | their      | key      | of            | merits | in terms of  |
|     | Environment        |      |     | Geology, mining and oil and gas |     |          |             |          |            |          |               |        |              |
ASD (incl. forensics) Industry – others (automotive etc.) resolution, bandwidth, etc.
|     | Industry – food and beverages              |     |     | Industry – chemistry                |     |           |         |          |            |         |               |     |             |
| --- | ------------------------------------------ | --- | --- | ----------------------------------- | --- | --------- | ------- | -------- | ---------- | ------- | ------------- | --- | ----------- |
|     | Industry – pharmaceutics and biotechnology |     |     | Industry – optical characterization |     |           |         |          |            |         |               |     |             |
|     | Research                                   |     |     |                                     |     |           | By now, | the most | popular    |         | but demanding |     | application |
|     |                                            |     |     |                                     |     | scenarios |         | of the   | integrated | optical | spectrometers |     | include     |
Fig.2Forecastsforspectrometermodulesofvarioussizes.
|     |     |     |     |     |     | biomedical |     | sensing | for | health | monitoring |     | and disease |
| --- | --- | --- | --- | --- | --- | ---------- | --- | ------- | --- | ------ | ---------- | --- | ----------- |
Reprintedfromref.27withpermissionfromTematys
|     |     |     |     |     |     | diagnosing, |      | chemical  | sensing |            | for pollution |     | monitoring, |
| --- | --- | --- | --- | --- | --- | ----------- | ---- | --------- | ------- | ---------- | ------------- | --- | ----------- |
|     |     |     |     |     |     | gas         | leak | detection | and     | industrial | emission      |     | screening   |
that can be used in a wide variety of material sensing etc. These detections rely on different vibrational spec-
700–2500nm),
applications for both qualitative and quantitative analy- troscopies such as near-infrared (NIR,
sis29. Continuous efforts are also being poured into mid-infrared (MIR, 2500–25,000nm), and Raman spec-
(2500–200,000nm)
developinglow-costchip-scalespectrometersthatcanbe troscopy techniques to measure the
integrated into consumer electronics such as smart- relevant markers30,31, i.e., to recognize certain chemical
phones. For instance, Fraunhofer-ENAS announced its substances or functional groups based on the interaction
|     |     |     | “one | spectrometer” |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | ---- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
goal of batch producing gram for between electromagnetic radiation with vibrational
smartphone integration at a cost of around one dollar10. molecules. Among them, since the MIR technique is not
Samsung patented their smartphone-embedded IR suitable for on-chip integration due to the lack of
spectrometers and prepared to integrate them in Galaxy appropriate integration platforms (e.g., the transparency
S11forskinmoisturedetectionandCO measurement27. windowsforSiorSiNdonotcoverthebroadMIRrange),
2
In 2020, trinamiX and Viavi Solutions had announced a it is not within the scope of this paper. Here we focus on
joint force in building a near infrared spectrometer the NIR and Raman spectroscopy techniques that are
module targeting for consumer devices. Very recently, applicable for chip-size integrated spectrometers and
Rockley Photonics, a silicon photonics enterprise focus- summarize their key spectroscopic performance metrics
ing on telecommunications, released a whitepaper about required for different application scenarios.
“clinic
| highly | manufacturable |        | on-chip       | spectrometers | for |            |     |         |     |     |     |     |     |
| ------ | -------------- | ------ | ------------- | ------------- | --- | ---------- | --- | ------- | --- | --- | --- | --- | --- |
| on     | the wrist”     | health | monitoring11. |               |     | Biomedical |     | sensing |     |     |     |     |     |
All these examples herald the rapid development of The sensing of biomarkers in either exhaled breath or
chip-scale spectrometers in the future, especially for the biofluids,e.g.,blood,breath,sweat,saliva,urine,isofgreat
consumer and biomedical applications. It is foreseeable importanceforbioanalysisandbiomedicaldiagnosis32–35.
that the next-generation integrated spectrometers will be Forinstance,thedetectionoftheglucoseconcentrationin
developed on the basis of silicon photonics to enjoy blood or saliva can provide diagnostic or monitoring
massive productibility at low cost and targeted for the information for diabetes, while measuring the electrolyte
adaptability in ecosystems of intelligent devices such as level in sweat helps screen for dehydration. These bio-
smartphone and wearable devices medical measurements are commonly achieved by NIR
|     |     |     |     |     |     | spectroscopy |     | techniques. |     | Since | the absorption |     | bands in |
| --- | --- | --- | --- | --- | --- | ------------ | --- | ----------- | --- | ----- | -------------- | --- | -------- |
Application-oriented analysis of integrated NIR region are prominently generated by a large number
spectrometers
ofovertonesandcombinationsoffundamentalvibrations
Chip-size integrated spectrometers offer great potential of-CH,-NH,and-OHfunctionalgroups,theinformation
for large-scale, in-field, and real-time spectroscopic sen- of various biomarkers can therefore be elucidated
Benefitting
sing.Nevertheless,ingeneral,thefootprintreductionofa accordingly. from the maturity of spectro-
spectrometer consequentially give rise to certain perfor- meter integration platform, NIR spectroscopy with por-
mance degradation regarding its operation bandwidth, table devices has gradually become a research hotspot,

<!-- page: 4 -->

Lietal.Light:Science&Applications         (2022) 11:174
Page4of18
700–1100nm),
showing promising prospects for in-vivo biomedical wavelength-NIR (SW-NIR, representing
sensing. the two main observe windows on which current analy-
Figure 3 presents the absorption bands for typical ticalmethodsarebased.Relatively,thespectralsignatures
functional groups of biological origins in the NIR in LW-NIR are more pronounced than those in SW-NIR
range36. In theory, by identifying the spectral signatures which enable higher precision for in-vitro measurement,
at different bands, quantitative information of corre- while the absorption index in SW-NIR bands is notably
sponded chemical compounds can be retrieved, e.g., the lower, allowing a deeper penetration depth for in-vivo
overtones of -CH stretch are associated with carbohy- testing. In Fig. 4, we summarize various reported in-vivo
drates while the overtones of -NH stretch relate to NIR-spectroscopy-based glucose sensing schemes indi-
proteins. However, given that these peaks in NIR region cating their target spectral bands and required spectro-
specified
are rather broad and do overlap, spectrometer meter resolutions. It can be seen that the SW-NIR based
metrics, as well as additional calibration processes, such schemesnormallyrequire<300nmbandwidthswithsub-
as partial least squares regression (PLSR), are needed to nanometer resolutions, while LW-NIR schemes need
300–1000nmbandwidthswithresolutionsbetween2and
| extract the    | mixed bio-information |      |     | with          | reasonable |       |     |     |     |
| -------------- | --------------------- | ---- | --- | ------------- | ---------- | ----- | --- | --- | --- |
| accuracy37,38. | Specifically,         | such | NIR | spectrometers |            | 15nm. |     |     |     |
should be designed to feature high resolution in parti- Besides glucose, NIR spectroscopy has also been
cular wavelength regions where the minimum peak demonstrated to extract information about other meta-
overlaps with water or other molecules exist, as well as bolites, including lactate, urea, glutamine, Ammonia, and
etc.46–52.
high sensitivity since the measurable light (either (de) oxygenated hemoglobin Since these com-
reflected by or transmitted through living tissues) is pounds have lower concentrations in blood or cells
always rather weak. compared to glucose, current measurement approaches
first
We take the measurement of blood glucose as a aremostlybasedonin-vitrosampletesting,whichrelyon
representativeexample.Asoneoftheearliestapplications several hundreds of nanometers wide bandwidths with
of NIR spectroscopy in medical diagnosis, researchers about1nmresolutionsintheLW-NIRrange.Notethatin
haveshowngreatinterestsinnon-invasivesystemsforin- ref. 53, the detection of deoxygenated hemoglobin (Hb)
vivobloodglucosemeasurementstoalleviatethepainand oxygenated hemoglobin (HbO 2 ) applies only two wave-
methods38–45.
high cost of conventional invasive The lengths at 730nm and 850nm because the absorption
informative peaks of the glucose molecule come from spectra at these wavelengths differ significantly between
the vibrations between -OH and -CH in either long Hb and HbO , and the ratio is then calculated to deter-
2
wavelength-NIR (LW-NIR, 1300–2500nm) or short mine the concentrations. However, this measurement is
|     |                       |      | Second overtone region |       |               |                       |              | Combination band region |             |
| --- | --------------------- | ---- | ---------------------- | ----- | ------------- | --------------------- | ------------ | ----------------------- | ----------- |
|     | Third overtone region |      |                        |       |               | First overtone region |              |                         |             |
|     | H2O                   | H2O  |                        |       | H2O           |                       | H2O          |                         |             |
|     | ROH                   | ROH  |                        |       | ROH           |                       | RCO2H RCO2R’ | ROH                     |             |
|     | ArOH RNH2             | ArOH | RNH2                   |       | ArOHCONH2RNH2 |                       | POH          |                         | RNH2        |
|     | ArCH RNHR’ ArCH       |      | ArCH                   |       | CONHR         | ArCH                  | SH CONH2     | CONH2(H)                |             |
|     | CH                    | CH   |                        | CH    | CH            |                       | CH           |                         | CHO CH      |
|     | CH2                   | CH2  |                        | CH2   | CH2           | CH2                   |              |                         | CC CH2      |
|     | CH3 CH3               |      | CH3                    |       | CH3           | CH3                   |              |                         | CH3         |
|     | 700 900               |      | 1,100                  | 1,300 | 1,500         | 1,700                 | 1,900        | 2,100                   | 2,300 2,500 |
Wavelength (nm)
Fig.3ApproximatepositionsofthevibrationalmodeassignmentsofexemplaryfunctionalgroupsintheNIRband.Reprintedfromref.35
withpermissionfromMetrohm

<!-- page: 5 -->

Li et al. Light: Science & Applications

 (2022) 11:174

Page 5 of 18

ref. 53

100

10

)

m
n
(
n
o
i
t
u
o
s
e
R

l

1

ref. 45

ref. 31

ref. 43

ref. 48

ref. 42

ref. 44

ref. 40

ref. 47

ref. 41

ref. 39

In vivo

In vitro

Glucose
Lactate
Urea
Glutamine
Ammonia
Hb/HbO2

ref. 51
ref. 46

ref. 50

ref. 40

0.1

700

900

1100

1300

1500

1700

1900

2100

2300

2500

Spectral range (nm)

Fig. 4 Summary of the spectrometer speciﬁcations for the detections of various biomarkers based on published demonstrations. Solid and
dashed lines correspond to in-vivo and in-vitro testing, respectively

not accurate on the patients with abnormal hemoglobin
structure, abnormal hemoglobin levels.

The above performance requirements can already be
met by some commercialized mini spectrometers but
are still quite challenging for chip-scale integrated
spectrometers. To realize wearable non-invasive devices
for in-vivo biomedical sensing, further evolvements in
both instrumentation and spectral analysis algorithms
are desired.

Industrial chemical detection

Besides biomedical applications, optical spectroscopic
sensing has also been proven as a versatile and powerful
tool for high-efﬁciency industrial chemical detection of
various substances. Among them, NIR and Raman spec-
troscopy are widely adopted and are regarded as a couple
of complementary techniques51. For instance, the strong
infrared absorption of water
severely
interferes the spectroscopic detection and limits the scope
of applications whilst Raman spectroscopy is insensitive
to water. Therefore, for chip-scale spectrometer, NIR and
Raman (800~2500 nm) and their combination spectro-
scopies are well competent
realizing the high-
efﬁciency chemical detection in a great variety of com-
plicated industrial scenarios54–59.

(H2O) always

for

Figure 5 indicates the spectrometer speciﬁcations for
industrial chemical detection of solids, liquids and gases
based on the NIR and Raman spectroscopy, respectively.
The spectroscopic sensing has been utilized to identify
and quantify diverse solid, liquid and gas substances for
pharmaceutical, agriculture, food, fuel, water pollution
and atmospheric monitoring. Most of the scenarios apply

spectrometers with a resolution in a range from 0.1 nm to
10 nm. However, the resolution required for gas detection
(pm-level) is almost three orders of magnitude higher
than that for solids and liquids (nm-level). Since mole-
cules in the gaseous state rotate freely, the ﬁne rotational
structures can be observed in the form of ﬁne absorption
peaks, especially occurring in the simple molecules (a
group of atoms held together by covalent bonds)60. So far,
the gas detection has been widely demanded by industrial
applications, including monitoring the hazardous gases
for production safety management, detecting the emission
of greenhouse gases and volatile organic compounds
(VOCs) for environmental protection61. It can be con-
cluded that for industrial applications except agriculture
and food analysis, it is always desirable for the spectro-
meters to have very high resolution (<1 nm) with a
bandwidth over 100 nm, which, as mentioned above,
remains a great challenge for integrated spectrometers at
this moment.

To summarize, the key spectroscopic requirements for
both biomedical and industrial chemical sensing applica-
tions are listed in Table 1, representing the goals that
chip-size integrated spectrometers need to attain. In the
following chapters, a variety of integrated spectrometer
technologies with diverse operating principles and archi-
tectures are discussed,
including the state-of-the-art
demonstrations and promising development directions.

Technological analysis of integrated
spectrometers

From the perspective of fundamental technology route,
the optical spectrometers can be roughly classiﬁed into two

<!-- page: 6 -->

Lietal.Light:Science&Applications         (2022) 11:174
Page6of18
10
|     |     | Pharmaceutical       |     | NIR   |     |     | ref. 56 |     |     |     |     |
| --- | --- | -------------------- | --- | ----- | --- | --- | ------- | --- | --- | --- | --- |
|     |     | Agriculture and food |     | Raman |     |     |         |     |     |     |     |
Fuel
Solid
|     |     | Water pollution        |     | Liquid |     |     |     |     |     |     |     |
| --- | --- | ---------------------- | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
|     |     | Atmospheric monitoring |     | Gas    |     |     |     |     |     |     |     |
1
|     | )mn( noituloseR |     | ref. 54 |     |     |     |     |     |     |     |     |
| --- | --------------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
ref. 55
|     |     | ref. 57 |     |     | ref. 57 |     |     |     |     |     |     |
| --- | --- | ------- | --- | --- | ------- | --- | --- | --- | --- | --- | --- |
0.1
ref. 58
ref. 59
0.01
|     |     | 700 900 | 1100 1300 | 1500 | 1700 | 1900 | 2100 | 2300 |     | 2500 |     |
| --- | --- | ------- | --------- | ---- | ---- | ---- | ---- | ---- | --- | ---- | --- |
Spectral range (nm)
Fig.5Summaryofthespectrometerspecificationsforindustrialapplicationsbasedonpublisheddemonstrations.Solidanddashline
representNIRandRamanspectroscopy,respectively
filters
Table 1 Key performance metricsrequired for different implemented by using an array of narrowband or a
spectral applications singletunablenarrowbandfilter,whosespectralresponses
determinethespectralcontentsarrivingatthedetector,as
| Applicationscenarios |     |     | Bandwidth | Resolution |     |     |     |     |     |     |     |
| -------------------- | --- | --- | --------- | ---------- | --- | --- | --- | --- | --- | --- | --- |
showninFig.6a,b.Incontrast,WMspectrometersdonot
requiretosplitthespectralcontentsofthespectrum,they
| Biomedical | Glucose |     | 150nm | 14.4nm |           |              |            |            |          |          |             |
| ---------- | ------- | --- | ----- | ------ | --------- | ------------ | ---------- | ---------- | -------- | -------- | ----------- |
|            |         |     |       |        | typically | pro-modulate |            | the entire | spectrum |          | and recon-  |
|            | Lactate |     | 70nm  | 3.8nm  |           |              |            |            |          |          |             |
|            |         |     |       |        | struct it | by signal    | processing |            | using    | specific | algorithms. |
Urea 125nm 1nm Dependent on the modulation principle, they can be fur-
Glutamine 297nm 2nm ther divided into FourierTransform Spectrometers (FTS),
orComputationalSpectrometers(CS)asshowninFig.6c,
|     | Ammonia |     | 297nm | 2nm |     |     |     |     |     |     |     |
| --- | ------- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
figures,
|            |                |     |      |     | d. Note | that, | in the | only | the | core | parts of the |
| ---------- | -------------- | --- | ---- | --- | ------- | ----- | ------ | ---- | --- | ---- | ------------ |
| Industrial | Pharmaceutical |     | 50nm | 1nm |         |       |        |      |     |      |              |
integratedspectrometersareillustrated,whichrefertothe
chemical
Agriculture&food 780nm 0.45nm integrated optical elements that are required to perfor-
Fuel 150nm 0.25nm mance the spectrum reconstruction and are typically
|     |                |     |       |        | unique       | for different | type       | of spectrometers. |          | While    | a com-        |
| --- | -------------- | --- | ----- | ------ | ------------ | ------------- | ---------- | ----------------- | -------- | -------- | ------------- |
|     | Waterpollution |     | 130nm | 0.1nm  |              |               |            |                   |          |          |               |
|     |                |     |       |        | plete system | of            | integrated | spectrometer      |          | contains | other         |
|     | Atmospheric    |     | 90nm  | 1.67pm |              |               |            |                   |          |          |               |
|     |                |     |       |        | necessary    | auxiliary     | elements   | or                | devices, | such     | as optical I/ |
monitoring
|     |     |     |     |     | Os which   | couple  | light                | in and    | out of | the     | chip, photo- |
| --- | --- | --- | --- | --- | ---------- | ------- | -------------------- | --------- | ------ | ------- | ------------ |
|     |     |     |     |     | detectors  | (either | on- of               | off-chip) | that   | convert | light to     |
|     |     |     |     |     | electrical | signal  | for post-processing, |           |        | driving | electronics, |
groups: wavelength de-multiplexing based (WdM) and tuning elements and temperature controller.
| wavelength | multiplexing | (WM) | based. As suggested | by  |     |     |     |     |     |     |     |
| ---------- | ------------ | ---- | ------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
their names, the WdM spectrometers need to de-multi- WdM spectrometers
signals’
plex, or in other words, split the incident spectra, Beingthemoststraightforwardspectroscopicapproach,
eitherspatiallyortemporally,andmeasuretheintensityof integrated WdM spectrometers don’t require complex
individual channel. On-chip WdM spectrometers are computational sources, thus have attracted numerous
typically implemented by dispersive structures, in which research attention to be demonstrated on silicon photo-
different wavelengths exhibit different propagation prop- nics platform. Till now, gratings are the most widely
erties and consequently arrive at detectors distributed at adopted elements for dispersive structures based WdM
different spatial locations or reach a single detector at spectrometers. The fundamental principle is to create
different time. Alternatively, WdM spectrometers can be multi-pathinterferenceeffectsbetweentheincidentsignal

<!-- page: 7 -->

Li et al. Light: Science & Applications

 (2022) 11:174

Page 7 of 18

a

c

Input

b

Input

Waveguide dispersion

Filter array

Tunable filter

Detector array

or

Tunable optical
path difference

Input

Detector

Detector array

Detector

d

Input

Broadband
filter array

or

Detector array

Broadband
detector array

Fig. 6 Working principles of on-chip spectrometers. Schematic illustration of the underlying principles for different on-chip integrated
spectrometers, including WdM spectrometers based on (a) dispersive structure, (b) arrayed or tunable narrowband ﬁlters, and WM spectrometers
based on (c) Fourier-transform spectrometers formed by tunable Mach–Zehnder interferometers, and (d) broadband ﬁlter or detector arrays with
distinctive spectral responses for computational spectrum reconstruction, respectively

and make different wavelengths arrive at different loca-
tions. Depending on how the multi-path interference is
created, gratings based spectrometers can be further
divided into planar concave grating (PCG) and arrayed
waveguide grating (AWG).

PCG is the planar version of the classic diffraction
grating spectrometer (such as Optical Spectrum Analy-
zer used in daily lab). The light enters from an input
aperture into the free propagation region (a slab wave-
guide section) after which it diffracts and hits the curved
grating on the other end, which reﬂects as well as focuses
different wavelengths at different output apertures
located along a so-called Rowland circle as shown in
Fig. 7a, b. The spectral resolution is linearly dependent
on the pitch of the output aperture (spacing between two
output waveguides) and inversely proportional to the
Rowland radius that determines the device footprint as
well as the group index of the material. Therefore,
demonstrating PCG on silicon photonics can offer sig-
niﬁcant reduction in footprint thanks to the high ﬁeld
conﬁnement in the waveguide core that leads to a small
output pitch and the strong modal dispersion the gen-
erates a large group index. The ﬁrst experimental
demonstration on silicon photonics was in 2007 con-
sisting of 4 channels with 20 nm channel spacing (i.e.,
spectral resolution) and a footprint of only 250 μm ×
180 μm62. The main research focus since then have been
given to improve the spectrometer’s performance by
including using Bragg reﬂec-
optimizing the gratings,
tors63,64 or photonics crystal reﬂectors65, coating grating
with silver ﬁlms66, Retro-reﬂecting V-shaped facets67.
etc., as plotted in Fig. 7c–e.

In contrast with PCGs that use a slab waveguide section
for the multi-path interference to take place, AWGs use
an array of waveguides with varying lengths to create the
multi-interference effect as shown in Fig. 6a. Light enters
from an input waveguide into a free space region and gets
distributed among the imbalanced arrayed waveguides
through in-plane diffraction. The phase shifts contributed
by the arrayed waveguides are wavelength dependent,
consequently, the light coming out of the arrayed wave-
guides interfere in another free space region, such that
different wavelengths arrive at different output apertures.
The length difference between the waveguide arms (delay
length) relates directly to the Free Spectral Range (FSR) or
the operation bandwidth of the AWG, while at a given
FSR, the spectral resolution can be simply improved by
increasing the number of waveguides. The beneﬁt of
using silicon photonics as the platform for AWG lies in
the high conﬁnement of light in the waveguide core,
allowing tight bend radius and narrow waveguide spacing.
the ﬁrst AWG on silicon photonics was
In 1997,
demonstrated consisting of 4 channels spaced at 1.9 nm
with a footprint of 2.7 cm × 2.7 cm40. Compared with
PCG, AWG is relatively simpler in design and resolution
it has larger footprint as it
improvement. However,
incorporates two free propagation regions and an array of
long waveguides. AWG is also more vulnerable to fabri-
cation variations that
induce phase errors along the
arrayed waveguides, this is why AWG typically exhibit
stronger channel crosstalk than PCG. Various innova-
tions have been created to combat those problems. For
instance, the footprint reduction can be achieved by
replacing the free propagation regions with multi-mode

<!-- page: 8 -->

Lietal.Light:Science&Applications         (2022) 11:174
Page8of18
| a   |     |     |         |     |     | b                  |     |     | c   |     |     |
| --- | --- | --- | ------- | --- | --- | ------------------ | --- | --- | --- | --- | --- |
|     |     |     | (cid:2) |     |     | Reference photonic |     |     |     |     |     |
|     |     |     | 2       |     |     | wire               |     |     |     |     |     |
(cid:2)
| Reflectors |     |     |     | 1   | In  |     |     |     |     |     |     |
| ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Free propagation
region
2 μm wide
shallowly etched
waveguides
500 nm wide
photonic wires
|     | Grating circle |     |       | Rowland circle |     |     |     |       |     | 500 μm |                |
| --- | -------------- | --- | ----- | -------------- | --- | --- | --- | ----- | --- | ------ | -------------- |
|     |                |     |       |                |     |     |     | 50 μm |     | 10 μm  |                |
| d   |                |     |       |                |     |     | e   |       |     |        |                |
|     |                |     | Input | Air trench     |     |     |     |       |     |        | Coupling taper |
Output
| PC reflector |     |     |     |     |     | Si  |                |     |          | Reference WG |     |
| ------------ | --- | --- | --- | --- | --- | --- | -------------- | --- | -------- | ------------ | --- |
|              |     |     |     |     |     |     | Coupling taper |     | Input WG |              |     |
Ag
|        |     | C o  | l li m ating |        | d    | (cid:3) i | S iO 2 |     |     |     |     |
| ------ | --- | ---- | ------------ | ------ | ---- | --------- | ------ | --- | --- | --- | --- |
|        |     | m ir | r o r        | 600 nm | 2r a | (cid:3) o |        |     |     |     |     |
| 100 μm |     |      |              |        |      |           | S i3 N |     |     |     |     |
4
SiO2
|      | SiO2Si | R e si st | R e s i | st   |     |      | Si  |     |     |                           |                |
| ---- | ------ | --------- | ------- | ---- | --- | ---- | --- | --- | --- | ------------------------- | -------------- |
| SiO2 |        | S iO      | S i O   | SiO2 |     | SiO2 |     |     |     | Output WG                 |                |
| Si   |        | Si 2      | Si      | 2 Si |     | Si   |     |     |     | Photolithography boundary | Coupling taper |
FPR
| -I- |     | -II- |     | -III- | -IV- | -V- |     |     |     |     |     |
| --- | --- | ---- | --- | ----- | ---- | --- | --- | --- | --- | --- | --- |
Fig.7PCGbasedspectrometersonsiliconphotonicsplatform.aSchematicillustrationofaPCGspectrometer.bSEMimageofasiliconPCG
spectrometer62.c–ePCGspectrometerswithBraggreflectors63,photonicscrystalreflector65,andcoatinggratingwithsilverfilms66,respectively.
bReprintedfromref.62withpermissionsfromIEEEPublishing.cReprintedwithpermissionfromref.63.Copyright2014AmericanChemicalSociety.
dReprintedfromref.65withpermissionfromIOPPublishing.eReprintedfromref.66withpermissionfromIEEEPublishing
interferometers(Fig.8a)68andconnectingtheendsofthe Mach–Zehnder-Interferometers (MZIs) with varying
arrayed waveguides to reflectors (Fig. 8b)69,70, while the armlength differences, spectrometers with spectral reso-
crosstalk can be suppressed by using advanced free pro- lutions from 0.13nm to 20nm can be easily synthe-
pagationregionsaswellaswiderwaveguides,asshownin sized73–75, as shown in Fig. 9a. By further optimizing the
Fig.8c,d71,72.Thistypeofintegratedspectrometersusing
|     |     |     |     |     |     |     | couplers | in MZI, | the spectrum | of each | channel of the |
| --- | --- | --- | --- | --- | --- | --- | -------- | ------- | ------------ | ------- | -------------- |
PCG or AWG can perform single-shot measurement as spectrometer can be tailored to flat-top instead of being
no tunning elements are present, thus the measurement Gaussian or Lorentzian shaped as those of dispersive
speedcanbefast.Thesystem’sdaynamicrangeisdirectly gratingsbasedspectrometers74,whichisplottedinFig.9b.
relatedwithitsoperationbandwidthandresolution,asfor MZI is a non-resonant filter which intrinsically occupies
filters
broader bandwidth and higher resolution, the incident large area, while using resonant such as ring reso-
light needs to be split into more ports, resulting in lower nators,Fabry-Perotetalons,photonicscrystalcavitiesand
detected power at the detectors. The main limitation lies Bragg gratings can significantly reduce the linewidth as
footprint76–78.
in the relatively short propagation path compared with well as the Fig. 9c shows a compact spec-
bulky system, which is the key factor toward high reso- trometer consisting of 84 micro-donut resonators that
lution, as longer waveguide length will inevitably bring could produce 0.6nm resolution within 50nm operation
200μm×
morepropagationlossandphaseerrorsduetofabrication bandwidth and only occupies a footprint of
imperfections, which in turn sacrifice the system’s 50μm79. 4 cascaded contra-coupled Bragg gratings can
dynamic range and reliability. As a consequence, the alsoachievesimilarspectralresponsescomparedwiththe
resolution of this type of integrated spectrometers is spectrometerconsistingofover10cascadedMZIsbuthas
smaller80,
typically limited to a few nm. a footprint that is one order of magnitude as
filters
Besides dispersive gratings, narrowband can also shown in Fig. 9d. Spectrometers based on narrowband
be developed toward WdM spectrometers. The most filters array have the advantages of single-shot measure-
|     |     |     | filters |     |     |     |     |     |     |     | flexibility |
| --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | ----------- |
important advantage of based spectrometer over ment (fast measurement speed) as well as to
dispersive gratings based spectrometer is the flexibility in tailor the resolution and bandwidth. Particularly for
tailoringthespectralresponse.Forinstance,bycascading resonant filters, it can be easily achieved ~10pm

<!-- page: 9 -->

Lietal.Light:Science&Applications         (2022) 11:174
Page9of18
| a   |     |     |     |     |     |     | b     |                      |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | -------------------- | --- | --- | --- | --- |
|     |     |     |     | e d |     |     | Input | 340 nm-thick Si area |     |     |     |     |
A r r a y des
|     |     |       |     | a v e g u i |     |     |     |     |     |     |     | a   |
| --- | --- | ----- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |       |     | w           | L   |     |     |     |     |     |     |     |
|     |     | LMM I |     | 1 2         | L 1 |     |     |     |     |     |     |     |
|     |     |       |     | j 3 4       | 2   |     |     |     |     |     |     |     |
n p u t
|     | p u t      | I 4 |   M M I |          |                 |     |        | Si Slab WG             |     |                      |     | Transition |
| --- | ---------- | --- | ------- | -------- | --------------- | --- | ------ | ---------------------- | --- | -------------------- | --- | ---------- |
| I   | n u i de s | 4 × |         |          |                 |     |        |                        |     |                      |     |            |
| w a | v e g W    | MMI |         |          | 1234 ye d       |     |        |                        |     |                      |     | unit       |
|     |            |     | L3      |          | j A r r a id es |     |        |                        |     |                      |     |            |
| 1   |            | L 4 |         | u t      | a v e g u       |     |        |                        |     |                      |     | MMI unit b |
| 2   | i          |     | O       | u t p MI | w               |     |        |                        |     |                      |     |            |
| 3 4 |            |     | 4×      | 4  M     |                 |     |        |                        |     |                      |     |            |
|     | y z        |     |         |          |                 |     |        | Transition area        |     |                      |     |            |
|     | x k        | W   | M I     | LMMI     |                 |     | Output |                        |     |                      |     |            |
|     |            |     | M       |          |                 |     |        | Loop-mirror reflectors |     |                      |     |            |
|     | 1          |     |         |          |                 |     |        |                        |     | 220 nm-thick Si area |     |            |
2
3 tp u t ides
4 O u g u
w av e
| c   |          |     |     |     |     | d   |     |        |     |                  |        |     |
| --- | -------- | --- | --- | --- | --- | --- | --- | ------ | --- | ---------------- | ------ | --- |
|     | Array of |     |     |     |     |     |     | 300 μm |     | sedigevaw tuptuO | 305 μm |     |
waveguides
|     |     |     |     |     |     |     | mμ 503 | Refocusing |     | Refocusing |     |     |
| --- | --- | --- | --- | --- | --- | --- | ------ | ---------- | --- | ---------- | --- | --- |
mμ 062
Gap
|     | Heating |     |     |     |     | 0.35 μm |     |     |     |     |     |     |
| --- | ------- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- |
OUTPUT
|     | system |     |     |     |     |     |     |     |     | Output star-coupler |     |     |
| --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | ------------------- | --- | --- |
Output star-coupler
Arrayed waveguide
sediugevaw tupnI
Diffraction
|     |     |     |     |     |     |     |     |     |     | sediugevaw |     | Diffraction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------- | --- | ----------- |
Waveguide
|     |     |     |     |     |     | width 0.8 μm |     |     | tupnI |     |     |     |
| --- | --- | --- | --- | --- | --- | ------------ | --- | --- | ----- | --- | --- | --- |
INPUT
Input star-coupler
|     |        |     | Whiskered     |     |     |     |     |     |     |     |     | Input star-coupler |
| --- | ------ | --- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | ------------------ |
|     | 200 μm |     | star couplers |     |     |     |     |     |     |     |     |                    |
Fig.8AWGbasedspectrometersonsiliconphotonicsplatform.aAWGwithMMIsforcompactfootprint68.bAWGwithreflectorstoreducehalf
ofthesize70.c,dAWGswithadvancedstarcouplersandwidewaveguidestoreducechannelcross-talk71,72.aAdaptedfromref.68withpermission
fromIEEEPublishing.bReprintedfromref.70withpermissionfromIEEEPublishing.cReprintedfromref.71withpermissionfromIEEEPublishing.
dReprintedfromref.72withpermissionfromIEEEPublishing
resolution. But at the same time, they are vulnerable to bandwidth with only 9 channels as shown in Fig. 9e,
fabrication variation that changes the operation wave- whichissignificantlyreducedcomparedtoaconventional
length as well as ambient environment fluctuations that AWG that would require 254 channels81.
| can induce | instability |     | of the | operation | wavelength. | Also, |     |     |     |     |     |     |
| ---------- | ----------- | --- | ------ | --------- | ----------- | ----- | --- | --- | --- | --- | --- | --- |
they have similar problem with PCG or AWG based WM based spectrometers
spectrometers that the dynamic range is directly related The fundamental principle of WdM spectrometers
with operation bandwidth and resolution. requires the spectrum to be split into multiple channels,
Another unique advantage of narrowband filter based which limits the power at each detector and the dynamic
spectrometercomparedwithdispersivegratingsliesinthe range of the spectrometer. In contrast, WM spectro-
tunability of its operation wavelength, particularly for meters pre-process the entire spectrum of the incident
filters,
resonant which makes scanning spectrometer that signal by certain type of modulation and reconstruct the
uses a single filter with ultra-compact footprint and large spectrum using proper algorithms to post-process the
dynamic range possible. However, for filters with very modulated spectrum. Based on the specific modulation,
narrow linewidth (high spectral resolution), tuning the WM based spectrometers can be categorized as Fourier
wavelength for a broad optical range will require a sig- transform spectrometers (FTSs) and Computational
nificantamountofpowerconsumptionandtherangewill
|           |            |     |          |          |                   |     | spectrometers |     | (CSs). |     |     |     |
| --------- | ---------- | --- | -------- | -------- | ----------------- | --- | ------------- | --- | ------ | --- | --- | --- |
| typically | be limited | by  | its free | spectral | range. Therefore, |     |               |     |        |     |     |     |
the trend of combining dispersive gratings and narrow- Fourier transform spectrometers
bandfiltersforspectrometerswithbothbroadbandwidth,
|     |     |     |     |     |     |     |     | FTSs modulate | the incident | light | via | tuning the optical |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------- | ------------ | ----- | --- | ------------------ |
high spectral resolution and small channel count is aris- path difference (OPD) to obtain the interferograms and
ing. The dispersive gratings are intended to have low- then convert them back to the wavelength domain by
resolution and split the spectrum into multiple channels performingFouriertransforminthepost-processingstage,
with large bandwidth, while a narrowband filter finely as shown in Fig. 10a82. Compared with WdM spectro-
scan each entire channel by tuning its center wavelength. meters that commonly measure different spectral compo-
Recently,thecombinationofaAWGandringresonators nents separately in the temporal or spatial domain, the
was demonstrated for 0.1nm resolution and 25.4nm multiplexing measurement of FTSs can provide much

<!-- page: 10 -->

Lietal.Light:Science&Applications         (2022) 11:174
Page10of18
|     | a   |     |     |     |     | c   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Input spectrum
|     |     |     |     | (cid:4) | (cid:5) |     | To detector array or CCD chip |     |     |     |
| --- | --- | --- | --- | ------- | ------- | --- | ----------------------------- | --- | --- | --- |
C1
Scatterer array
(cid:4)
|     |            | B1  |          | (cid:4) | (cid:5) |                 |       |               |         | S p e c t ra l re s p o n s e     |
| --- | ---------- | --- | -------- | ------- | ------- | --------------- | ----- | ------------- | ------- | --------------------------------- |
|     |            |     | 2(cid:5) | C2      |         | Resonator array |       |               |         | of  th e   s p e c tr o m e t e r |
|     |            |     |          |         |         |                 | λ 1 λ | λ λ λ N-1 λ N |         |                                   |
|     | (cid:4)    |     |          |         |         |                 | 2     | 3 4           |         |                                   |
|     | A 4(cid:5) |     |          |         |         |                 | Input |               | Through |                                   |
(cid:4)
|     |     | (cid:4) |          | C3  | (cid:5) |     |     |     |     | R e c o n s tructed |
| --- | --- | ------- | -------- | --- | ------- | --- | --- | --- | --- | ------------------- |
|     |     | B2      | 2(cid:5) |     |         |     |     |     |     | sp e c t ru m       |
(cid:4)
|     |        |     |     | C4  | (cid:5) |     |          |              |        |     |
| --- | ------ | --- | --- | --- | ------- | --- | -------- | ------------ | ------ | --- |
|     |        |     |     |     |         |     | d Drop 2 |              | Drop 4 |     |
|     | b      |     |     |     |         |     |          | W2           |        | W2  |
|     | 40 μμm |     |     |     |         |     |          | Out of phase |        |     |
O1
|     |     |     |     |     |     |     | Input | Λ Win |     | Λ Through |
| --- | --- | --- | --- | --- | --- | --- | ----- | ----- | --- | --------- |
|     |     |     |     | O2  |     |     |       | 1     |     | 2         |
O3
Out of phase
O4
|     |     |     |     |     | a   |     |        | W1  |        | W1  |
| --- | --- | --- | --- | --- | --- | --- | ------ | --- | ------ | --- |
|     |     |     |     |     |     |     | Drop 1 |     | Drop 3 |     |
e
|     |     |     |     |     |     |     |     | Bonds pads |     | PD array |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------- | --- | -------- |
Heater array
|     | 10 μm           |     | 10 μm           |     |     |     |          |     |     |     |
| --- | --------------- | --- | --------------- | --- | --- | --- | -------- | --- | --- | --- |
|     |                 | b   |                 |     | c   |     |          |     |     |     |
|     | 1271 nm CH (O2) |     | 1311 nm CH (O1) |     |     |     |          |     |     |     |
|     | 1291 nm CH (O4) |     | 1331 nm CH (O3) |     |     |     | AWG Ch 1 |     |     |     |
Ch 2
)Bd( ecnattimsnarT 0
Ch 3
|     | –10 |     |     |     |     |     |     |     | MRR array | Cladding |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --------- | -------- |
mn 022
–20
Input
|     | –30  |      |      |           |     |     |     |     |     | 450 nm |
| --- | ---- | ---- | ---- | --------- | --- | --- | --- | --- | --- | ------ |
|     | 1260 | 1280 | 1300 | 1320 1340 |     |     |     |     |     |        |
Wavelength (nm)
Fig.9Narrowband-filtersbasedspectrometersonsiliconphotonicsplatform.aSchematicofacascadedMZIfiltersbasedspectrometer73.
bSpectrumtailoringofcascadedMZIfiltersbasedspectrometersbyoptimizingthecouplersateachMZI74.cSchematicofaringresonatorsarraybased
spectrometer79.dCascadedBragggratingsbasedspectrometer80.eSpectrometercomposedofbothAWGandringresonators81.aReprintedfromref.73
withpermissionfromIEEEPublishing.bReprintedfromref.74withpermissionfromIEEEPublishing.cReprintedfromref.79withpermissionfromOptica
PublishingGroup.dReprintedfromref.80withpermissionfromOpticaPublishingGroup.eReprintedfromref.81withpermissionfromIEEEPublishing
betterSNRwithhigheropticalthroughputcapturedbythe of imbalanced MZIs, each of which produce a linearly
detectors, especially when the detector noise is dominant, increasing amount of OPD to the signal, together they
which is identified as the Fellgett’s advantage (multiplex) couldproduceadigitizedinterferogramoftheinputsignal.
|     | Jacquinot’s |     |     |     |     |     |     | configuration |     |     |
| --- | ----------- | --- | --- | --- | --- | --- | --- | ------------- | --- | --- |
and the advantage (high optical throughput). This kind of can easily produce a very large
AccordingtotheRayleighcriterion,thespectralresolution OPDthatturnsintohighspectralresolution,butitsuffers
δλ and bandwidth Δλ of FTSs are determined by the from a similar problem with WdM based spectrometers:
maximum OPD introduced to the signal and the number inherent trade-off between spectral performance (opera-
of OPDs, respectively. For conventional free-spaced FTSs, tionbandwidth,spectralresolution)andchannelcount.For
example,thedemonstrationinref.83implements32MZIs
| the | OPD modulation |     | can be | easily | performed | using | a   |     |     |     |
| --- | -------------- | --- | ------ | ------ | --------- | ----- | --- | --- | --- | --- |
movablemirrorasshowninFig.10a.Whiledemonstrating foraresolutionof0.04nm,butthebandwidthislimitedto
FTSs on integrated planar platform such as silicon pho- only 0.75nm. The degree of polarization is exploited to
tonics will require to identify approaches to implement furtherenhance its performance at a given channel count.
variable OPD without mechanically moving parts. A Dual-polarization SH-FTS that can process both fun-
DependingonthemechanismofintroducingvariousOPD damental transverse electric and transverse magnetic
tothe signal,FTSsdemonstrated onsiliconphotonics can modes was successfully demonstrated in 201915. In detail,
be further categorized into spatial heterodyne FTSs (SH- the dual-polarized SH-FTS is composed of MZIs with
FTS) and temporal heterodyne FTSs (TH-FTS). different waveguide widths and arm imbalances, where
SH-FTS are based on a simple and stable multi- each MZI can contribute two sampling OPDs, one from
interferometer configuration composed of a spatial array the TE mode and the other from the TM mode. As a

<!-- page: 11 -->

Lietal.Light:Science&Applications         (2022) 11:174
Page11of18
| a   |     |     | b   |     |     | c   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Fixed mirror
|     |     |     | p   |     |     |     | ΔΔL0 |       |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | ----- | --- |
|     |     |     | in  |     | ΔL1 |     |      | MZI 0 |     |
ΔL1
| Incident spectrum |     | Movable mirror |     |     |     | 1 mm |     | MZI 1 |     |
| ----------------- | --- | -------------- | --- | --- | --- | ---- | --- | ----- | --- |
ytisnetnl
ΔL2
|            | Beam splitter |     |     |     |     |      |     | MZI 2  |     |
| ---------- | ------------- | --- | --- | --- | --- | ---- | --- | ------ | --- |
| Wavelength |               |     |     |     |     | P    |     | P      |     |
|            |               | OPD |     |     |     | iinn |     | oouutt |     |
ΔLi
|     | Photo detector |     |     |     |     |     |     | MZI i |     |
| --- | -------------- | --- | --- | --- | --- | --- | --- | ----- | --- |
F(xi)
Reconstruction
|     |                                                           | FT  |     |     |     |     | ΔLN |     |     |
| --- | --------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | lnterferogram 0000000 ....... 0000000 0000000 3210123–1.0 |     |     |     |     |     |     |     |     |
ytisnetnl
|     | –––                 |     |     |     |     |                |                | MZI N     |     |
| --- | ------------------- | --- | --- | --- | --- | -------------- | -------------- | --------- | --- |
|     | –0.5 OP0D.0(DS) 0.5 | 1.0 |     |     |     |                |                |           |     |
|     |                     |     |     |     |     | TE-GC          | TM-GC Y-branch | Waveguide |     |
| d   |                     |     |     | e   |     | Output light f |                |           |     |
to photodetector
kth repeated unit
Top arm
|     | –ΔL           | –22k ΔL  |     |     |     |     |     |     | 500 nm WG |
| --- | ------------- | -------- | --- | --- | --- | --- | --- | --- | --------- |
|     | Switch Switch |          | 2×1 |     |     |     |     |     |           |
|     | 1 2k+1        | combiner |     |     |     |     |     |     |           |
1 um WG
| lnput 1 × | 2      |     | 2× 1 S i n g l e    |                  |     |     |     |     |            |
| --------- | ------ | --- | ------------------- | ---------------- | --- | --- | --- | --- | ---------- |
| sp l      | it ter |     | com b iner e le m e | n t lnc o m in g |     |     |     |     | 1.12 um WG |
Botto m   a rm d e t e c t o r l ig ht Arm 1 Arm 2 Arm 1 Arm 2
|     |                    |     |      |                       |     | 0 . 5   μ m Arm  | 1 Arm 2 |     | Taper |
| --- | ------------------ | --- | ---- | --------------------- | --- | ---------------- | ------- | --- | ----- |
|     | S w itc h S w i tc | h   | 2× 1 | O p t ic a l  m o d e |     | 1 . 5   μ m      |         |     |       |
2 2ΔL 2 k + 2 22k+1 ΔL com b iner ( q u a s i- T E ) Ml #2 Ml #3 Edge coupler
M l #1
|     |     |     |     |     | Heater Silicon |     |     |     |     |
| --- | --- | --- | --- | --- | -------------- | --- | --- | --- | --- |
Oxide
Fig.10Fouriertransformspectrometersonsiliconphotonicsplatform.aGeneralframeworkofaFTS17.b,cFTSonsiliconphotonicswithOPDs
introducedbyanarrayofimbalancedMZIs15,83.d,eFTSonsiliconphotonicswithOPDstunableintimedomain16,118.fThestate-of-the-artworkon
siliconTH-FTSwith180nmbandwidthand0.16nmresolution17.aReprintedfromref.17withpermissionfromJohnWileyandSons.bReprintedwith
permissionfromref.83.©OpticaPublishingGroup.cReprintedwithpermissionfromref.15.©OpticaPublishingGroup.dReprintedbypermission
fromSpringerNature:NatureCommunicationsref.118,2018.eReprintedbypermissionfromSpringerNature:NatureCommunicationsref.16,2018.
fReprintedfromref.17withpermissionfromJohnWileyandSons
consequence,thesamenumberofMZIscanprovidetwice impose limit on the operation bandwidth of the spectro-
OPD compared with a single polarization operation, as meter. More importantly, there will be always a leakage of
shown in Fig. 10c. To further increase the spectral per- signal that propagates along undesired pathway, leading to
formance of SH-FTS at a given channel count, advanced unwanted crosstalk when measuring interferograms at
post-processing algorithms can be explored such as com- differentOPDs,thereforeintroducingdifficultyinthepost-
|     | sensing84 | learning85. |     |     |     |     |     |     |     |
| --- | --------- | ----------- | --- | --- | --- | --- | --- | --- | --- |
pressive and machine processing. The second approach quasi-continuously
The multi-interferometer configuration with a single- modulate the OPD by taking advantage of thermos-optic
effecttochangetheeffectiveindexofafixedwaveguide,as
| aperture | input allows the | single-shot | interference | capture |     |     |     |     |     |
| -------- | ---------------- | ----------- | ------------ | ------- | --- | --- | --- | --- | --- |
for rapid spectral measurement, while sacrificing the Jac- shown in Fig. 10e. The challenge behind this approach
quinot (throughput) advantage. Since the incident light is mainly lies in the theoretical part dealing with various
required to be split equally into every MZI through tree- unwanted effects that only exist for waveguide structures,
structured cascaded Y-junctions, the actual throughput for such as waveguide dispersion that makes different spectral
interference modulation at every OPD dramatically componentsexperiencedifferentOPD,fabricationvariation
decreases with the interferometer number. Temporal het- thatcausestwoarmsoftheMZIunequal,thermalinduced
erodyne FTS (TH-FTS), on the other hand, is more ana- expansions that make waveguide length varying when
logous to conventional free-space based FTS, as the OPDs changingOPDetc.Aftersuccessfullyaddressingthisissues,
aremodulatedintimedomain,andasingledetectorisused the first experimental demonstration on silicon photonics
to capture the interferogram. The measurement time is was reported in 2018, with a bandwidth over 60nm and a
sacrificed
in order to maintain Jacquinot (throughput) spectral resolution of only 3 nm16. After that, the research
advantage.Recently,twodifferentmechanismsofachieving attention has been given to further increase its resolution.
temporal modulation of the OPD are demonstrated. First The fundamental reasons for this low resolution include
oneissimilarwithSH-FTSinthesensethattheOPDsare short waveguide length and low power injection to the
also in the form of varying physical length difference, but heater. Increasing waveguide length will result in large
optical switches are employed to dynamically change the propagation loss and high electrical resistance for the hea-
physical pathway and realize the temporal modulation of ter. By using advanced waveguide design to reduce the
OPD86,
as shown in Fig. 10d. This approach indeed main- optical loss as well as heater structures to receive higher
tains the Jacquinot(throughput) advantage while produces powerinjection,Lietal.successfullyincreasethewaveguide
very high spectral resolution. But the optical switches length from 3cm in ref. 16 to 10cm in ref. 87, and the

<!-- page: 12 -->

Lietal.Light:Science&Applications         (2022) 11:174
Page12of18
N=M.
spectralresolutionisincreasedtosub-nanometer.Later,Li equation can only be solved when While for
et al.combines multiple techniques to further increase the computational spectrometers, with advanced algorithms
resolutionto0.16nm,includingMichelsoninterferometers and proper F NxM , this equation can still be reasonably
N≪M,
(MI)structuretodoubletheOPD,anoptimizedheaterand solved at the case obeying the following rule:
| air trenches | to              | achieve | higher   | thermal      | efficiency, |     | a novel |                         |     |     |          |                            |     |     |
| ------------ | --------------- | ------- | -------- | ------------ | ----------- | --- | ------- | ----------------------- | --- | --- | -------- | -------------------------- | --- | --- |
|              |                 |         |          |              |             |     |         | minimizejjI(cid:2)AFΦjj |     |     | þαjjΓΦjj | subjectto0(cid:3)Φ(cid:3)1 |     |     |
| multiple     | interferometers |         | approach |              | is employed |     | which   |                         |     |     |          |                            |     |     |
|              |                 |         |          |              |             |     |         |                         |     | 2   |          | 2                          |     |     |
| combines     | balanced        | MI      | with     | N statically | imbalanced  |     | MIs,    |                         |     |     |          |                            |     |     |
thereby increasing the OPD of a single MI by factor of where α represents the coefficient of the regularization
| N+1,          |       |               |        |     |     |     |     | termthathelpssmoothenthespectrumandΓisamatrix |     |                |       |          |         |     |
| ------------- | ----- | ------------- | ------ | --- | --- | --- | --- | --------------------------------------------- | --- | -------------- | ----- | -------- | ------- | --- |
| as            | shown | in Fig.       | 10f17. |     |     |     |     |                                               |     |                |       |          |         |     |
|               |       |               |        |     |     |     |     | helping calculate                             |     | the derivative | of    | Φ, which | is used | for |
| Computational |       | spectrometers |        |     |     |     |     |                                               |     |                | fixed |          |         |     |
|               |       |               |        |     |     |     |     | regularization                                |     | purpose.       | At a  | channel  | number  |     |
Recently, a new scheme of WM based spectrometer (typically limited by footprint and/or SNR), the channel
named computational spectrometer has drawn extensive spectral responses will influence the quality of spectrum
significantly.
| study,whichutilizesanarrayofpropagationchannelswith |     |     |     |     |     |     |     | reconstruction |     |     |     |     |     |     |
| --------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | -------------- | --- | --- | --- | --- | --- | --- |
distinctspectralresponses,eachofwhichcanbeinterpreted Using this concept for reconstructing signals in a
|     | coefficients |     |     |     |     |     |     | specific |     |     |     |     |     |     |
| --- | ------------ | --- | --- | --- | --- | --- | --- | -------- | --- | --- | --- | --- | --- | --- |
as sampling of the incident spectrum at each domain is not novel. Back in 1987, researchers
wavelength point, as shown in Fig. 11a. Therefore, each already proposed to design a velocimeter (a device
channel can sample the entire spectrum simultaneously. reconstructing velocities) using random patterns88. In
The incident spectrum can be accurately reconstructed 1997 a holographic-sensor was designed using random
usingadvancedalgorithmstoprocessthesampledresultsof gratings89. Applying this concept in signal acquisition
allchannels.Incontrast,eachchannel(filter)ofnarrowband
|         |     |     |     |     |     |     |     | and imagingprocessinghasalso |     |     | been | a well-established |            |     |
| ------- | --- | --- | --- | --- | --- | --- | --- | ---------------------------- | --- | --- | ---- | ------------------ | ---------- | --- |
| filters |     |     |     |     |     |     |     |                              |     |     |      |                    | identified |     |
based spectrometers only samples the incident technique starting from early of 2000, as
spectrum at a specific wavelength point or a small band compressed sensing90. In the field of optical spectro-
equivalent with spectral resolution. Consequently, no meter, this concept was originally adopted only to
combatwiththenon-idealityofnarrowbandfilters91–94.
| advanced | signal | post-processing |     | is required, |     | but the | num- |     |     |     |     |     |     |     |
| -------- | ------ | --------------- | --- | ------------ | --- | ------- | ---- | --- | --- | --- | --- | --- | --- | --- |
(filters)
ber of channels must equal the ratio of operation In other words, these spectrometers still consist of
|     |     |     |     |     |     |     |     |     | filters, |     |     |     |     | filters’ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | -------- | --- | --- | --- | --- | -------- |
bandwidthandspectralresolution.Whileforcomputational narrowband but optical span outside
spectrometers, with proper engineering of channels’ spec- passbands is not zero due to fabrication imperfections,
tral responses, the number of channels can be drastically causing unwanted sampling at other wavelength span.
reduced, leading to a significant improvement upon foot- Only till 2013, researchers theoretically verified the
printanddynamicrangeatsamebandwidthandresolution. possibility to employ intentionally designed filters with
spectrometer’s
The principlecan alsobe mathematically explained.When random transmittances for improving
asignalwithaspectrumΦ(λ)propagatesthroughachannel performance, as shown in Fig. 11b95. The main efforts
|     |     |     | F(λ) |     |     |     |     |     |     |     | find |     | filters |     |
| --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | ------- | --- |
with spectral response and gets detected by a photo- since then have been put to integrated or
detector, the output current is dispersive media with desirable spectral responses in
ordertoprovidegoodperformance(largeM)withonlya
Z
λ
|     | M          |     |     |     |     |     |     | smallnumberofchannels(smallN).Generallyspeaking, |          |           |        |     |                |     |
| --- | ---------- | --- | --- | --- | --- | --- | --- | ------------------------------------------------ | -------- | --------- | ------ | --- | -------------- | --- |
| I¼A | FðλÞΦðλÞdλ |     |     |     |     |     |     |                                                  |          |           |        |     |                |     |
|     |            |     |     |     |     |     |     | the channel                                      | spectral | responses | should |     | meet following |     |
λ
1
requirements:
whereArepresentsthelinklossincludingtheresponsibility
|                  |     |       |         |        |          |     |        | ● Each | channel’s | spectral | response | should | be  | linearly |
| ---------------- | --- | ----- | ------- | ------ | -------- | --- | ------ | ------ | --------- | -------- | -------- | ------ | --- | -------- |
| of the detector, |     | λ and | λ refer | to the | starting | and | ending |        |           |          |          |        |     |          |
|                  |     | 1     | M       |        |          |     |        |        |           |          |          |        |     |          |
independentwiththeotherstoprovideuncorrelated
| wavelength | of       | the | spectrum, | respectively. |                | For | signal |          |           |           |          |     |        |         |
| ---------- | -------- | --- | --------- | ------------- | -------------- | --- | ------ | -------- | --------- | --------- | -------- | --- | ------ | ------- |
|            |          |     |           |               |                |     |        | spectrum |           | sampling. |          |     |        |         |
| processing | purpose, | the | equation  | can           | be discretized |     | as     |          |           |           |          |     |        |         |
|            |          |     |           |               |                |     |        | Each     | channel’s | spectral  | response |     | should | contain |
●
|      |     |     |     |     |     |     |     | adequate                                     |                 | sharp features | to provide |              | high sampling |     |
| ---- | --- | --- | --- | --- | --- | --- | --- | -------------------------------------------- | --------------- | -------------- | ---------- | ------------ | ------------- | --- |
| I¼AF | Φ   |     |     |     |     |     |     |                                              |                 |                |            |              |               |     |
|      | 1xM | Mx1 |     |     |     |     |     | resolutionastheminimumopticaldistancebetween |                 |                |            |              |               |     |
|      |     |     |     |     |     |     |     | two                                          | distinguishable |                | points in  | the spectral | response      |     |
filter.
|            |        |        |        |         |     |          |      | determines |          | the spectral | resolution  | of  | this |        |
| ---------- | ------ | ------ | ------ | ------- | --- | -------- | ---- | ---------- | -------- | ------------ | ----------- | --- | ---- | ------ |
| Similarly, | if the | signal | passes | through | N   | channels | with |            |          |              |             |     |      |        |
|            |        |        |        |         |     |          |      | The        | channels | should       | be compact, | low | loss | and be |
●
| distinct | F, the equation |     | has | the form | of  |     |     |      |          |         |             |     |     |     |
| -------- | --------------- | --- | --- | -------- | --- | --- | --- | ---- | -------- | ------- | ----------- | --- | --- | --- |
|          |                 |     |     |          |     |     |     | able | to enjoy | massive | production. |     |     |     |
I ¼AF Φ It is nontrivial to get an array of filters that meet those
| Nx1 | NxM | Mx1 |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
first
|     |     |     |     |     |     |     |     | requirements | simultaneously. |     | The | demonstration |     | on  |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------ | --------------- | --- | --- | ------------- | --- | --- |
Fornarrowbandfiltersbasedspectrometer,Fisamatrix silicon photonics was based on random media with
with only one nonzero component at each row, thus the numerous air holes distributed in the light propagation

<!-- page: 13 -->

Lietal.Light:Science&Applications         (2022) 11:174
Page13of18
| a   |     |     |     |     | b   |     |     |     | c   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Light source
|     |     |     | F1 ((cid:2)) |     |     |     |                    |              | 100 μm |     |     |
| --- | --- | --- | ------------ | --- | --- | --- | ------------------ | ------------ | ------ | --- | --- |
|     |     | 1   |              |     |     |     | Object of interest | Filter array |        |     |     |
SOl wafer
|     |     | 0 (cid:2)1(cid:2)2(cid:2)3Wavelength | (cid:2)M |     |     |     |     |     | CCD array |     |     |
| --- | --- | ------------------------------------ | -------- | --- | --- | --- | --- | --- | --------- | --- | --- |
|     |     | Sampling channel 1                   |          |     |     |     |     |     | mμ 05     |     |     |
Smart phone with digital signal processing chip
Incident spectrum
|              |     | 1                                    | F2 ((cid:2)) | Reconstructed spectrum |     |     |                             |                 |     |        |     |
| ------------ | --- | ------------------------------------ | ------------ | ---------------------- | --- | --- | --------------------------- | --------------- | --- | ------ | --- |
| 1 Φ((cid:2)) |     |                                      |              | Φ((cid:2))             |     |     | Analog to digital converter |                 |     | Random |     |
|              |     |                                      |              | 1                      |     |     |                             |                 |     | medium |     |
|              |     | 0 (cid:2)1(cid:2)2(cid:2)3Wavelength | (cid:2)M     |                        |     |     |                             | Raw spectrum, y |     |        |     |
0 (cid:2) 1(cid:2) (cid:2) (cid:2) Sampling channel 2 0(cid:2)1(cid:2)2(cid:2) (cid:2)M Photonic
| 2 3        | M   |     |     | 3           | ecnattimsnarT 1 | Filter–5 |     |     |     |     | crystal |
| ---------- | --- | --- | --- | ----------- | --------------- | -------- | --- | --- | --- | --- | ------- |
| Wavelength |     |     |     | W avelength |                 |          |     |     |     |     |         |
0.5
0
|     |     |     | FN ((cid:2)) |     |     | 300 350 400 | 450 500         | 550 600 | 650 700 |     |     |
| --- | --- | --- | ------------ | --- | --- | ----------- | --------------- | ------- | ------- | --- | --- |
|     |     | 1   |              |     |     |             | Wavelength (nm) |         |         |     |     |
ecnattimsnarT Filter–20
|     |     | 0(cid:2)1(cid:2)2(cid:2)3Wavelength |          |     | 1   |             |         |         |         |     |     |
| --- | --- | ----------------------------------- | -------- | --- | --- | ----------- | ------- | ------- | ------- | --- | --- |
|     |     |                                     | (cid:2)M |     | 0.5 |             |         |         |         |     |     |
|     |     | Sampling channel N                  |          |     | 0   |             |         |         |         |     |     |
|     |     |                                     |          |     |     | 300 350 400 | 450 500 | 550 600 | 650 700 |     |     |
Wavelength (nm)
| d   |     |     |     |     | ecnattimsnarT | Filter–34 |     |     |     |     |     |
| --- | --- | --- | --- | --- | ------------- | --------- | --- | --- | --- | --- | --- |
1
|     |     | Tapered |     | Integrated | 0.5 |     |     |     |     |     |     |
| --- | --- | ------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- |
|     |     | region  |     | detectors  |     |     |     |     |     |     |     |
0
|     |     |     |     |     |     | 300 350 400 | 450 500 | 550 600 | 650 700 |     |     |
| --- | --- | --- | --- | --- | --- | ----------- | ------- | ------- | ------- | --- | --- |
Wavelength (nm)
|     | Spiral    |     |     |     |     | e   |     |     |                              |     |     |
| --- | --------- | --- | --- | --- | --- | --- | --- | --- | ---------------------------- | --- | --- |
|     | structure |     |     |     |     |     |     |     | N=32 << bandwidth/resolution |     |     |
SWFs
Edge couplers
Taps
| Lensed |     |     |     |     |     |     | Incident spectrum |     |     |     |     |
| ------ | --- | --- | --- | --- | --- | --- | ----------------- | --- | --- | --- | --- |
fiber
Input waveguide
rewoP
Wavelength
Fig.11Computationalspectrometersonsiliconphotonicsplatform.aGeneralschematicforcomputationalspectrometers.bThefirst
demonstrationofcomputationalspectrometers87.c–eTherecentlydemonstratedcomputationalspectrometersonsiliconphotonicsusing
disorderedmedium13,ultra-longmultimodewaveguide96andstratifiedwaveguidefilters20,respectively.bReprintedwithpermissionfromref.87.
©OpticaPublishingGroup.cReprintedbypermissionfromSpringerNature:NaturePhotonicsref.13,2013.dReprintedwithpermissionfromref.96.
©OpticaPublishingGroup.eReprintedbypermissionfromSpringerNature:NatureCommunicationsref.20,2021
11c13.
area as shown in Fig. Thanks to its high level of relatively limited due to the very sharp speckles in the
randomness,thefirsttworequirementsweremetandthe spectralresponses.Moreover,thewaveguidelengthhasto
spectrometer with about 30 channels can produce a beverylonginordertoproviderichinterferencepatterns,
spectral resolution of 0.75nm within 25nm bandwidth. which inevitably increase the device’s footprint and opti-
The use of silicon photonics indeed enables massive cal loss. Very recently, a novel computational spectro-
|     |     |     |     |     |     |     |     |     | stratified |     | filters |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------- | --- | ------- |
production for such spectrometer, but the large amount meter utilizes an array of waveguide with
of air holes introduces significant loss to the signal (as distinct spectral responses was demonstrated20,97. The
|     |     |     |     |     |     |     | stratified |     | filter |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---------- | --- | ------ | --- | --- |
evident in Fig. 11c, most of the light scattered outside waveguide combines the random medium
before arriving at the detectors), which makes it impos- theory and low-loss silicon strip waveguide to produce
sible to be used in power-sensitive applications like distinct spectral response but suppress scattering loss
wearable devices for glucose and lactic acid monitoring. inducedbyrandommediumasshowninFig.11e.Only32
Also 25nm bandwidth is inadequate for most health channels were adequate to produce a bandwidth of
monitoring devices. On the other hand, researchers 180nm and a resolution of 0.45nm. Even if the compu-
explore interferences instead of scatterings to create tational spectrometers exhibit distinct advantages in
physical channels with distinct spectral responses to terms of footprint, dynamic range and measurement
minimize the optical loss. An ultra-long multimode sili- time,butthenatureofusingmuchlessequationstosolve
con waveguide with a spiral shape was developed toward many unknown values determines it is only good to
computationalspectrometerin2016,plottedinFig.11d96.
|     |     |     |     |     |     |     | reconstruct | sparsespectra,whichreferto |     |     | smoothspectra |
| --- | --- | --- | --- | --- | --- | --- | ----------- | -------------------------- | --- | --- | ------------- |
The interference between the modes in the waveguide as orspectrawithonlyafewnonzerocomponents.Whilefor
well as the intentional evanescent coupling between densespectrathatcontain rapidlychangingfeaturessuch
filters
neighboring arms of the spiral contribute to a random a series of dips and peaks, the number of have to
spectral response at each detector. The resolution is beensignificantlyincreasedinordertomaintainsatisfying
| reported | to be | as high | as 0.01nm | but the | bandwidth | is  | performance. |     |     |     |     |
| -------- | ----- | ------- | --------- | ------- | --------- | --- | ------------ | --- | --- | --- | --- |

<!-- page: 14 -->

Lietal.Light:Science&Applications         (2022) 11:174
Page14of18
| Table | 2   | The general | characteristics |     | ofdifferentspectrometer |     |     | schemes |     |     |     |
| ----- | --- | ----------- | --------------- | --- | ----------------------- | --- | --- | ------- | --- | --- | --- |
Principle Resolution SNR Dynamicrange Detectionspeed Computingresource Footprint
| WdM | Dispersion                |     |     | Designdependent |     | Low | Small |     | One-shot | None | Large |
| --- | ------------------------- | --- | --- | --------------- | --- | --- | ----- | --- | -------- | ---- | ----- |
|     | Narrowbandfilter(spatial) |     |     | High            |     | Low | Small |     | One-shot | None | Large |
Narrowbandfilter(temporal) High Moderate Moderate Secondstominutes None Moderate
WM Fouriertransform(spatial) Moderate Moderate Moderate One-shot High Moderate
Fouriertransform(temporal) High High Large Secondstohours High Moderate
Reconstruction Designdependent Moderate Moderate One-shot Moderate Small
|     | In this | chapter, we | review | the mainstream |     | approaches |     |     |     |     |     |
| --- | ------- | ----------- | ------ | -------------- | --- | ---------- | --- | --- | --- | --- | --- |
a
towardintegratedspectrometersonsiliconphotonics.For
or
| summary, |       | we present    | the general   | characteristics |     |       | for dif- |     |     |     |     |
| -------- | ----- | ------------- | ------------- | --------------- | --- | ----- | -------- | --- | --- | --- | --- |
| ferent   | types | of integrated | spectrometers |                 | in  | Table | 2.       |     |     |     |     |
Outlook
|       | As discussed | above,     | due to        | strong | demand        | from | prac-  |     |                   |                             |     |
| ----- | ------------ | ---------- | ------------- | ------ | ------------- | ---- | ------ | --- | ----------------- | --------------------------- | --- |
|       |              |            |               |        |               |      |        |     | Passive splitting | Active path reconfiguration |     |
| tical | applications | such       | as biomedical |        | sensing       | and  | indus- |     |                   |                             |     |
| trial | detection,   | developing | integrated    |        | spectrometers |      | with   |     |                   |                             |     |
|       |              |            |               |        |               |      |        | b   |                   | c                           |     |
sufficientperformanceandmassivemanufacturabilityhas
SPECT 1
never been so imperative. To date, silicon photonics is M (1,1) M (1,2) M (1,j)
stillthemostpromisingplatformduetoitsuniqueCMOS
SPECT 2
|                |     |             |      |           |     |              |     | M (2,1) | M (2,2) M (2,j) |     |     |
| -------------- | --- | ----------- | ---- | --------- | --- | ------------ | --- | ------- | --------------- | --- | --- |
| compatibility. |     | Considering | that | currently |     | demonstrated |     |         |                 |     |     |
unsatisfiable
| integrated |     | spectrometers | are | still |     |     | to the |     |     |     |     |
| ---------- | --- | ------------- | --- | ----- | --- | --- | ------ | --- | --- | --- | --- |
market requirements, we foresee four possible directions M (i,1) M (i,2) M (i,j)
SPECT N
| for | developing | the | next-generation |     | spectrometers |     | on  |     |                     |                |     |
| --- | ---------- | --- | --------------- | --- | ------------- | --- | --- | --- | ------------------- | -------------- | --- |
|     |            |     |                 |     |               |     |     |     | Reconfigurable PICs | Demultiplexing |     |
silicon photonics:
Fig.12Conceptualillustrationsofsomepromisingtechnological
pathstowardthenext-generationintegratedspectrometers.
| Active |     | path scanning | computational |     |     |     |     |     |     |     |     |
| ------ | --- | ------------- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- |
aComputationalspectrometersbasedonactivepathreconfiguration
spectrometers
ratherthanpassivepowersplitting.bProgrammablespectrometers
The rapidly growing consumer market in biomedical basedonreconfigurablePICs.cParallelisminthedesignof
| and           | chemical    | sensing       | applications  |           | have   | placed     | high | spectrometersystems |     |     |     |
| ------------- | ----------- | ------------- | ------------- | --------- | ------ | ---------- | ---- | ------------------- | --- | --- | --- |
| spectroscopic |             | requirements, |               | including | broad  | bandwidth, |      |                     |     |     |     |
| high          | resolution, | and           | large dynamic |           | range. | However,   | no   |                     |     |     |     |
integrated spectrometer has so faraccomplished all these demonstrationsstillrequiretheincidentsignaltobesplit
meritsduetorespectivelimitations.Forinstance,inorder over30~50samplingchannelsandthechannelcounthas
to achieve broad bandwidth and high resolution, a large toscaleupinordertoachievebetterperformance,which
number of splitting channels is required for dispersive reducesthepowerintensityineachchannel,resultingina
filters
gratings, narrowband and SH-FTS spectrometers, worse SNR and smaller dynamic range. One potential
whichinevitablydegradethesystem’sdynamicrange.TH- solution is to replace the passive optical power splitting
| FTSdoesn’trequiretosplitthesignalandcanenjoylarge |     |     |     |     |     |     |     |             |                |                      | configure |
| ------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | ----------- | -------------- | -------------------- | --------- |
|                                                   |     |     |     |     |     |     |     | with active | path scanning, | that is, to actively |           |
dynamic range, but it requires a large amount of power different optical paths (sampling channels) for the inci-
consumption (>5W) for sub-nm resolution, which is dentsignalovertime,ratherthansplittingitoverspace,as
unacceptable for consumer electronics. shown in Fig. 12a. Consequently, a single detector is
Computational spectrometers are believed promising adequatetoreconstructtheincidentspectrum,leadingto
for achieving a balanced performance with compact a large dynamic range for the spectrometer. Such recon-
figurable
footprint and low power consumption, as it can sig- switching network can be easily scaled up with
nificantly reduce the number of channels compared with exponentially increasing channel numbers to support
filters
dispersive gratings or narrowband based spectro- ultra-high resolution, though at the cost of larger foot-
meter,anddonotdemandpowerconsumptioncompared print, higher power consumption, and more complex
withtunablefiltersspectrometersorTH-FTS.Butcurrent driving circuits. Since the mainstream thermo-optic or

<!-- page: 15 -->

Li et al. Light: Science & Applications

 (2022) 11:174

Page 15 of 18

electro-optic based optical
switch technologies can
achieve at least microsecond scale switching time98,99, the
total detection time for such path-reconﬁgurable spec-
trometer can be within one second even for hundreds of
detection channels.

Spectrometer with programmability

Currently demonstrated spectrometers, irrespective of
platforms and working principles, are all ﬁxed in terms of
performance, such as the center wavelength, operation
bandwidth and spectral resolution. While it is highly
desirable to develop a universal spectrometer that can
dynamically tune its performance in order
to suit
requirements of different applications or working sce-
narios. Ideally, all of the spectrometers’ performance
indicators are desired to be programmable, while in
practice, it would be valuable enough to develop a spec-
trometer with adjustable bandwidth and resolution. This
idea can be possibly realized in incorporation with pro-
(PICs)100,101,
grammable photonic integrated circuits
which is an emerging technology allowing the on-chip
optical signal to be manipulated at run-time to enable
various applications. As shown in Fig. 12b, a reconﬁgur-
able PIC-based spectrometer system can be established
with arrayed modules which include different compo-
nents such as Mach–Zehnder interferometers, ring reso-
nators, photon detectors, and etc. By dynamically
conﬁguring the interconnections between the modules,
the spectrometer architectures can be tailored for differ-
ent application scenarios, e.g., the resolution can be
adjusted by selecting different ﬁlter arrays. Similarly,
though with sacriﬁces in device size and power comsup-
tion, such designs could bring wide ﬂexibility and versa-
tility in practical applications.

Parallelism in spectrometer system

Parallelism, which has always existed in the design of
optical transmission system since the arise of wavelength
division multiplexing (WdM) technologies102,103, can also
be explored to enhance spectrometer’s performance.
Currently, WdM is widely adopted for on-chip optical
communication to increase the data volume and has been
proved to be able to cover a broad bandwidth, such as C
+L-band WdM104 and O+C-band WdM105. Analogically,
parallelism can also be introduced into the design of
spectrometer systems as shown in Fig. 12c, e.g., as a single
integrated spectrometer may suffer from its limited
bandwidth, by parallelly implementing a spectrometer
array with different operating spectral ranges, the com-
bined bandwidth can be signiﬁcantly increased. More
speciﬁcally, for applications, such as the NIR bio-sensing
where various signature peaks at some speciﬁc wave-
lengths are to be detected, it is not realistic and also cost-
worthy to build an ultra-broadband spectrometer that

covers the whole spectral range with high resolution.
Instead, the NIR incident signal can be ﬁrstly demulti-
plexed into multiple target bands (with those unwanted
bands abandoned) and then detected by different spec-
trometers, respectively. Unlike the spatial power splitting
which harms the signal intensity, the wavelength demul-
tiplexing process does not affect the signal quality. In
addition, the spectrometers targeted for different bands
can be customized to match the practical performance
requirements at that band. Again, such spectrometer
systems will inevitably be more complicated and require
more building blocks than a single spectrometer but are
still highly feasible for low-cost massive production
thanks to the advances in large-scale photonic integration
techniques106,107.

Hybrid platforms for spectrometers

Besides the design of spectrometer system itself, to
realize full functionalities, it is desired to also implement
high-performance light sources and photon detectors
within the same chip package, which requires the
introduction of other materials on the basis of silicon
photonics. Currently, the mainstream integrated pho-
todetectors are based on germanium, as it’s already a
standard fabrication process in many CMOS foundries.
However, Ge-on-Si photon detectors always suffer from
high dark currents and low absorptivity attributed to its
nature of indirect bandgap, and normally cannot cover
the spectral range beyond NIR108,109. III-V materials, in
contrast, feature direct and tunable bandgap, thus can
achieve high absorption coefﬁcients at different spectral
bands. Moreover, they can also serve as gain materials
for optical emitters, such as lasers110 or LEDs111. Cur-
rently, high-density cost-efﬁcient III-V-on-Silicon inte-
gration relies on hybrid integration approaches, such as,
ﬂip-chip bonding112, die/wafer-to-wafer bonding113, and
micro-transfer printing114. Therefore, it is predictable
that hybrid integrated platforms will play an important
role in the future commercialization of
integrated
spectrometers.

Beyond silicon photonic platforms, polymer-based 3D
lithography offers new possibilities for massive producible
miniaturized spectrometers. Based on the laser-induced
polymerization effect, current commercial 3D nano printer
can implement arbitrary three-dimensional pattern with
<200 nm feature size. A variety of demonstrations of 3D-
nanoprinted spectrometers have been reported based on
different principles ranging from free-space optics to
computational reconsctruction115,116. An additional design
dimension could bring unique advantages for 3D nano-
printed spectrometers, such as ultra-compact footprint. A
wide operation bandwidth can also be expected thanks to
the various ultra-broadband 3D optical coupling strate-
gies117. However, at current stage, 3D nano printing only

<!-- page: 16 -->

Lietal.Light:Science&Applications         (2022) 11:174
Page16of18
supportspassivepolymerstructures,makingexternallight 3. Chow,A.W.Lab-on-a-chip:opportunitiesforchemicalengineering.AIChEJ.
sources and photo detectors indispensable. Therefore, by 48,1590–1595(2002).
Crocombe,R.A.Portablespectroscopy.Appl.Spectrosc.72,1701–1751
4.
| implanting | the | 3D nano-printed |     | spectrometer | onto | the | (2018). |     |     |     |     |     |     |
| ---------- | --- | --------------- | --- | ------------ | ---- | --- | ------- | --- | --- | --- | --- | --- | --- |
hybrid integrated III-V-on-Silicon PICs, it is possible to 5. McGonigle, A.J. S. et al. Smartphone spectrometers.Sensors 18,223
| enjoy the | advantages | from | both | sides, | representing | a   | (2018). |     |     |     |     |     |     |
| --------- | ---------- | ---- | ---- | ------ | ------------ | --- | ------- | --- | --- | --- | --- | --- | --- |
reflectance
|           |             |            |     |     |     |     | 6. Hakala, | T. et al.   | Direct      | measurements |              | from | drones: sensor |
| --------- | ----------- | ---------- | --- | --- | --- | --- | ---------- | ----------- | ----------- | ------------ | ------------ | ---- | -------------- |
| promising | development | direction. |     |     |     |     |            |             |             |              |              |      | reflectance    |
|           |             |            |     |     |     |     | absolute   | radiometric | calibration | and          | system tests | for  | forest         |
characterization.Sensors18,1417(2018).
Conclusion 7. Blind, N. et al. Spectrographs for astrophotonics. Opt. Express 25,
27341–27369(2017).
WiththerapiddevelopmentofInternet-of-Thingsand
|            |                |     |          |         |            |     | 8. He,Z.P.,Shu,R.&Wang,J.Y.ImagingspectrometerbasedonAOTFandits |     |     |     |     |     |     |
| ---------- | -------------- | --- | -------- | ------- | ---------- | --- | --------------------------------------------------------------- | --- | --- | --- | --- | --- | --- |
| popularity | of intelligent |     | portable | device, | the demand | for |                                                                 |     |     |     |     |     |     |
prospectsindeep-spaceexplorationapplication.InProceedingsofSPIE8196,
|           |              |              |     |               |     |     | International | Symposium | on  | Photoelectronic | Detection | and | Imaging (SPIE, |
| --------- | ------------ | ------------ | --- | ------------- | --- | --- | ------------- | --------- | --- | --------------- | --------- | --- | -------------- |
| low-cost, | lightweight, | miniaturized |     | spectrometers |     | has |               |           |     |                 |           |     |                |
Beijing,2011).
| never been | so          | imperative.    | Various | efforts | have          | been |                                                                       |     |     |     |     |     |     |
| ---------- | ----------- | -------------- | ------- | ------- | ------------- | ---- | --------------------------------------------------------------------- | --- | --- | --- | --- | --- | --- |
|            |             |                |         |         |               |      | 9. Kulakowski,J.&d’Humières,B.Chip-sizespectrometersdrivespectroscopy |     |     |     |     |     |     |
| made to    | miniaturize | spectrometers, |         | yet     | they somewhat |      |                                                                       |     |     |     |     |     |     |
towardsconsumerandmedicalapplications.InProceedingsofSPIE11693,
lack technological readiness for commercial products. PhotonicInstrumentationEngineeringVIII(SPIE,2021).
|                  |     |           |     |             |         |      | 10. Fraunhofer. | Miniature                                                          | spectrometer | for | the smartphone | (Fraunhofer-Gesell- |     |
| ---------------- | --- | --------- | --- | ----------- | ------- | ---- | --------------- | ------------------------------------------------------------------ | ------------ | --- | -------------- | ------------------- | --- |
| Being compatible |     | with CMOS |     | technology, | silicon | pho- |                 |                                                                    |              |     |                |                     |     |
|                  |     |           |     |             |         |      | schaft,         | 2021). https://www.fraunhofer.de/en/press/research-news/2021/july- |              |     |                |                     |     |
tonics is widely accepted to be one of the most pro- 2021/miniature-spectrometer-for-the-smartphone.html.
mising platforms for mass-manufacturable photonic 11. RockleyPhotonics.Real-time,non-invasivebiomarkersensingonthewrist.
https://rockleyphotonics.com/wp-content/uploads/2021/07/Rockley-
| integrated | circuits. | Therefore, |     | in this paper | we  | review |     |     |     |     |     |     |     |
| ---------- | --------- | ---------- | --- | ------------- | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
Photonics-Biomarker-Sensing-on-the-Wrist.pdf(2021).
recent progresses in integrated spectrometers that 12. Yang, Z. Y. et al. Miniaturization of optical spectrometers. Science 371,
| leverage | silicon | photonics | technology, |     | including | their | eabe0722(2021).                                                  |     |     |     |     |     |     |
| -------- | ------- | --------- | ----------- | --- | --------- | ----- | ---------------------------------------------------------------- | --- | --- | --- | --- | --- | --- |
|          |         |           |             |     |           |       | 13. Redding,B.etal.Compactspectrometerbasedonadisorderedphotonic |     |     |     |     |     |     |
markettrends,application-orientedrequirementswitha chip.Nat.Photonics7,746–751(2013).
special focus on biomedical sensing and industrial 14. Yang, Z. Y. et al. Single-nanowire spectrometers. Science 365, 1017–1020
| detections, | and | technological |     | evolution | that | covers | (2019).                                                                |     |     |     |     |     |     |
| ----------- | --- | ------------- | --- | --------- | ---- | ------ | ---------------------------------------------------------------------- | --- | --- | --- | --- | --- | --- |
|             |     |               |     |           |      |        | 15. Wang,H.J.etal.On-chipFouriertransformspectrometersbydual-polarized |     |     |     |     |     |     |
mainstream structures for silicon integrated spectro- detection.Opt.Lett.44,2923–2926(2019).
meters. Four possible research directions are foreseen 16. Souza, M. C. M. M. et al. Fourier transform spectrometer on silicon with
thermo-opticnon-linearityanddispersioncorrection.Nat.Commun.9,665
| for developing |     | next-generation |     | integrated | spectro- |     |     |     |     |     |     |     |     |
| -------------- | --- | --------------- | --- | ---------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
(2018).
| meters.We           | expecttoseeexpandingintegration |      |          |             |     | ofchip- |                                                                       |     |     |     |     |     |     |
| ------------------- | ------------------------------- | ---- | -------- | ----------- | --- | ------- | --------------------------------------------------------------------- | --- | --- | --- | --- | --- | --- |
|                     |                                 |      |          |             |     |         | 17. Li,A.&Fainman,Y.IntegratedsiliconFouriertransformspectrometerwith |     |     |     |     |     |     |
| scale spectrometers |                                 | into | consumer | productions |     | within  |                                                                       |     |     |     |     |     |     |
broadbandwidthandultra-highresolution.LaserPhotonicsRev.15,2000358
(2021).
| the next | few years, | providing  |     | cost-effective | and | reliable |                                                                    |     |     |     |     |     |     |
| -------- | ---------- | ---------- | --- | -------------- | --- | -------- | ------------------------------------------------------------------ | --- | --- | --- | --- | --- | --- |
|          |            |            |     |                |     |          | 18. Bao,J.&Bawendi,M.G.Acolloidalquantumdotspectrometer.Nature523, |     |     |     |     |     |     |
| services | to users   | worldwide. |     |                |     |          |                                                                    |     |     |     |     |     |     |
60–70(2015).
|     |     |     |     |     |     |     | 19. Zhu,X.X.etal.Broadbandperovskitequantumdotspectrometerbeyond |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---------------------------------------------------------------- | --- | --- | --- | --- | --- | --- |
Acknowledgements humanvisualresolution.Light.:Sci.Appl.9,73(2020).
|     |     |     |     |     |     |     | 20. Li,A.&Fainman,Y.On-chipspectrometersusingstratifiedwaveguidefilters. |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ------------------------------------------------------------------------ | --- | --- | --- | --- | --- | --- |
ThisworkissupportedbyNationalKeyR&DProgramofChina(Grantno.
2021YFB2801500),NationalNaturalScienceFoundationofChina(Grantno. Nat.Commun.12,2704(2021).
62105149),NaturalScienceFoundationofJiangsuProvince(Grantno. 21. Soref,R.Thepast,present,andfutureofsiliconphotonics.IEEEJ.Sel.Top.
QuantumElectron.12,1678–1687(2006).
BK20210288),FastSupportProgram(grantNo.80914010402)andShuang
ChuangProgramofJiangsuProvince. 22. Khan, S. et al. Silicon-on-nitride waveguides for mid- and near-infrared
integratedphotonics.Appl.Phys.Lett.102,121104(2013).
|     |     |     |     |     |     |     | 23. Yang,H.J.etal.Transfer-printedstackednanomembranelasersonsilicon. |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --------------------------------------------------------------------- | --- | --- | --- | --- | --- | --- |
Authordetails
1KeyLaboratoryofRadarImagingandMicrowavePhotonics,Ministryof Nat.Photonics6,615–620(2012).
Chen,S.M.Electricallypumpedcontinuous-waveIII–Vquantumdotlasers
| Education,NanjingUniversityofAeronauticsandAstronautics,Nanjing210016, |     |     |     |     |     |     | 24. |     |     |     |     |     |     |
| ---------------------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
onsilicon.Nat.Photonics10,307–311(2016).
China.2LitinTechnology,Xuzhou,Jiangsu,China.3DepartmentofEngineering,
|     |     |     |     |     |     |     | 25. Kulakowski,J.&d’Humières,B.Compactspectrometers:technologies,market |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----------------------------------------------------------------------- | --- | --- | --- | --- | --- | --- |
UniversityofCambridge,9JJThomsonAvenue,CambridgeCB30FA,UK.
4CollegeofAutomationEngineering,NanjingUniversityofAeronauticsand trendsandneeds.PhotonicsViews18,28–30(2021).
Astronautics,Nanjing210016,China.5DepartmentofElectricalandComputer 26. High sensitivity in the near infrared region (to 1050 nm), ultra-compact
Engineering,UniversityofCaliforniaatSanDiego,LaJolla,CA,USA grating type spectrometer. https://www.hamamatsu.com/eu/en/product/
type/C14384MA-01/index.html(2019).
|     |     |     |     |     |     |     | 27. K u l a ko | w sk i, J. & | d ’H u m iè r es | , B .M in i a tu | re , m ic r o | a n d c h i p - | si z e s p e ctrometers: |
| --- | --- | --- | --- | --- | --- | --- | -------------- | ------------ | ---------------- | ---------------- | ------------- | --------------- | ------------------------ |
Conflictofinterest
|     |     |     |     |     |     |     | te c h n o | log ie s, m ar | ke t t ren d s | a n d cu st o m | e rs ’ ne e d s | (T e m a t y s , | 2 0 2 0 ) . |
| --- | --- | --- | --- | --- | --- | --- | ---------- | -------------- | -------------- | --------------- | --------------- | ---------------- | ----------- |
Theauthorsdeclarenocompetinginterests.
|     |     |     |     |     |     |     | 28. NeoSpectra-Micro |     | spectral | FT-IR sensor. | https://www.photonicsolutions.co. |     |     |
| --- | --- | --- | --- | --- | --- | --- | -------------------- | --- | -------- | ------------- | --------------------------------- | --- | --- |
uk/product-detail.php?prod=6815(2022).
|     |     |     |     |     |     |     | 29. Ikoba, | J. J. Samsung | patents | a smartphone-embedded |     |     | IR Spectrometer; |
| --- | --- | --- | --- | --- | --- | --- | ---------- | ------------- | ------- | --------------------- | --- | --- | ---------------- |
Received:3November2021Revised:10April2022Accepted:15May2022
|     |     |     |     |     |     |     | could | be on the | Galaxy | S11. https://www.gizmochina.com/2019/10/01/ |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --------- | ------ | ------------------------------------------- | --- | --- | --- |
samsung-patents-a-smartphone-embedded-ir-spectrometer-could-be-on-
the-galaxy-s11/(2019).
|     |     |     |     |     |     |     | 30. Malin,S.F.etal.Noninvasivepredictionofglucosebynear-infrareddiffuse |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----------------------------------------------------------------------- | --- | --- | --- | --- | --- | --- |
reflectancespectroscopy.Clin.Chem.45,1651–1658(1999).
References
1. Savage,N.Spectrometers.Nat.Photonics3,601–602(2009). 31. Uwadaira, Y. et al. Development of a non-invasive blood glucose sensor
2. Bacon,C.P.,Mattley,Y.&DeFrece,R.Miniaturespectroscopicinstru- using short-wavelength near-infrared spectroscopy and its application to
mentation:applicationstobiologyandchemistry.Rev.Sci.Instrum.75, glycemicindexdetermination.NipponShokuhinKagakuKogakuKaishi58,
97–104(2011).
1–16(2004).

<!-- page: 17 -->

Li et al. Light: Science & Applications

 (2022) 11:174

Page 17 of 18

32. Ahn, H. et al. Emerging optical spectroscopy techniques for biomedical
applications—a brief review of recent progress. Appl. Spectrosc. Rev. 53,
264–278 (2018).

33. Parachalil, D. R. et al. Analysis of bodily ﬂuids using vibrational spectro-
scopy: a direct comparison of Raman scattering and infrared absorption
techniques for the case of glucose in blood serum. Analyst 144, 3334–3346
(2019).

34. Zhou, X. Y. et al. Nanomaterial-based gas sensors used for breath diagnosis. J.

Mater. Chem. B 8, 3231–3248 (2020).

35. Metrohm NIRSystems. A guide to near-infrared spectroscopic analysis of

36.

industrial manufacturing processes (Spring, 2013).
Türker-Kaya, S. & Huck, C. W. A review of mid-infrared and near-infrared
imaging: principles, concepts and applications in plant tissue analysis.
Molecules 22, 168 (2017).

37. Henn, R. et al. Hemodialysis monitoring using mid- and near-infrared spec-
troscopy with partial least squares regression. J. Biophotonics 11, e201700365
(2018).

38. Uwadaira, Y. et al. Identiﬁcation of informative bands in the short-wavelength
NIR region for non-invasive blood glucose measurement. Biomed. Opt.
Express 7, 2729–2737 (2016).

39. Xue, J. T. et al. Noninvasive and fast measurement of blood glucose in vivo
by near infrared (NIR) spectroscopy. Spectrochimica Acta Part A Mol. Biomo-
lecular Spectrosc. 179, 250–254 (2017).

40. Heise, H. M. et al. Noninvasive blood glucose sensors based on near-infrared

spectroscopy. Artif. Organs 18, 439–447 (1994).

41. Burmeister, J. J., Arnold, M. A. & Small, G. W. Noninvasive blood glucose
measurements by near-infrared transmission spectroscopy across human
tongues. Diabetes Technol. Therapeutics 2, 5–16 (2004).

42. Xu, K. X. et al. Non-invasive glucose sensing with near-infrared spectroscopy
enhanced by optical measurement conditions reproduction technique. Opt.
Lasers Eng. 43, 1096–1106 (2005).

43. Zuo, P. et al. Analysis of noninvasive measurement of human blood glucose
with ANN-NIR spectroscopy. In Proceedings of 2005 international conference
on neural networks and brain (IEEE, Beijing, 2005), 1350–1353.

44. Brown, C. D. et al. Clinical assessment of near-infrared spectroscopy for
noninvasive diabetes screening. Diabetes Technol. Therapeutics 7, 456–466
(2005).

45. Guevara, E. & Gonzalez, F. J. Joint optical-electrical technique for noninvasive

46.

47.

glucose monitoring. Rev. Mexicana De. F.íSci. 56, 430–434 (2010).
Lafrance, D., Lands, L. C. & Burns, D. H. Measurement of lactate in whole
human blood with near-infrared transmission spectroscopy. Talanta 60,
635–641 (2003).
Lafrance, D., Lands, L. C. & Burns, D. H. In vivo lactate measurement in human
tissue by near-infrared diffuse reﬂectance spectroscopy. Vibrational Spectrosc.
36, 195–202 (2004).

48. Ramasahayam, S. & Chowdhury, S. R. Non invasive estimation of blood urea
concentration using near infrared spectroscopy. Int. J. Smart Sens. Intell. Syst.
9, 449–467 (2016).
Eddy, C. V. & Arnold, M. A. Near-infrared spectroscopy for measuring urea in
hemodialysis ﬂuids. Clin. Chem. 47, 1279–1286 (2001).

49.

50. Chung, H. et al. Simultaneous measurement of glucose and glutamine in
aqueous solutions by near infrared spectroscopy. Appl. Biochem. Biotechnol.
50, 109–125 (1995).

51. Rhiel, M. et al. Nondestructive near-infrared spectroscopic measurement of
multiple analytes in undiluted samples of serum-based cell culture media.
Biotechnol. Bioeng. 77, 73–82 (2002).

52. Cao, N. & Gao, T. X. Noninvasive tissue blood oxygenation measurement
based on near infrared spectroscopy (NIRS). In Proceedings of the 2009 3rd
International Conference on Bioinformatics and Biomedical Engineering (IEEE,
Beijing, 2009), 1–4. https://doi.org/10.1109/ICBBE.2009.5163118.

57.

Li, M. G. et al. Data fusion of Raman and near-infrared spectroscopies for the
rapid quantitative analysis of methanol content in methanol–gasoline. Energy
Fuels 33, 12286–12294 (2019).

58. Cabernard, L. et al. Comparison of Raman and Fourier transform infrared
spectroscopy for the quantiﬁcation of microplastics in the aquatic environ-
ment. Environ. Sci. Technol. 52, 13279–13288 (2018).

59. Cossel, K. C. et al. Open-path dual-comb spectroscopy to an airborne ret-

roreﬂector. Optica 4, 724–728 (2017).

60. Campanella, B., Palleschi, V. & Legnaioli, S. Introduction to vibrational spec-

61.

troscopies. ChemTexts 7, 5 (2021).
Khan, S., Le Calvé, S. & Newport, D. A review of optical interferometry
techniques for VOC detection. Sens. Actuators A: Phys. 302, 111782
(2020).

62. Brouckaert, J. et al. Planar concave grating demultiplexer fabricated on a
J. Lightwave Technol. 25,

nanophotonic silicon-on-insulator platform.
1269–1275 (2007).

63. Pottier, P., Strain, M. J. & Packirisamy, M. Integrated microspectrometer with
elliptical Bragg mirror enhanced diffraction grating on silicon on insulator.
ACS Photonics 1, 430–436 (2014).

64. Muneeb, M. et al. Demonstration of Silicon-on-insulator mid-infrared spec-
trometers operating at 3.8 μm. Opt. Express 21, 11659–11669 (2013).
65. Momeni, B. et al. An on-chip silicon grating spectrometer using a photonic

crystal reﬂector. J. Opt. 12, 035501 (2010).

66. Xie, S. J. et al. Silicon nitride/silicon dioxide echelle grating spectrometer for

operation near 1.55 μm. IEEE Photonics J. 10, 4502207 (2018).

67. Brouckaert, J. et al. Planar concave grating demultiplexer with high reﬂective
Bragg reﬂector facets. IEEE Photonics Technol. Lett. 20, 309–311 (2008).
Taha, A. M. et al. Compact MMI-based AWGs in a scalable monolithic silicon
photonics platform. IEEE Photonics J. 13, 6600306 (2021).

68.

70.

69. Dai, D. X. et al. Experimental demonstration of an ultracompact Si-nanowire-
based reﬂective arrayed-waveguide grating (de)multiplexer with photonic
crystal reﬂectors. Opt. Lett. 35, 2594–2596 (2010).
Fang, Q. et al. Folded silicon-photonics arrayed waveguide grating integrated
with loop-mirror reﬂectors. IEEE Photonics J. 10, 4900508 (2018).
Tondini, S. et al. Methods for low crosstalk and wavelength tunability in
arrayed-waveguide grating for on-silicon optical network. J. Lightwave
Technol. 35, 5134–5141 (2017).

71.

72. Pathak, S. et al. Comparison of AWGs and echelle gratings for wavelength
IEEE Photonics J. 6, 4900109

division multiplexing on silicon-on-insulator.
(2014).

73. Munk, D. et al. Eight-channel silicon-photonic wavelength division multi-
plexer with 17 GHz spacing. IEEE J. Sel. Top. Quantum Electron. 25, 8300310
(2019).

74. Xu, H. N. & Shi, Y. C. Flat-top CWdM (de)multiplexer based on MZI with bent
directional couplers. IEEE Photonics Technol. Lett. 30, 169–172 (2018).
75. Davis, J. A. et al. Novel spectral-shaping building block: a narrowband Mach-

Zehnder interferometer. Photonics Res. 8, 1059–1063 (2020).
Li, A. & Bogaerts, W. Experimental demonstration of a single silicon ring
resonator with an ultra-wide FSR and tuning range. Opt. Lett. 42, 4986–4989
(2017).
Li, A. & Bogaerts, W. Using backscattering and backcoupling in silicon ring
resonators as a new degree of design freedom. Laser Photonics Rev. 13,
1800244 (2019).
Li, A. et al. Backscattering in silicon microring resonators: a quantitative
analysis. Laser Photonics Rev. 10, 420–431 (2016).

79. Xia, Z. X. et al. High resolution on-chip spectroscopy based on miniaturized

microdonut resonators. Opt. Express 19, 12356–12364 (2011).
Shi, W. et al. Ultra-compact, ﬂat-top demultiplexer using anti-reﬂection
contra-directional couplers for CWDM networks on silicon. Opt. Express 21,
6733–6738 (2013).

76.

77.

78.

80.

53. Ayaz, H. et al. Early diagnosis of traumatic intracranial hematomas. J. Biomed.

81. Zheng, S. N. et al. A single-chip integrated spectrometer via tunable

Opt. 24, 051411 (2019).

54. Doddridge, G. D. & Shi, Z. Q. Multivariate ﬁgures of merit (FOM) investigation
on the effect of instrument parameters on a Fourier transform-near infrared
spectroscopy (FT-NIRS) based content uniformity method on core tablets. J.
Pharm. Biomed. Anal. 102, 535–543 (2015).

55. Wiercigroch, E. et al. Raman and infrared spectroscopy of carbohydrates: a
review. Spectrochimica Acta Part A Mol. Biomolecular Spectrosc. 185, 317–335
(2017).

56. Wang, H. J. et al. Note: a unibody NIR transmission probe for in situ liquid

detection. Rev. Sci. Instrum. 89, 036104 (2018).

82.

microring resonator array. IEEE Photonics J. 11, 6602809 (2019).
Faix, O. Fourier transform infrared spectroscopy.
Chemistry (eds. Lin, S. Y. & Dence, C. W.) 83–109 (Berlin: Springer, 1992).
83. Velasco, A. V. et al. High-resolution Fourier-transform spectrometer chip with
microphotonic silicon spiral waveguides. Opt. Lett. 38, 706–708 (2013).
84. Podmore, H. et al. Demonstration of a compressive-sensing Fourier-trans-

In Methods in Lignin

form on-chip spectrometer. Opt. Lett. 42, 1440–1443 (2017).

85. Herrero-Bermello, A. et al. On-chip Fourier-transform spectrometers and
machine learning: a new route to smart photonic sensors. Opt. Lett. 44,
5840–5843 (2019).

<!-- page: 18 -->

Li et al. Light: Science & Applications

 (2022) 11:174

Page 18 of 18

86.

Li, A. et al. Fabrication-tolerant Fourier transform spectrometer on silicon with
broad bandwidth and high resolution. Photonics Res. 8, 219–224 (2020).
87. Oliver, J., Lee, W. B. & Lee, H. N. Filters with random transmittance for
improving resolution in ﬁlter-array-based spectrometers. Opt. Express 21,
3969–3989 (2013).

88. Aizu, Y., Ogino, K. & Asakura, T. A laser velocimeter using a random pattern.

Opt. Commun. 64, 205–210 (1987).

89. Ojeda-Castañeda, J. & Sauceda, A. Random gratings as correlator sensors. Opt.

Lett. 22, 257–258 (1997).

90. Donoho, D. L. Compressed sensing.

IEEE Trans.

(2006).

Inf. Theory 52, 1289–1306

91. Oliver, J. et al. Improving resolution of miniature spectrometers by exploiting

107.

sparse nature of signals. Opt. Express 20, 2613–2625 (2012).

92. Chang, C. C. et al. Spectrum reconstruction for ﬁlter-array spectrum sensor

from sparse template selection. Optical Eng. 50, 114402 (2011).
Kurokawa, U., Choi, B. I. & Chang, C. C. Filter-based miniature spectrometers:
spectrum reconstruction using adaptive regularization.
IEEE Sens. J. 11,
1556–1563 (2011).

94. Chang, C. C. & Lee, H. N. On the estimation of target spectrum for ﬁlter-array

110.

93.

95.

based spectrometers. Opt. Express 16, 1056–1061 (2008).
Li, A. et al. Ultra-compact single-shot spectrometer enabled by stratiﬁed
waveguide ﬁlters. In Proceedings of the 26th Optoelectronics and Commu-
nications Conference (OSA, Hong Kong, China, 2021).

96. Redding, B. et al. Evanescently coupled multimode spiral spectrometer.

Optica 3, 956–962 (2016).

97. Zhou, H. Y. et al. Compact, submilliwatt, 2 × 2 silicon thermo-optic switch
based on photonic crystal nanobeam cavities. Photonics Res. 5, 108–112
(2017).

98. Abdelatty, M. Y., Badr, M. M. & Swillam, M. A. Compact silicon electro-optical
modulator using hybrid ITO tri-coupled waveguides. J. Lightwave Technol. 36,
4198–4204 (2018).

99. Bogaerts, W. et al. Programmable photonic circuits. Nature 586, 207–216

(2020).

100. Park, T., Jeong, Y. & Yu, K. Cascaded optical resonator-based programmable

photonic integrated circuits. Opt. Express 29, 4645–4660 (2021).

101. Winzer, P. J. & Neilson, D. T. From scaling disparities to integrated parallelism:
a decathlon for a decade. J. Lightwave Technol. 35, 1099–1115 (2017).
102. Yao, W. M., Smit, M. K. & Wale, M. J. Monolithic 300 Gb/s parallel transmitter in
InP-based generic photonic integration technology. IEEE J. Sel. Top. Quantum
Electron. 24, 6100711, https://doi.org/10.1109/JSTQE.2017.2762602 (2018).

103. Gnauck, A. H. et al. 25.6-Tb/s C+L-band transmission of polarization-
multiplexed RZ-DQPSK signals. In Proceedings of National Fiber Optic Engineers
Conference (Optical Society of America, Anaheim, 2007).

104. Hong, Y. et al. Experimental demonstration of dual O+C-Band WdM trans-
mission over 50-km SSMF with direct detection. J. Lightwave Technol. 38,
2278–2284 (2020).

105. Wonfor, A. et al. Large port count high-speed optical switch fabric for
use within datacenters [Invited]. J. Optical Commun. Netw. 3, A32–A39
(2011).

106. Cheng, Q. X. et al. Recent advances in optical technologies for data centers: a

review. Optica 5, 1354–1370 (2018).
Lacaita, A. et al. Single-photon detection beyond 1 μm: performance of
commercially available germanium photodiodes. Appl. Opt. 33, 6902–6918
(1994).

108. Michel, J., Liu, J. F. & Kimerling, L. C. High-performance Ge-on-Si photo-

detectors. Nat. Photonics 4, 527–534 (2010).

109. Billah, M. R. et al. Hybrid integration of silicon photonics circuits and InP lasers

by photonic wire bonding. Optica 5, 876–883 (2018).
Li, N. et al. Ultra-low-power sub-photon-voltage high-efﬁciency light-emitting
diodes. Nat. Photonics 13, 588–592 (2019).

111. Matsumoto, T. et al. Hybrid-integration of SOA on silicon photonics
platform based on ﬂip-chip bonding. J. Lightwave Technol. 37, 307–313
(2019).
Luo, X. S. et al. Wafer-scale dies-transfer bonding technology for hybrid III/V-
on-silicon photonic integrated circuit application. IEEE J. Sel. Top. Quantum
Electron. 22, 8200612 (2016).

112.

113. Yoon, J. et al. Heterogeneously integrated optoelectronic devices enabled by

114.

micro-transfer printing. Adv. Optical Mater. 3, 1313–1335 (2015).
Toulouse, A. et al. 3D-printed miniature spectrometer for the visible range
with a 100 × 100 μm2 footprint. Light.: Adv. Manuf. 2, 20–30 (2021).
115. Hadibrata, W. et al. Compact, high-resolution inverse-designed on-chip
spectrometer based on tailored disorder modes. Laser Photonics Rev. 15,
2000556 (2021).

116. Yu, S. L. et al. Optical Free-form couplers for high-density integrated pho-
interface. J. Lightwave Technol. 38,

tonics (OFFCHIP): a universal optical
3358–3365 (2020).
Jimenez Gordillo, O. A. et al. Plug-and-play ﬁber to waveguide connector.
Opt. Express 27, 20305–20310 (2019).

117.

118. Kita, D. M. et al. High-performance and scalable on-chip digital Fourier

transform spectroscopy. Nat. Commun. 9, 4405 (2018).
