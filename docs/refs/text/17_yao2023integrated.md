# 17 Integrated reconstructive spectrometer with programmable photonic circuits

- PDF: `docs/refs/papers/17_yao_2023_integrated_reconstructive_spectrometer.pdf`
- Authors: Yao, Chunhui; Xu, Kangning; Zhang, Wanlu; Chen, Minjia; Cheng, Qixiang; Penty, Richard
- Year: 2023
- Venue: Nature Communications
- DOI: 10.1038/s41467-023-42197-3

<!-- page: 1 -->

Article

https://doi.org/10.1038/s41467-023-42197-3

Integrated reconstructive spectrometer with
programmable photonic circuits

Received: 7 May 2023

Accepted: 29 September 2023

Chunhui Yao1, Kangning Xu2, Wanlu Zhang1, Minjia Chen 1,
Qixiang Cheng 1,2 & Richard Penty1

Check for updates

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

Optical spectroscopic sensors are a powerful tool to reveal light-matter
interactions in many ﬁelds. Miniaturizing the currently bulky spectrometers
has become imperative for the wide range of applications that demand in situ
or even in vitro characterization systems, a ﬁeld that is growing rapidly. In this
paper, we propose a novel integrated reconstructive spectrometer with pro-
grammable photonic circuits by simply using a few engineered MZI elements.
This design effectively creates an exponentially scalable number of uncorre-
lated sampling channels over an ultra-broad bandwidth without incurring
additional hardware costs, enabling ultra-high resolution down to single-digit
picometers. Experimentally, we implement an on-chip spectrometer with a
6-stage cascaded MZI structure and demonstrate <10 pm resolution with
>200 nm bandwidth using only 729 sampling channels. This achieves a
bandwidth-to-resolution ratio of over 20,000, which is, to our best knowledge,
about one order of magnitude greater than any reported miniaturized
spectrometers to date.

to compact optical

The past decades have witnessed an ever-growing demand for in situ,
in vitro and in vivo spectroscopic measurement techniques to facilitate
various applications, ranging from wearable healthcare monitoring,
imaging
portable chemical sensing tools,
systems1,2. This trend has propelled the rapid progression of minia-
turized optical spectrometers in both academia and industry. The
development of mini- or micro- spectrometers follows the same
principles as for their benchtop counterparts3,4, including wavelength
demultiplexing spectrometers (WDSs) with dispersive elements or
narrowband ﬁlters, and spatial or temporal heterodyne Fourier trans-
form spectrometers (FTSs). With the advances in nano-fabrication
technologies, these schemes were later applied to photonic integrated
circuits (PICs) for on-chip spectrometry, enabling signiﬁcantly reduced
device footprints5. Nevertheless, due to physical constraints on avail-
able chip area, number of building blocks, and/or power consumption,
their performance, especially the resolution and bandwidth, is inevi-
tably bounded. For example, the WDSs, including those based on
arrayed waveguide gratings6, echelle diffraction gratings7, or tunable
narrowband resonantors8–10, spectrally decompose the incident light

into spatial or temporal detection channels. This results in a strict one-
to-one linear mapping between the spectral pixels and channel num-
ber. Consequently, the pixel number, i.e., the bandwidth-to-resolution
ratio, is ultimately bounded by the minimum detectable power per
channel. On-chip FTSs also suffer the trade-off between performance
and resource consumption, as the resolution is inversely proportional
to the optical path length or the maximum driving voltage, while the
bandwidth depends on large interferometer arrays or complex
wavelength-division-multiplexing (WDM) strategies11–13. A clear per-
formance boundary can be seen that the reported on-chip WDSs and
FTSs to date typically have a moderate bandwidth-to-resolution ratio
in the range from tens to hundreds, with a few exceptions reaching a
few thousands14–16.

In recent years, the emergence of reconstructive spectrometers
(RSs) have revolutionized this ﬁeld by leveraging computational
algorithms to ease the hardware burden in conventional schemes17.
Speciﬁcally, RSs follow a global sampling strategy whereby they use a
limited number of sampling channels encoded with varied spectral
responses to sample the entire incident spectrum and recover a larger

1Centre for Photonic Systems, Electrical Engineering Division, Department of Engineering, University of Cambridge, Cambridge CB3 0FA, UK. 2GlitterinTech
Limited, Xuzhou 221000, China.

e-mail: qc223@cam.ac.uk

Nature Communications |

 (2023) 14:6376

1

<!-- page: 2 -->

Article

https://doi.org/10.1038/s41467-023-42197-3

number of spectra pixels by solving inverse problems. This naturally
facilitates the development of on-chip RSs as fewer resources are
required. For example, various RS designs have been proposed based
on nanophotonic structures, such as random scattering media18–20,
metasurfaces21, or photonic crystal-based ﬁlter arrays22, to allow
compact footprints. However, as they require the incident light to be
passively split into many physical detection channels, the channel
numbers are inevitably restricted due to the power splitting loss.
Researchers have also explored active RSs using lumped structures
with tunable sampling spectral responses, including detector-only RSs
with tunable absorption spectra23,24, ﬁlter-based RSs with MEMS25 and
thermally tunable resonance cavities26,27. However, as the sampling
channels are generated by setting different levels of driving powers to
alter the waveform, they inevitably suffer from a poor decorrelation
with each other, resulting in a compromised resolution (typically on
the order of nanometers27,28) and limited scalability. In our earlier work,
we introduce an RS design that utilizes a reconﬁgurable network with
distributed micro-ring resonator ﬁlters to create well-decorrelated
sampling responses, while its bandwidth is constrained by the
switching network, and the resolution has a trade-off against device
complexity29. So far, the reported on-chip RS schemes haven’t shown a
deﬁnitive performance advantage over the WDSs and FTSs.

In this paper, we ﬁrst reveal that in order to fully harness the
beneﬁts of a global sampling strategy in RSs and facilitate ultra-high
spectroscopic performance, a substantial number of broadband sam-
pling channels with desirable spectral responses is necessary. To fulﬁll
this target while minimizing the on-chip resource consumption, we
present a powerful RS scheme based on a programmable photonic
sampling circuit comprising multiple stages of
tunable inter-
ferometers. In our design, each interferometer’s spectral properties
are engineered to achieve an overlaid transmission spectrum with
rapid pseudo-random ﬂuctuations, enabling a small auto-correlation
width that enhances global sampling efﬁciency. By programming the
phase shift of each interferometer individually, the resultant trans-
mission spectra can be temporally decorrelated, enabling sampling
channels with low cross-correlation. More attractively, in such a cas-
cading conﬁguration, the total number of sampling channels (corre-
sponds to the overall combination of phase shifts), can exponentially
expand with an increase in either the number of interferometer stages
or phase states per interferometer, while improving the sampling
performance per channel. Thereby, with only a few waveguide com-
ponents, hundreds or even thousands of high-performance sampling
channels can be efﬁciently generated to escalate the spectrometer
resolution, reaching down to single-digit picometers. Experimentally,
we implement a 6-stage device with unbalanced Mach-Zehnder inter-
ferometers (MZIs) on a commercial Silicon Nitride (SiN) photonic
integration platform and show that 729 sampling channels are sufﬁ-
cient for attaining an ultra-high resolution of <10 pm over a broad
bandwidth of >200 nm, i.e., a bandwidth-to-resolution ratio of over
20,000. This is, to our best knowledge, about one order of magnitude
greater than any reported miniaturized spectrometers, being com-
parable to or even exceeding many commercial benchtop spectrum
analyzers30. It is, however, noted that the experimentally resolved
resolution and bandwidth are limited by the available lab equipment.
We thus further investigate the device’s capability via rigorous simu-
lations that predict <5 pm resolution. Meanwhile, by utilizing
dispersion-engineered waveguide components, we showcase that the
device bandwidth could be readily enhanced to >400 nm. The recon-
ﬁgurability of our design offers users the versatility to customize the
device to achieve performance trade-offs on resolution, reconstruc-
tion accuracy, sampling time, and computational complexity by
grouping different combinations of sampling channels, covering the
application scenarios from identifying signature spectral peaks with
acceptable levels of performance31 to relative metrology with ultra-
high resolution and low errors32.

Results
Principle and design
For RSs, the output power intensity I of an unknown incident spectrum
Φ λð Þ propagating through a broadband sampling channel with a
transmission spectral response T λð Þ can be described as:

Z

I =

T λð ÞΦ λð Þdλ

ð1Þ

Likewise, M sampling channels encoded with distinctive spectral
responses correspond to M power intensities to be detected, such that
the Eq. (1) can be discretized and expressed in a matrix format, as:

IM × 1 = T M × N

Φ

N × 1

ð2Þ

where N denotes the number of spectral pixels in the wavelength
domain, while T M × N is the well-known transmission matrix. Accord-
ingly, Φ λð Þ can be reconstructed by solving the inverse problem
deﬁned by Eq. (2), even under the case when the sampling number M is
considerably smaller than the dimension of incident spectrum N (i.e.,
an underdetermined problem where M≪N), which points out the
advantage of the global sampling strategy of RSs. Conventional ways of
solving an inverse problem can be expressed as33:

Minimize jI (cid:2) TΦj

2 subject to 0 ≤ Φ ≤ 1

ð3Þ

In practice, to reduce the ill-conditioning of the undetermined
problem, Eq. (3) is often modiﬁed by adding additional regularization
terms, such as the modiﬁed Tikhonov regularization34, to be written as:

Minimize jI (cid:2) TΦj

2 + α jΓΦj

2 subject to 0 ≤ Φ ≤ 1

ð4Þ

where α is the regularization weight and Γ is a difference-operator that
calculates the derivative of Φ, which helps effectively mitigate the
reconstruction errors induced by noise. The concept of compressive
sensing (CS) can be borrowed to help understand the reconstruction in
underdetermined systems (please ﬁnd more discussions in Supple-
mentary Section S1). As revealed by CS theories, the minimum number
of sampling channels (i.e., M) required to reconstruct an N-dimension
incident spectrum is proportional to A log N, where A is a constant
related to the design of transmission matrix35,36. In other words, a
properly engineered transmission matrix could leverage a large
number of spectral pixels with limited sampling channels, hence
enabling a high bandwidth-to-resolution ratio. Numerically, we use
auto-correlation and cross-correlation to assess the performance of
transmission matrices. The auto-correlation function of a transmission
matrix is written as18:

C 4λð

Þ =

(cid:2)

*

(cid:2)

Iðλ,kÞIðλ + 4λ,kÞ
λ
(cid:3)
(cid:2)
λ Iðλ + 4λ,kÞ

(cid:3)
Iðλ,kÞ

(cid:3)

+

(cid:2) 1

λ

k

ð5Þ

h

where Iðλ,kÞ is the transmission intensity at channel k for wave-
i corresponds to the average over wavelengths or
length λ, and (cid:3) (cid:3) (cid:3)
channels. The half-width-half-maximum (HWHM) of C 4λð
Þ, namely
the auto-correlation width δλ, represents the wavelength shift that
is sufﬁcient to reduce the degree of correlation of individual
sampling channels by half, indicating the capability of distinguish-
ing adjacent wavelength pixels. Thus, δλ is usually regarded as an
important performance indicator for the sampling channels37.
However, it should be noted that the resolution of the spectrometer
system is jointly determined by many other factors including
number of sampling channels, algorithm performance, signal-to-
noise ratio (SNR), and etc.29,38,39. In the following, we show that
the resolved resolution can signiﬁcantly exceed the value of
δλ by employing a sufﬁcient number of sampling channels.

Nature Communications |

 (2023) 14:6376

2

<!-- page: 3 -->

| Article |     |     |     |     |     |     |     |     | https://doi.org/10.1038/s41467-023-42197-3 |     |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- | --- | ------------------------------------------ | --- | --- | --- |
|         |     |     |     |     |     |     | Φ   |     |                                            |     | Φ   |     |
Cross-correlation, on the other hand, denotes the similarity where is the reconstructed spectrum and is the reference.
0
betweendifferentchannels. Notably,arelativeerrorlowerthan0.1istypicallyconsideredasastrict
Mathematically,themostidealtransmissionmatrixshouldfollow benchmarkindicativeofhighaccuracy10,26,29,38,41.AsshownbyFig.1b,
anindependentrandomdistribution36,37,i.e.,thetransmissioninten- therelativeerrorεcontinuouslydecreaseswithanincreasingnumber
sitiesateachspecificwavelengtharediscretelyindependentamong of sampling channels, reaching <0.02 when the channel number
channelstoensurethatboththevalueofδλandtheaveragedcross-
exceeds200.
correlationcanbesuppressedclosetozero.This,however,cannotbe The above simulation results clearly illustrate the necessity of
physically achieved since the spectral response of any photonic scalingtohundreds,oreventhousandsofhighperformancesampling
structures is continuous. Therefore, to explore the performance channels to approachanRS performancewith ultra-high resolution
boundaryofRSsasaguideforpracticaldesigns,werandomlygenerate andaccuracy.Toefficientlymeetsucharequirement,here,wepro-
a group of broadband, continuous sampling channels with rapid pose a programmable design cascading multiple stage of tunable
spectralfluctuationsovera200nmwavelengthrange(hencefeaturing interferometers.Figure2aschematicallyshowstheimplementationof
lowδλandcross-correlation)toapproximatetheidealtransmission
ourdesignviaaseriesof1×1unbalancedMZIs.Insuchasystem,the
matrix,asshowninSupplementaryFig.1a.Theδλofallmatricesisset
|                                                              |           |     |                    |                        |     | transmission |     | spectrumofan |     | arbitraryMZIstagei | can bedescribed |     |
| ------------------------------------------------------------ | --------- | --- | ------------------ | ---------------------- | --- | ------------ | --- | ------------ | --- | ------------------ | --------------- | --- |
| at0.2nm,whiletheaveragedcross-correlationisbelow0.05,serving |           |     |                    |                        |     | as42:        |     |              |     |                    |                 |     |
| as a reasonable                                              | benchmark |     | for reconstructive | spectrometers18,20,26. |     |              |     |              |     |                    |                 |     |
Detailed procedures for generating these matrices are provided in T =ρ2+ð1(cid:2)ρÞ2(cid:2)2ρð1(cid:2)ρÞcosðβ4L +δÞ ð7Þ
|     |     |     |     |     |     |     |     | i   |     |     | i i |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
SupplementarySectionS1.Accordingly,wefirsttesttherelationship
betweenthenumberofsamplingchannelsandtheRSresolutionby wheretheamplitudeoftheperiodicoscillationtermcosðβ4L +δÞ
i i
isdeterminedbythepowerspittingratioρofthedirectionalcou-
solvingdualspectrallineslocatedattwoadjacentwavelengthpixels
| (theRayleighCriterion,i.e.,theresolutionbeingequaltoλ |     |     |     |     |           | =N)    |       |           |            |     |                       | 4L  |
| ----------------------------------------------------- | --- | --- | --- | --- | --------- | ------ | ----- | --------- | ---------- | --- | --------------------- | --- |
|                                                       |     |     |     |     | bandwidth | plers, | while | its phase | is decided | by  | the length difference | i   |
betweenthetwoarmsaswellastherelativephaseshiftδ.There-
basedonEq.(4).Here,CVXconvexoptimizationalgorithmisusedfor
i
thespectrumrecoveryinsimulations40.Figure1aplotsthenumberof fore,byengineeringthespectralpropertiesofeachMZI,suchasthe
samplingchannelsrequiredtoreconstructvaryingnumbersofspec- free spectral range (FSR) and extinction ratio (ER), and phase-
tralpixels.ItcanbeseenthatasthetargetspectralpixelNincreases, tuning of individual MZI stage, the waveform of the overlaid
i.e.,theresolutiongraduallyimproves,therequiredchannelnumberM transmission spectrum can be fully manipulated. Specifically, we
ascendsinastepwisefashion.ThisfindingagreeswiththeCStheoryas introducedistinctlengthdifferencesinvariousMZIstagestocreate
M∼OðAlogNÞ.Specifically,whenNisrelativelysmallandAcouldbe
|     |     |     |     |     |     | interferograms |     | with | different | FSRs, | such that the cascaded |     |
| --- | --- | --- | --- | --- | --- | -------------- | --- | ---- | --------- | ----- | ---------------------- | --- |
considered as a low-value constant, M exhibits a gradual but slow interferogram no longer displays the original periodicities and
growth as N expands over long intervals, reflecting the logarithmic exhibitsapseudo-randomfluctuationinthewavelengthdomain,as
relationship between M and N. As N growslarger, the changes in A shownbytheinsetsinFig.2a.TheERsarealsotailoredtomaximize
become more pronounced, such that even a small increment in N thefluctuationrangeofthecascadedinterferogram,facilitatinga
resultsinasubstantialincreaseinM(seefurtherdiscussionsinSup- high sampling efficiencywithlowexcessloss.Thermo-optic(TO)
plementarySectionS1).Forexample,asillustratedinFig.1a,a12pm phaseshiftersareimplementedontheMZIarmstotunethephase
resolutioncanbeachievedusingaround50samplingchannels;how- of each interferogram, thereby de-correlating different sampling
ever, to further improve the resolution to <9pm, more than 300 channels. Thus, by temporally programming different combina-
channels are needed. Besides, we also investigate the impact of tions of phase shifts, the cascaded interferogram can exhibit
channelnumberonthereconstructionerrorbyrecoveringabroad- uniquespectraresponses,yieldingatransmissionmatrixwithlow
bandinputspectrum(withaconstantspectralpixelnumberNsetas cross-correlation,asshowninFig.2b.Furtherdetailsregardingthe
5000).SimulationdetailsareelaboratedinSupplementarySectionS1. MZIs’parameterdesign,TOphasetuning,andpowerefficiencycan
Here,theL2-normrelativeerrorεisutilizedtoquantifythespectrum befoundinSupplementarySectionS2.Asthephaseshiftofeach
metric2,10, MZIstagecanbetunedindividuallyfrom0to2π,theoveralltuning
| reconstruction | accuracy | as  | a widely adopted |     |     | which is |     |     |     |     |     |     |
| -------------- | -------- | --- | ---------------- | --- | --- | -------- | --- | --- | --- | --- | --- | --- |
definedasfollows:
|     |     |     |     |     |     | state | (i.e., | the total | number | of temporal | sampling channels) |     |
| --- | --- | --- | --- | --- | --- | ----- | ------ | --------- | ------ | ----------- | ------------------ | --- |
featuresanexponentialscalability,as:
jjΦ (cid:2)Φjj
|     |     | ε=  | 0 2 |     |     | ð6Þ |     |     | N   | =P Nstage |     | ð8Þ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- | --- |
ch state
jj Φ jj
|     |     |     | 0 2 |                 |     |      |     |     |     |     |     |     |
| --- | --- | --- | --- | --------------- | --- | ---- | --- | --- | --- | --- | --- | --- |
|     |     | a   |     | Resolution (pm) |     | b    |     |     |     |     |     |     |
|     |     |     | 40  | 20              | 10  | 6.67 |     |     |     |     |     |     |
1000
Spectral pixel N = 5000
|     |     |                  |     | Resolution @ ~9 pm |     |     | ε rorre noitcurtsnoceR |     |     |     |     |     |
| --- | --- | ---------------- | --- | ------------------ | --- | --- | ---------------------- | --- | --- | --- | --- | --- |
|     |     | M rebmun lennahC |     |                    |     |     | 0.2                    |     |     |     |     |     |
100
|     |     |     | Resolution @ ~12 pm |     |     |     | 0.1 |     |     |     |     |     |
| --- | --- | --- | ------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ε 0.02
0.0
10
|     |     |     | 5000 | 10000            | 20000 | 30000 | 0   | 200              | 400 | 600 |     |     |
| --- | --- | --- | ---- | ---------------- | ----- | ----- | --- | ---------------- | --- | --- | --- | --- |
|     |     |     |      | Spectral pixel N |       |       |     | Channel number M |     |     |     |     |
Fig.1|ImpactofthesamplingchannelnumberonRSperformance.Simulation and(b)therelationshipbetweenreconstructionerrorsandthesamplingchannel
analysesregarding(a)thenumberofsamplingchannelsutilizedtoreconstruct number,respectively,basedonrandomlygeneratedhigh-performancetransmis-
| varyingnumbersofspectralpixels(i.e.,toachievedifferentlevelsofresolution), |     |     |     |     |     | sionmatrices. |     |     |     |     |     |     |
| -------------------------------------------------------------------------- | --- | --- | --- | --- | --- | ------------- | --- | --- | --- | --- | --- | --- |
3
| NatureCommunications|(        2023)1  |     |     | 4:6376  |     |     |     |     |     |     |     |     |     |
| ------------------------------------- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

<!-- page: 4 -->

| Article |     |     |     |     |     |     |     | https://doi.org/10.1038/s41467-023-42197-3 |     |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- | ------------------------------------------ | --- | --- | --- |
a
|     |     | Stage1 |     | Stage2 |     |     |     |     | StageN |     |     |
| --- | --- | ------ | --- | ------ | --- | --- | --- | --- | ------ | --- | --- |
1storderinterferogram 2ndorderinterferogram Cascadedinterferogram
...
| In  |     |     |     |     |     |     |     |     |     |     | Out |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Directional
CouplerPair
∆
1
∆
2
∆
Thermo-optic PhaseShifter
b
|     |     | Spectrumreconstruction |     |     |     |     |     | Channeldecorrelation |     |            |     |
| --- | --- | ---------------------- | --- | --- | --- | --- | --- | -------------------- | --- | ---------- | --- |
|     |     |                        |     |     |     |     |     |                      |     | cos( ∆ 1 + | 1 ) |
+⋯
|     |     |     |     |     |     |     |     |     |     | ⋯        | noitalupinam esahp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | -------- | ------------------ |
|     |     |     |     |     |     |     |     |     |     | cos( ∆ + | )                  |
murtcepstupnI
snoitceted DP
|     | =   |                    |     | .   |     |     |     |     |     |          |     |
| --- | --- | ------------------ | --- | --- | --- | --- | --- | --- | --- | -------- | --- |
|     |     | Transmissionmatrix |     |     |     |     |     |     |     | cos( ∆ + | ′)  |
1 1
|     |     |     |     |     |     |     |     | +⋯  |     | ⋯        |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | -------- | --- |
|     |     |     |     |     |     |     |     |     |     | cos( ∆ + | ′)  |
1
|     |     |     |     | ax  |     |          | @   | 1            | @   | 2 ax |     |
| --- | --- | --- | --- | --- | --- | -------- | --- | ------------ | --- | ---- | --- |
| c   |     |     | d   |     |     |          |     | e            |     |      |     |
|     |     |     | 0.3 |     |     |          |     | 1.0          |     |      |     |
|     |     | 1.0 |     |     |     | Nstage=4 |     | noissimsnarT |     |      |     |
0.8
N s t a g e = 5
| λδhtdiwnoitalerroc-otuA |     | )λ∆(C 0.5 ẟλ=0.58nm |                   |     |     | N        | = 6 | 0.6 |     |     |     |
| ----------------------- | --- | ------------------- | ----------------- | --- | --- | -------- | --- | --- | --- | --- | --- |
|                         | 0.8 |                     | noitalerroc-ssorC |     |     | s t a g  | e   |     |     |     |     |
|                         |     |                     |                   |     |     | Nstage=7 |     | 0.4 |     |     |     |
Nstage=8
|     |     | 0.0 |     |     |     |     |     | 0.2 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
0.0
|     | 0.6 | 0 1    | 2 3 0.2 |     |     |     |     |              | 1440 1480 | 1520 1560       | 1600 |
| --- | --- | ------ | ------- | --- | --- | --- | --- | ------------ | --------- | --------------- | ---- |
|     |     | ∆λ(nm) |         |     |     |     |     | 1.0          |           |                 |      |
|     |     |        |         |     |     |     |     | noissimsnarT |           | Closestchannels |      |
0.8
0.6
|     | 0.4 |     |     |     |     |     |     | 0.4 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
0.2
|     |     |       | 0.1 |     |       |     |     | 0.0  |                |           |      |
| --- | --- | ----- | --- | --- | ----- | --- | --- | ---- | -------------- | --------- | ---- |
|     | 4   | 5 6 7 | 8   | 2 3 | 4 5   | 6   | 7   | 1500 | 1510           | 1520 1530 | 1540 |
|     |     | N     |     |     | P     |     |     |      | Wavelength(nm) |           |      |
|     |     | stage |     |     | state |     |     |      |                |           |      |
Fig.2|Spectrometerdesignandsimulation.aSchematicofourproposedpro- simulatedusingthespectrometerdesignswithdifferentstagenumbers.Theinset
showstheauto-correlationfunctionofa6-stagedesignwithaδλof0.58nm.
grammablespectrometerwithmultiplestagesofunbalancedMZIs,eachwitha
singularinputandoutputport.Theinsetsshowtheincreasingspectralrandomness dAveragedcross-correlationbetweenthesamplingchannelsgeneratedbyspec-
inthecascadedinterferogram.bConceptillustrationofthetransmissionmatrix trometerdesignswithvaryingnumbersofMZIstagesandphasestatesperstage.
generatedthroughtemporalphasemanipulation.Theinsetsdepicttwoexemplary eSeveralexamplechannelspectralresponsesfroma6-stagespectrometerdesign
samplingchannelswithdifferentcombinationsofphaseshifts,thusexhibiting with3phasetuningstatesperstage.Theredsolidanddashedlinesrepresentthe
| decorrelatedspectralresponses.Thetwodashedlinesatλ |     |     | andλ |     |     |     |     |     |     |     |     |
| -------------------------------------------------- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
1 2 highlightthe closestpairofsamplingchannelsthathavediversephasetuningatonlyonestage,
differencesofphaseshifts.cAuto-correlationwidthδλofthesamplingchannels butstillfeatureasignificantspectraldifference.
where N and N represent the channel and stage number, N andP andcalculatetheirauto-andcross-correlations(see
|     | ch stage |     |     |     | stage |     | state |     |     |     |     |
| --- | -------- | --- | --- | --- | ----- | --- | ----- | --- | --- | --- | --- |
respectively.P denotesthenumberofphasetuningstatesperMZI SupplementarySectionS2formoredetails).AspresentedbyFig.2c,
state
stage.Forexample,4096samplingchannelsareeasilygeneratedina the auto-correlation width δλ continuously decreases with a larger
6-stagedesignwith4phasestatesperstage(i.e.,0,π/2,π,and3π/2). stagenumber,indicatinganenhancedsamplingefficiencyperchannel
To further quantify the performance, we simulate the channel (notethattheP isirrelevanttoauto-correlationasphaseshifting
state
spectralresponsesofourprogrammablespectrometerswithdifferent does not affect channel’s waveform). Figure 2d plots the averaged
4
| NatureCommunications|(        2023)1  |     | 4:6376  |     |     |     |     |     |     |     |     |     |
| ------------------------------------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

<!-- page: 5 -->

| Article |     |     |     |     |     |     | https://doi.org/10.1038/s41467-023-42197-3 |     |     |
| ------- | --- | --- | --- | --- | --- | --- | ------------------------------------------ | --- | --- |
| a       |     |     |     |     |     | b   |                                            |     |     |
|         |     |     |     |     | In  |     | UHNA-Fiber array                           |     |     |
TO phase
shifters
Out
|     | Stage1 Stage2 | Stage3 Stage4 | Stage5 | Stage6 |     |     |     |     |     |
| --- | ------------- | ------------- | ------ | ------ | --- | --- | --- | --- | --- |
Coupling region
200 μm
| c   |     |     | d       |     |     |     | e   |     |     |
| --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- |
|     |     |     | 1.0 1.0 |     |     |     | 1.0 |     |     |
700
rebmun lennahC
noissimsnarT 0.8
500
)λ∆(C
|     |     |     | 0.6 |     |     |     |     | ẟλ=0.75 nm |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------- | --- |
|     |     |     | 0.5 |     |     |     | 0.5 |            |     |
| 300 |     |     | 0.4 |     |     |     |     |            |     |
0.2
100
|      |                 |           | 0.0 0.0 |      |                 |           | 0.0 |        |     |
| ---- | --------------- | --------- | ------- | ---- | --------------- | --------- | --- | ------ | --- |
| 1430 | 1470 1510       | 1550 1590 |         | 1430 | 1470 1510       | 1550 1590 | 0   | 1      | 2 3 |
|      | Wavelength (nm) |           |         |      | Wavelength (nm) |           |     | ∆λ(nm) |     |
Fig.3|Fabricatedspectrometeranditscalibration.aMicroscopeimageofthe channels.dTransmissionspectraofseveralrepresentativesamplingchannels,
fabricatedon-chipspectrometerina6-stagedesignwithenlargedviewsofaMZI exhibitingthepseudo-randomfluctuationsinthewavelengthdomain.eThecal-
stageandadirectionalcoupler.bPhotographofthephotonicchipwirebondedto culatedspectralauto-correlationfunctionbetween729channelswithaδλ
| acustomizedPCBboard.AnUHNA-fiberarrayisusedfortheopticalcoupling. |     |     |     |     | of0.75nm. |     |     |     |     |
| ----------------------------------------------------------------- | --- | --- | --- | --- | --------- | --- | --- | --- | --- |
cNormalizedtransmissionmatrixoftheprogrammablespectrometerwith729
cross-correlation between one specific sampling channel to all the tobelarger.Accordingly,allmeasuredspectraarereconstructedover
other channels generated from the designs with varying N and sucha200nmspectralrange.Theminoroveralldownwardtrendin
stage
P . It can be seen that the averaged cross-correlation also sig- the transmission can be attributed to the dispersion effect of the
state
nificantlydecreaseswithanincreasingnumberofMZIstage,reaching directionalcoupler,whichexhibitsaslightincreaseinsplittingratioat
<0.2withover6stages.AlargerP state couldalsohelpdecreasethe longer wavelengths. This can be further improved by employing
cross-correlation, and it gradually converges when P exceeds 4. dispersion-engineered components, such as curved directional cou-
state
Thanks to these attractive features, the sampling channels of our plers,tofacilitateaflatsplittingratiooverabroaderbandwidthrange.
spectrometercouldbeexponentiallyscaledup,whileenjoyingeven Detailed discussion of various directional coupler designs can be
bettersamplingperformanceperchannel.Figure2eplotsthesimu- found in Supplementary Section S2. Moreover, in Supplementary
latedtransmissionspectraofseveralrepresentativesamplingchannels SectionS3,weshowthatbyemployingcurveddirectionalcouplers,
in a 6-stage design with 3 tuning states per stage (owning a δλ of thedevicebandwidthcouldbefurtherextendedtoover400nm.Note
0.58nmandaveragedcross-correlationof0.176),illustratingahigh thatthedispersionfromtheconnectingwaveguideshasanegligible
degreeofspectralrandomnessandsufficientdecorrelationbetween
|     |     |     |     |     | impact on | the device performance, | as  | it is incorporated | as part of |
| --- | --- | --- | --- | --- | --------- | ----------------------- | --- | ------------------ | ---------- |
samplingchannels. spectralresponses.Theδλofauto-correlationfunctioniscalculatedto
be0.75nm,asshownbyFig.3e,whiletheaveragedcross-correlationis
Experimentalcharacterization aslowas0.169,bothvaluesbeingingoodagreementwiththesimu-
| Figure3ashowsthemicroscopephotoofthefabricatedspectrometer. |     |     |     |     | lationresults. |     |     |     |     |
| ----------------------------------------------------------- | --- | --- | --- | --- | -------------- | --- | --- | --- | --- |
In thisdemonstration,weimplement a 6-stage design with 3phase Totestthespectrometerperformance,wefirstlaunchaseriesof
settingsperstage(i.e.,729samplingchannelsintotal)asabalanced distributed feedback laser diode signals at different wavelengths as
choiceamongthedeviceperformance,measurementtimeandcom- narrowband inputs. An electrical control system based on a micro-
putationalcomplexity.TheinsetspresenttheenlargedviewsofanMZI controllerunitisprogrammedtoautomaticallydeploythebiasvol-
stageandadirectionalcoupler.Thechipisconnectedtocustomized tages for the configuration ofall sampling channels and collectthe
PCBboardsviawire-bondingforelectricalfan-out,whileanUltra-high- real-time output signal intensity from a photodiode. The time for
NA(UHNA)fiberarrayisusedforedgecoupling,asshowninFig.3b. thewholesetofmeasurementsiswithinonly0.8seconds(seemore
Firstly,wecalibratealltheMZIsandderivealook-uptablethatdetails detailsabouttheexperimentalset-upinSupplementarySectionS4).
thebiasvoltagesrequiredforthephasemanipulationofeachstage. Figure4adepictsthereconstructedlasersignalswiththecalculated
| Thetransmissionmatrixisthencalibratedbylaunchingtheamplified |     |     |     |     |                | ε       |               |           |                 |
| ------------------------------------------------------------ | --- | --- | --- | --- | -------------- | ------- | ------------- | --------- | --------------- |
|                                                              |     |     |     |     | relative error | ranging | between 0.026 | to 0.062, | indicating high |
spontaneous emission (ASE) of a semiconductor optical amplifier reconstruction accuracy. The full-width-half-maximums (FWHMs) of
(SOA)throughthechipandmeasuringthespectralresponsesfordif- the resolved peaks at different wavelength locations maintain con-
ferentsamplingchannels using a commercialspectrumanalyzer,as sistentlyatabout10pm.Toverifytheresolutionofourdevice,wealso
shown in Fig. 3c. Figure 3d plots several examples of the sampling simultaneouslylaunchtwocloselasersignalsasdual-peakinputs.We
channels,showingthepseudo-randomfluctuationsinthewavelength gradually reduce the spacing between the two spectral lines from
domain.Here,thecalibrationisperformedwithina200nmspectral 100pmto10pmtoconductaconvergencetest,asshownbyFig.4b.It
windowfrom1410nmto1610nm,whichislimitedbythebandwidthof canbeseenthatallthepeakintensitiescanbewelldistinguishedwitha
theASEsource—theactualbandwidthofthespectrometerisexpected relativeerrorlowerthan0.056ataspacingof10pm,illustratingan
5
| NatureCommunications|(        2023)1  |     | 4:6376  |     |     |     |     |     |     |     |
| ------------------------------------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |

<!-- page: 6 -->

| Article |     |     |     |     |     |     |     |     |     | https://doi.org/10.1038/s41467-023-42197-3 |     |     |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------------------------------------------ | --- | --- | --- | --- |
a
1.0
ytisnetnidezilamroN 1506.14nm 1528.73nm 1550.14nm 1562.35nm 1607.99nm
0.8
0.6
0.4
0.2
|     |     | ε=0.026 |     |     | ε=0.047 |     | ε=0.036 |     |     | ε=0.041 |     |     | ε=0.062 |     |
| --- | --- | ------- | --- | --- | ------- | --- | ------- | --- | --- | ------- | --- | --- | ------- | --- |
0.0
1505.9 1506.4 1528.5 1529.0 1549.9 1550.4 1562.2 1562.7 1607.8 1608.3
Wavelength(nm)
b
1.0
Reconstruction
|     | Reference |     | ∆λ=100pm |     |     | ∆λ=50pm |     |     | ∆λ=20pm |     |     |     | ∆λ=10pm |     |
| --- | --------- | --- | -------- | --- | --- | ------- | --- | --- | ------- | --- | --- | --- | ------- | --- |
ytisnetnidezilamroN 0.8
0.6
0.4
| 0.2 |     |     | ε=0.046 |     |     | ε=0.045 |     |     | ε=0.056 |     |     |     | ε=0.030 |     |
| --- | --- | --- | ------- | --- | --- | ------- | --- | --- | ------- | --- | --- | --- | ------- | --- |
0.0
1545.2 1545.4 1545.6 1545.8 1545.2 1545.4 1545.6 1545.8 1545.2 1545.4 1545.6 1545.81545.2 1545.4 1545.6 1545.8
|     |     | Wavelength(nm) |     |     | Wavelength(nm) |     |     | Wavelength(nm) |     |     |     | Wavelength(nm) |     |     |
| --- | --- | -------------- | --- | --- | -------------- | --- | --- | -------------- | --- | --- | --- | -------------- | --- | --- |
c
|     | Reconstruction |     |           |     | 1.0 |     |     |     |     |     |           | 1.0 |     |     |
| --- | -------------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --------- | --- | --- | --- |
|     |                |     | 1527.61nm |     |     |     |     |     |     |     | 1546.52nm |     |     |     |
ytisnetnidezilamroN Reference
| 1.0                 |                |      |                | ∆λ=10pm | 0.5  |               | 1.0                 |                |     | ∆λ=10pm        |     | 0.5  |         |        |
| ------------------- | -------------- | ---- | -------------- | ------- | ---- | ------------- | ------------------- | -------------- | --- | -------------- | --- | ---- | ------- | ------ |
|                     |                |      |                |         | 0.0  |               |                     |                |     |                |     | 0.0  |         |        |
|                     |                |      |                |         |      | 1545.4 1545.6 |                     |                |     |                |     |      | 1545.4  | 1545.6 |
| 0.5                 |                |      |                |         |      |               | 0.5                 |                |     |                |     |      |         |        |
|                     |                |      |                |         |      | ε=0.074       |                     |                |     |                |     |      | ε=0.060 |        |
| 0.0                 |                |      |                |         |      |               | 0.0                 |                |     |                |     |      |         |        |
|                     | 1510           | 1520 | 1530           | 1540    | 1550 | 1560          |                     | 1540           |     | 1545           |     | 1550 |         | 1555   |
|                     |                |      | Wavelength(nm) |         |      |               |                     |                |     | Wavelength(nm) |     |      |         |        |
| d                   |                |      |                |         |      |               | e                   |                |     |                |     |      |         |        |
| 1.0                 |                |      |                |         |      |               | 1.0                 |                |     |                |     |      |         |        |
|                     | Reconstruction |      |                |         |      |               |                     | Reconstruction |     |                |     | 40   |         |        |
| ytisnetnidezilamroN | Reference      |      |                |         |      |               | ytisnetnidezilamroN | Reference      |     |                |     |      |         |        |
| 0.8                 |                |      |                |         |      |               | 0.8                 |                |     |                |     |      |         |        |
20
| 0.6 |     |     |     |     |     |     | 0.6 |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
0
| 0.4 |     |     |     |     |     |         | 0.4 |     |     |     |     |     | 1562.2  | 1562.6 |
| --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | ------- | ------ |
| 0.2 |     |     |     |     |     |         | 0.2 |     |     |     |     |     |         |        |
|     |     |     |     |     |     | ε=0.038 |     |     |     |     |     |     | ε=0.064 |        |
| 0.0 |     |     |     |     |     |         | 0.0 |     |     |     |     |     |         |        |
1490 1510 1530 1550 1570 1590 1610 1490 1510 1530 1550 1570 1590 1610
|                     |     |     | Wavelength(nm) |     |                                      |      |     |     |     | Wavelength(nm) |     |     |     |        |
| ------------------- | --- | --- | -------------- | --- | ------------------------------------ | ---- | --- | --- | --- | -------------- | --- | --- | --- | ------ |
| f                   |     |     |                |     | g                                    |      |     |     |     |                |     |     |     |        |
| 0.20                |     |     |                | 400 |                                      |      |     |     |     |                |     |     |     |        |
|                     |     |     |                |     | 1.0                                  |      |     |     |     |                |     |     |     | 0.31nm |
|                     |     |     |                |     |                                      | 10C  |     |     |     |                | 0.6 |     |     |        |
|                     |     |     |                |     | )s(emitgnitupmoC ytisnetnidezilamroN | 20°C |     |     |     |                |     |     |     |        |
| εrorreevitaleR 0.15 |     |     |                | 300 |                                      | 30C  |     |     |     |                | 0.4 |     |     |        |
0.2
| 0.10 |     |     |     | 200 | 0.5 |     |     |     |     |     | 1450 |     | 1455   | 1460 |
| ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | ------ | ---- |
|      |     |     |     |     |     |     |     |     |     |     | 0.6  |     | 0.31nm |      |
| 0.05 |     |     |     | 100 |     |     |     |     |     |     | 0.4  |     |        |      |
0.2
| 0.00 |     |     |     | 0   | 0.0 |     |     |     |     |     |     |     |     |     |
| ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
100 200 300 400 500 600 700 1430 1470 1510 1550 1590 1545 1550 1555
|     | Channelnumber |     |     |     |     |     | Wavelength(nm) |     |     |     |     |     |     |     |
| --- | ------------- | --- | --- | --- | --- | --- | -------------- | --- | --- | --- | --- | --- | --- | --- |
Fig.4|Experimentaltestingresultsofthespectrometer.aReconstructed bothbroadbandandnarrowbandspectralcomponents.Theinsetexhibitthe
spectraforaseriesofnarrowbandspectrallines.Theblackdashedlinesmarktheir reconstructionofthenarrowbandcomponent.fInvestigationregardingthe
centerwavelengths.bReconstructedspectrafordualspectrallineswitha reconstructionaccuracyandcomputingtimeversusthenumberofsampling
decreasingspectralspacingfrom100pmdownto10pm,respectively. channels.gMeasuredtransmissionspectraofonespecificsamplingchannelat
cReconstructedspectraforthreespectrallinesatdifferentwavelengths,witha differenttemperatures.Theinsetspresentthesmallspectrumredshiftasthe
| spectralspacingof10pmbetweentwoofthem.dReconstructedspectrumfora |     |     |     |     |     |     | temperaturerises. |     |     |     |     |     |     |     |
| ---------------------------------------------------------------- | --- | --- | --- | --- | --- | --- | ----------------- | --- | --- | --- | --- | --- | --- | --- |
continuous,broadbandsignal.eReconstructedspectrumforahybridsignalwith
6
| NatureCommunications|(        2023)1  |     |     | 4:6376  |     |     |     |     |     |     |     |     |     |     |     |
| ------------------------------------- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

<!-- page: 7 -->

Article

https://doi.org/10.1038/s41467-023-42197-3

ultra-high resolution of that value. Note that we stop such convergence
test at 10 pm only due to the limitation of the lab equipment, as no
stable spectral spacing at the single-digit picometer level can be gen-
erated. However, rigorous simulations on the reconstruction of dual-
peak inputs using the same 729 sampling channels indicates a reso-
lution of 8 pm (see Supplementary Fig. 4a). In addition, we show that
this resolution could readily achieve <5 pm by programming a larger
number of sampling channels, as detailed in the Discussion and Sup-
plementary Section S3. Beyond the dual-peak experiment, we conduct
a more challenging triple-peak testing, wherein the spectral spacing
among two peaks is set at 10 picometers. Figure 4c shows the resolved
three laser peaks with a relative error of 0.074 and 0.060, respectively.
In addition, the reconstruction of a continuous, broadband
spectrum is demonstrated by using the ASE spectrum of an EDFA
followed by a bandpass ﬁlter as input signal. As shown by Fig. 4d, the
spectral features are well recovered with a low relative error ε of 0.038.
Furthermore, we examine a more challenging case of hybrid spectrum,
where both broadband and narrowband signals are presented. To
synthesize such incidence, we combine the ASE source and a laser
source via a 3 dB ﬁber coupler. Accordingly, the Eq. (4) is modiﬁed by
introducing segmented regularization terms, as:

Minimize jI (cid:2) TðΦ

1 + Φ

2

2 + α jΦ
Þj

1

1 + β jΓ
j

2

Φ

j

2 subject to 0 ≤ Φ

1,Φ

2

2

≤ 1

ð9Þ

1 and Φ

where Φ
2 denote the narrowband and broadband spectral
components, respectively. α and β are the corresponding regulariza-
tion weights that can be optimized via cross-validation analysis25.
Figure 4e presents the resolved hybrid spectra with a ε of 0.064,
showing that a high reconstruction accuracy can be still achieved.

As previously discussed, the global sampling strategy of RS allows
a fewer number of sampling channels to coarsely reconstruct the
whole input spectrum. This feature naturally offers our device versa-
tility that trade-offs could be made between various performance
metrics, such as the reconstruction accuracy and computational
complexity. To investigate their underlying relationship, we analyze
the reconstruction error and computing time as a function to the
channel number, using the ASE spectrum of EDFA as an example case.
Note that here the experiments are conducted by varying the number
of phase states across different MZI stages to attain different number
of channels. As illustrated in Fig. 4f, the reconstruction error gradually
decreases with a larger number of sampling channels, albeit with
increasing computing time. Hence, the performance of our design
could be user-deﬁned to suit the requirements under different
scenarios17.

For high-resolution spectrometers, the tolerance to temperature
variations is also of great concern, as it may severely distort the
channel spectral responses26. Hence, we implement our design on the
SiN platform to take advantage of its low thermal sensitivity relative to
other materials such as Si or SiO2. As shown by Fig. 4g, the channel
spectral responses of our device redshifts only 0.31 nm for a tem-
perature increase from 10 °C to 30 °C, while the waveform shape
remains consistent. Accordingly, we model the thermal stability of our
spectrometer as described in Supplementary Section S5. The results
reveal that the input spectra can still accurately be reconstructed with
a temperature variation up to ± 0.9 °C. In practice, on-chip tempera-
ture stabilization techniques can be used to minimize the temperature
drift, while the shift in spectral responses could also be offset from an
algorithmic perspective through real-time temperature monitoring.

Discussion
In this paper, we showcase a novel on-chip RS design that facilitates
unprecedented spectroscopic performance, using a programmable
photonic sampling circuit with cascaded tunable interferometers. The
spectral properties of each interferometer are engineered to realize an
rapid pseudo-random
spectrum with
overlaid transmission

ﬂuctuations, enabling a small auto-correlation width δλ. By individually
programming the phase shift for each interferometer, the system
spectral responses can thereby be decorrelated temporally, facilitating
sampling channels with low cross-correlation. Such a cascading
scheme allows the total number of sampling channel to scale expo-
nentially with the increase in either stage number or phase tuning
states per interferometer. Therefore, a massive number of high-
performance sampling channels can be readily created on a single
chip. Experimentally, we realize an ultra-high resolution of <10 pm
over a broad bandwidth of >200 nm, using a 6-stage unbalanced MZI
design with only 729 temporal sampling channels programmed. Its
performance can be further enhanced by programming a larger
number of channels and employing dispersion-engineered waveguide
components. We show that a 6-stage design but with curved direc-
tional coupler designs can operate over a 400 nm bandwidth with a
reconstructed resolution at 5 pm (see Supplementary Section S3 for
more details). Leveraging the global sampling scheme, our design
features versatility that trade-offs can be made among the recon-
struction performance, sampling time, and computational complexity
by grouping different combinations of sampling channels, resulting in
a user-deﬁnable performance to suit different applications.

Demonstrated on a commercial SiN platform, our device is fully
compatible with the developed Complementary Metal-Oxide-
Semiconductor (CMOS) processes, allowing mass-production at low
cost43,44. The ultra-high resolution of the proposed device opens doors
to numerous applications with critical demands on precision, includ-
ing the detection of methanol, water pollutants, or gas concentrations,
which may require a resolution of <0.1 nm or even 1 pm2,45–47, and the
identiﬁcation of subtle peak shifts for ﬁber Bragg grating sensors in
monitoring temperature, strain, or chemical variations48–50.

with

along

respectively,

reconstruction,

To highlight the breakthrough accomplished by this work, we
present a comprehensive comparison against the state-of-the-art
competitors. Figure 5a plots the resolution and bandwidth (as two
most important metrics) of integrated spectrometers based on dis-
persive optics, narrowband ﬁltering, Fourier transform and computa-
our
tional
device7,9,11,13,14,16,18,21,28,29,39,51–63. Note that only reported spectrometers
with claimed resolutions that are experimentally veriﬁed by dual-peak
testing (i.e., the Rayley criterion) with high reconstruction accuracies
are included. As can be seen, the previously reported spectrometers
exhibit clear trade-offs between the bandwidth and resolution,
resulting in bandwidth-to-resolution ratios that mostly range from tens
to hundreds. Recent demonstrations based on narrowband ﬁltering
have made improvements on this to a few thousands but require long
sampling times and heavily rely on the electrical control. In compar-
ison, the proposed programmable spectrometer decouples such a
trade-off and achieves a record-high bandwidth-to-resolution ratio of
20,000, which can be improved further. We also evaluate the spec-
trometer performance in terms of the ratio between the number of
spectral pixel (denoted as Nspectral) to device footprint, and the ratio of
the number of spectral pixels to the number of spatial detection
channel (denoted as Ndetection channel), as shown by Fig. 5b. The two
terms offer valuable insights showing the capacity of spectral pixels
that can be accommodated per unit area or per individual detector,
respectively16. Our device exhibits a record-high spectral pixel-to-
spatial channel ratio, thanks to its excellent reconstruction capability
and the utilization of only one physical detection channel. As for the
spectral pixel-to-footprint ratio, our device also exceeds the perfor-
mance of most of the competitors. It should be noted that we speci-
ﬁcally select the SiN platform as it offers a superior tolerance to the
temperature variations (±0.9 °C), especially when comparing to other
spectrometer designs with ultra-high resolutions (see Table S1 in
Supplementary Section S6 for detailed comparison). However, this
trades off the device footprint (about 1.9 × 3.7 mm2) since the SiN
platform has a smaller index contrast comparing to the Si platform. By

Nature Communications |

 (2023) 14:6376

7

<!-- page: 8 -->

| Article |     |     |     |       |     |     |          |     |     | https://doi.org/10.1038/s41467-023-42197-3 |     |       |     |
| ------- | --- | --- | --- | ----- | --- | --- | -------- | --- | --- | ------------------------------------------ | --- | ----- | --- |
| a       |     |     |     |       |     |     |          | b   |     |                                            |     |       |     |
|         |     |     |     | Ref14 |     |     | ThisWork |     |     |                                            |     | Ref16 |     |
(Sim.)
|     | 0.01 |     |     |     |     |     |     |     |     |     |     |     | ThisWork |
| --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | -------- |
(Si)
|     |     |     |     |     |     |     | ThisWork |     | 105 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | -------- | --- | --- | --- | --- | --- | --- |
(Exp.)
|     |     |     | Ref63 |     | Ref62 |     |     |     | Ref18 |     |     |     |     |
| --- | --- | --- | ----- | --- | ----- | --- | --- | --- | ----- | --- | --- | --- | --- |
)2-mm(tnirptooF/
|     |                |                | Ref61 | Ref38  |          |         |             |          |       |       |       |        |          |
| --- | -------------- | -------------- | ----- | ------ | -------- | ------- | ----------- | -------- | ----- | ----- | ----- | ------ | -------- |
|     |                |                |       |        |          | Ref 29  |             |          | Ref28 |       |       |        | ThisWork |
|     | )mn(noituloseR |                |       |        |          |         |             |          |       |       |       |        | (SiN)    |
|     |                | Ref11 B -to -R |       | B -t   | o- R     | Re f 16 | B -t o -R   |          |       |       | Ref14 |        |          |
|     |                | rat io =       | 100   | rat io | = 1 000  | r a ti  | o = 1 0000  |          |       | Ref38 |       |        |          |
|     |                |                |       |        |          |         |             |          | Ref62 | Ref60 |       |        |          |
|     | 0.1            |                |       | Ref52  |          |         |             |          |       |       |       |        |          |
|     |                |                | Ref60 |        | Ref9     |         |             |          |       |       | Ref57 |        |          |
|     |                |                |       |        | Ref51    |         |             |          |       |       |       | Ref 29 |          |
|     |                |                |       | Ref58  |          |         |             | lartceps | 102   |       |       |        |          |
Ref54
Ref53
|     |     |     |     |      |     | Ref56 |     |     | Ref52 |       |       |     |     |
| --- | --- | --- | --- | ---- | --- | ----- | --- | --- | ----- | ----- | ----- | --- | --- |
|     |     |     |     |      |     | Ref57 |     | N   |       | Ref63 | Ref58 |     |     |
|     |     |     |     | Ref7 |     |       |     |     |       |       | Ref9  |     |     |
|     |     |     |     |      |     | Ref54 |     |     |       | Ref13 | Ref61 |     |     |
Ref21
|     | 1   |            |     |     | Ref18 |     | Ref21 |     | Ref53 |     |     |            |     |
| --- | --- | ---------- | --- | --- | ----- | --- | ----- | --- | ----- | --- | --- | ---------- | --- |
|     |     | Dispersion |     |     |       |     |       |     |       |     |     | Dispersion |     |
R e f 7
|     |     | Narrowbandfiltering |     |     |     |     |     |     | Ref11 |     |     | Narrowbandfiltering |     |
| --- | --- | ------------------- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | ------------------- | --- |
R e f 5 1
|     |     | Fouriertransform |               |     |       |     |       |      | R e   | f 5 5 |                           | Fouriertransform |     |
| --- | --- | ---------------- | ------------- | --- | ----- | --- | ----- | ---- | ----- | ----- | ------------------------- | ---------------- | --- |
|     |     |                  |               |     |       |     | Ref55 |      | Ref59 |       |                           |                  |     |
|     |     | Reconstruction   |               |     |       |     |       |      | R e   | f 5 6 |                           | Reconstruction   |     |
|     |     |                  |               |     | Ref13 |     | Ref59 |      |       |       |                           |                  |     |
|     |     |                  |               |     |       |     | Ref28 | 10-1 |       |       |                           |                  |     |
|     |     | 1                |               | 10  |       | 100 |       |      | 100   | 101   | 102                       | 103              | 104 |
|     |     |                  | Bandwidth(nm) |     |       |     |       |      |       | N     | /N                        |                  |     |
|     |     |                  |               |     |       |     |       |      |       |       | spectral detectionchannel |                  |     |
Fig.5|Performancecomparisonwithstate-of-the-artcompetitors.Comparison simulationperformancewhenapplyingalargernumberofsamplingchannelsand
withvariousreportedspectrometersregarding(a)theresolutionandbandwidth, curveddirectionalcouplers,whilethedashedlinesdisplaythebandwidth-to-
(b)thespectralpixel-to-footprintratioandthespectralpixel-to-spatialdetection resolutionratiosatdifferentordersofmagnitude.Thedashedgraystarin(b)
channelratio,respectively.Thesolidredstarin(a)and(b)representstheexperi- representstheexpectedperformancewhenapplyingthesamespectrometer
mentalperformanceofourdevice.Thedashedgraystarin(a)denotesthe designtoastandard220nmSiplatform.
implementing the same design on a standard 220nm silicon-on- customizeddrivingboardandinjectedintothespectrometerchip,
insulator(SOI)platform43,thefootprintisanticipatedtobereducedto enabling the temporal phase manipulation. The real-time output
<0.4mm2,whichwouldfurtherenhancethespectralpixel-to-footprint signalsfromthephotodiodearecollectedusingananalog-to-digital
ratiobyanorderofmagnitude,asillustratedinFig.5b. converter (ADC) module embedded in the MCU. To stabilize the
Insummary,webelievetheproposeddesignoffersapromising global temperature during our measurements, a thermoelectric
pathway for the future development of low-cost, mass-manufactur- cooler is positioned beneath the chip with the temperature
| able, chip-scale |     | spectroscopic | devices. |     | Its ultra-high |     | performance | fixedat25°C. |     |     |     |     |     |
| ---------------- | --- | ------------- | -------- | --- | -------------- | --- | ----------- | ------------ | --- | --- | --- | --- | --- |
makesitholdgreatpromisetoplayaroleinavastrangeofapplica-
| tionareas. |     |     |     |     |     |     |     | Dataavailability |     |     |     |     |     |
| ---------- | --- | --- | --- | --- | --- | --- | --- | ---------------- | --- | --- | --- | --- | --- |
Alldatapertainingtothedevicedesigncanbefoundinthearticleand
Methods itsSupplementaryInformation.Thedatathatsupporttheplotswithin
Devicefabrication,design,andlossanalysis thisarticleareavailableintheUniversityofCambridgeRepositoryat
The spectrometer was fabricated via a CORNERSTONE SiN multi- https://doi.org/10.17863/CAM.101562.
projectwafer(witha300nmLPCVDSiNlayer)runusingstandardDUV
lithography (250nm feature size). The waveguides are designed to Codeavailability
supportTEpolarizationwithawidthof1200nm.Theedgecouplers Thecodeusedinthisstudyisavailablefromthecorrespondingauthor
| are designed |     | to have a mode | diameter |     | about | 3.5µm | to match the | uponrequest. |     |     |     |     |     |
| ------------ | --- | -------------- | -------- | --- | ----- | ----- | ------------ | ------------ | --- | --- | --- | --- | --- |
UHNAfiberarray,resultinginacouplinglossof<3.2dBperfacet.The
References
| measured | on-chip | loss of | the 6-stage | device | is  | about | 4.9dB, corre- |     |     |     |     |     |     |
| -------- | ------- | ------- | ----------- | ------ | --- | ----- | ------------- | --- | --- | --- | --- | --- | --- |
spondingtoalossofroughly0.8dBperstage. 1. McGonigle,A.J.S.etal.Smartphonespectrometers.Sensors18,
223(2018).
Numericalcalculationsandsimulations 2. Li,A.etal.Advancesincost-effectiveintegratedspectrometers.
The spectrum reconstructions are performed by running the CVX LightSci.Appl.11,174(2022).
optimizationalgorithmonMATLAB,basedonaXeon7980CPUwith 3. Neumann,N.,Ebermann,M.,Hiller,K.&Kurth,S.Tunableinfrared
64GBmemory.ANSYSLumericalFDTDisusedtoperformthephysical detectorwithintegratedmicromachinedFabry-Perotfilter.MOEMS
Miniat.Syst.VI6466,50–61(2007).SPIE.
simulationsofthedirectionalcouplersandedgecouplers,whilethe
system spectral responses of the programmable spectrometers are 4. Manzardo,O.,Herzig,H.P.,Marxer,C.R.&deRooij,N.F.Minia-
simulatedintheANSYSLumericalINTERCONNECTmodule. turizedtime-scanningFouriertransformspectrometerbasedon
silicontechnology.Opt.Lett.24,1705–1707(1999).
Electricalandthermalcontrol 5. Wang,J.,Zheng,B.&Wang,X.Strategiesforhighperformanceand
A microcontroller unit (MCU) is programmed to automatically scalableon-chipspectrometers.J.Phys.Photonics3,012006
| generate | the | control signals | based | on  | the pre-calibrated |     | voltage | (2020). |     |     |     |     |     |
| -------- | --- | --------------- | ----- | --- | ------------------ | --- | ------- | ------- | --- | --- | --- | --- | --- |
look-uptable,whicharethensenttoahigh-resolutionmulti-chan- 6. Cheben,P.etal.Ahigh-resolutionsilicon-on-insulatorarrayed
nel digital-to-analog converter (DAC). The DAC thereby produces waveguidegratingmicrospectrometerwithsub-micrometeraper-
theanalogelectoralsignalsthataresubsequentiallyamplifiedbya turewaveguides.Opt.Express15,2299–2306(2007).
8
| NatureCommunications|(        2023)1  |     |     | 4:6376  |     |     |     |     |     |     |     |     |     |     |
| ------------------------------------- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

<!-- page: 9 -->

Article

https://doi.org/10.1038/s41467-023-42197-3

7. Ma, X., Li, M. & He, J.-J. CMOS-compatible integrated spectrometer
based on echelle diffraction grating and MSM photodetector array.
IEEE Photonics J. 5, 6600807–6600807 (2013).

8. Nitkowski, A., Chen, L. & Lipson, M. Cavity-enhanced on-chip

absorption spectroscopy using microring resonators. Opt. Express
16, 11930–11936 (2008).
Zheng, S. et al. A single-chip integrated spectrometer via tunable
microring resonator array. IEEE Photonics J. PP, 1–1 (2019).
10. Xu, H., Qin, Y., Hu, G. & Tsang, H. K. Integrated single-resonator

9.

spectrometer beyond the free-spectral-range limit. ACS Photonics
10, 654–666 (2023).

11. Velasco, A. V. et al. High-resolution Fourier-transform spectrometer

chip with microphotonic silicon spiral waveguides. Opt. Lett. 38,
706 (2013).

12. Yang, M., Li, M. & He, J.-J. Static FT imaging spectrometer based on
a modiﬁed waveguide MZI array. Opt. Lett. 42, 2675–2678 (2017).
13. Souza, M. C. M. M., Grieco, A., Frateschi, N. C. & Fainman, Y. Fourier
transform spectrometer on silicon with thermo-optic non-linearity
and dispersion correction. Nat. Commun. 9, 665 (2018).
14. Zhang, L. et al. Ultrahigh-resolution on-chip spectrometer with
silicon photonic resonators. OEA 5, 210100–210100 (2022).
15. Paudel, U. & Rose, T. Ultra-high resolution and broadband chip-

scale speckle enhanced Fourier-transform spectrometer. Opt.
Express 28, 16469 (2020).

16. Xu, H., Qin, Y., Hu, G. & Tsang, H. K. Breaking the resolution-
bandwidth limit of chip-scale spectrometry by harnessing a
dispersion-engineered photonic molecule. Light Sci. Appl. 12,
64 (2023).

spectrum-analyzer/aq6380-optical-spectrum-analyzer/#
Documents-Downloads. (2021)

31. Manley, M. Near-infrared spectroscopy and hyperspectral imaging:

non-destructive analysis of biological materials. Chem. Soc. Rev.
43, 8200–8214 (2014).

32. Rank, E. A. et al. Toward optical coherence tomography on a chip:

in vivo three-dimensional human retinal imaging using photonic
integrated circuit-based arrayed waveguide gratings. Light Sci.
Appl. 10, 1–15 (2021).

33. Candes, E. J., Romberg, J. & Tao, T. Robust uncertainty principles:
exact signal reconstruction from highly incomplete frequency
information. IEEE Trans. Inf. Theory 52, 489–509 (2006).

34. Golub, G. H., Hansen, P. C. & O’Leary, D. P. Tikhonov regularization
and total least squares. SIAM J. Matrix Anal. Appl. 21, 185–194 (1999).
35. Chen, S. S., Donoho, D. L. & Saunders, M. A. Atomic decomposition

by basis pursuit. SIAM J. Sci. Comput. 20, 33–61 (1998).

36. Candes, E. J. & Wakin, M. B. An introduction to compressive sam-

pling. IEEE Signal Process. Mag. 25, 21–30 (2008).

37. Oliver, J., Lee, W.-B. & Lee, H.-N. Filters with random transmittance
for improving resolution in ﬁlter-array-based spectrometers. Opt.
Express 21, 3969–3989 (2013).

38. Wan, Y., Fan, X. & He, Z. Review on speckle-based spectrum ana-

lyzer. Photonic Sens 11, 187–202 (2021).

39. Zhang, Z. et al. Compact high resolution speckle spectrometer by
using linear coherent integrated network on silicon nitride platform
at 776 nm. Laser Photonics Rev. 15, 2100039 (2021).

40. Grant, M. C. & Boyd, S. P. CVX: Matlab software for disciplined
convex programming, version 2.2. http://cvxr.com/cvx. (2020).

17. Yang, Z., Albrow-Owen, T., Cai, W. & Hasan, T. Miniaturization of

41. Kurokawa, U., Choi, B. I. & Chang, C.-C. Filter-based miniature

optical spectrometers. Science 371, eabe0722 (2021).

18. Redding, B. Compact spectrometer based on a disordered photo-

nic chip. Nat. Photonics 7, 6 (2013).

19. Hartmann, W. et al. Waveguide‐integrated broadband spectro-

meter based on tailored disorder. Adv. Opt. Mater. 8,
1901602 (2020).

20. Hadibrata, W., Noh, H., Wei, H., Krishnaswamy, S. & Aydin, K.

Compact, high‐resolution inverse‐designed on‐chip spectrometer
based on tailored disorder modes. Laser Photonics Rev. 15,
2000556 (2021).

21. Xiong, J. et al. One-shot ultraspectral imaging with reconﬁgurable

metasurfaces. arXiv preprint arXiv:2005.02689 (2020).

22. Wang, Z. et al. Single-shot on-chip spectral sensors based on

photonic crystal slabs. Nat. Commun. 10, 1020 (2019).
23. Yuan, S., Naveh, D., Watanabe, K., Taniguchi, T. & Xia, F. A

wavelength-scale black phosphorus spectrometer. Nat. Photonics
15, 601–607 (2021).

24. Yoon, H. H. et al. Miniaturized spectrometers with a tunable van der

Waals junction. Science 378, 296–299 (2022).

spectrometers: spectrum reconstruction using adaptive regular-
ization. IEEE Sens. J. 11, 1556–1563 (2011).

42. Saghaei, H., Elyasi, P. & Karimzadeh, R. Design, fabrication, and

characterization of Mach–Zehnder interferometers. Photonics
Nanostruct. Fundam. Appl. 37, 100733 (2019).

43. Su, Y., Zhang, Y., Qiu, C., Guo, X. & Sun, L. Silicon photonic platform

for passive waveguide devices: materials, fabrication, and appli-
cations. Adv. Mater. Technol. 5, 1901153 (2020).

44. Martens, D. et al. A low-cost integrated biosensing platform based
on SiN nanophotonics for biomarker detection in urine. Anal.
Methods 10, 3066–3073 (2018).

45. Li, M., Xue, J., Du, Y., Zhang, T. & Li, H. Data fusion of Raman and
near-infrared spectroscopies for the rapid quantitative analysis of
methanol content in methanol–gasoline. Energy Fuels 33,
12286–12294 (2019).

46. Cabernard, L., Roscher, L., Lorenz, C., Gerdts, G. & Primpke, S.

Comparison of Raman and Fourier transform infrared spectroscopy
for the quantiﬁcation of microplastics in the aquatic environment.
Environ. Sci. Technol. 52, 13279–13288 (2018).

25. Qiao, Q. et al. MEMS-enabled on-chip computational mid-infrared

47. Hodgkinson, J. & Tatam, R. P. Optical gas sensing: a review. Meas.

spectrometer using silicon photonics. ACS Photonics 9,
2367–2377 (2022).

26. Sun, C. et al. Scalable on‐chip microdisk resonator spectrometer.

Laser Photonics Rev. 17, 2200792 (2023).

Sci. Technol. 24, 012004 (2012).

48. Zhang, D., Wang, J., Wang, Y. & Dai, X. A fast response temperature
sensor based on ﬁber Bragg grating. Meas. Sci. Technol. 25,
075105 (2014).

27. Zhang, J., Cheng, Z., Dong, J. & Zhang, X. Cascaded nanobeam
spectrometer with high resolution and scalability. Optica 9,
517 (2022).

49. Campanella, C. E., Cuccovillo, A., Campanella, C., Yurt, A. & Pas-
saro, V. M. Fibre Bragg grating based strain sensors: review of
technology and applications. Sensors 18, 3115 (2018).

28. Yang, Z. et al. Single-nanowire spectrometers. Science 365,

1017–1020 (2019).

29. Yao, C. et al. Broadband picometer-scale resolution on-chip spec-
trometer with reconﬁgurable photonics. Light Sci. Appl. 12,
156 (2023).

30. Yokogawa Test & Measurement Corporation. AQ6380 Highest

Performance Optical Spectrum Analyzer. https://tmi.yokogawa.
com/solutions/products/optical-measuring-instruments/optical-

50. Xu, B., Huang, J., Xu, X., Zhou, A. & Ding, L. Ultrasensitive NO gas
sensor based on the graphene oxide-coated long-period ﬁber
grating. ACS Appl. Mater. Interfaces 11, 40868–40874 (2019).
51. Zhang, Y., Zhan, J., Veilleux, S. & Dagenais, M. Arrayed waveguide
grating with reusable delay lines (RDL-AWG) for high resolving
power, highly compact, photonic spectrographs. IEEE Photonics
Conf. 1–2 https://ieeexplore.ieee.org/abstract/document/
9975744?casa_token=UwCRhMVtA-8AAAAA:

Nature Communications |

 (2023) 14:6376

9

<!-- page: 10 -->

Article

https://doi.org/10.1038/s41467-023-42197-3

p0nlRitKr14KAiCKuECAhCqtrX9Kuj5oEJGV-n-8US4vHiLq1fPTh9A_
OVCPQUr9nPLJ0PIg#citations (2022).

52. Kyotoku, B. B. C., Chen, L. & Lipson, M. Sub-nm resolution cavity

enhanced microspectrometer. Opt. Express 18, 102–107 (2010).
53. Zhu, A. Y. et al. Ultra-compact visible chiral spectrometer with

meta-lenses. APL Photonics 2, 036103 (2017).

54. Xia, Z. et al. High resolution on-chip spectroscopy based on min-

iaturized microdonut resonators. Opt. Express 19, 12356–12364
(2011).

55. Emadi, A., Wu, H., de Graaf, G. & Wolffenbuttel, R. Design and

implementation of a sub-nm resolution microspectrometer based
on a linear-variable optical ﬁlter. Opt. Express 20, 489–507 (2012).

56. Katzir, A., Livanos, A., Shellan, J. & Yariv, A. Chirped gratings in
integrated optics. IEEE J. Quantum Electron 13, 296–304 (1977).

57. Zheng, S. N. et al. Microring resonator-assisted Fourier transform

spectrometer with enhanced resolution and large bandwidth in
single chip solution. Nat. Commun. 10, 2349 (2019).

58. Kita, D. M. et al. High-performance and scalable on-chip digital
Fourier transform spectroscopy. Nat. Commun. 9, 4405 (2018).
59. Bao, J. & Bawendi, M. G. A colloidal quantum dot spectrometer.

Nature 523, 67–70 (2015).

60. Yi, D., Zhang, Y., Wu, X. & Tsang, H. K. Integrated multimode

waveguide with photonic lantern for speckle spectroscopy. IEEE J.
Quantum Electron 57, 1–8 (2021).

61. Du, J. et al. High-resolution on-chip Fourier transform spectrometer
based on cascaded optical switches. Opt. Lett. 47, 218–221 (2022).

62. Lin, Z. et al. High-performance, intelligent, on-chip speckle spec-

trometer using 2D silicon photonic disordered microring lattice.
Optica 10, 497–504 (2023).

63. Piels, M. & Zibar, D. Compact silicon multimode waveguide spec-
trometer with enhanced bandwidth. Sci. Rep. 7, 43454 (2017).

Acknowledgements
This work was supported by UK EPSRC, project QUDOS, under Grant EP/
T028475/1. The authors thank CORNERSTONE - University of South-
ampton for providing free access to their SiN MPW run, funded by the
CORNERSTONE 2 project under Grant EP/T019697/1. The authors also
thank Mr. Peng Bao for the help in experiments. C.Y. acknowledges the
ﬁnancial support provided by the CSC-Trust Scholarship for his doctoral
studies.

Author contributions
C.Y. conceived the spectrometer design, performed the optical simu-
lations, drawn the chip layout, carried out the experimental measure-
ments with W.Z.’s assistance, and analyzed the experimental data. K.X.
conducted the numerical simulations regarding the impact of sampling

channel number on the reconstruction performance. W.Z. and M.C.
developed the automatic electrical control system. C.Y. and Q.C. wrote
the manuscript, with K.X. and R.P. inputs. Q.C. and R.P. supervised the
project.

Competing interests
The GlitterinTech Limited declares a ﬁled pending patent application
with the China National Intellectual Property Administration (inventors:
C.Y. and T.Y., application number: CN2023106783413), which relates to
the spectrometer design presented in this manuscript. This patent was
also pursued as a pending PCT application (application number: PCT/
CN2023/116853). The authors declare no other competing interests.

Additional information
Supplementary information The online version contains
supplementary material available at
https://doi.org/10.1038/s41467-023-42197-3.

Correspondence and requests for materials should be addressed to
Qixiang Cheng.

Peer review information Nature Communications thanks the anon-
ymous reviewer(s) for their contribution to the peer review of this work. A
peer review ﬁle is available.

Reprints and permissions information is available at
http://www.nature.com/reprints

Publisher’s note Springer Nature remains neutral with regard to jur-
isdictional claims in published maps and institutional afﬁliations.

Open Access This article is licensed under a Creative Commons
Attribution 4.0 International License, which permits use, sharing,
adaptation, distribution and reproduction in any medium or format, as
long as you give appropriate credit to the original author(s) and the
source, provide a link to the Creative Commons licence, and indicate if
changes were made. The images or other third party material in this
article are included in the article’s Creative Commons licence, unless
indicated otherwise in a credit line to the material. If material is not
included in the article’s Creative Commons licence and your intended
use is not permitted by statutory regulation or exceeds the permitted
use, you will need to obtain permission directly from the copyright
holder. To view a copy of this licence, visit http://creativecommons.org/
licenses/by/4.0/.

© The Author(s) 2023

Nature Communications |

 (2023) 14:6376

10
