# 06 Integrated photonic spectrometers: a critical review

- PDF: `docs/refs/papers/06_peters_2025_integrated_photonic_spectrometers_critical_review.pdf`
- Authors: Peters, Maarten R. A.; Mojahed, Diana; Ma, Wenchao; Pestourie, Raphaël; Gu, Tian; Johnson, Steven G.; Hu, Juejun
- Year: 2025
- Venue: Photonics Insights
- DOI: 10.3788/pi.2025.r10

<!-- page: 1 -->

Integrated photonic spectrometers: a critical
review

Maarten R. A. Peters,a Diana Mojahed,a Wenchao Ma,b Raphaël Pestourie,c Tian Gu,a Steven G. Johnson,d and
Juejun Hua,*
aDepartment of Materials Science and Engineering, Massachusetts Institute of Technology, Cambridge, USA
bDepartment of Chemistry, Massachusetts Institute of Technology, Cambridge, USA
cSchool of Computational Science and Engineering, Georgia Institute of Technology, Atlanta, USA
dDepartment of Mathematics, Massachusetts Institute of Technology, Cambridge, USA

Abstract. Integrated photonics, where optical components are fabricated on a chip-scale platform leveraging
standard microfabrication technologies, has transformed telecommunications and data communications,
quantum optics, and molecular sensing. Optical spectrometry is yet another field that integrated photonics
is poised to revolutionize. Unlike traditional bulky, costly benchtop spectrometers, integrated photonics
promises miniaturized,
rugged, and low-cost spectrometer-on-a-chip modules with broad application
prospects ranging from communications to medical imaging. In this review, we survey the various designs
of integrated photonic spectrometers through the lens of their underlying operating principles, aiming to
transcend specific implementations. This approach
reveal quantitative performance scaling laws that
enables a general, physically grounded comparison of spectrometer capabilities without being bogged
down by device-level details. We further provide guidance on selecting appropriate spectrometer
architectures for different applications, taking into account not only their reported advantages but also the
practical limitations and implementation challenges.

Keywords: integrated photonics; waveguide; spectrometry; spectroscopy.

Received May 8, 2025; revised manuscript received Aug. 6, 2025; accepted Oct. 8, 2025; published online Nov. 7, 2025.

© The Authors. Published by CLP and SPIE under a Creative Commons Attribution 4.0 International License. Distribution or
reproduction of this work in whole or in part requires full attribution of the original publication, including its DOI.

[DOI: 10.3788/PI.2025.R10]

1 Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
2 Generic Model of Optical Spectrometers. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
3 Spectrum Reconstruction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
3
3.1 Overdetermined Reconstruction. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4
3.2 Underdetermined Reconstruction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
4 Spatially Dispersed On-Chip Spectrometers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
4
4.1 Classical Dispersive Spectrometers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
4.2 Resonator Array Spectrometers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
4.3 Wavelength Multiplexing Spectrometers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
4.4 Stationary-Wave Integrated Fourier-Transform Spectrometers . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5 On-Chip Spectrometers Based on Time-Domain Modulation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
8
5.1 Narrowband Tunable Filter Spectrometers. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
5.2 Fourier-Transform Spectrometers. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
10
5.3 Tunable Broadband Filter Spectrometers. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6 Constraints to On-Chip Spectrometer Implementation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10

*Address all correspondence to Juejun Hu, hujuejun@mit.edu

Photonics Insights

R10-1

2025 (cid:129) Vol. 4(4)

<!-- page: 2 -->

|     |     |     | Peters | et  | al.: Integrated |     | photonic | spectrometers: |     | a critical | review |     |     |     |     |
| --- | --- | --- | ------ | --- | --------------- | --- | -------- | -------------- | --- | ---------- | ------ | --- | --- | --- | --- |
7 Integrated Photonic Spectrometer Applications. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11
7.1 Biological and Chemical Sensing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11
7.2 Telecommunications . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12
7.3 Spectral Domain Optical Coherence Tomography . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
7.4 Astronomy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
8 Selecting the Right Spectrometer. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14
9 Future Directions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
Appendix A: Performance Metrics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
Acknowledgments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
References . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
|     |     |     |     |     |     |     |     | Finally, | PICs | facilitate | interfacing |     | with | other | chip-scale |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | ---- | ---------- | ----------- | --- | ---- | ----- | ---------- |
1 Introduction
micro-modulessuchaselectronicsforsignalprocessingandmi-
| Optical | spectrum | analysis | is the | cornerstone |     | of spectroscopic |     |             |             |     |           |             |     |         |         |
| ------- | -------- | -------- | ------ | ----------- | --- | ---------------- | --- | ----------- | ----------- | --- | --------- | ----------- | --- | ------- | ------- |
|         |          |          |        |             |     |                  |     | crofluidics | for analyte |     | handling, | potentially |     | leading | to full |
sensing,opticalnetworkperformancemonitoring,hyperspectral
|          |              |               |     |     |          |        |       | system-in-a-package |     | solutions. |     |     |     |     |     |
| -------- | ------------ | ------------- | --- | --- | -------- | ------ | ----- | ------------------- | --- | ---------- | --- | --- | --- | --- | --- |
| imaging, | astronomical | spectroscopy, |     | and | spectral | domain | opti- |                     |     |            |     |     |     |     |     |
Inthisreview,weaimtoprovideacomprehensivesurveyof
cal coherence tomography (SD-OCT). Such analysis tradition- the state-of-the-art in PIC-based spectrometers. The review is
allyinvolvesbulkyandcostlybenchtopinstrumentsonlyfound
|              |               |              |           |                     |               |         |         | organized    | as follows.    | We             | will     | start with | describing   |             | a generic |
| ------------ | ------------- | ------------ | --------- | ------------------- | ------------- | ------- | ------- | ------------ | -------------- | -------------- | -------- | ---------- | ------------ | ----------- | --------- |
| in dedicated | laboratories. |              | Emerging  | marketopportunities |               |         | rang-   |              |                |                |          |            |              |             |           |
|              |               |              |           |                     |               |         |         | model of     | optical        | spectrometers, |          | followed   | by           | an overview | of        |
| ing from     | point-of-care | diagnostics  |           | to                  | sensor        | network | deploy- |              |                |                |          |            |              |             |           |
|              |               |              |           |                     |               |         |         | the spectrum | reconstruction |                | methods. |            | Next,        | we will     | proceed   |
| ment are     | now           | increasingly | demanding |                     | spectrometers |         | with    |              |                |                |          |            |              |             |           |
|              |               |              |           |                     |               |         |         | to review    | different      | variants       | of       | PIC-based  | spectrometer |             | designs   |
metrics.[1–4]
reduced size, weight, power, and cost (SWaP-C) andassesstheirrelativemerits.GiventhefocusonPICtechnol-
(PICs),[5–9]
| Photonic   | integrated | circuits  |       |             | the | optical | analog of |           |       |           |     |             |     |                 |     |
| ---------- | ---------- | --------- | ----- | ----------- | --- | ------- | --------- | --------- | ----- | --------- | --- | ----------- | --- | --------------- | --- |
|            |            |           |       |             |     |         |           | ogies, we | limit | the scope | of  | this review | to  | waveguide-based |     |
| electronic | integrated | circuits, | offer | a promising |     | route   | towards   |           |       |           |     |             |     |                 |     |
spectrometers,andwedirectinterestedreaderstootherreviews
| miniaturized | spectrometers. |     | Compared |     | to conventional |     | spec- |            |         |               |     |        |     |       |          |
| ------------ | -------------- | --- | -------- | --- | --------------- | --- | ----- | ---------- | ------- | ------------- | --- | ------ | --- | ----- | -------- |
|              |                |     |          |     |                 |     |       | that cover | non-PIC | spectrometers |     | (which | may | still | leverage |
trometers based on bulk optics, PIC technologies promise sev- chip-scale microsystem technologies).[12–17] Beachhead markets
eralcriticalperformanceadvantagesinadditiontotheirapparent where PIC-based spectrometers are likely to make a disruptive
| SWaP-C            | benefits. | Photonic   | integration |          | defines   | devices  | on-chip  |            |       |            |            |     |               |     |     |
| ----------------- | --------- | ---------- | ----------- | -------- | --------- | -------- | -------- | ---------- | ----- | ---------- | ---------- | --- | ------------- | --- | --- |
|                   |           |            |             |          |           |          |          | impact are | then  | evaluated. |            |     |               |     |     |
| with lithographic |           | precision, | thereby     | largely  | obviating |          | the need |            |       |            |            |     |               |     |     |
| for stringent     | alignment |            | between     | discrete | optical   | elements | and      |            |       |            |            |     |               |     |     |
|                   |           |            |             |          |           |          |          | 2 Generic  | Model |            | of Optical |     | Spectrometers |     |     |
dramaticallyboostingtheruggednessofspectrometermodules.
The advent of ultralow-loss optical waveguides[10] allows long In its generic incarnation, a spectrometer is a linear optical de-
opticalpathstobefoldedontoasmallchip,enablingspectrom- viceinvolvingasetofphotodetectors,eachwithdistinctspectral
eterswithexceptionalspectralresolution.PICsalsoprovideac- responses(Fig.1).Thedifferentspectralresponsesarecustom-
cesstoultra-compact,high-speedopticalswitchestoroutelight arily defined by optical filters concatenated with the detectors.
between different paths through thermo-optic (TO), electro- Thephotodetectorscanbeaspatialarrayofdetectorpixels,ora
optic (EO), or micro-electromechanical systems (MEMS), an single-pixeldetectorintegratedwithatime-varyingfilter,effec-
essential feature for time-domain modulated spectrometers.[11] tively creating a time-domain sequence of the detector set (or
Fig.1 Genericmodelandinverseproblemforanopticalspectrometercomprisingasetofphoto-
detectorscoupledtoopticalfilters.Tonumericallydescribethespectrometer,theinputspectrumis
approximatedbyintensitiess atasetofdiscretewavelengthsλ j.Thephotodetectorscollectsig-
j
y
|     |     | nals i, | which | are used | to  | reconstruct | the input | spectrum. |     |     |     |     |     |     |     |
| --- | --- | ------- | ----- | -------- | --- | ----------- | --------- | --------- | --- | --- | --- | --- | --- | --- | --- |
(cid:129)
| Photonics | Insights |     |     |     |     |     |     | R10-2 |     |     |     |     |     | 2025 | Vol. 4(4) |
| --------- | -------- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | ---- | --------- |

<!-- page: 3 -->

|     |     |     |     | Peters | et  | al.: Integrated | photonic | spectrometers: |     | a critical | review |     |     |     |
| --- | --- | --- | --- | ------ | --- | --------------- | -------- | -------------- | --- | ---------- | ------ | --- | --- | --- |
some combination of the two configurations). This distinction makingitnonlinearandnonconvex,sowefocusonlinearmod-
Ax
definestwomajorclassesofopticalspectrometers:classicaldis- els in this review.
persivespectrometersbasedonprismsorgratingsareexamples Setting B to an identity matrix yields x(cid:4)s and makes the
oftheformerconfiguration,whereasFourier-transforminfrared matrixequationforyinEq.(3)identicaltothatinEq.(2).This
(FTIR) spectrometers epitomize the latter time-domain modu- is, for example, the case for classical dispersive spectrometers,
lated design.[11] where there is a one-to-one correspondence between wave-
|     |     |     |     |     |     |     |     |     |     |     |     |     |     | A G |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Thewavelength-dependentopticaltransmittanceforeachof length and detector pixel and thus the matrices and are
thedetectorsisdenotedbyT (cid:1)λ(cid:3),whereλisthewavelengthand square. For classical dispersive spectrometers with low cross-
i
i denotes the detector number in either the spatial- or time-do- talk, A and G can be well approximated as diagonal matrices
main. The index i takes a value between 1 and the number of whose diagonal elements are determined by the wavelength-
|     |     |     | M.  |     |     | ith |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
measurements The signal intensity on the detector is dependent insertion loss and detector responsivity.
InthecaseofasquarematrixA,xmaybeinferredstraight-
therefore
|     | Z   |     |     |     |     |     |     | forwardlybyinvertingA.WhenthematrixAisnotsquare,e.g., |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------------------------------------------------- | --- | --- | --- | --- | --- | --- |
becausethenumberofdetectorpixelsMisnotequaltothenum-
| I   | (cid:4) R | (cid:1)λ(cid:3)T | (cid:1)λ(cid:3)S(cid:1)λ(cid:3)dλ(cid:5)η | ;   |     |     |     |     |     |     |     |     |     |     |
| --- | --------- | ---------------- | ----------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
i i i i (1) ber of wavelength points N (and B∉RN×M), Eq. (3) is either
over-orunderdeterminedandtheinversereconstructiontaskbe-
whereR (cid:1)λ(cid:3)denotestheresponsivityofthephotodetector,S(cid:1)λ(cid:3) comesaproblemoflinearalgebraandoptimization.Inthefol-
i
givestheinputspectrumormorespecificallythepowerspectral lowingsection,wewilltreatthisoptimizationprobleminmore
density of the input signal received through the spectrometer’s detail before moving on to discuss the performance metrics of
|       |           |     | η     |              |        | ith       |     | spectrometers. |     |     |     |     |     |     |
| ----- | --------- | --- | ----- | ------------ | ------ | --------- | --- | -------------- | --- | --- | --- | --- | --- | --- |
| input | aperture, |     | and i | is the noise | at the | detector. |     |                |     |     |     |     |     |     |
Inordertoreconstructtheinputspectrum,itiscustomaryto
discretize over a discrete set of wavelength points λ j, with 3 Spectrum Reconstruction
1≤j≤N,whereN isthespectralchannelcount.Equation(1) Previously,wenotedthatAbecomesasquarematrixwhenthe
| can | then | be approximated |     | as a weighted |               | sum at these | discrete |          |             |        |     |                     |     |          |
| --- | ---- | --------------- | --- | ------------- | ------------- | ------------ | -------- | -------- | ----------- | ------ | --- | ------------------- | --- | -------- |
|     |      |                 |     |               |               |              |          | spectrum | coefficient | vector | x   | and the measurement |     | vector y |
|     |      |                 | λ   |               | rule[18–20]): |              |          |          |             |        |     |                     |     |          |
wavelength points j (a quadrature havethesamenumberofelements.Inthiscase,xcouldbeesti-
X matedasxˆ (cid:4)A−1y.Therearetwocomplications.First,thepres-
| I   | (cid:4) | w R (cid:1)λ | (cid:3)T (cid:1)λ | (cid:3)S(cid:1)λ (cid:3)(cid:5)η | ⇔   | y(cid:4)Gs(cid:5)η; |     |     |     |     |     |     |     |     |
| --- | ------- | ------------ | ----------------- | -------------------------------- | --- | ------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
i j i j i j j i (2) ence of noise means that one must be concerned with the
|     |     |     |     |     |     |     |     | “conditioning”       |     |               |              | A:[34] A |          |              |
| --- | --- | --- | --- | --- | --- | --- | --- | -------------------- | --- | ------------- | ------------ | -------- | -------- | ------------ |
|     | j   |     |     |     |     |     |     |                      |     | of the matrix |              | if       | is close | to singular  |
|     |     |     |     |     |     |     |     | (“ill-conditioned”), |     | then          | the solution | can      | be very  | sensitive to |
where on the right, we have expressed the weighted sum in a noise. For an ill-conditioned A, different spectra x can yield
matrix form: y is the column vector with I as its elements, nearlythesamemeasurementsyandwillbeimpossible todis-
i
theelementsofcolumnvectorηrepresentthenoiseateachde-
tinguishoncenoiseisadded.Thisissueisaddressedby(1)de-
tector,thecolumnvectorshaslengthN signingtheopticstoyieldawell-conditionedA(differentinput
andcontainsthepower
|     |     |     |     |     | λ   | G   |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
spectral density at each wavelength j, and is a matrix with spectral components should form very different intensity pat-
entries G (cid:4)w R (cid:1)λ (cid:3)T (cid:1)λ (cid:3) (analogous to the “point spread terns on the detector array) or related figures of merit for the
|     |     | ij  | j i j | i j |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
function (PSF) matrix” in imaging). The simplest quadrature inference error, through, e.g., inverse design[35] or “end-
rule is a Riemann sum, with equally spaced λ (cid:4)λ (cid:5)jδλ to-end” co-design;[36–43]
|     |     |     |     |     |     |     | j 0 |     | optics/inference |     |     | and/or | (2) | adding reg- |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------------- | --- | --- | ------ | --- | ----------- |
w (cid:4)δλ.[21,22] ularizationsbasedonpriorknowledge.[44–52]Thesecondcompli-
| and | equal | weights | j   |     |     |     |     |     |     |     |     |     |     |     |
| --- | ----- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
λ
Discretizing the integral into a finite number of points j is cationisthat,inpractice,Awilloftenbenon-square:itiseither
closely related to discretizing the unknown spectrum S(cid:1)λ(cid:3) into overdetermined(moremeasurementsthanunknowns)orunder-
a finitevector s of discrete S(cid:1)λ (cid:3) samples. Given thesesamples determined(moreunknownsthanmeasurements,whichalsore-
j
S(cid:1)λ (cid:3),onemusttheninterpolatethemsomehowtoobtainS(cid:1)λ(cid:3).In
|     | j   |     |     |     |     |     |     | quires | additional | prior | knowledge). | We  | discuss | the over/ |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | ---------- | ----- | ----------- | --- | ------- | --------- |
fact, the choice of quadrature scheme usually implicitly underdetermined situations in more detail below.
definesacorrespondinginterpolation:Riemannsumscorrespond
| to          | piecewise | constant |           | interpolation,        |     | a trapezoidal | rule[18–20]  |     |                |                |     |     |     |     |
| ----------- | --------- | -------- | --------- | --------------------- | --- | ------------- | ------------ | --- | -------------- | -------------- | --- | --- | --- | --- |
|             |           |          |           |                       |     |               |              | 3.1 | Overdetermined | Reconstruction |     |     |     |     |
| corresponds |           | to       | piecewise | linear interpolation, |     | and           | more sophis- |     |                |                |     |     |     |     |
ticated schemes like Gaussian quadrature or Clenshaw–Curtis A straightforward approach to overdetermined reconstruction
quadrature[19,20] solves the least squares[53,54] to find the coefficients:[55–59]
|     |     |     | correspond | to higher-order |     | polynomial | interpo- |     |     |     |     |     |     |     |
| --- | --- | --- | ---------- | --------------- | --- | ---------- | -------- | --- | --- | --- | --- | --- | --- | --- |
λ
| lants | (from | carefully |     | chosen, | unequally | spacedPpoints |     | j). |     |     |     |     |     |     |
| ----- | ----- | --------- | --- | ------- | --------- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- |
Alternatively, one could explicitly expand S(cid:1)λ(cid:3)≈ b (cid:1)λ(cid:3)x xˆ (cid:4)argminkAx−yk2 : (4)
|     |      |            |          |           |     |                    | l l | l   |     | 2   |     |     |     |     |
| --- | ---- | ---------- | -------- | --------- | --- | ------------------ | --- | --- | --- | --- | --- | --- | --- | --- |
| in  | some | finite set | of basis | functions | b   | (e.g., polynomials |     | and |     |     |     |     |     |     |
l
radial basis functions[23] such as Gaussians[24–26]) and unknown Ifthebasisfunctionsarenonnegative,onemayalsowishtoim-
|              |     | x   |            |          |     |              |        | posetheconstraintx≽0(i.e.,allelementsofxarenonnegative) |     |     |     |     |     |     |
| ------------ | --- | --- | ---------- | -------- | --- | ------------ | ------ | ------------------------------------------------------- | --- | --- | --- | --- | --- | --- |
| coefficients |     | l.  | The matrix | equation | and | the spectrum | vector |                                                         |     |     |     |     |     |     |
in Eq. (2) can be expressed in terms of this basis: inordertoensurethatthereconstructedspectrumisnonnegative
|     |     |     |     |     |     |     |     | atall | frequencies.In | manycases, |     | however, | we havefound | that |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | -------------- | ---------- | --- | -------- | ------------ | ---- |
y≈Ax(cid:5)η; A(cid:4)GB; s≈Bx; (3) this additional constraint seems to be unnecessary to obtain a
|                           |     |     |     |     |                   |                        |     | nonnegative |     | spectrum, | and we | omit it | below. | Least-squares |
| ------------------------- | --- | --- | --- | --- | ----------------- | ---------------------- | --- | ----------- | --- | --------- | ------ | ------- | ------ | ------------- |
| withBamatrixwithelementsB |     |     |     |     | (cid:4)b (cid:1)λ | (cid:3)andxacolumnvec- |     |             |     |           |        |         |        |               |
jl l j problems, with or without nonnegativity constraints (and other
|     |     | L   |     | x   |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
tor of length composed of l. variationssuchasweightingforunequalorcorrelatednoisebe-
Evenmoregenerally,S(cid:1)λ(cid:3)couldbeexpressedasanonlinear tween different sensors), are convex quadratic optimization
function of unknown coefficients, such as some type of neural problems that can be solved by many well-known efficient
network[27–33]—this complicates the reconstruction problem by algorithms.[54,60–62]
(cid:129)
| Photonics |     | Insights |     |     |     |     |     | R10-3 |     |     |     |     | 2025 | Vol. 4(4) |
| --------- | --- | -------- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | ---- | --------- |

<!-- page: 4 -->

Peters et al.: Integrated photonic spectrometers: a critical review

To mitigate vulnerability to noise, one may trade off model
2 for denoising. A common practice is Tikhonov

error kAx − yk
regularization (also known as ridge regression):

ˆx (cid:4) arg min
x

kAx − yk2
2

(cid:5) αkxk2
2

;

(5)

where α ≥ 0 is a regularization coefficient[44–46] and the term
αkxk2
2 penalizes the magnitude of the reconstructed spectrum.
More generally,
the regularization term can be written as
2, with Φ being a matrix chosen according to prior
αkΦxk2
knowledge of the spectrum and the features that should be sup-
pressed or enhanced. Two or more regularization terms may be
used simultaneously,[63] including terms with other norms such
as the L
1 norm discussed below [Ref. [57] used L1 regulariza-
tion, similar to Ref. [50] (private communications with Hui Cao,
2024)]. Ideally, Eq. (5) requires the noise η on each detector to
be identical and uncorrelated. If the requirement is not satisfied,
Eq. (5) may still be applicable, while a corrected version of
Eq. (5) may be available given sufficient knowledge about the
noise.[64] A regularization trade-off very similar to Tikhonov is
achieved by a truncated singular value decomposition (discard-
ing singular values of A below some threshold),[58,65] which is
related to principal component regression.[66]

3.2 Underdetermined Reconstruction

In an underdetermined inverse problem (reconstructing more
unknowns x than measurements y), infinitely many solutions
exist. Although one may still use Tikhonov regularization
for reconstruction and denoising, prior knowledge about the
measured spectrum is generally needed for meaningful
reconstruction.

As a simple example, if we assume that the spectrum consists
only of a few bright peaks/lines in a dark background, or per-
haps comprises a few spectral patterns out of a large set of pos-
sibilities, so that the solution ˆx is “sparse” (mostly zero) in an
appropriate basis, the well-known techniques of “compressed
sensing” can be applied.[47–52] The most common such technique
is least squares with L
1 regularization (also called LASSO, for
“least absolute shrinkage and selection”):[67,68]

ˆx (cid:4) arg min
x

kAx − yk2
2

(cid:5) αkxk

;

1

(6)

P

1

(cid:4)

j jxjj penalizes non-sparse solutions with pen-
where kxk
alty strength α ≥ 0. There are many variations on this idea; e.g., if
one also adds a Tikhonov (L
2) regularization, it is called an
“ElasticNet”.[68] A key point is that all of these variants are still
convex problems with many efficient solution algorithms.[60,62]
Hyperparameters are sometimes determined with the help of val-
idation against additional data not used for training/fitting.[69–71]
Recall from Eq. (3) that x contains the expansion coefficients
of the spectrum S(cid:1)λ(cid:3) in a basis described by B (also called a
dictionary in compressed sensing). Unlike the overdetermined
case, the basis here may be overcomplete (i.e., B’s columns
may be linearly dependent).[72] The sparseness of x relies on
the choice of B. If prior knowledge about an appropriate B is
unavailable or insufficient, the optimization can include the ba-
sis B itself in the optimization parameters, as in “dictionary
learning”.[72,73]

Other machine-learning methods have also been used, espe-
cially in the related problem of imaging,[74–76] in which neural

networks provide nonlinear regularization and reconstruction.
These techniques have the advantage that they can learn to re-
construct spectra that are similar to a given training set, even if
the characteristics of the training data are not easily described by
a simple formula such as those involving L
1 regulariza-
tion. Their disadvantage is that a much larger training set is typ-
ically required, and it is often unclear how well the resulting
algorithm and trained parameters will generalize to new out-
of-sample data.[77,78]

2 or L

In the succeeding sections, we will discuss various types of
PIC-based spectrometers. The discussion focuses on the perfor-
mance metrics that relate to the spectral features, including the
spectral channel count N, i.e., the number of data points com-
prising the optical spectrum, spectral resolution δλ, characteriz-
ing the minimum resolvable wavelength spacing between the
data points (Fig. 1), and bandwidth Δλ, the operational wave-
length range of the spectrometer, which is classically given by
the product of N and δλ when the wavelength points are roughly
equally spaced. Metrics related to the signal-to-noise ratio
(SNR) are separately discussed in Sec. 8.

4 Spatially Dispersed On-Chip

Spectrometers

In this part of the review, we discuss the different types of on-
chip spectrometers that have been proposed. We first consider
spatially dispersed spectrometers, where the spectral response is
spread out in space (Fig. 1). We distinguish four categories of
spatially dispersed spectrometers,
i.e., classical dispersive
spectrometers, resonator array spectrometers, wavelength multi-
plexing spectrometers, and stationary-wave integrated Fourier-
transform spectrometers.

4.1 Classical Dispersive Spectrometers

In a classical dispersive spectrometer, the incident light is split
into different spectral components using a dispersive element,
such as a grating, prism, or hologram. Each of these components
is then captured using detectors in an array to give the optical
spectrum. For a well-designed classical dispersive spectrometer
with low optical crosstalk, the signal at each detector yi thus
directly correlates to spectral intensity si (at wavelength λi).
Most on-chip implementations of such spectrometers make use
in particular echelle gratings
of planar waveguide gratings,
[Fig. 2(a)][79–88] or arrayed waveguide gratings
[AWGs,
Fig. 2(b)].[80,81,89–93] Other approaches include photonic crystal
(PhC) gratings,[94] digital planar holograms,[95,96] PhC super-
prisms[97], and in-plane metalenses.[98]

Let us now have a look at the performance metrics (Table 1).
The scaling behavior of N and δλ is important for on-chip in-
tegration. For classical spectrometers, the spatial separation be-
tween wavelengths scales with the optical path length (OPL)
between the dispersive element and the detector array. In other
words, both the spectral channel count and resolution improve
linearly with the OPL and most likely also scale linearly with the
geometric dimensions of the spectrometer. Consequently, on-
chip classical dispersive spectrometers typically suffer a perfor-
mance loss compared to their benchtop counterpart.

The next metric we discuss is the operating bandwidth Δλ.
Consider a very broadband signal incident on a grating or other
dispersive element. Due to the emergence of different diffraction
orders, different wavelengths can couple into the same output
channel. The free spectral range (FSR) is defined as the spacing

Photonics Insights

R10-4

2025 (cid:129) Vol. 4(4)

<!-- page: 5 -->

|     |     |     | Peters | et  | al.: Integrated |     | photonic | spectrometers: |     | a   | critical review |     |     |     |     |
| --- | --- | --- | ------ | --- | --------------- | --- | -------- | -------------- | --- | --- | --------------- | --- | --- | --- | --- |
Fig. 2 Schematic representations of the types of spatially dispersed on-chip spectrometers.
(a)Classicaldispersivespectrometerbasedonanechellegrating.(b)Classicaldispersivespec-
trometerbasedonanarrayedwaveguidegrating.(c)Resonatorarrayspectrometercomprisedof
microringresonators.(d)Wavelengthmultiplexingspectrometerbasedonabroadbandfilterarray.
Examplesof(uncorrelated)transmissionspectraT areplottednexttoeachfilter.(e)Stationary
i
Fourier-transform (FT) spectrometer with multiple input waveguides. (f) Stationary-wave inte-
gratedFourier-transformspectrometer(SWIFTS)inthecounterpropagativeconfiguration.Aproto-
|     |     | typical | standing | wave | electric | field profile | is  | plotted in | the SWIFTS. |     |     |     |     |     |     |
| --- | --- | ------- | -------- | ---- | -------- | ------------- | --- | ---------- | ----------- | --- | --- | --- | --- | --- | --- |
betweentwoconsecutivewavelengthsthatarecoupledintothe crosstalk.[86]Opticalcrosstalkinthiscasearisesfrominaccurate
|     |     |     |     |     |     | Δλ  |     |     |     |     |     |     |     | elements[85] |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------------ | --- |
same spectral channel (Fig. 3). The maximum of the spec- placement and size variation in the grating or PhC
trometer isdeterminedbythisFSR.TheFSRisdeterminedby or from non-uniformity in the thickness of the waveguide
| thedesignofthedispersiveelement,e.g.,foragrating,theFSR |           |                   |            |                 |       |              |      | layer. |           |       |               |     |     |     |     |
| ------------------------------------------------------- | --------- | ----------------- | ---------- | --------------- | ----- | ------------ | ---- | ------ | --------- | ----- | ------------- | --- | --- | --- | --- |
| isinverselyproportionaltothediffraction                 |           |                   |            |                 | order | m.Toincrease |      |        |           |       |               |     |     |     |     |
| the operating                                           | bandwidth |                   | in echelle | gratings,       |       | neighboring  | dif- |        |           |       |               |     |     |     |     |
|                                                         |           |                   |            |                 |       |              |      | 4.2    | Resonator | Array | Spectrometers |     |     |     |     |
| fraction                                                | orders    | can be suppressed |            | by specifically |       | engineering  |      |        |           |       |               |     |     |     |     |
each individual grating facet.[79] Another strategy to extend The second approach to spatially dispersed on-chip spectrom-
thebandwidthofthespectrometer(Table1)iscascadingdisper-
|                        |     |        |                  |     |            |     |         | eters | uses optical | resonator | arrays. | In this | case, each | resonator |     |
| ---------------------- | --- | ------ | ---------------- | --- | ---------- | --- | ------- | ----- | ------------ | --------- | ------- | ------- | ---------- | --------- | --- |
| sive elements.[93,126] |     | First, | a low-resolution |     | dispersive |     | element |       |              |           |         |         |            |           |     |
willbetunedtoadifferentresonantwavelength[Fig.2(c)].So,
splitsthebroadbandlightintomultiplewavelengthbands.Then, whenabroadbandsignalcomesin,eachresonatorwillnowsplit
a second set of elements splits each band into the high-resolu- off a spectral component and funnel it into a photodetector.
tionopticalchannels(wherehighresolutionreferstosmallδλ). Proposed types of resonators include microdonut or microring
| Finally, | we note | that for | some | dispersive | elements, | such | as an |            |     |                    |     |                        |     |     |        |
| -------- | ------- | -------- | ---- | ---------- | --------- | ---- | ----- | ---------- | --- | ------------------ | --- | ---------------------- | --- | --- | ------ |
|          |         |          |      |            |           |      |       | resonators |     | (MRRs)[99,101,128] | and | PhC cavities.[100,129] |     | One | advan- |
AWG,atrade-offarisesbetweenbandwidthandresolution.This tageofsuchadesignisthatthespectralresolutionisnotdirectly
δλ
trade-off results from a decrease in both and the FSR when limitedbythephysicalsizeoftheopticalcomponents.Instead,
the optical path length difference (OPD) between the wave- δλ is determined by the quality factor Q of the resonator. On-
guides in the AWG increases (for fixed free propagation chipresonatorscanachieveveryhighQ,allowingforcompact
| regions). |     |     |     |     |     |     |     |               |     |      |                 |            |        | δλ) |       |
| --------- | --- | --- | --- | --- | --- | --- | --- | ------------- | --- | ---- | --------------- | ---------- | ------ | --- | ----- |
|           |     |     |     |     |     |     |     | spectrometers |     | with | a high spectral | resolution | (small |     | and a |
Finally, we discuss the influence of fabrication imperfec- small footprint (Table 1).
tions. In classical dispersive spectrometers, such imperfections Similar to the classical dispersive spectrometers, the band-
generally result inoptical crosstalk, i.e., thespilloverfrom one width of the device is limited by the FSR of the resonator
| wavelength | into | the neighboring |     | spectral | channels. |     | When it |       |                  |     |             |             |         |           |     |
| ---------- | ---- | --------------- | --- | -------- | --------- | --- | ------- | ----- | ---------------- | --- | ----------- | ----------- | ------- | --------- | --- |
|            |      |                 |     |          |           |     |         | (Fig. | 3). Furthermore, |     | there still | is a linear | scaling | behavior, |     |
comes to arrayed waveguide gratings, the crosstalk is usually butitnowappliestoN.Eachresonatorcorrespondstoonespec-
N,
inducedbythenon-uniformityofthewaveguidesacrossthelin- tral channel or wavelength, so for a large a large resonator
| earwaveguidegrating.Thisnon-uniformityisusuallycausedby |     |     |     |     |     |     |     | array | is needed. |     |     |     |     |     |     |
| ------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | ----- | ---------- | --- | --- | --- | --- | --- | --- |
variation in waveguidewidth across the chip, leading to a dis- For some resonators, e.g., MRRs, the trade-off between
tortionofthewavefrontcomparedtothedesign.[127]Forechelle present.[130]
|     |     |     |     |     |     |     |     | bandwidth |     | and resolution | is also |     | This | trade-off | re- |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- | -------------- | ------- | --- | ---- | --------- | --- |
gratings, as well as other grating-based or holographic spec- sultsfromthescalingoftheperformancemetricswiththeradius
trometers,thelightpropagatesthroughaslabwaveguide,rather RoftheMRR.TheFSRoftheresonatorincreasesaswereduce
than a strip waveguide. In this case, width variations do not R. The quality factor on the other hand depends on the optical
pose an issue, and the device generally exhibits less optical loss in the resonator. When the bending loss exceeds the other
(cid:129)
| Photonics | Insights |     |     |     |     |     |     | R10-5 |     |     |     |     | 2025 | Vol. | 4(4) |
| --------- | -------- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | ---- | ---- | ---- |

<!-- page: 6 -->

|     |     |     | Peters | et  | al.: Integrated | photonic |     | spectrometers: | a   | critical | review |     |     |     |     |
| --- | --- | --- | ------ | --- | --------------- | -------- | --- | -------------- | --- | -------- | ------ | --- | --- | --- | --- |
Fig. 3 (a) Each color represents the transmission into one spectral channel of a spectrometer
based on a classical dispersive element or resonator array. Wavelengths separated by the
FSR of the dispersive element are collected by the same detector. (b) Typical example of the
averagedspectralcorrelationfunction[Eq.(7)]asafunctionofwavelengthspacing.Thespectral
|     |     | resolution | relates | to the | half-width | at half-maximum |     | (HWHM) | of the | curve. |     |     |     |     |     |
| --- | --- | ---------- | ------- | ------ | ---------- | --------------- | --- | ------ | ------ | ------ | --- | --- | --- | --- | --- |
sourcesofopticallossintheMRR,thereductionofRandthus methods described in Sec. 3. Wavelength multiplexing spec-
an increase in FSR is accompanied by an increasing loss, thus trometers are thus the first type of spectrometers we encounter
reducing Q and increasing δλ. Therefore, bending loss sets that belong to the class of so-called computational spectrome-
a practical limit to size downscaling of MRR-array-based ters. Computational spectrometers generally suffer from
spectrometers. longer reconstruction times than classical dispersive and reso-
Fabrication imperfections, such as sidewall roughness and nator-based spectrometers. On the other hand, computational
variation in waveguide dimensions, influence the resonator ar- spectrometersaregenerallymorerobustagainstfabricationim-
rayspectrometersintwoways.Firstly,fabricationimperfections
|     |     |     |     |     |     |     |     | perfections, | since | potential | imperfections, |     | such as | variations | in  |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------ | ----- | --------- | -------------- | --- | ------- | ---------- | --- |
introducelossesthatdecreasethequalityfactoroftheresonator, waveguide thickness throughout the chip, are captured in the
resultinginincreasedcrosstalkorreducedresolutionofthede- calibration of matrix A.
vice.Secondly,imperfectionsresultinreducedcontroloverthe The operating bandwidth Δλ of wavelength multiplexing
resonantfrequencyofindividualresonatorsandagainincreased spectrometers is determined by the wavelength range over
crosstalkbetweenthechannels.Thesecondissue,however,can whichthematrixAiscalibrated.ForagivenΔλ,theresolution
|     |     |     |     |     |     |     |     | δλ  |     |     |     | N   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
potentially be mitigated by active tuning of the resonant and the spectral channel count are then dictated by the
frequencies at the expense of device complexity. choice of filters as well as the reconstruction algorithm.
Takingadvantageofthecomputationalreconstructionandprior
knowledgeofthespectrum,thenumberoffiltersM
| 4.3 Wavelength |     | Multiplexing |     | Spectrometers |     |     |     |     |     |     |     |     |     | canbesig- |     |
| -------------- | --- | ------------ | --- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- |
N.[102,105,106]
|     |     |     |     |     |     |     |     | nificantly | smaller | than |     | Multiplexing |     | spectrometers |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------- | ------- | ---- | --- | ------------ | --- | ------------- | --- |
Sofar,wehavediscussedtheuseofdispersiveelementsorres-
thusallowforareduceddevicefootprintwithsimilarresolution
| onators | to separate | the | different | spectral | components | into | indi- |              |            |                |     |            |     |                |     |
| ------- | ----------- | --- | --------- | -------- | ---------- | ---- | ----- | ------------ | ---------- | -------------- | --- | ---------- | --- | -------------- | --- |
|         |             |     |           |          |            |      |       | to classical | dispersive | spectrometers. |     | Increasing |     | the resolution |     |
vidual wavelength channels. Alternatively, the principle of ofthedevice,however,isnotasstraightforwardasjustincreas-
wavelengthmultiplexingcanbeutilizedtorealizeon-chipspec- ingthenumberoffilters.ItisimportantthatthefunctionsT (cid:1)λ(cid:3)
i
trometers.Figure2(d)sketchestheworkingprincipleofsucha
|         |        |                                  |     |     |     |            |     | give a unique | response |            | across the | operating | bandwidth. |            | The |
| ------- | ------ | -------------------------------- | --- | --- | --- | ---------- | --- | ------------- | -------- | ---------- | ---------- | --------- | ---------- | ---------- | --- |
| device. | Unlike | narrowband-resonator-array-based |     |     |     | spectrome- |     |               |          |            |            |           |            |            |     |
|         |        |                                  |     |     |     |            |     | uniqueness    | of an    | individual | filter’s   | response  | with       | wavelength |     |
ters,thewavelengthmultiplexingspectrometeremploysbroad-
isgenerallyquantifiedwiththespectralcorrelationfunction:[131]
| band filters. | The        | operating | principle     | of     | the device | is therefore |      |     |     |     |     |     |     |     |     |
| ------------- | ---------- | --------- | ------------- | ------ | ---------- | ------------ | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
| distinctively | different. |           | Nevertheless, | recent | work       | shows        | that |     |     |     |     |     |     |     |     |
hT (cid:1)λ(cid:3)T (cid:1)λ(cid:5)dλ(cid:3)i
thesameprinciples(discussedbelow)canbeappliedtoclassical C(cid:1)dλ;i(cid:3)(cid:4) i i −1; (7)
|     |     |     |     |     |     |     |     |     | hT (cid:1)λ(cid:3)ihT | (cid:1)λ(cid:5)dλ(cid:3)i |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --------------------- | ------------------------- | --- | --- | --- | --- | --- |
dispersive spectrometers[98] and resonator array spectrome- i i
| ters.[101,129] | In these | cases, | the dispersive |     | or resonator | elements |     |     |     |     |     |     |     |     |     |
| -------------- | -------- | ------ | -------------- | --- | ------------ | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
withdλrepresentingthespacingbetweenwavelengthpointsand
| are effectively |     | treated | as broadband | filters | in order | to achieve |     |     |     |     |     |     |     |     |     |
| --------------- | --- | ------- | ------------ | ------- | -------- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
wherehf(cid:1)λ(cid:3)irepresentstheaveragingofthefunctionf(cid:1)λ(cid:3)with
ahigherspectralchannelcountwithalimitednumberofdetec-
λ.
torsortoreducetherequiredqualityfactorQoftheresonators. respect to When averaged over all filters, the spectral corre-
Classical dispersivespectrometersandresonator array spec- lation function should peak at dλ(cid:4)0 [Fig. 3(b)]. The half-
trometerstraditionallyoperateundertheassumptionthatGisa width at half-maximum (HWHM) can then be used as a proxy
forthespectralresolutionδλ.[57]Here,wenotethatonecanex-
square,diagonalmatrix[Eq.(2)].Inotherwords,thefunctions
T (cid:1)λ (cid:3) λ perimentallyachieveaδλmuchsmallerthantheHWHMofthe
| i j are | assumed |     | to be zero | for all | j≠i. | For wavelength |     |     |     |     |     |     |     |     |     |
| ------- | ------- | --- | ---------- | ------- | ---- | -------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
multiplexing spectrometers, however, each T (cid:1)λ (cid:3) represents a averagedspectralcorrelationfunction[124]whentheopticalSNR
|     |     |     |     |     | i   | j   |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
broadbandfiltertransmittanceandiscomposedofalinearcom- is sufficiently high. Nevertheless, C remains a key figure-of-
binationofmanywavelengths.Toallowdeterminationofanun- meritwhencomparingthespectralresolvingpowerofdifferent
knowninputspectrumS(cid:1)λ(cid:3),thematrixAisgenerallycalibrated spectrometer designs.
with atunablelaser (oraknown broadbandsourceinconjunc- The choice of filters determines the scaling behavior of the
tion with a calibrated spectrometer). Once the matrix A is device. Broadband filterimplementations includerandom scat-
known, thewavelength multiplexing spectrometer can be used tering,[57,104,132] Mach–Zehnder interferometers (MZIs),[51,133–143]
tomeasureandreconstructunknowninputspectrabasedonthe multimode interference,[102,144,145] stratified waveguides,[105]
(cid:129)
| Photonics | Insights |     |     |     |     |     | R10-6 |     |     |     |     |     | 2025 | Vol. | 4(4) |
| --------- | -------- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | ---- | ---- | ---- |

<!-- page: 7 -->

|     |     | Peters | et al.: | Integrated | photonic | spectrometers: |     | a critical | review |     |     |
| --- | --- | ------ | ------- | ---------- | -------- | -------------- | --- | ---------- | ------ | --- | --- |
Table 1 Overview of Performance Metrics for Representative Examples of Each Spectrometer Typea
|       |                    |     |                  |              |            |     | λ      | δλ    | Δλ   | F (mm2) | D     |
| ----- | ------------------ | --- | ---------------- | ------------ | ---------- | --- | ------ | ----- | ---- | ------- | ----- |
| Ref.  | Category           |     |                  | Method       |            |     | c (nm) | (nm)  | (nm) |         |       |
| [84]  | Classical          |     |                  | Echelle      | grating    |     | 1550   | 0.5   | 60   | 9       | 121   |
| [86]  |                    |     |                  | Echelle      | grating    |     | 1300   | 4.5   | 18   | 0.02    | 4     |
| [87]  |                    |     |                  | Echelle      | gratingb   |     | 1300   | 7     | 1400 | 4       |       |
| [89]  |                    |     |                  |              | AWG        |     | 1545   | 0.2   | 20   | 64      | 50    |
| [93]  |                    |     |                  | Cascaded     | AWGs       |     | 1550   | 1     | 195  | 110     | 195   |
| [95]  |                    |     |                  | Planar       | holograms  |     | 740    | 0.15  | 148  | 200     | 926c  |
| [98]  |                    |     |                  | Metalensesd  |            |     | 1550   | 0.14  | 50   | 0.01    | 32    |
| [99]  | Resonator array    |     |                  |              | MRR        |     | 1580   | 0.6   | 50   | 1       | 84    |
| [100] |                    |     |                  | PhC          | cavity     |     | 840    | 0.3   | 35   | 0.004   | 100   |
| [101] |                    |     |                  | MRRd         |            |     | 809    | 0.17  | 12   | 0.15    | 3     |
| [51]  | Multiplexing       |     |                  |              | FT         |     | 1550   | 0.03  | 0.78 |         | 14    |
| [102] |                    |     |                  | Multimode    | spiral     |     | 1520   | 0.01  | 2    | 0.25    | 40    |
| [103] |                    |     | Speckle-enhanced |              |            | FT  | 1556   | 0.003 | 12   | 100     | 600e  |
| [104] |                    |     |                  | Scattering   |            |     | 1556   | 0.25  | 30   | 0.0004  | 8     |
| [105] |                    |     | Stratified       |              | waveguides |     | 1560   | 0.45  | 180  | 0.009   | 32    |
| [106] |                    |     |                  | Coherent     | network    |     | 776    | 0.02  | 12   | 0.11    | 8     |
| [107] |                    |     |                  | Disordered   | lattice    |     | 1545   | 0.015 | 40   | 1       | 4096c |
| [108] | SWIFTS             |     |                  | Lippmann     |            |     | 633    | 0.16  | 256  | 0.032   | 2000f |
| [109] |                    |     |                  | Tunable      | SWIFTS     |     | 1500   | 40    | 1000 | 0.001   | 5     |
| [110] |                    |     | Multi-aperture   |              | Lippmann   |     | 842.5  | 0.2   | 75   | 5.12    | 160   |
| [111] | Tunable narrowband |     |                  |              | MRR        |     | 1580   | 0.15  | 19   | 0.6     | 1     |
| [112] |                    |     |                  | PhC          | cavity     |     | 1455   | 0.5   | 12.3 |         | 1     |
| [113] |                    |     |                  | FP cavity    | array      |     | 1472   | 0.43  | 73.2 | 0.026   | 5     |
| [114] |                    |     |                  | MRR +        | MRR array  |     | 1550   | 0.005 | 9.7  | 0.35    | 11    |
| [115] |                    |     |                  | Photonic     | moleculed  |     | 1550   | 0.04  | 100  | 0.004   | 1     |
| [116] |                    |     |                  | Microdiskd   |            |     | 1505   | 0.01  | 0.3  | 0.24    | 1     |
| [117] |                    |     |                  | Cascaded     | MRRsd      |     | 1550   | 0.1   | 200  | 0.004   | 3     |
| [118] |                    |     |                  | Cascaded     | MRRsd      |     | 1440   | 0.008 | 520  | 0.6     | 1     |
| [52]  | FT                 |     |                  |              | dFTg       |     | 1560   | 0.2   | 20   | 1.9     | 1     |
| [119] |                    |     |                  | Thermo-optic |            |     | 1550   | 0.9   | 56   | 0.9     | 1     |
| [120] |                    |     |                  | MRR assisted |            | TO  | 1571   | 0.47  | 90   |         | 1     |
| [121] |                    |     |                  | MEMS         |            |     | 1550   | 0.2   | 100  | 0.075   | 1     |
| [122] |                    |     |                  | 2D           | FT         |     | 1550   | 0.125 | 200  |         | 128   |
[123] Tunable broadband Multimode spiral 1554 0.015 2 3.36 12
| [124] |     |     |                 | Cascaded | MZIs |        | 1510 | 0.01  | 200 | 8   | 1   |
| ----- | --- | --- | --------------- | -------- | ---- | ------ | ---- | ----- | --- | --- | --- |
| [125] |     |     | Cavity-enhanced |          | mode | mixing | 1550 | 0.005 | 100 | 1.5 | 1   |
aForeachexample,thespectrometercategory,implementationmethod,centerwavelengthλ c,spectralresolutionδλ,bandwidthΔλ,footprintF,and
| numberofdetectorsD | arelisted.AmorecompleteoverviewcanbefoundinAppendixA. |     |     |     |     |     |     |     |     |     |     |
| ------------------ | ----------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
bRequirescryogenictemperaturesandNbNsuperconductingnanowiresforsingle-photondetection.
cMakesuseofanoff-chipcamera.
dEmployscomputationalspectralreconstructionbasedonacalibratedAmatrix.
eEachdatapointconsistsofanaverageoveracolumnofoff-chipcamerapixels.
fNumberofmetalscatteringcenters.
gDigitalFouriertransform(dFT).
(cid:129)
| Photonics | Insights |     |     |     |     | R10-7 |     |     |     | 2025 | Vol. 4(4) |
| --------- | -------- | --- | --- | --- | --- | ----- | --- | --- | --- | ---- | --------- |

<!-- page: 8 -->

|     |     |     | Peters | et  | al.: Integrated |     | photonic | spectrometers: | a   | critical | review |     |     |     |     |
| --- | --- | --- | ------ | --- | --------------- | --- | -------- | -------------- | --- | -------- | ------ | --- | --- | --- | --- |
coherent networks,[106,146] self-coupled waveguides,[147] disor- relationemergeswheretheresolutionimproveswithincreasing
dered MRR lattices,[107] and disordered in-plane metasurfa- devicelength.Thebandwidthatagivendevicelengthdepends
ces.[148] For a straightforward filter-array approach,[105,147] on the sampling rate, i.e., the spacing between the detectors
linearscalingofthefootprintwiththenumberofmeasurement Δx.[151]Giventherelativelylargefootprintofcurrentlyavailable
channelsMholds.Asaresult,eithertheresolutionorbandwidth integrated photodetectors,[152] demonstrated SWIFTSs employ
will scale linearly with the filter array footprint. For other ap- scattering arrays in combination with off-chip detector arrays
proaches, the spectral correlation of the filtertransmittance de- to achieve a narrower on-chip sampling pitch. As a result,
pends on the OPL. Δx and consequently Δλ are diffraction-limited.
SpatialheterodyneorstationaryFourier-transform(FT)spec- One method to increase Δλ is to couple the input spectrum
trometers [Fig. 2(e)][51,133–143] consist of an array of MZIs with a into multiple waveguides[110] or a slab waveguide[108] (Table 1).
| uniqueOPD.InthecasethatN |     |     | (cid:4)MwithlinearlyspacedOPDs, |     |     |     |     |     |     |     |     |     |     |     |     |
| ------------------------ | --- | --- | ------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Thisallowsthedetectors/scatteringcenterstobespreadoutlat-
G
the inversion of matrix becomes equivalent to a classical erally, enabling an enhanced sampling rate along the standing-
Fourier transform,[133,134] hence the name FT spectrometer. The wave pattern. Additionally, the coupling of the input light into
resolution of such a spectrometer is dictated by the FSR of the multiplewaveguides[Fig. 2(e)]oraslab waveguideallowsfor
|                                                     |     |        |           |              |      |         |     | an increased | spectrometer |     | etendue, | a   | topic we | explore | further |
| --------------------------------------------------- | --- | ------ | --------- | ------------ | ---- | ------- | --- | ------------ | ------------ | --- | -------- | --- | -------- | ------- | ------- |
| MZIs. This                                          | FSR | scales | inversely | proportional | with | the OPD | of  |              |              |     |          |     |          |         |         |
| theMZI.AlongpathlengthwillgiveasmallFSRandthusallow |     |        |           |              |      |         |     | in Sec. 6.   |              |     |          |     |          |         |         |
Asanalternativeapproach,onecanimproveΔλbyapplying
| for a high | spectral | resolution. | Additionally, |     | stationary | FT  | spec- |     |     |     |     |     |     |     |     |
| ---------- | -------- | ----------- | ------------- | --- | ---------- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
trometersagainfollowalinearscalinglaw.Forhighspectralres- a phase shift to the input light, e.g., with a tunable MZI,[151]
olution a large number M of interferometers is needed, which electro-optic modulators,[109,153] or thermo-optic modulators.[154]
|               |     |             |         |           |     | δλ. |     | By implementing |     | a phase | delay | between | the two | inputs | (in a |
| ------------- | --- | ----------- | ------- | --------- | --- | --- | --- | --------------- | --- | ------- | ----- | ------- | ------- | ------ | ----- |
| again results | in  | a trade-off | between | footprint | and |     |     |                 |     |         |       |         |         |        |       |
Forrandom-scattering-basedspectrometers,duetotheoccur- counterpropagativeconfiguration),oneisabletoshifttheloca-
renceofmultiplescatteringevents,theeffectivepathlengthon- tion of the center of the interferogram. By stepwise increasing
chipcanbemuchlongerthanthelengthofthescatteringregion. thephasedelayandconsecutivesamplingoftheinterferogram,
Asaresult,theresolutionnolongerimproveslinearlywiththe theentireinterferogramcanbesampledevenatalargedetector
pitch.Notethatthismeasurementtechniquerequiresactivetun-
| geometric | dimension | of      | the device.      | Instead, | in         | the diffuse | re- |            |               |     |        |      |             |         |     |
| --------- | --------- | ------- | ---------------- | -------- | ---------- | ----------- | --- | ---------- | ------------- | --- | ------ | ---- | ----------- | ------- | --- |
|           |           |         |                  |          |            |             |     | ing of the | spectrometer, |     | and we | have | effectively | changed | the |
| gime, a   | quadratic | scaling | is observed.[57] |          | Similarly, | evanescent  |     |            |               |     |        |      |             |         |     |
coupling between waveguides in a spiral[102] or coupling to spatiallydispersedSWIFTSintoacombinedspatiallydispersed
G
MRRs[106,107,146] can be employed to increase the OPL and thus and time-domain modulated device. The matrix now must
modify the scaling behavior of the spectrometer. incorporate the transmission functions for every wavelength
|                 |                    |             |           |         |                  |               |         | in both space | and           | time. |     |       |     |          |     |
| --------------- | ------------------ | ----------- | --------- | ------- | ---------------- | ------------- | ------- | ------------- | ------------- | ----- | --- | ----- | --- | -------- | --- |
| Alternatively,  |                    | cascading   | broadband |         | filter elements, | such          | as      |               |               |       |     |       |     |          |     |
| disordered      | metasurfaces,[148] |             | can       | achieve | a                | more narrowly |         |               |               |       |     |       |     |          |     |
|                 |                    |             |           |         |                  |               |         | 5 On-Chip     | Spectrometers |       |     | Based |     | on Time- |     |
| peaked spectral |                    | correlation | function. | In      | this case,       | the           | perfor- |               |               |       |     |       |     |          |     |
mance metrics of the device are still expected to scale linearly Domain Modulation
| with the | number | of filter | elements. |     |     |     |     |     |     |     |     |     |     |     |     |
| -------- | ------ | --------- | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Wehavediscussedspatiallydispersedon-chipspectrometersin
theprevioussection.Inthefinalparagraph,weencounteredan
4.4 Stationary-Wave Integrated Fourier-Transform example of a spectrometer that utilizes time-domain modula-
Spectrometers tion. In this section, we explore other on-chip spectrometers
|     |     |     |     |     |     |     |     | based on | time-domain | modulation. |     | Instead | of spatially |     | spread |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | ----------- | ----------- | --- | ------- | ------------ | --- | ------ |
Thelasttypeofspectrometerwediscussinthecategoryofspa- static filters (Fig. 1), tunable filters are used in time-domain
| tially dispersed | spectrometers |     | is  | the stationary-wave |     | integrated |     |     |     |     |     |     |     |     |     |
| ---------------- | ------------- | --- | --- | ------------------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
modulatedspectrometers.Thisallowsformodulationofthefil-
Fourier-transform spectrometer or SWIFTS, which can also be ter’sspectralresponseasafunctionoftime.Asaresult,instead
consideredaspecialclassofwavelengthmultiplexingspectrom-
|     |     |     |     |     |     |     |     | of a detector | array, | only | a single | detector | is required. |     | Now the |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------- | ------ | ---- | -------- | -------- | ------------ | --- | ------- |
eters.TheSWIFTSoperatesbycreatingastanding-waveinter- photodetectorreadoutygivesatimesequenceofintensityread-
ference pattern in the waveguide [Fig. 2(f)]. By integrating a ingsfromthesingledetector,insteadofthesignalreadoutofthe
linear array of detectors, the spatial intensity distribution of y
|     |     |     |     |     |     |     |     | detector | array. Each | element |     | i thus gives | the | readout | at one |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | ----------- | ------- | --- | ------------ | --- | ------- | ------ |
thestandingwavecanbemapped.Fromthisintensitydistribu-
|     |     |     |     |     |     |     |     | particular | point in | time or, | in other | words, | at one | specific | state |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------- | -------- | -------- | -------- | ------ | ------ | -------- | ----- |
tion, the input spectrum can be inferred. Similar to the spatial ofthetunablefilter.EachrowinthematrixGnowcorresponds
heterodyneFTspectrometers,spectralreconstructionbasedona toafiltertransmittancefunctionT (cid:1)λ(cid:3)foroneparticulartunable
i
| standing-waveinterferogramsampledatconstantpitchisequiv- |             |                    |     |     |     |     |     | filter state | i.  |     |     |     |     |     |     |
| -------------------------------------------------------- | ----------- | ------------------ | --- | --- | --- | --- | --- | ------------ | --- | --- | --- | --- | --- | --- | --- |
| alent to                                                 | a classical | Fourier-transform. |     |     |     |     |     |              |     |     |     |     |     |     |     |
WedistinguishthreeSWIFTSconfigurations:theLippmann
|                         |     |     |                    |     |                     |     |     | 5.1 Narrowband |     | Tunable | Filter | Spectrometers |     |     |     |
| ----------------------- | --- | --- | ------------------ | --- | ------------------- | --- | --- | -------------- | --- | ------- | ------ | ------------- | --- | --- | --- |
| configuration,[108,110] |     | the | counterpropagative |     | configuration,[149] |     |     |                |     |         |        |               |     |     |     |
configuration.[150]
and the copropagative In the Lippmann con- Thefirstvariantofsuchatime-domainmodulatedspectrometer
figuration,thestandingwaveiscreatedbymeansofareflector, we discuss is a spectrometer based on a narrowband tunable
suchthatthereflectedlightinterfereswiththeincidentlight.In filter.[111–113,115,116,118,155,156]Acommonchoiceofnarrowbandfilter
the counterpropagative configuration, light is propagating in is an MRR or microdisk resonator integrated with an optical
both directions of the spectrometer waveguide. In the configu- phase modulator, such as a thermo-optic phase shifter
|     |     |     |     |     |     |     |     | 4(a)].[111,116,156] |     |     |     |     |     | Fabry–Pérot |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------------- | --- | --- | --- | --- | --- | ----------- | --- |
ration, two parallel waveguides with different effective indices [Fig. Other filter choices include
areusedtogenerateastanding-waveinterferencepatterninbe- (FP)[112,113] and PhC cavities.[155]
tween the two waveguides. Tunable-filter-basedspectrometerstendtohaveanadvantage
Regardlessoftheconfiguration,theresolutionofanSWIFTS over resonator arrays in terms of optical crosstalk. The advan-
is limited by the length of the interferogram. Again, a linear tage arises from the fact that only a single resonator is used.
(cid:129)
| Photonics | Insights |     |     |     |     |     | R10-8 |     |     |     |     |     | 2025 |     | Vol. 4(4) |
| --------- | -------- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | ---- | --- | --------- |

<!-- page: 9 -->

Peters et al.: Integrated photonic spectrometers: a critical review

Fig. 4 Schematic representations of
time-domain modulated spectrometers.
the types of
(a) Narrowband filter spectrometer based on an MRR with a thermo-optic phase shifter. (b) FT
spectrometer consisting of an MZI with a tunable delay in one of the arms. (c) dFT spectrometer
architecture[52] with double detector configuration. In each arm of the main MZI, optical switches
route the light to one of two possible paths (either path 1 or path 2). Each combination of switch
states gives a unique OPD at the main MZI output. (d) Tunable broadband filter spectrometer,
where a wavelength multiplexing spectrometer based on an evanescently coupled multimode spi-
ral waveguide is combined with an optical switching matrix.[123] (e) Cascaded tunable MRR
spectrometer.[118]

Consequently, we do not have to worry as much about fabrica-
tion imperfection and the resulting resonator-to-resonator
variation.

Similar to resonator array spectrometers (Sec. 4.2), the oper-
ating bandwidth of a tunable narrowband filter is limited by the
FSR of the resonator. In addition to the FSR, the attainable
wavelength tuning range can limit Δλ. The resolution is again
not directly limited by the physical size. Instead, δλ is deter-
mined by the quality factor Q. Since only a single narrowband
filter and photodetector are required, the footprint of the spec-
trometer can be much smaller than that of spatially dispersed
spectrometers (Table 1). Furthermore, we have a unique scaling
behavior, where both N and δλ do not scale with the device foot-
print, but instead depend on the resonator’s Q and the phase
modulation range.

In the case of a tunable MRR,[111] we again have that reducing
the ring radius leads to an increasing FSR, but decreasing Q
when radiative bending loss takes over. Hence, a similar
trade-off between resolution and bandwidth arises as for MRR
arrays. FP and PhC cavities, on the other hand, can exhibit
high Q with a large FSR. These large FSR cavities, however,

generally still exhibit a limited Δλ, due to a limited tuning
range.

There again exist several approaches to achieving both a
broad bandwidth and a high resolution. First, the operating
bandwidth can be extended by cascading multiple tunable
cavities,[113,155] in which the wavelength tuning range of each
is centered around a different part of the total bandwidth, or by
co-integration of a resonator with a tunable lattice filter[157,158] or
tunable FT spectrometer (Sec. 5.2).[120] A third approach entails
co-integration of a tunable narrowband filter with a dispersive
element.[114,159–162] Such a co-integrated design is similar to cas-
caded dispersive spectrometers (Sec. 4.1). The dispersive
element is used to split the broadband signal into multiple wave-
length bands. Each output of the dispersive element is now
routed to a tunable filter (instead of a second dispersive
element), where we perform a high-resolution scan of the wave-
length band. Alternatively, the order of co-integrated compo-
nents can be reversed.[120,159,161,162] In that case, the broadband
signal first passes a resonator, where a set of wavelengths with
a spacing equal to the FSR is filtered out of the input. The fil-
tered wavelengths are then sent through a coarse dispersive

Photonics Insights

R10-9

2025 (cid:129) Vol. 4(4)

<!-- page: 10 -->

|     |     |     | Peters | et  | al.: Integrated |     | photonic | spectrometers: | a   | critical | review |     |     |     |
| --- | --- | --- | ------ | --- | --------------- | --- | -------- | -------------- | --- | -------- | ------ | --- | --- | --- |
“lost”
splittingelement,whichrouteseachofthefilteredwavelengths are retained. These photons can be reclaimed by imple-
toaspecificdetector.Boththecascadedcavityaswellastheco- mentingatwo-detectorconfiguration.Inthistwo-detectorcon-
integratedapproaches,however,requiremultiplephotodetectors figuration,insteadofa2×1combinerattheendoftheMZI,a
aswellasanincreaseddevicefootprint.Thefinalapproachwe 2×2 coupler is used [Fig. 4(c)]. By doing so, we can actually
discuss is the engineering of the MRR system to obtain oper- doublethesignal.Ifthespectrometernoiseisdominatedbythe
Δλ
ation spanning multiple FSRs. A broadened could, for ex- detectornoise,[180]thetwodpete(cid:2)(cid:2)(cid:2)ctorapproachachievesanetgain
ample, be obtained by the Vernier effect[163,164] or using of the SNR by a factor of 2 compared to the single-detector
| microgearresonators.[165]Recentworksemploydispersionengi- |                |                 |      |               |        |                |     | configuration. |           |     |                      |     |     |     |
| --------------------------------------------------------- | -------------- | --------------- | ---- | ------------- | ------ | -------------- | --- | -------------- | --------- | --- | -------------------- | --- | --- | --- |
| neering                                                   | in photonic    | molecules,[115] |      | selective     | mode   | coupling,[166] |     |                |           |     |                      |     |     |     |
| or cascaded                                               | MRRs.[117,118] |                 | Note | that in these | cases, | the narrow-    |     |                |           |     |                      |     |     |     |
|                                                           |                |                 |      |               |        |                |     | 5.3 Tunable    | Broadband |     | Filter Spectrometers |     |     |     |
bandfilteriseffectivelyconvertedintoa(sparse)broadbandfil-
ter(Sec.5.3)andreconstructionoftheinputspectrumisbased In this class of spectrometers, a broadband transmission spec-
on a measured matrix A (Sec. 3). trumistuned.Thesespectrometersemploythesameprinciples
|                       |     |     |               |     |     |     |     | as wavelength | multiplexing |            | spectrometers | (Sec.     | 4.3),   | with the |
| --------------------- | --- | --- | ------------- | --- | --- | --- | --- | ------------- | ------------ | ---------- | ------------- | --------- | ------- | -------- |
|                       |     |     |               |     |     |     |     | addition of   | active       | modulation | of the        | broadband | filters | to vary  |
| 5.2 Fourier-Transform |     |     | Spectrometers |     |     |     |     |               |              |            |               |           |         |          |
thesignalatone[124,125,181]ormultiplephotodetectors.[123,179,182–184]
Thesecondtypeofspectrometersbasedontime-domainmodu- SimilartothedFTspectrometer,aphotonic-switching-based
lationistheFTspectrometer[Fig.4(b)],whichcanberegarded approach has been applied to multimode-interference-based
asthetime-domainmodulated counterpartofthestationaryFT wavelength multiplexing spectrometers [Fig. 4(d)].[123,179,182]
spectrometerthatwediscussedinSec.4.3.AnFTspectrometer Here, the switches are used to selectively launch modes into
consists of a variable MZI, where in one or both of the arms a a multimode waveguide. Since the effective OPL in the multi-
tunable delay is integrated to generate a tunable OPD between mode waveguide is independent of the optical switches, the
thetwoarms.Thetunabledelaycanbeimplementedinvarious spectral resolution does not directly depend on the number of
|     |     |     |     |     |     |     |     | switchesk. |     |     | M andΔλchangewith |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------- | --- | --- | ----------------- | --- | --- | --- |
ways, including electro-optic modulators,[167,168] thermo-optic optical Instead, thenumber
| modulators,[119,120,169–171] |     |     |     |     |     |     |     |     |     |     |     | M   | k   |     |
| ---------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
or MEMS.[121,172] The resolution is of optical switches. The relation between and depends on
inversely proportional to the maximum OPD that can be the exactdevice implementation.Scaling withk,[123]2k,[179] and
achieved by the tunable delay. As a result, for a given choice k2[182] has been demonstrated.
ofmodulator,weagainobservealinearscalingbehavior,where Alternativetunablebroadbandfilterimplementationsinclude
the resolution improves with increasing device footprint. tunablecoherentnetworks,[181,183]tunable-cavity-enhancedmode
ToincreasetheOPDbeyondthetypicalon-chipphasemod- mixing,[125] and disordered metalenses with beam steering.[184]
ulators’ tuning range, a combination of spatial heterodyne and Similar to their stationary counterparts, these approaches em-
time-domain modulated FT can be used.[170,172,173] In this case, ploy resonators, evanescent coupling between waveguides,
| each MZI | is used | to tune | the | OPL over | a   | unique range | of  |              |        |          |             |     |           |                   |
| -------- | ------- | ------- | --- | -------- | --- | ------------ | --- | ------------ | ------ | -------- | ----------- | --- | --------- | ----------------- |
|          |         |         |     |          |     |              |     | and cascaded | filter | elements | to increase | the | effective | OPL               |
|          |         |         |     |          |     |              |     |              |        |          |             |     |           | T (cid:1)λ(cid:3) |
OPDs. A different combination of spatial heterodyne and and decrease the correlation of transmission functions i
time-domain modulated FT can be implemented by cascading [Eq. (7)]. As a result, a complicated scaling behavior is recov-
a tunable FTwitha spatial heterodyne FT spectrometer.[122]An ered.Inthecaseofcavity-enhancedmodemixing,forexample,
alternative device architecture, the on-chip digital FT (dFT) theresolutionisfoundtoberelativelyindependentoftheoverall
| spectrometer | [Fig. | 4(c)],[11,52,171,174–178] |     | has | also | been proposed. |     |             |            |     |                |               |     |          |
| ------------ | ----- | ------------------------- | --- | --- | ---- | -------------- | --- | ----------- | ---------- | --- | -------------- | ------------- | --- | -------- |
|              |       |                           |     |     |      |                |     | size of the | resonator, | but | instead scales | approximately |     | linearly |
InadFTspectrometer,weintegrateacascadedarrayofoptical with the size of the mode mixing region.[125]
switchesoneacharmoftheinterferometer.Eachswitchallows Finally, another tunable-MZI-based spectrometer was re-
fortogglingtheopticalpathbetweentwowaveguides.Eachper- centlyproposed.[124]InsteadofanFTspectrometerwithasingle
mutation of the optical switch states results in a unique OPD. MZI, multiple cascaded MZIs were used to generate a compli-
Sinceswitchingofwaveguidepathspresentsafarmoreefficient catedinterferencesignalattheoutput.Asaresult,theresolution
way to introduce phase delay compared to electro-optic or isnolongerlimitedbythemaximumOPDthatcanbeachieved
thermo-optic modulation, the waveguide lengths needed in inasingleMZI.Anexponentialscalingisrecovered,wherethe
dFT spectrometers to achievethe same OPD can be more than scalingdependsonthenumberofcascadedelementskandthe
twoordersofmagnitudeshorter.Insteadofalinearscalingwith number of states per element. An alternative approach to
|     |     |     |     | M   |     |     | 2k, |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
footprint, the number of optical states is proportional to this type of exponential scaling employs cascaded MRRs
wherekisthetotalnumberofopticalswitches.Asaresult,the
[Fig.4(e)],[118]whichcanbeusedtoimplementabroadbandtun-
spectralresolutionalsoscaleswith2k.Thisexponentialscaling
ablefilter(Sec.5.1).Withfourtuningstatesperring,Mispro-
allows for a compact integrated devicewith a high optical per- portional to 4k. With a dispersion-engineered six-ring design
formance.ItisworthhighlightingthatthedFTspectrometerrep- (M (cid:4)4096) a record-high resolution-to-bandwidth ratio was
resentsthefirstexampleofamoregenericclassoftime-domain achieved (Table 1).
| modulated | spectrometers |     | based | on cascaded |     | tunable elements |     |     |     |     |     |     |     |     |
| --------- | ------------- | --- | ----- | ----------- | --- | ---------------- | --- | --- | --- | --- | --- | --- | --- | --- |
toachieveexponentialscaling,wherethetotalnumberMofop- 6 Constraints to On-Chip Spectrometer
| tical states | scales | with the | product | of state | numbers | across | all |     |     |     |     |     |     |     |
| ------------ | ------ | -------- | ------- | -------- | ------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
Implementation
elements.Weshallseemoreexamplesofthisclassofspectrom-
sections.[118,124,125,179]
eters in other Now that we discussed the different types of PIC-based spec-
Finally, we note that for both stationary as well as time- trometers and their performance metrics, we proceed to assess
domain modulated FT spectrometers in a single-detector con- somefundamentalconstraintsanddesignconsiderationsforon-
figuration,onaverage,halfofthephotonsinabroadbandsignal chip spectrometers.Theseconstraints determinetheapplicabil-
willbetossedout,sinceonlyconstructivelyinterferingphotons ity of on-chip spectrometers under different circumstances.
(cid:129)
| Photonics | Insights |     |     |     |     |     | R10-10 |     |     |     |     |     | 2025 | Vol. 4(4) |
| --------- | -------- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- | ---- | --------- |

<!-- page: 11 -->

|     |     |     |     | Peters | et al.: | Integrated |     | photonic | spectrometers: | a critical | review |     |     |     |     |
| --- | --- | --- | --- | ------ | ------- | ---------- | --- | -------- | -------------- | ---------- | ------ | --- | --- | --- | --- |
G
In the following section, we treat the application areas where correction to the matrix that accounts for the thermally in-
T (cid:1)λ(cid:3).[192,193]
PIC-based spectrometers promise a significant impact. duced shift in i Consider the case of a classical dis-
The most significant limitation of waveguide-based spec- persiveorresonator-basedspectrometerwithasquare,diagonal
trometers is the optical throughput: compared to free-space Gasaconcreteexample.Athighertemperaturesthandesigned
spectrometers, PIC-based spectrometers generally exhibit sig- for, wavelength λ can be collected at detector channel i<j
j
i(cid:4)j.
nificantly reduced optical throughput due to the small etendue instead of the intended channel When the chip temper-
of on-chip waveguides. In some spectrometer designs, such as atureatthetimeofmeasurement isknown,thisoffset between
resonator array spectrometers,[100] SWIFTS,[108] and specific the detector and the wavelength channel can be corrected. A
wavelength multiplexing spectrometers,[103,106,139,140,146] the spec- drawbackinthiscaseofadiagonalGmatrix(especiallyforde-
|          |         |     |     |           |             |     |               |     | signs with | a larger FSR | than Δλ) | is potential |     | loss of | spectral |
| -------- | ------- | --- | --- | --------- | ----------- | --- | ------------- | --- | ---------- | ------------ | -------- | ------------ | --- | ------- | -------- |
| trometer | etendue | can | be  | increased | by coupling |     | into multiple |     |            |              |          |              |     |         |          |
information,[147]resultingfromthefactthatthesignalattheedge
| waveguidesor |     | slab | waveguides.Nonetheless, |     |     | the | etenduegen- |     |     |     |     |     |     |     |     |
| ------------ | --- | ---- | ----------------------- | --- | --- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
erallyremainssmallcomparedtofree-spacespectrometers,such of the bandwidth is no longer collected at any detector.
as 2D filter-detector array spectrometers.[185,186] Therefore, PIC- Spectrometer designs based on non-diagonal G matrices, i.e.,
based spectrometers work best with light sources that have a spectrometers implementing broadband filters, are better
|      |        |            |            |     |      |         |      |          | equipped | to handle large | temperature |     | changes, | since | even |
| ---- | ------ | ---------- | ---------- | --- | ---- | ------- | ---- | -------- | -------- | --------------- | ----------- | --- | -------- | ----- | ---- |
| high | degree | of spatial | coherence. |     | When | dealing | with | a large- |          |                 |             |     |          |       |      |
|      |        |            |            |     |      |         |      |          | T        | (cid:1)λ(cid:3) |             |     |          |       |      |
area light source with low spatial coherence, the performance though i changes with temperature, light from all wave-
of on-chip spectrometers is severely limited. lengths continues to reach the detector. By performing calibra-
Another important consideration relating to spectrometer tionoveralargerangeoftemperatures,theentireinputspectrum
applicability is the material platform on which to implement can thus be recovered over a larger temperature range.[147,193]
Finally,thermalstabilitycanbetakenintoaccountduringthe
| the | spectrometer. |     | Firstly, | the wavelength |     | range | covered | by  |     |     |     |     |     |     |     |
| --- | ------------- | --- | -------- | -------------- | --- | ----- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
spectrometer.[142]
PIC spectrometers is limited by the material platform. design of the Firstly, the material platform in
Silicon-on-insulator(SOI),which,duetoitscompatibilitywith which the spectrometer is integrated is important. The TO
standard complementary metal-oxide-semiconductor (CMOS) coefficientforSiN,e.g.,issignificantlysmallerthantheTOco-
processing, allows for low-cost and scalable manufacturing, efficient for Si. Consequently, spectrometers implemented on
SiNaregenerallymorethermallystablethanonSOI.Secondly,
| is the | most | widely | used platform | for | PICs | in the | near-infrared |     |     |     |     |     |     |     |     |
| ------ | ---- | ------ | ------------- | --- | ---- | ------ | ------------- | --- | --- | --- | --- | --- | --- | --- | --- |
(near-IR). However, due to considerable absorption in the vis- one can aim to design the spectrometer such that the spectral
ible range and at longer mid-IR wavelengths (>3.5 μm for response does not change with temperature, e.g., by adding
oxide-cladded devices and >6.7 μm for suspended Si wave- anextraopticalcomponentthatcompensatesforthetemperature
guides),theSOIplatformisnotsuitedforspectrometryoutside dependence of the filters.[190,194] In a recent work, an athermal
|        |                  |     |      |        |              |     |        |         | echelle grating[194] | was             | implemented | by    | compensating |             | for the |
| ------ | ---------------- | --- | ---- | ------ | ------------ | --- | ------ | ------- | -------------------- | --------------- | ----------- | ----- | ------------ | ----------- | ------- |
| of the | short-wavelength |     | part | of the | IR spectrum. |     | In the | visible |                      |                 |             |       |              |             |         |
|        |                  |     |      |        |              |     |        |         | thermally            | induced tilt in | the phase   | front | in           | the grating | with    |
range,siliconnitride(SiN)hasemergedasaCMOS-compatible
alternative.[8,187] Other material platforms are required for the thermal response of an asymmetric MZI at the input of
| spectroscopic |     | sensing | in  | the so-called |     | “fingerprint |     | region” | the device. |     |     |     |     |     |     |
| ------------- | --- | ------- | --- | ------------- | --- | ------------ | --- | ------- | ----------- | --- | --- | --- | --- | --- | --- |
(7–20 μm,
|          |     | containing | the                | primary | absorption | bands | of  | many |              |          |              |     |     |     |     |
| -------- | --- | ---------- | ------------------ | ------- | ---------- | ----- | --- | ---- | ------------ | -------- | ------------ | --- | --- | --- | --- |
|          |     |            |                    |         |            |       |     |      | 7 Integrated | Photonic | Spectrometer |     |     |     |     |
| chemical | and | biological | molecules).[7,188] |         |            |       |     |      |              |          |              |     |     |     |     |
Beyondthetransparencywindow,thechoiceofmaterialcan Applications
influencespectrometerperformance.Waveguidelossesaregen-
|        |           |     |            |       |     |             |     |        | We discuss | four application | areas | where | PICs | promise | keyad- |
| ------ | --------- | --- | ---------- | ----- | --- | ----------- | --- | ------ | ---------- | ---------------- | ----- | ----- | ---- | ------- | ------ |
| erally | dominated | by  | scattering | loss, | due | to sidewall |     | rough- |            |                  |       |       |      |         |        |
vantagesandopportunitiesasaresultoftheirreducedSWaP-C
ness.[10]
|           | Processing         |             | capabilities |            | and the         | resulting   | sidewall  |       | metrics.        |              |              |         |     |          |       |
| --------- | ------------------ | ----------- | ------------ | ---------- | --------------- | ----------- | --------- | ----- | --------------- | ------------ | ------------ | ------- | --- | -------- | ----- |
| roughness |                    | are related | to           | the choice | of              | material    | platform. | In    |                 |              |              |         |     |          |       |
| the       | near-IR,           | SiN has     | emerged      | as         | a low           | sidewall    | roughness |       |                 |              |              |         |     |          |       |
|           |                    |             |              |            |                 |             |           |       | 7.1 Biological  | and Chemical |              | Sensing |     |          |       |
| and       | thus ultralow-loss |             | waveguide    |            | platform.[8,10] |             | Lower     | wave- |                 |              |              |         |     |          |       |
| guide     | losses             | not only    | promise      | higher     | optical         | throughput, |           | but   |                 |              |              |         |     |          |       |
|           |                    |             |              |            |                 |             |           |       | Both absorption | and Raman    | spectroscopy |         | are | powerful | tech- |
can directly influence spectrometer performance metrics. For niquestodirectlyidentifychemicalandbiologicalsamples.[1,14]
example, due to these ultralow losses, the SiN platform prom- Due to the size and cost of traditional spectrometers, this
ises higher Q resonators[189] than SOI, allowing for higher res- spectroscopic analysis is historically performed in a laboratory
olution inresonator-basedspectrometers. Becauseof thelower setting. There is however an increasing demand for spectrom-
refractiveindexcontrastwiththeoxidecladding,however,SiN
|     |     |     |     |     |     |     |     |     | eters that | can be brought | out into | the | field, | enabling | on-site |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------- | -------------- | -------- | --- | ------ | -------- | ------- |
waveguides exhibit larger bending losses than Si waveguides. analysis for a wide range of applications, including industrial,
Consequently,SiNwaveguidesrequirelargerbendingradii,re- environmental, or toxic gas sensing,[195] point-of-care diagnos-
sulting in a larger device footprint and limited microring FSR. tics,[196] bioprocess monitoring,[197,198] and forensics.[199]
Finally,wediscussthethermalstabilityofon-chipspectrom- Integrated photonics provides a unique opportunity for so-
| eters. | Changes | to the | on-chip | temperature |     | generate | refractive |     |     |     |     |     |     |     |     |
| ------ | ------- | ------ | ------- | ----------- | --- | -------- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
calledlab-on-chipsystemintegration,whereinthelightsource,
indexchangesinthewaveguidethroughthethermo-opticeffect. sensing element, and detector are all integrated into the same
As the TOcoefficient in most PIC platforms is positive,an in- platform [Fig. 5(a)].[200–203] Spiral waveguides and on-chip res-
crease in temperature generally yields redshifted transmittance onators allow for long interaction lengths with a small foot-
functionsT (cid:1)λ(cid:3).[124,147,190–192]Themoststraightforwardsolutionis print.[204,205] Compared to other (on-chip) sensing techniques,
i
5(b)],[200]
activemonitoringandregulationofthetemperatureofthePIC, such as refractive index sensing [Fig. spectroscopic
e.g., with a thermo-electric cooler. Such thermal control, how- sensing [Fig. 5(c)] offers high selectivity without the need
ever, increases the power consumption of the device. for target-specific functionalization or labeling. Unlike sensors
Alternatively, monitoring the on-chip temperature allows relying on surface functionalization coatings, which are typi-
for compensation for temperature variations by applying a cally for single-use only due to the irreversible binding nature
(cid:129)
| Photonics |     | Insights |     |     |     |     |     | R10-11 |     |     |     |     |     | 2025 | Vol. 4(4) |
| --------- | --- | -------- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- | ---- | --------- |

<!-- page: 12 -->

|     |     |     | Peters |     | et al.: | Integrated | photonic | spectrometers: | a critical review |     |     |     |
| --- | --- | --- | ------ | --- | ------- | ---------- | -------- | -------------- | ----------------- | --- | --- | --- |
Fig.5 (a)Exampleofanintegratedphotoniclab-on-chipsystem.Reprintedwithpermissionfrom
Ref.210©ChineseLaserPress.(b)Refractiveindexsensingforleaddetectionusingfunction-
alizedMZIs.AdaptedfromRef.211underCreativeCommonslicense.[212](c)Waveguide-based
methane absorption sensor. Reprinted with permission from Ref. 213 © Optical Society of
America.
of the coatings, lab-on-chip systems based on spectroscopic network, allowing for scaling up or scaling down the network
sensingcanberepeatedlyused,e.g.,forapplicationswherecon- depending on the network traffic.[214–216]
tinuous monitoring is needed. Furthermore, waveguide-based Dynamic (software-based) control of modern networks
sensing can provide enhanced sensitivity in Raman spectros- (Fig.6)isonlypossiblewithopticalnetworkmonitoring.[217,218]
copy.[206–209]
|     |     |     |     |     |     |     |     | Efficient monitoring | throughout | the entire | network | requires |
| --- | --- | --- | --- | --- | --- | --- | --- | -------------------- | ---------- | ---------- | ------- | -------- |
Recentworkinintegratedspectrometersforsensingapplica- low-cost,compactmonitorsthatareabletotracktheindividual
tions includes gas sensing,[162,172] sensing of volatile organic wavelength channels. Integrated photonic spectrometers have
compounds,[128] absorption sensing,[118,138] and Raman spectros- thepotentialtofulfilltheserequirementsforlow-costlarge-scale
copy.[110] One specific example focused on a spectrometer for manufacturingandcanprovidereal-timemonitoringoftheindi-
sensingmultiplegases,suchasHF,CO,H S,andCO ,atwave- vidualchannels.Initialproposalsforsuchopticalchannelmon-
|     |     |     |     |     | 2   |     | 2   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
lengths between 1310 and 1930 nm.[162] The proposed design itors rely on classical dispersive elements such as echelle
consisted of a multimode-waveguide-grating-based filter array gratings[219]andAWGs[220]todirectlymonitortheopticalpower,
in combination with tunable MRRs. The authors were able to SNR,andwavelengthdriftinthechannels.Analternativemon-
“homodyne detection”,
implementachip-scalespectrometerforhigh-resolutionsensing itoring approach is so-called for which
(0.08–0.37
nm) over this broad bandwidth using four multi- monitoring is based on the interference spectrum between the
mode waveguide gratings as bandpass filters, each centered monitoredsignalandatunablelaser.[214,221]Inarecentwork,[222]
on a narrow wavelength band of interest (6–10 nm at 1310, aspectrometerdesignusingatunableMRRcascadedwithtwo
1560, 1570, and 1930 nm). In another study,[118] a cascaded interlaced AWGs was proposed for high-resolution (∼1.4 GHz
|                  |     |         |     |         |     |             |         | or∼0.01 nm)opticalnetworkmonitoringintheC-band(1530– |     |     |     |     |
| ---------------- | --- | ------- | --- | ------- | --- | ----------- | ------- | ---------------------------------------------------- | --- | --- | --- | --- |
| MRR spectrometer |     | is used | to  | measure | the | reflectance | spectra |                                                      |     |     |     |     |
of various plastic and coffee samples as well as the concentra- 1565 nm) on a SiN platform.
| tion-dependent |            | transmission | spectra |             | of various | solutions   |       | (such |     |     |     |     |
| -------------- | ---------- | ------------ | ------- | ----------- | ---------- | ----------- | ----- | ----- | --- | --- | --- | --- |
| as ethanol     | or glucose | aqueous      |         | solutions). |            | The authors | train | a     |     |     |     |     |
supportvectormachinetoidentifythedifferentplasticorcoffee
| samples             | on the           | reconstructed |         | spectra.  | Additionally, |            | the          | inte- |     |     |     |     |
| ------------------- | ---------------- | ------------- | ------- | --------- | ------------- | ---------- | ------------ | ----- | --- | --- | --- | --- |
| grated spectrometer |                  | achievesa     |         | detection | limit         | of         | 0.1% glucose |       |     |     |     |     |
| in solution,        | comparable       |               | to that | of a      | benchtop      | dispersive |              | and a |     |     |     |     |
| benchtop            | FT spectrometer. |               |         |           |               |            |              |       |     |     |     |     |
7.2 Telecommunications
Opticalfibersprovidehigh-bandwidth,low-lossopticalcommu-
nicationsworldwide.Recentyears,however,haveseenasignifi-
| cant increase      | in  | data traffic | and    | a demand |           | for even   | faster   | (6G) |     |     |     |     |
| ------------------ | --- | ------------ | ------ | -------- | --------- | ---------- | -------- | ---- | --- | --- | --- | --- |
| data transmission, |     | due          | to the | rise of  | big data, | artificial | intelli- |      |     |     |     |     |
gence,andtheinternetofthings.Tokeepupwiththeseincreas-
ing demands, network communication is being extended from Fig. 6 Dynamic software-based control and management of
theC+L-bandsintotheS-,E-,O-,andU-bands.Dynamiccon- optical networks. Reprinted with permission from Ref. [223]
| trol is essential |     | for energy-efficient |     |     | operation | of  | a multi-band |                   |             |     |     |     |
| ----------------- | --- | -------------------- | --- | --- | --------- | --- | ------------ | ----------------- | ----------- | --- | --- | --- |
|                   |     |                      |     |     |           |     |              | © Optical Society | of America. |     |     |     |
(cid:129)
| Photonics | Insights |     |     |     |     |     |     | R10-12 |     |     | 2025 | Vol. 4(4) |
| --------- | -------- | --- | --- | --- | --- | --- | --- | ------ | --- | --- | ---- | --------- |

<!-- page: 13 -->

|     |     |     | Peters | et  | al.: Integrated | photonic | spectrometers: |     | a critical review |     |     |     |
| --- | --- | --- | ------ | --- | --------------- | -------- | -------------- | --- | ----------------- | --- | --- | --- |
7.3 Spectral Domain Optical Coherence Tomography channelAWGwasusedforin-vivoimagingofzebrafish,larvae,
|            |           |            |               |       |                       |             | and human     | skin | with a sensitivity | of 92 | dB. |     |
| ---------- | --------- | ---------- | ------------- | ----- | --------------------- | ----------- | ------------- | ---- | ------------------ | ----- | --- | --- |
| Optical    | coherence | tomography |               | (OCT) | is an interferometric |             |               |      |                    |       |     |     |
| 3D imaging | technique |            | that provides |       | high-resolution,      |             | cross-        |      |                    |       |     |     |
|            |           |            |               |       |                       |             | 7.4 Astronomy |      |                    |       |     |     |
| sectional  | imaging   | for a      | wide range    | of    | scientific            | and medical |               |      |                    |       |     |     |
applications.[224] It is the gold standard for retinal imaging Spectroscopictechniquesarefundamentaltoastronomyandare
(Fig. 7) in ophthalmology and is increasingly used in cardiol- used to determine chemical composition, measure motion, and
| ogy, dermatology, |     | and | other | medical | fields. | Additionally, |                         |     |       |                                   |     |     |
| ----------------- | --- | --- | ----- | ------- | ------- | ------------- | ----------------------- | --- | ----- | --------------------------------- | --- | --- |
|                   |     |     |       |         |         |               | detect exoplanets,among |     | other | applications.[235,236]Theseastro- |     |     |
OCTisappliedinnon-destructivetesting(NDT)toprovidein- physicalstudiesrequirelarge-diameter(D)telescopestocollect
formationonsubsurface structuresanduniformity inmanufac- lightfromfaintanddistantsources.Conventionalspectroscopic
turing, aviation, automotive, display panels, and medical instrumentation scales in size with D and consequently scales
devices. with D2 to D3 in terms of volume, mass, and cost.[235,237] The
| While | there | are a few | embodiments |     | of time-domain |     | and      |                |          |                |               |     |
| ----- | ----- | --------- | ----------- | --- | -------------- | --- | -------- | -------------- | -------- | -------------- | ------------- | --- |
|       |       |           |             |     |                |     | field of | astrophotonics | provides | a path towards | spectroscopic |     |
Fourier-domain OCT, spectrometers play a crucial role in instrumentation at reduced SWaP-C.
spectral-domainopticalcoherencetomography(SD-OCT).The In astrophotonics, light is coupled from a (large) telescope
bandwidthandresolutionofthespectrometerdirectlyinfluence into a fiber and can then be coupled further into an integrated
theaxialresolutionandsignal-to-noiseratiooftheOCTsystem, circuit. Although light coupling from the telescope into a fiber
making it an essential component in the performance of OCT. 1988,[238]
|     |     |     |     |     |     |     | was already | proposed | in  | the coupling | efficiency | has |
| --- | --- | --- | --- | --- | --- | --- | ----------- | -------- | --- | ------------ | ---------- | --- |
Traditionally, benchtop dispersive spectrometers are used in been limited by atmospheric turbulence.[236] With recent devel-
OCTsystems,buttherehavebeenrecentinvestigationsintoin- opmentsinadaptiveoptics,thecouplingefficiencytofibershas
tegrated photonic approaches. PICs allow for the miniaturiza- significantly improved,[239] and astrophotonics is becoming in-
tion of OCT systems, making them more portable and creasingly important to astronomical instrumentation. For a
accessibleforvariousapplications,includingpoint-of-carediag-
morecompleteoverviewofthefieldofastrophotonics,wedirect
nostics and field use. Additionally, the integration of photonic interestedreaderstootherreviewarticles.[236,240]Here,webriefly
components onto a single chip can lead to substantial cost re- discuss integrated photonic spectrometers developed for astro-
ductions by simplifying manufacturing processes and reducing nomical purposes.
the need for bulky, discrete optical elements. In recent years, Although there is interest in using echelle gratings (due to
there has been an effort to bring other components of the finesse)[235,237]
|     |     |     |     |     |     |     | their larger |     | or FT | spectrometers | (for high-resolu- |     |
| --- | --- | --- | --- | --- | --- | --- | ------------ | --- | ----- | ------------- | ----------------- | --- |
OCTsystemontoPICs,[226]includingbeamsplitters,[227,228]delay
tion,broadbandoperation),[235]mostdemonstrationsofintegrated
lines,[227,229] and light sources.[230] spectrometers for astronomy have so far focused on AWGs
Notably, one of the latest works in the field developed two (Fig.8).[91,237,241]Onenotablestudy[242]foundthatbyremovingthe
OCTspectrometerdesignsbasedonAWGsonaSiNplatform. inputwaveguidesandinsteadcouplinglightdirectlyfromafiber
| The devices | featured | sufficiently |     | broad | bandwidths | (22 | and      |                  |        |            |                |     |
| ----------- | -------- | ------------ | --- | ----- | ---------- | --- | -------- | ---------------- | ------ | ---------- | -------------- | --- |
|             |          |              |     |       |            |     | into the | free propagation | region | of an AWG, | the resolution | in- |
(δλ
48nmcenteredaround800nm)toprovidehighaxialresolution creased reduced from 0.63 to 0.22 nm at 1540 nm wave-
μm,
(10.7 and 6.5 respectively).[225] These were the first length) while simultaneously allowing for light injection from
instanceswherePIC-basedspectrometerswereusedtoprovide multiplefibersorsourcesintothesamespectrometer.Similarly,
in-vivo retinal OCT imaging (Fig. 7) and achieved sensitivity on the output side of the AWG, the different spectral channels
above90dB.Highsensitivityiscrucialformedicalapplications
|     |     |     |     |     |     |     | were not | collected | in a set of | output waveguides. | Instead, | for |
| --- | --- | --- | --- | --- | --- | --- | -------- | --------- | ----------- | ------------------ | -------- | --- |
duetothecriticalimportanceofaccuratediagnosis,asitensures these astronomical spectrometers, the focal plane of the output
detailedandpreciseimagingnecessaryforidentifyingandmon- couplerwasalignedwiththeedgeofthechip,andthespectrum
itoring medical conditions. This innovation builds on AWG- was imaged with an off-chip camera.[91,242] In another recent
based spectrometers[92,126,231] and OCT demonstrations,[161,232,233] study,[144] the solar spectrum was collected with a telescope
whichfocusonwavelengthsaround800or1300nm,including
androutedtoamultimodeinterferencespectrometer.Theauthors
imaging demonstrations of human skin.[228] In a follow-up showed accurate reconstruction of the Fraunhofer A absorption
work,[234] an OCT spectrometer comprised of a single, 512 line in the solar spectrum (located at a wavelength of 760 nm).
Fig. 7 (a) OCT set-up for retinal imaging with an AWG-based dispersive spectrometer. (b) 3D
image of the retina as recorded with this set-up. (c) Corresponding OCT angiography (OCTA)
image calculated from B-scan repetitions. Adapted from Ref. 225 under Creative Commons
license.[212]
(cid:129)
| Photonics | Insights |     |     |     |     |     | R10-13 |     |     |     | 2025 | Vol. 4(4) |
| --------- | -------- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | ---- | --------- |

<!-- page: 14 -->

|     |     | Peters et | al.: Integrated | photonic spectrometers: | a critical | review |     |     |
| --- | --- | --------- | --------------- | ----------------------- | ---------- | ------ | --- | --- |
Fig. 8 Schematic of a telescope set-up integrated with AWG-based on-chip spectrometers for
exoplanet spectroscopy. Reprinted from Ref. [235] under Creative Commons license.
8 Selecting the Right Spectrometer spectrometer of choice when resolution is the most important
metric.InSecs.4and5,wediscussedtherelationshipbetween
| In this section, | we discuss | how to selectthe | right spectrometer |            |               |                   |                       |     |
| ---------------- | ---------- | ---------------- | ------------------ | ---------- | ------------- | ----------------- | --------------------- | --- |
|                  |            |                  |                    | resolution | and footprint | for the different | types of spectrometer |     |
foranintendedapplication.Perapplication,theidealspectrom-
designs[Fig.9(a)].Inthissection,wefocusonwhetherthein-
eter type depends on the requirements with respect to the per- tendedapplicationrequiresnarrowbandorbroadbandoperation
|                  | (δλ, | Δλ,             |               | [Fig. 9(b)]. |     |     |     |     |
| ---------------- | ---- | --------------- | ------------- | ------------ | --- | --- | --- | --- |
| formance metrics |      | and SNR). Here, | we start with | the          |     |     |     |     |
Fig.9 Hereweplot(a)thespectrometerfootprintand(b)thenormalizedbandwidth(Δλ (cid:4)Δλ)
|     |     |     |     |     |     | norm | λ   |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- |
asafunctionoftheresolvingpower(R (cid:4) λ)forvariousintegratedspectrometers.Anoverviewof
δλ
|     | the plotted | data can be | found in Appendix | A.  |     |     |     |     |
| --- | ----------- | ----------- | ----------------- | --- | --- | --- | --- | --- |
(cid:129)
| Photonics | Insights |     |     | R10-14 |     |     | 2025 | Vol. 4(4) |
| --------- | -------- | --- | --- | ------ | --- | --- | ---- | --------- |

<!-- page: 15 -->

Peters et al.: Integrated photonic spectrometers: a critical review

For narrowband operation, resonator-based spectrometers are
promising candidates. Resonator-based spectrometers allow for
very high resolution that is only limited by the resonators’ Q.
Additionally, due to the narrow transmission function of a res-
onator, these spectrometers are able to selectively measure the
target wavelengths without interference from any of the back-
ground. Notably, in recent work, a tunable MRR in combination
with an MRR array was used to achieve a high resolution of
5 pm over a bandwidth of 9.7 nm.[114] Alternatively, spatially
dispersed wavelength multiplexing spectrometers, such as sta-
tionary FT[51] or multimode-interference-based spectrometers,[102]
are well-suited for high resolution under narrowband operation.
With a so-called speckle-enhanced FT spectrometer,[103] a high
resolution of 3 pm over a 12 nm bandwidth was achieved
(Table 1). However, we do note that this speckle-enhanced FT
relies on the detection of light propagating both in strip wave-
guides as well as the substrate of the SOI PIC. Therefore, an
off-chip camera is required to detect the spectrometer’s output
signals.

For broadband operation, due to the bandwidth-resolution
trade-off, resonator-based spectrometers generally are not the
best choice. Instead, a design that allows for exponential scaling
with device footprint
is needed to achieve high-resolution,
broadband operation on-chip. Designs that allow for such scal-
ing include cascaded MRRs,[118] dFT, and tunable broadband fil-
ter spectrometers.[124] The unique scaling in these types of
spectrometers is ideal for achieving a large number of optical
states M,
thus enabling enhanced broadband performance.
Furthermore, we note that these spectrometers’ bandwidth is
actually not limited by the bandwidth of the individual compo-
nents, such as the optical switches. A switching-based device,
for example, does not require perfect power switching between
the different waveguides, as long as each switch permutation
transmittance Ti(cid:1)λ(cid:3). Ultimately
generates a unique spectral
the bandwidth and resolution of these spectrometers will only
be limited by the waveguide single-mode condition and the
SNR.

and each spectral

In the remainder of this section, we discuss the best choices
for integrated spectrometers based on the SNR. Time-domain
FT and tunable broadband filter spectrometers exhibit a theoreti-
cal SNR advantage over spatially dispersed and time-domain
modulated narrowband filter spectrometers, known as the
“multiplex advantage” or “Fellgett’s advantage”.[243] This
SNR advantage occurs when the main source of noise is from
the photodetector (as opposed to light-intensity-dependent noise
contributions, such as photon shot noise or background
noise).[180] For classical dispersive and resonator-based spec-
trometers, the input spectrum is split into many spectral chan-
nels
is detected separately.
channel
Multiplexing spectrometers and SWIFTS similarly spread the
optical intensity over multiple detectors. As a result, the signal
at the detector is diminished. Time-domain FT and tunable
broadband filter spectrometers concentrate the light on a single
or a few detectors, allowing for superior SNR. This SNR en-
hancement holds when comparing the same measurement band-
width or,
the same integration time. The
enhancement factor depends on the spectrometer configuration,
and the specific formalisms can be found elsewhere.[180] It is
important to note that this SNR advantage is generally non-
existent when working with a sparse spectrum that only offers
a few discrete spectral lines. In the spatially dispersed wave-
length multiplexing designs, however, due to the use of

in other words,

broadband filters, the diminished SNR persists even in the case
of sparse spectra.

When optical noise spillover becomes significant,

time-
domain modulated FT and tunable or spatially dispersed multi-
plexing spectrometers suffer from “Fellgett’s disadvantage”.
When the matrix G is non-diagonal, optical noise from all wave-
length channels can impact the measurement. In this case, low-
intensity signals can be overshadowed by large photon shot
noise from another wavelength with high light intensity, for ex-
ample, in the case of laser spectroscopy.

9 Future Directions
Finally, we discuss the direction in which the field of integrated
spectrometry is headed. We first discuss expected developments
in terms of spectrometer design, before discussing expected in-
novation in terms of signal analysis.

Integrated spectrometer designs have moved from classical
dispersive and resonator-based designs with a one-to-one corre-
spondence between detector i and spectral channel j, towards
underdetermined A matrices and computational reconstruction
(Sec. 3). Recently, we have seen the emergence of spectrometer
designs whose number of optical states M and thus performance
metrics scale exponentially. This exponential scaling promises
integrated spectrometers with both ultrahigh resolution and ul-
trabroad bandwidth. Early demonstrations of such architectures,
such as the dFT spectrometer,[52] employ optical switches to
achieve this exponential scaling (2k for k switches). More recent
work has demonstrated the potential for further enhanced scal-
ing by cascading tunable elements, such as MZIs[124] or
MRRs.[118] With n states per tunable element, the scaling factor
is increased to nk. We expect this trend to continue, with future
breakthroughs in spectrometer designs that allow for excep-
tional performance improvements with the number of integrated
elements.

These types of exponentially scaling spectrometers generally
suffer from Fellgett’s disadvantage. Co-integration of these
spectrometers with additional filters or careful design of the
spectrometer’s spectral filters can overcome this disadvantage.
In the case of laser spectroscopy, for example, the SNR can be
significantly improved with a notch filter, filtering out the un-
desired laser line.

Furthermore, we note that current on-chip spectrometer dem-
onstrations rely heavily on off-chip functionalities. A large por-
tion of the research discussed in this review employs off-chip
photodetectors or cameras for data collection. Moreover, the dis-
cussed spectrometers generally only collect the data, while post-
processing and spectral reconstruction are then performed on a
computer. As integrated photonics technology matures, we an-
ticipate that more and more components of the spectrometer will
be integrated on-chip.

On-chip/waveguide-integrated photodetectors are an on-
going topic of research.[244,245] Currently, integrated photonic
foundries offer Ge photodetectors[246] directly integrated on Si
waveguides. Unsurprisingly, a large portion of the spectrometers
covered in this review that use on-chip photodetectors employ
such Ge-on-Si diodes.[52,139,160,179] Other implementations are
based on metal-semiconductor-metal photodetectors,[82]
two
photon absorption,[156] and single-photon detectors.[87,88] Out of
these, on-chip single-photon detectors offer an obvious advan-
tage in terms of SNR. However, the demonstrated spectrometers
with single-photon detectors require cryogenic temperatures for
operation, limiting the spectrometer’s application and increasing

Photonics Insights

R10-15

2025 (cid:129) Vol. 4(4)

<!-- page: 16 -->

|     |     |     | Peters | et  | al.: Integrated |     | photonic | spectrometers: |     |     | a critical | review |     |     |
| --- | --- | --- | ------ | --- | --------------- | --- | -------- | -------------- | --- | --- | ---------- | ------ | --- | --- |
thecosts.Integratedavalanchephotodetectorsofferapromising neural networks.[117,144] Reconstruction can potentially be im-
alternative.These avalanche photodetectors offer sensitivity up proved by exploring other, carefully chosen basis functions
tothesingle-photonlevelatornearroomtemperature[247–249]and forunknownspectra.Additionally,samplingoftheinputspec-
havebeenshownforultraviolet,[250]visible,[249,251]near-IR,[248,252] trumatunequallyspacedwavelengthpoints[35]andvariousregu-
wavelengths.[253,254] larizationtechniquescanbeexplored.Suchchoicesinbasisand
and mid-IR
The next step towards full on-chip integration is the integra- discretizationrequirepriorknowledgeoftheinputspectrumand
tion of the electronic control and read-out circuit with the arelikelytobeapplicationspecific.Forapplicationsthatrelyon
photonic circuit. There are two approaches towards this co- spectralinformationbutdonotrequireexplicitknowledgeofthe
integration. In the first approach, for example, proposed by spectrumitself,onecouldopttotrainamodelorneuralnetwork
TSMC,[255]anelectronicdieisdirectlybondedontothePIC.The to directly perform the task at hand.[107,257]
secondapproach,as,forexample,offeredatGlobalFoundries,[256]
consistsofmonolithicintegrationofelectronicandphotoniccir- Appendix A: Performance Metrics
| cuits ontoa | singledie.Asthese |     |     | platforms | mature, | they | willen- |     |     |     |     |     |     |     |
| ----------- | ----------------- | --- | --- | --------- | ------- | ---- | ------- | --- | --- | --- | --- | --- | --- | --- |
Inthisappendix,weprovideanoverviewoftheexperimentally
“end-to-end”
able true spectrometer design, where the optical demonstratedperformancemetricsforthevariouscategoriesof
circuit, signal read-out, and signal processing are co-designed integratedphotonicspectrometers.Someofthedatalistedhere
and integrated onto a single chip. is plotted in Fig. 9. For each category of integrated photonic
| Finally, we     | note           | that | spectrometers |                  | have so | far mainly | fo-    |               |     |     |                |              |     |     |
| --------------- | -------------- | ---- | ------------- | ---------------- | ------- | ---------- | ------ | ------------- | --- | --- | -------------- | ------------ | --- | --- |
|                 |                |      |               |                  |         |            |        | spectrometer, |     | a   | separate table | is compiled. |     |     |
| cused on direct | reconstruction |      |               | of a discretized |         | equally    | spaced |               |     |     |                |              |     |     |
s,[51,52]
| input spectrum |     | while | some | works | employ | radial | basis |     |           |     |            |               |     |     |
| -------------- | --- | ----- | ---- | ----- | ------ | ------ | ----- | --- | --------- | --- | ---------- | ------------- | --- | --- |
|                |     |       |      |       |        |        |       | A.1 | Classical |     | Dispersive | Spectrometers |     |     |
functions[23](suchasGaussians[116,155]),separationofsparsenar-
rowbandandsmoothbroadbandspectralcomponents,[124,166]and
Table 2 Overview of Performance Metrics for On-Chip Classical Dispersive Spectrometersa
| Ref. Year |     |     |     | Method |     |     | λ (nm) |     | δλ (nm) |     | Δλ (nm) | M   | F (mm2) | D   |
| --------- | --- | --- | --- | ------ | --- | --- | ------ | --- | ------- | --- | ------- | --- | ------- | --- |
c
| [89] 2007 |     |          |          | AWG               |     |     | 1545 |     | 0.2   |     | 20   | 50  | 64    | 50  |
| --------- | --- | -------- | -------- | ----------------- | --- | --- | ---- | --- | ----- | --- | ---- | --- | ----- | --- |
| [79] 2010 |     |          | Echelle  | grating           |     |     | 1550 |     | 0.8   |     | 2.4  | 3   | 24    | 3   |
| [94] 2010 |     |          | PhC      | grating           |     |     | 1560 |     | 2.5   |     | 55   | 22  | 0.384 | 22  |
| [80] 2013 |     |          |          | AWG               |     |     | 3800 |     | 9.6   |     | 77   | 6   | 0.75  | 6   |
| [80] 2013 |     |          | Echelle  | grating           |     |     | 3800 |     | 10    |     | 105  | 8   | 3.06  | 8   |
| [81] 2013 |     |          | Echelle  | grating           |     |     | 1550 |     | 3.2   |     | 115  | 8   | 0.56  | 8   |
| [81] 2013 |     |          | Echelle  | grating           |     |     | 1650 |     | 7     |     | 121  | 14  | 0.24  | 14  |
| [81] 2013 |     |          | Echelle  | grating           |     |     | 2125 |     | 6     |     | 150  | 16  | 0.54  | 16  |
| [81] 2013 |     |          | Echelle  | grating           |     |     | 2320 |     | 5     |     | 60   | 8   | 1.04  | 8   |
| [81] 2013 |     |          |          | AWG               |     |     | 2200 |     | 1.6   |     | 13   | 6   | 1     | 6   |
| [81] 2013 |     |          |          | AWG               |     |     | 2200 |     | 4.8   |     | 38   | 6   | 0.48  | 6   |
| [82] 2013 |     |          | Echelle  | grating           |     |     | 850  |     | 0.5   |     | 30   | 60  | 54    | 60  |
| [83] 2014 |     |          | Echelle  | grating           |     |     | 1550 |     | 12.7  |     | 125  | 15  | 4     | 15  |
| [95] 2014 |     |          | Planar   | holograms         |     |     | 740  |     | 0.15  |     | 148  | 926 | 200   | 926 |
| [96] 2014 |     | Hologram |          | + interferometers |     |     | 790  |     | 0.145 |     | 142  |     | 20    |     |
| [90] 2016 |     |          |          | AWG               |     |     | 760  |     | 0.5   |     | 4    | 8   | 2.8   | 8   |
| [91] 2017 |     |          |          | AWG               |     |     | 1550 |     | 1.6   |     | 9    | 5   | 112   | 5   |
| [84] 2018 |     |          | Echelle  | grating           |     |     | 1550 |     | 0.5   |     | 60   | 121 | 9     | 121 |
| [85] 2018 |     |          | Echelle  | grating           |     |     | 1545 |     | 4.9   |     | 25   | 5   | 2.25  | 5   |
| [86] 2019 |     |          | Echelle  | grating           |     |     | 1300 |     | 4.5   |     | 18   | 4   | 0.02  | 4   |
| [87] 2019 |     |          | Echelle  | grating           |     |     | 1300 |     | 7     |     | 1400 |     | 4     |     |
| [87] 2019 |     |          | Echelle  | grating           |     |     | 1550 |     | 2.5   |     | 160  |     |       |     |
| [92] 2019 |     |          |          | AWG               |     |     | 860  |     | 1.5   |     | 60   | 40  | 0.62  | 40  |
| [93] 2020 |     |          | Cascaded | AWGs              |     |     | 1550 |     | 1     |     | 195  | 195 | 110   | 195 |
| [88] 2023 |     |          | Echelle  | grating           |     |     | 1505 |     | 0.4   |     | 20   | 16  | 0.2   | 16  |
| [98] 2023 |     |          |          | Metalenses        |     |     | 1550 |     | 0.14  |     | 50   | 32  | 0.01  | 32  |
aForeachexample,theyearofpublicationofthereferencedpaper,implementationmethod,centerwavelengthλ c,spectralresolutionδλ,bandwidth
Δλ,numberofmeasurementsM,footprintF,andnumberofdetectorsD
arelisted.
(cid:129)
| Photonics Insights |     |     |     |     |     |     | R10-16 |     |     |     |     |     | 2025 | Vol. 4(4) |
| ------------------ | --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- | ---- | --------- |

<!-- page: 17 -->

|               |     |       | Peters        | et  | al.: Integrated |     | photonic | spectrometers: |     | a critical | review |     |     |
| ------------- | --- | ----- | ------------- | --- | --------------- | --- | -------- | -------------- | --- | ---------- | ------ | --- | --- |
| A.2 Resonator |     | Array | Spectrometers |     |                 |     |          |                |     |            |        |     |     |
Spectrometersa
|      |      | Table | 3 Overview |     | of Performance |     | Metrics | for On-Chip | Resonator | Array   |     |         |     |
| ---- | ---- | ----- | ---------- | --- | -------------- | --- | ------- | ----------- | --------- | ------- | --- | ------- | --- |
| Ref. | Year |       | Method     |     |                | λ   | (nm)    | δλ (nm)     |           | Δλ (nm) | M   | F (mm2) | D   |
c
| [99]  | 2011 |     |     | MRR    |     | 1580 |     | 0.6  |     | 50   | 84  | 1      | 84  |
| ----- | ---- | --- | --- | ------ | --- | ---- | --- | ---- | --- | ---- | --- | ------ | --- |
| [100] | 2012 |     | PhC | cavity |     | 840  |     | 0.3  |     | 35   | 100 | 0.004  | 100 |
| [126] | 2021 |     | MRR | + AWG  |     | 860  |     | 0.75 |     | 57.5 | 70  | 1.4    | 70  |
| [129] | 2021 |     | PhC | cavity |     | 1580 |     | 5    |     | 70   | 38  | 0.0007 | 38  |
| [128] | 2022 |     |     | MRR    |     | 3410 |     | 23   |     | 90   | 4   | 0.01   | 4   |
| [101] | 2023 |     |     | MRR    |     | 809  |     | 0.17 |     | 12   | 3   | 0.15   | 3   |
aForeachexample,theyearofpublicationofthereferencedpaper,implementationmethod,centerwavelengthλ c,spectralresolutionδλ,bandwidth
| Δλ,numberofmeasurementsM,footprintF,andnumberofdetectorsD |     |              |     |               |     |     |     | arelisted. |     |     |     |     |     |
| --------------------------------------------------------- | --- | ------------ | --- | ------------- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- |
| A.3 Wavelength                                            |     | Multiplexing |     | Spectrometers |     |     |     |            |     |     |     |     |     |
Spectrometersa
Table 4 Overview of Performance Metrics for Spatially Dispersed Wavelength Multiplexing
| Ref. | Year |     |     | Method |     |     | λ (nm) | δλ (nm) |     | Δλ (nm) | M   | F (mm2) | D   |
| ---- | ---- | --- | --- | ------ | --- | --- | ------ | ------- | --- | ------- | --- | ------- | --- |
c
| [57]  | 2013 |              | Scattering       |              |     |     | 1512 | 0.75  |     | 25   | 33     | 0.005  | 33     |
| ----- | ---- | ------------ | ---------------- | ------------ | --- | --- | ---- | ----- | --- | ---- | ------ | ------ | ------ |
| [133] | 2013 |              |                  | FT           |     |     | 1550 | 0.04  |     | 0.75 | 32     | 12     | 18     |
| [134] | 2013 |              |                  | FT           |     |     | 1550 | 0.05  |     | 2    | 32     | 24     | 32     |
| [135] | 2015 |              |                  | FT           |     |     | 3750 | 2.7   |     | 54   | 42     | 95     | 42     |
| [102] | 2016 |              | Multimode        | spiral       |     |     | 1520 | 0.01  |     | 2    | 40     | 0.25   | 40     |
| [51]  | 2017 |              |                  | FT           |     |     | 1550 | 0.03  |     | 0.78 | 14     |        | 14     |
| [136] | 2017 |              |                  | FT           |     |     | 1400 | 4.8   |     | 600  | 201    | 165    | 201    |
| [137] | 2019 |              |                  | FT           |     |     | 1550 | 0.038 |     | 0.5  | 34     | 4.75   | 34     |
| [103] | 2020 |              | Speckle-enhanced |              | FT  |     | 1556 | 0.003 |     | 12   | 640    | 100    | 640    |
| [132] | 2020 |              | Scattering       |              |     |     | 755  | 0.3   |     | 15   | 13     | 0.02   | 13     |
| [132] | 2020 |              | Scattering       |              |     |     | 955  | 1     |     | 15   | 13     | 0.02   | 13     |
| [132] | 2020 |              | Scattering       |              |     |     | 1550 | 3     |     | 40   | 13     | 0.02   | 13     |
| [104] | 2021 |              | Scattering       |              |     |     | 1556 | 0.25  |     | 30   | 8      | 0.0004 | 8      |
| [105] | 2021 |              | Stratified       | waveguides   |     |     | 1560 | 0.45  |     | 180  | 32     | 0.009  | 32     |
| [106] | 2021 |              | Coherent         | network      |     |     | 776  | 0.02  |     | 12   | 8      | 0.11   | 8      |
| [139] | 2021 |              |                  | FT           |     |     | 1568 | 0.09  |     | 0.6  | 16     | 4.5    | 16     |
| [140] | 2021 |              |                  | FT           |     |     | 1460 | 0.05  |     | 340  | 16     | 10     | 16     |
| [141] | 2022 |              |                  | FT           |     |     | 850  | 3.4   |     | 400  | 32     | 3.06   | 32     |
| [107] | 2023 |              | Disordered       | lattice      |     |     | 1545 | 0.015 |     | 40   | 4096   | 1      | 4096   |
| [142] | 2023 |              |                  | FT           |     |     | 1560 | 0.4   |     | 7    | 32     | 27     | 32     |
| [143] | 2023 |              |                  | FT           |     |     | 1550 | 3     |     | 35   | 16     | 1.64   | 16     |
| [146] | 2023 |              | Coherent         | network      |     |     | 1520 | 0.1   |     | 10   | 25     | 0.026  | 5      |
| [147] | 2023 | Self-coupled |                  | waveguides   |     |     | 1550 | 0.1   |     | 100  | 64     | 3      | 64     |
| [144] | 2024 |              | Multimode        | interference |     |     | 795  | 1     |     | 40   |        | 0.625  |        |
| [144] | 2024 |              | Multimode        | interference |     |     | 795  | 0.05  |     | 2    | 144000 |        | 144000 |
| [145] | 2025 |              | Multimode        | interference |     |     | 1570 | 0.1   |     | 30   | 12     | 0.0003 | 12     |
| [148] | 2025 |              | Metasurfaces     |              |     |     | 1550 | 0.047 |     | 40   | 1200   | 0.045  | 1200   |
aForeachexample,theyearofpublicationofthereferencedpaper,implementationmethod,centerwavelengthλ c,spectralresolutionδλ,bandwidth
Δλ,numberofmeasurementsM,footprintF,andnumberofdetectorsD
arelisted.
(cid:129)
| Photonics | Insights |     |     |     |     |     |     | R10-17 |     |     |     | 2025 | Vol. 4(4) |
| --------- | -------- | --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | ---- | --------- |

<!-- page: 18 -->

|                     |     | Peters     | et al.: Integrated | photonic | spectrometers: | a critical | review |     |     |
| ------------------- | --- | ---------- | ------------------ | -------- | -------------- | ---------- | ------ | --- | --- |
| A.4 Stationary-Wave |     | Integrated | Fourier-Transform  |          | Spectrometers  |            |        |     |     |
Table 5 Overview of Performance Metrics for Stationary-Wave Integrated Fourier-Transform Spectrometersa
| Ref. | Year | Method |     | λ (nm) | δλ (nm) | Δλ (nm) | M   | F (mm2) | D   |
| ---- | ---- | ------ | --- | ------ | ------- | ------- | --- | ------- | --- |
c
| [150] | 2017 | Copropagative |        | 900   | 6    | 100  |      | 0.1   |      |
| ----- | ---- | ------------- | ------ | ----- | ---- | ---- | ---- | ----- | ---- |
| [108] | 2018 | Lippmann      |        | 633   | 0.16 | 256  | 2000 | 0.032 | 2000 |
| [109] | 2018 | Tunable       | SWIFTS | 1500  | 40   | 1000 | 347  | 0.001 | 5    |
| [153] | 2020 | Tunable       | SWIFTS | 1550  | 5.5  | 500  |      | 10    | 87   |
| [110] | 2024 | Lippmann      |        | 842.5 | 0.2  | 75   | 160  | 5.12  | 160  |
aForeachexample,theyearofpublicationofthereferencedpaper,implementationmethod,centerwavelengthλ c,spectralresolutionδλ,bandwidth
| Δλ,numberofmeasurementsM,footprintF,andnumberofdetectorsD |            |        |               |     | arelisted. |     |     |     |     |
| --------------------------------------------------------- | ---------- | ------ | ------------- | --- | ---------- | --- | --- | --- | --- |
| A.5 Tunable                                               | Narrowband | Filter | Spectrometers |     |            |     |     |     |     |
Table 6 Overview of Performance Metrics for On-Chip Tunable Narrowband Filter Spectrometersa
| Ref. | Year | Method |     | λ (nm) | δλ (nm) | Δλ (nm) | M   | F (mm2) | D   |
| ---- | ---- | ------ | --- | ------ | ------- | ------- | --- | ------- | --- |
c
| [159] | 2010 | MRR +         | AWG      | 1488 | 0.1   | 10    | 100   | 2      | 25  |
| ----- | ---- | ------------- | -------- | ---- | ----- | ----- | ----- | ------ | --- |
| [111] | 2016 | MRR           |          | 1580 | 0.15  | 19    | 126   | 0.6    | 1   |
| [160] | 2019 | MRR +         | AWG      | 1555 | 0.1   | 25.4  | 254   | 9      | 9   |
| [112] | 2022 | PhC           | cavity   | 1455 | 0.5   | 12.3  | 25    |        | 1   |
| [113] | 2022 | FP cavity     | array    | 1472 | 0.43  | 73.2  | 170   | 0.026  | 5   |
| [113] | 2022 | FP cavity     | array    | 1472 | 0.51  | 102.7 | 201   | 0.036  | 7   |
| [114] | 2022 | MRR + MRR     | array    | 1550 | 0.005 | 9.7   | 17389 | 0.35   | 11  |
| [155] | 2022 | PhC           | cavity   | 1556 | 0.32  | 16    | 100   | 0.0045 | 3   |
| [161] | 2022 | MRR +         | AWG      | 1300 | 0.2   | 70    | 350   | 0.12   | 10  |
| [115] | 2023 | Photonic      | molecule | 1550 | 0.04  | 100   | 2501  | 0.004  | 1   |
| [116] | 2023 | Microdisk     |          | 1505 | 0.01  | 0.3   | 65    | 0.24   | 1   |
| [116] | 2023 | Microdisk     |          | 1510 | 0.2   | 20    | 321   | 0.24   | 1   |
| [166] | 2023 | Multimode     | MRR      | 1550 | 0.08  | 100   | 1250  | 0.0007 | 2   |
| [117] | 2024 | Cascaded      | MRRs     | 1550 | 0.1   | 200   | 2187  | 0.004  | 3   |
| [117] | 2024 | Cascaded      | MRRs     | 1550 | 2     | 200   | 192   | 0.004  | 3   |
| [118] | 2024 | Cascaded      | MRRs     | 1440 | 0.008 | 520   | 4096  | 0.6    | 1   |
| [156] | 2024 | MRR           |          | 1550 | 0.4   | 10    |       | 0.0003 | 1   |
| [157] | 2024 | MRR + lattice | filter   | 1550 | 0.2   | 35    |       | 1.9    | 8   |
| [158] | 2025 | MRR + lattice | filter   | 1550 | 0.2   | 40    |       | 0.21   | 4   |
aForeachexample,theyearofpublicationofthereferencedpaper,implementationmethod,centerwavelengthλ c,spectralresolutionδλ,bandwidth
Δλ,numberofmeasurementsM,footprintF,andnumberofdetectorsD
arelisted.
(cid:129)
| Photonics | Insights |     |     |     | R10-18 |     |     | 2025 | Vol. 4(4) |
| --------- | -------- | --- | --- | --- | ------ | --- | --- | ---- | --------- |

<!-- page: 19 -->

|                       |     |               | Peters | et al.: Integrated |     | photonic | spectrometers: |     | a   | critical review |     |     |     |     |
| --------------------- | --- | ------------- | ------ | ------------------ | --- | -------- | -------------- | --- | --- | --------------- | --- | --- | --- | --- |
| A.6 Fourier-Transform |     | Spectrometers |        |                    |     |          |                |     |     |                 |     |     |     |     |
Table 7 Overview of Performance Metrics for On-Chip Fourier-Transform Spectrometersa
| Ref. | Year |     | Method |     |     | λ (nm) |     | δλ (nm) | Δλ  | (nm) | M   |     | F (mm2) | D   |
| ---- | ---- | --- | ------ | --- | --- | ------ | --- | ------- | --- | ---- | --- | --- | ------- | --- |
c
| [167] | 2014 |         | Lithium niobate |     |     | 1550 |     | 68   |     | 450  |     |     |       | 1   |
| ----- | ---- | ------- | --------------- | --- | --- | ---- | --- | ---- | --- | ---- | --- | --- | ----- | --- |
| [52]  | 2018 |         | dFT             |     |     | 1560 |     | 0.2  |     | 20   | 64  |     | 1.9   | 1   |
| [169] | 2018 |         | Thermo-optic    |     |     | 1550 |     | 3.0  |     | 56   | 18  |     | 1     | 1   |
| [120] | 2019 | MRR     | assisted        | TO  |     | 1571 |     | 0.47 |     | 90   |     |     |       | 1   |
| [170] | 2019 |         | Thermo-optic    |     |     | 7700 |     | 79   |     | 2900 |     |     |       |     |
| [175] | 2019 |         | dFT             |     |     | 2300 |     | 0.1  |     | 130  | 64  |     | 5.3   |     |
| [119] | 2020 |         | Thermo-optic    |     |     | 1550 |     | 0.9  |     | 56   | 63  |     | 0.9   | 1   |
| [172] | 2020 |         | MEMS            |     |     | 1550 |     | 2.7  |     | 20   |     |     | 108   | 4   |
| [173] | 2021 | Spatial | heterodyne      | TO  |     | 1560 |     | 0.16 |     | 130  |     |     |       | 3   |
| [177] | 2022 |         | dFT             |     |     | 1552 |     | 0.02 |     | 3    | 127 |     |       |     |
| [121] | 2024 |         | MEMS            |     |     | 1550 |     | 0.2  |     | 100  | 53  |     | 0.075 | 1   |
| [121] | 2024 |         | MEMS            |     |     | 4150 |     | 1.5  |     | 300  | 53  |     |       | 1   |
| [122] | 2024 |         | 2D FT           |     |     | 1550 |     | 0.13 |     | 200  |     |     |       | 128 |
| [168] | 2024 |         | Lithium niobate |     |     | 1550 |     | 5.3  |     | 100  |     |     |       | 1   |
| [178] | 2024 |         | dFT             |     |     | 3875 |     | 8    |     | 450  | 128 |     |       | 1   |
aForeachexample,theyearofpublicationofthereferencedpaper,implementationmethod,centerwavelengthλ c,spectralresolutionδλ,bandwidth
| Δλ,numberofmeasurementsM,footprintF,andnumberofdetectorsD |           |     |                      |     |     |     | arelisted. |     |     |     |     |     |     |     |
| --------------------------------------------------------- | --------- | --- | -------------------- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- |
| A.7 Tunable                                               | Broadband |     | Filter Spectrometers |     |     |     |            |     |     |     |     |     |     |     |
Table 8 Overview of Performance Metrics for On-Chip Tunable Broadband Filter Spectrometersa
| Ref.  | Year |           | Method    |              |     | λ c  | (nm) | δλ (nm) |     | Δλ (nm) | M   |     | F (mm2) | D   |
| ----- | ---- | --------- | --------- | ------------ | --- | ---- | ---- | ------- | --- | ------- | --- | --- | ------- | --- |
| [123] | 2017 |           | Multimode | spiral       |     | 1554 |      | 0.015   |     | 2       | 144 |     | 3.36    | 12  |
| [179] | 2021 | Multimode |           | interference |     | 1565 |      | 0.3     |     | 6.4     | 64  |     |         | 4   |
| [182] | 2022 | Multimode |           | interference |     | 1590 |      | 0.02    |     | 100     | 384 |     | 1.5     | 6   |
| [124] | 2023 |           | MZIs      |              |     | 1510 |      | 0.01    |     | 200     | 729 |     | 8       | 1   |
[125] 2023 Cavity-enhanced mode mixing 1550 0.005 100 2001 1.5 1
| [183] | 2023 |     | Coherent | network |     | 1559 |     | 0.03 |     | 115 | 256 |     | 16.65 | 4   |
| ----- | ---- | --- | -------- | ------- | --- | ---- | --- | ---- | --- | --- | --- | --- | ----- | --- |
| [181] | 2024 |     | Coherent | network |     | 1520 |     | 0.01 |     | 120 | 400 |     | 0.5   | 1   |
| [181] | 2024 |     | Coherent | network |     | 1520 |     | 0.3  |     | 120 | 132 |     | 0.5   | 1   |
[184] 2025 Beam-steered metasurfaces 1560 0.07 100 1200 0.1425
aForeachexample,theyearofpublicationofthereferencedpaper,implementationmethod,centerwavelengthλ c,spectralresolutionδλ,bandwidth
| Δλ,numberofmeasurementsM,footprintF,andnumberofdetectorsD |     |     |     |     |     |     | arelisted. |                 |     |             |                 |     |            |          |
| --------------------------------------------------------- | --- | --- | --- | --- | --- | --- | ---------- | --------------- | --- | ----------- | --------------- | --- | ---------- | -------- |
| Acknowledgments                                           |     |     |     |     |     |     | References |                 |     |             |                 |     |            |          |
| WeacknowledgefundingsupportprovidedbytheNASASTTR          |     |     |     |     |     |     |            |                 |     |             |                 |     | “Miniature |          |
|                                                           |     |     |     |     |     |     |            | 1. C. P. Bacon, |     | Y. Mattley, | and R. DeFrece, |     |            | spectro- |
contract 80NSSC23CA018, the NSF Award 2122581, the US chemistry,”
|               |        |         |     |           |     |         |     | scopic    | instrumentation: |     | applications | to biology | and |     |
| ------------- | ------ | ------- | --- | --------- | --- | ------- | --- | --------- | ---------------- | --- | ------------ | ---------- | --- | --- |
| Army Research | Office | through | the | Institute | for | Soldier |     |           |                  | 75, |              |            |     |     |
|               |        |         |     |           |     |         |     | Rev. Sci. | Instrum.         | 1   | (2004).      |            |     |     |
Nanotechnologies Award W911NF-23-2-0121, and the 2. R.A.Crocombe,Handheldspectrometers:thestateoftheart,in
Simons Foundation through the Simons Collaboration on Next-Generation Spectroscopic Technologies VI, Vol. 8726
| Extreme Wave | Phenomena |     | Based on | Symmetries. |     |     |     | (2013), | p. 174. |     |     |     |     |     |
| ------------ | --------- | --- | -------- | ----------- | --- | --- | --- | ------- | ------- | --- | --- | --- | --- | --- |
(cid:129)
| Photonics | Insights |     |     |     |     | R10-19 |     |     |     |     |     |     | 2025 | Vol. 4(4) |
| --------- | -------- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- | --- | ---- | --------- |

<!-- page: 20 -->

|                                                      |     |     | Peters | et  | al.: Integrated | photonic |     | spectrometers: |     | a critical | review |     |     |     |     |
| ---------------------------------------------------- | --- | --- | ------ | --- | --------------- | -------- | --- | -------------- | --- | ---------- | ------ | --- | --- | --- | --- |
| S.DiNonnoandR.Ulber,“Smartphone-basedopticalanalysis |     |     |        |     |                 |          |     |                |     | “A         |        |     |     |     |     |
3. 30. H. Liao et al., neural network computational spectrometer
| systems,” |     | 146, |     |     |     |     |     |     |     |     |     |     |     |     | filters,” |
| --------- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --------- |
Analyst 2749 (2021). trained by a small dataset with high-correlation optical
24,
4. R.A.Crocombe, Miniatureandmulti-spectral spectrometersin Sensors 1553 (2024).
Z.Wangetal.,“Opto-intelligencespectrometerusingdiffractive
| consumer | goods | and   | wearables, | in MOEMS |     | and Miniaturized |     | 31. |            |     |     |     |     |     |     |
| -------- | ----- | ----- | ---------- | -------- | --- | ---------------- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- |
|          |       | 12434 |            |          |     |                  |     |     | networks,” |     |     |     | 13, |     |     |
Systems XXII, Vol. (2023), p. 50. neural Nanophotonics 3883 (2024).
M.J.Hecketal.,“Hybridsiliconphotonicintegratedcircuittech- J.Wangetal.,“MiniaturizedspectrometerbasedonMLPneural
| 5.       |     |     |     |     |     |     |     | 32. |     |     |     |           |     |     |     |
| -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- | --- | --- |
| nology,” |     |     |     |     |     | 19, |     |     |     |     |     | encoder,” |     | 32, |     |
IEEE J. Sel. Top. Quantum Electron. 6100117 networks and afrosted glass Opt. Express 30632
| (2012). |     |     |     |     |     |     |     | (2024). |     |     |     |     |     |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
R.Wangetal.,“III–V-on-siliconphotonicintegratedcircuitsfor J.Liangetal.,“Lenslessspecklereconstructivespectrometervia
| 6.  |     |     |     |     |     |     |     | 33. |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
spectroscopicsensinginthe2–4μmwavelengthrange,”Sensors network,”
|     |     |     |     |     |     |     |     | physics-aware |     | neural |     | arXiv:2412.18238 |     | (2024). |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------- | --- | ------ | --- | ---------------- | --- | ------- | --- |
17,
1788 (2017). 34. L.N.TrefethenandD.Bau,NumericalLinearAlgebra(SIAM,
“Mid-infrared
| 7. H. Lin     | et al., |     |     | integrated | photonics | on silicon: | a   | 2022). |                      |     |     |     |     |     |     |
| ------------- | ------- | --- | --- | ---------- | --------- | ----------- | --- | ------ | -------------------- | --- | --- | --- | --- | --- | --- |
| perspective,” |         |     |     | 7,         |           |             |     |        | etal.,“Inversedesign |     |     |     |     |     |     |
Nanophotonics 393 (2017). 35. W.Ma for robust inferencein integrated
| T.Sharmaetal.,“Reviewofrecent |     |     |     |     |     |     |     |     |     | spectrometry,” |     |     |     |     |     |
| ----------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | -------------- | --- | --- | --- | --- | --- |
8. progressonsiliconnitride- computational arXiv:2506.02194 (2025).
circuits,” IEEE Access 8, G.Wetzsteinetal.,“Inferenceinartificialintelligencewithdeep
| based | photonic | integrated |     |     |     | 195436 |     | 36.    |     |             |        |      |            |     |     |
| ----- | -------- | ---------- | --- | --- | --- | ------ | --- | ------ | --- | ----------- | ------ | ---- | ---------- | --- | --- |
|       |          |            |     |     |     |        |     | optics | and | photonics,” | Nature | 588, | 39 (2020). |     |     |
(2020).
9. F.Gardesetal.,“Areviewof capabilities andscopeforhybrid 37. V.Sitzmannetal.,“End-to-endoptimizationofopticsandimage
integration offered by silicon-nitride-based photonic integrated processing for achromatic extended depth of field and super-
circuits,” Sensors 22, 4227 (2022). resolution imaging,” ACM Trans. Graph. 37, 1 (2018).
10. M. J. Heck et al., “Ultra-low loss waveguide platform and its 38. Q. Sun et al., “End-to-end learned, optically coded super-
integration with silicon photonics,” Laser Photonics Rev. 8, resolution SPAD camera,” ACM Trans. Graph. 39, 1 (2020).
667 (2014). 39. E.Tsengetal.,“Differentiablecompoundopticsandprocessing
11. D.M.Kitaetal.,“On-chipinfraredspectroscopicsensing:rede- pipeline optimization for end-to-end camera design,” ACM
fining the benefits of scaling,” IEEE J. Sel. Top. Quantum Trans. Graph. 40, 1 (2021).
Electron. 23, 340 (2017). 40. Z. Lin et al., “End-to-end nanophotonic inverse design for im-
12. Z. Yang et al., “Miniaturization of optical spectrometers,” aging and polarimetry,” Nanophotonics 10, 1177 (2021).
Science 371, eabe0722 (2021). 41. Z. Lin et al., “End-to-end metasurface inverse design for
13. A. Li et al., “Advances in cost-effective integrated spectrome- single-shot multi-channel imaging,” Opt. Express 30, 28358
| ters,” | Light | Sci. Appl. | 11, 174 | (2022). |     |     |     | (2022). |     |     |     |     |     |     |     |
| ------ | ----- | ---------- | ------- | ------- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
14. K. B. Beć, J. Grabska, and C. W. Huck, “Principles and appli- 42. W.F.Lietal.,“Transcendingshift-invarianceintheparaxialre-
cations of miniaturized near-infrared (NIR) spectrometers,” gimeviaend-to-endinversedesignoffreeformnanophotonics,”
Chem.–A Eur. J. 27, 1514 (2021). Opt. Express 31, 24260 (2023).
15. W.Wei-pingandJ.Li,“Researchprogressofon-chipspectrom- 43. G. Arya et al., “End-to-end optimization of metasurfaces for
eterbasedonthesiliconphotonicsplatform,”Spectros.Spectral imaging with compressed sensing,” ACS Photonics 11, 2077
| Anal. | 40, 333 | (2020). |     |     |     |     |     | (2024). |     |     |     |     |     |     |     |
| ----- | ------- | ------- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
16. A. Ravindran et al., “Optical grating techniques for MEMS- 44. U.Kurokawa,B.I.Choi,andC.-C.Chang,“Filter-basedminia-
basedspectrometer—areview,”IEEESens.J.21,5645(2020). turespectrometers:Spectrumreconstructionusingadaptiveregu-
17. L. Gao et al., “Computational spectrometers enabled by nano- larization,” IEEE Sens. J. 11, 1556 (2011).
photonics and deep learning,” Nanophotonics 11, 2507 (2022). 45. T.Yangetal.,“Novelhighresolutionminiaturespectrometerus-
18. K.Atkinson,AnIntroductiontoNumericalAnalysis(JohnWiley ing an integrated diffraction hole array,” in 2012 17th Opto-
& Sons, 1991). Electronics and Communications Conference (IEEE, 2012),
| 19. P.J.DavisandP.Rabinowitz,MethodsofNumericalIntegration |     |     |     |     |     |     |     | p.  | 865. |     |     |     |     |     |     |
| ---------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
(Dover Publications, 2007). 46. T.Yangetal.,“Anultracompactspectrometerbasedontheop-
20. L. N. Trefethen, Approximation Theory and Approximation tical transmission through a micro interferometer array,” Optik
| Practice | (SIAM, | 2019). |     |     |     |     |     | 124, | 1377 | (2013). |     |     |     |     |     |
| -------- | ------ | ------ | --- | --- | --- | --- | --- | ---- | ---- | ------- | --- | --- | --- | --- | --- |
21. R. G. Bartle and D. R. Sherbert, Introduction to Real Analysis 47. J.Oliveretal.,“Improvingresolutionofminiaturespectrometers
(John Wiley & Sons, 2011). by exploiting sparse nature of signals,” Opt. Express 20, 2613
| 22. S. Abbott, |     | Understanding | Analysis | (Springer, |     | 2015). |     | (2012). |     |     |     |     |     |     |     |
| -------------- | --- | ------------- | -------- | ---------- | --- | ------ | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
23. M. D. Buhmann, Radial Basis Functions: Theory and 48. Y. August and A. Stern, “Compressive sensing spectrometry
Implementations (Cambridge University Press, 2003). based on liquid crystal devices,” Opt. Lett. 38, 4996 (2013).
24. C.-C. Chang et al., “Spectrum reconstruction for filter-array 49. Z. Wang and Z. Yu, “Spectral analysis based on compressive
spectrum sensor from sparse template selection,” Opt. Eng. sensing in nanophotonic structures,” Opt. Express 22, 25608
| 50, | 114402 | (2011). |     |     |     |     |     | (2014). |     |     |     |     |     |     |     |
| --- | ------ | ------- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
25. C.-C. Chang et al., “A sparse template selection algorithm for 50. S. F. Liew et al., “Broadband multimode fiber spectrometer,”
spectrummeasurementusingminiaturefilterarrayspectrumsen- Opt. Lett. 41, 2029 (2016).
sors,” in 2012 7th IEEE Conference on Industrial Electronics 51. H. Podmore et al., “Demonstration of a compressive-sensing
and Applications (ICIEA), Vol. 17 (IEEE, 2012), p. 437. Fourier-transform on-chip spectrometer,” Opt. Lett. 42, 1440
| 26. Z. Yang | et  | al., “Single-nanowire |     | spectrometers,” |     | Science | 365, | (2017). |     |     |     |     |     |     |     |
| ----------- | --- | --------------------- | --- | --------------- | --- | ------- | ---- | ------- | --- | --- | --- | --- | --- | --- | --- |
1017 (2019). 52. D.M.Kitaetal.,“High-performanceandscalableon-chipdigital
27. C.C.Aggarwal,NeuralNetworksandDeepLearning(Springer, Fourier transform spectroscopy,” Nat. Commun. 9, 4405
| 2018). |     |     |     |     |     |     |     | (2018). |     |     |     |     |     |     |     |
| ------ | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
28. C. Brown et al., “Neural network-based on-chip spectroscopy 53. P. C. Hansen, V. Pereyra, and G. Scherer, Least Squares Data
using a scalable plasmonic encoder,” ACS Nano 15, 6305 Fitting with Applications (JHU Press, 2013).
(2021). 54. G. Strang, Linear Algebra and Learning from Data (SIAM,
| 29. L. Yang | et  | al., “A lightweight |     | neural | network | compatible | with | 2019). |     |     |     |     |     |     |     |
| ----------- | --- | ------------------- | --- | ------ | ------- | ---------- | ---- | ------ | --- | --- | --- | --- | --- | --- | --- |
high-correlationbroadbandopticalfiltersincomputationalspec- 55. Z.Xuetal.,“Multimodalmultiplexspectroscopyusingphotonic
troscopy,” Opt. Lasers Eng. 167, 107630 (2023). crystals,” Opt. Express 11, 2126 (2003).
(cid:129)
| Photonics | Insights |     |     |     |     |     | R10-20 |     |     |     |     |     | 2025 |     | Vol. 4(4) |
| --------- | -------- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- | ---- | --- | --------- |

<!-- page: 21 -->

|                                        |     |     | Peters et | al.: Integrated | photonic |     | spectrometers: |     | a critical | review |     |     |             |
| -------------------------------------- | --- | --- | --------- | --------------- | -------- | --- | -------------- | --- | ---------- | ------ | --- | --- | ----------- |
| C.-C.ChangandH.-N.Lee,“Ontheestimation |     |     |           |                 |          |     |                |     |            |        |     |     | “Integrated |
56. of targetspec- 83. P. Pottier, M. J. Strain, and M. Packirisamy,
trumforfilter-arraybasedspectrometers,”Opt.Express16,1056
microspectrometerwithellipticalBraggmirrorenhanceddiffrac-
|         |     |     |     |     |     |     |     |              |            | insulator,” |     |               | 1,  |
| ------- | --- | --- | --- | --- | --- | --- | --- | ------------ | ---------- | ----------- | --- | ------------- | --- |
| (2008). |     |     |     |     |     |     |     | tion grating | on silicon | on          |     | ACS Photonics | 430 |
B.Reddingetal.,“Compactspectrometerbasedonadisordered
| 57. |        |     |     |     |     |     |     | (2014). |                  |     |     |     |     |
| --- | ------ | --- | --- | --- | --- | --- | --- | ------- | ---------------- | --- | --- | --- | --- |
|     | chip,” |     | 7,  |     |     |     |     |         | “High-resolution |     |     |     |     |
photonic Nat. Photonics 746 (2013). 84. K. Ma et al., compact on-chip spectrometer
“All-fiber
58. B. Redding, S. M. Popoff, and H. Cao, spectrometer basedonanechellegratingwithdenselypackedwaveguidear-
basedonspecklepatternreconstruction,”Opt.Express21,6584 ray,” 11,
|     |     |     |     |     |     |     |     | IEEE | Photonics | J. 1 | (2018). |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | --------- | ---- | ------- | --- | --- |
“Silicon
(2013). 85. S. Xie, Y. Meng, J. Bland-Hawthorn et al., nitride/sil-
P.WangandR.Menon,“Computationalspectrometerbasedona
59. icon dioxide echelle grating spectrometer for operation near
|     |     |     | optic,” | 22, |     |     |     | μm,” |     | 10, |     |     |     |
| --- | --- | --- | ------- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- |
broadband diffractive Opt. Express 14575 (2014). 1.55 IEEE Photonics J. 1 (2018).
D.Melatietal.,“Compactandlowcrosstalkechellegratingde-
| 60. S.BoydandL.Vandenberghe,ConvexOptimization,Cambridge |     |     |     |     |     |     | 86. |     |     |     |              |     |     |
| -------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------------ | --- | --- |
|                                                          |     |     |     |     |     |     |     |     |     |     | technology,” |     | 8,  |
University Press (2004). multiplexer on silicon-on-insulator Electronics
“Nonnegativity
| 61. D. Chen | and         | R. J.  | Plemmons, |              | constraints | in  |     | 687 (2019). |                    |         |               |     |           |
| ----------- | ----------- | ------ | --------- | ------------ | ----------- | --- | --- | ----------- | ------------------ | ------- | ------------- | --- | --------- |
|             | analysis,”  |        | The Birth | of Numerical | Analysis,   |     |     |             | et al., “Broadband |         |               |     |           |
| numerical   |             |        | in        |              |             |     | 87. | R. Cheng    |                    | on-chip | single-photon |     | spectrom- |
|             |             |        |           |              |             |     |     | eter,” Nat. | Commun.            | 10,     |               |     |           |
| (World      | Scientific, | 2010), | p. 109.   |              |             |     |     |             |                    | 4104    | (2019).       |     |           |
Lectures on Modern Convex 88. J.Zhengetal.,“Anon-chipphoton-countingreconstructivespec-
| 62. A. Ben-Tal | and | A. Nemirovski, |     |     |     |     |     |     |     |     |     |     |     |
| -------------- | --- | -------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Optimization: Analysis, Algorithms, and Engineering trometer with tailored cascaded detector array,” Adv. Dev.
| Applications |     | (SIAM, | 2001). |     |     |     |     | Instrum. 4, | 0021 (2023). |     |     |     |     |
| ------------ | --- | ------ | ------ | --- | --- | --- | --- | ----------- | ------------ | --- | --- | --- | --- |
63. D.Brooks et al., “Inverseelectrocardiography bysimultaneous 89. P.Chebenetal.,“Ahigh-resolutionsilicon-on-insulatorarrayed
imposition of multiple constraints,” IEEE Trans. Biomed. Eng. waveguidegratingmicrospectrometerwithsub-micrometeraper-
| 46, | 3 (1999). |     |     |     |     |     |     | turewaveguides,” | Opt. | Express | 15, 2299 | (2007). |     |
| --- | --------- | --- | --- | --- | --- | --- | --- | ---------------- | ---- | ------- | -------- | ------- | --- |
64. P.C.Hansen,Rank-DeficientandDiscreteIll-PosedProblems: 90. E. Stanton et al., “Low-loss arrayed waveguide grating at
Numerical Aspects of Linear Inversion (Society for Industrial 760 nm,” Opt. Lett. 41, 1785 (2016).
and Applied Mathematics, 1998). 91. P.Gatkineetal.,“Arrayedwaveguidegratingspectrometersfor
65. Q. Hang et al., “Photonic bandgap fiber bundle spectrometer,” astronomicalapplications:newresults,”Opt.Express25,17918
| Appl. | Opt. 49, | 4791 | (2010). |     |     |     |     | (2017). |     |     |     |     |     |
| ----- | -------- | ---- | ------- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- |
66. J. E. Jackson, A User’s Guide to Principal Components (John 92. Z.Zhang,Y.Wang,andH.K.Tsang,“Ultracompact40-channel
Wiley & Sons, 2005). arrayedwaveguidegratingonsiliconnitrideplatformat860nm,”
67. S. Foucart and H. Rauhut, A Mathematical Introduction to IEEE J. Quantum Electron. 56, 1 (2019).
Compressive Sensing (Springer, 2013). 93. A.vanWijketal.,“Compactultrabroad-bandwidthcascadedar-
68. T. J. Hastie, R. J. Tibshirani, and M. J. Wainwright, Statistical rayed waveguidegratings,” Opt. Express 28, 14618 (2020).
Learning with Sparsity: The Lasso and Generalizations (CRC 94. B.Momenietal.,“Anon-chipsilicongratingspectrometerusing
Press, 2015). a photonic crystal reflector,” J. Opt. 12, 035501 (2010).
69. S. Shalev-Shwartz and S. Ben-David, Understanding Machine 95. G.Calafioreetal.,“Holographicplanarlightwavecircuitforon-
Learning: From Theory to Algorithms (Cambridge University chip spectroscopy,” Light Sci. Appl. 3, e203 (2014).
Press, 2014). 96. A.Koshelevetal.,“Combinationofaspectrometer-on-chipand
70. M.Mohri,FoundationsofMachineLearning(MITPress,2018). anarrayofYoung’sinterferometersforlaserspectrummonitor-
71. G. James et al., An Introduction to Statistical Learning: with ing,” Opt. Lett. 39, 5645 (2014).
Applications in R (Springer US, 2021). 97. J.Uphametal.,“Realizationofaflat-bandsuperprismon-chip
72. I. Tošić and P. Frossard, “Dictionary learning,” IEEE Signal fromparallelogramlatticephotoniccrystals,”Opt.Lett.43,4981
| Process | Mag. | 28, 27 | (2011). |     |     |     |     | (2018). |     |     |     |     |     |
| ------- | ---- | ------ | ------- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- |
73. S.Zhangetal.,“Aspectralreconstructionalgorithmofminiature 98. Z. Zhang et al., “Folded digital meta-lenses for on-chip spec-
spectrometerbasedonsparseoptimizationanddictionarylearn- trometer,” Nano Lett. 23, 3459 (2023).
ing,” Sensors 18, 644 (2018). 99. Z. Xia et al., “High resolution on-chip spectroscopy based on
74. J. Zhang et al., “A survey on computational spectral miniaturized microdonut resonators,” Opt. Express 19, 12356
| reconstruction |     | methods | from RGB to | hyperspectral | imaging,” |     |     | (2011). |     |     |     |     |     |
| -------------- | --- | ------- | ----------- | ------------- | --------- | --- | --- | ------- | --- | --- | --- | --- | --- |
Sci. Rep. 12, 11905 (2022). 100. X.Ganetal.,“Ahigh-resolutionspectrometerbasedonacom-
75. A. Kazerouni et al., “Diffusion models in medical imaging: a pactplanartwodimensionalphotoniccrystalcavityarray,”Appl.
comprehensive survey,” Med. Image Anal. 88, 102846 (2023). Phys. Lett. 100, 231104 (2012).
76. G.WebberandA.J.Reader,“Diffusionmodelsformedicalimage 101. X.Chenetal.,“On-chipmicro-ringresonatorarrayspectrumde-
reconstruction,” BJR|Artificial Intelligence1, ubae013(2024). tection system based on convex optimization algorithm,”
77. D. Jakubovitz, R. Giryes, and M. R. D. Rodrigues, Nanophotonics 12, 715 (2023).
GeneralizationErrorinDeepLearning,(SpringerInternational 102. B.Reddingetal.,“Evanescentlycoupledmultimodespiralspec-
| Publishing, | 2019), | p.  | 153. |     |     |     |     | trometer,” | Optica 3, | 956 (2016). |     |     |     |
| ----------- | ------ | --- | ---- | --- | --- | --- | --- | ---------- | --------- | ----------- | --- | --- | --- |
78. Y.Wangetal.,“Generalizingfromafewexamples:asurveyon 103. U. Paudel and T. Rose, “Ultra-high resolution and broadband
few-shot learning,” ACM Comput. Surv. 53, 1 (2020). chip-scale speckle enhanced Fourier-transform spectrometer,”
79. J. Song and J. F. Ding, “Echelle diffraction grating demulti- Opt. Express 28, 16469 (2020).
plexers with a single diffraction passband,” Opt. Commun. 104. W.Hadibrataetal.,“Compact,high-resolutioninverse-designed
283, 537 (2010). on-chip spectrometer based on tailored disorder modes,” Laser
80. M. Muneeb et al., “Demonstration of silicon-on-insulator mid- Photonics Rev. 15, 2000556 (2021).
infrared spectrometers operating at 3.8 μm,” Opt. Express 21, 105. A. Li and Y. Fainman, “On-chip spectrometers using stratified
11659 (2013). waveguide filters,” Nat. Commun. 12, 2704 (2021).
81. E.Ryckeboeretal.,“Silicon-on-insulatorspectrometerswithin- 106. Z.Zhangetal.,“Compacthighresolutionspecklespectrometer
tegrated GaInAsSb photodiodes for wide-band spectroscopy by using linear coherent integrated network on silicon nitride
from 1510 to 2300 nm,” Opt. Express 21, 6101 (2013). platformat776nm,”LaserPhotonicsRev.15,2100039(2021).
82. X.Ma,M.Li,andJ.-J.He,“CMOS-compatibleintegratedspec- 107. Z. Lin et al., “High-performance, intelligent, on-chip speckle
trometer based on echelle diffraction grating and MSM photo- spectrometerusing2Dsiliconphotonicdisorderedmicroringlat-
detector array,” IEEE Photonics J. 5, 6600807 (2013). tice,” Optica 10, 497 (2023).
(cid:129)
| Photonics | Insights |     |     |     |     | R10-21 |     |     |     |     |     | 2025 | Vol. 4(4) |
| --------- | -------- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- | ---- | --------- |

<!-- page: 22 -->

|     |     |           | Peters | et al.: | Integrated | photonic | spectrometers: |     | a   | critical review  |     |     |     |
| --- | --- | --------- | ------ | ------- | ---------- | -------- | -------------- | --- | --- | ---------------- | --- | --- | --- |
|     |     | “Lippmann |        |         |            |          |                |     |     | “High-resolution |     |     |     |
108. M. Madi et al., waveguide spectrometer with en- 133. A. V. Velasco et al., Fourier-transform spec-
waveguides,”
hancedthroughputandbandwidthforspaceandcommercialap- trometer chip with microphotonic silicon spiral
| plications,” |      |         | 26,  |         |     |     |     |      | 38,   |             |     |     |     |
| ------------ | ---- | ------- | ---- | ------- | --- | --- | --- | ---- | ----- | ----------- | --- | --- | --- |
|              | Opt. | Express | 2682 | (2018). |     |     |     | Opt. | Lett. | 706 (2013). |     |     |     |
“All P.J.Bocketal.,“SubwavelengthgratingFourier-transforminter-
| 109. J. Loridat | et al., |     | integrated lithium |     | niobate standing | wave | 134. |     |     |     |     |     |     |
| --------------- | ------- | --- | ------------------ | --- | ---------------- | ---- | ---- | --- | --- | --- | --- | --- | --- |
spectrometer,” ferometerarrayinsilicon-on-insulator,”LaserPhotonicsRev.7,
| Fourier | transform | electro-optic |     |     | J.  | Lightwave |     |     |     |     |     |     |     |
| ------- | --------- | ------------- | --- | --- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
36,
| Technol. | 4900 | (2018). |     |     |     |     |     | L67 (2013). |     |     |     |     |     |
| -------- | ---- | ------- | --- | --- | --- | --- | --- | ----------- | --- | --- | --- | --- | --- |
S.Kermanetal.,“Scalableminiatureon-chipFouriertransform “Mid-infrared
| 110. |     |     |     |     |     |     | 135. | M.  | Nedeljkovic | et al., |     | silicon-on-insulator |     |
| ---- | --- | --- | --- | --- | --- | --- | ---- | --- | ----------- | ------- | --- | -------------------- | --- |
spectrometerforRamanspectroscopy,”LightSci.Appl.14,208 chip,”
|     |     |     |     |     |     |     |     | Fourier-transform |     | spectrometer |     | IEEE | Photonics |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------------- | --- | ------------ | --- | ---- | --------- |
28,
| (2025). |     |                  |     |     |     |     |     | Technol. | Lett. | 528 (2015).        |     |     |     |
| ------- | --- | ---------------- | --- | --- | --- | --- | --- | -------- | ----- | ------------------ | --- | --- | --- |
|         |     | “High-resolution |     |     |     |     |     |          |       | andJ.-J.He,“Static |     |     |     |
111. S. Zheng et al., on-chip spectrometer with a 136. M.Yang,M.Li, FTimaging spectrometer
|         |            |           | filter,” |     |       |              |     | basedonamodifiedwaveguideMZIarray,”Opt.Lett.42,2675 |     |     |     |     |     |
| ------- | ---------- | --------- | -------- | --- | ----- | ------------ | --- | --------------------------------------------------- | --- | --- | --- | --- | --- |
| tunable | micro-ring | resonator |          | in  | CLEO: | Applications |     |                                                     |     |     |     |     |     |
AM1J–2
| and Technology, |     |          | (Optica | Publishing | Group, | 2016). |     | (2017). |     |          |     |     |     |
| --------------- | --- | -------- | ------- | ---------- | ------ | ------ | --- | ------- | --- | -------- | --- | --- | --- |
|                 |     | “Tunable |         |            |        |        |     |         |     | “On-chip |     |     |     |
112. C. Sun et al., narrow-band single-channel add-drop 137. H. Wang et al., Fourier transform spectrometers by
|     |     |     |     | FSR,” | PhotoniX | 3,  |     |     |     | detection,” | Opt. Lett. | 44, |     |
| --- | --- | --- | --- | ----- | -------- | --- | --- | --- | --- | ----------- | ---------- | --- | --- |
integrated optical filter with ultrawide 12 dual-polarized 2923 (2019).
|         |     |     |     |     |     |     |      |                     |     | et al., | “On-chip |                   |       |
| ------- | --- | --- | --- | --- | --- | --- | ---- | ------------------- | --- | ------- | -------- | ----------------- | ----- |
| (2022). |     |     |     |     |     |     | 138. | A. Herrero-Bermello |     |         |          | Fourier-transform | spec- |
et al., “Broadband
113. C. Sun and high-resolution integrated spec- trometers andmachine learning: a new route to smart photonic
trometer based on a tunable FSR-free optical filter array,” sensors,” Opt. Lett. 44, 5840 (2019).
ACS Photonics 9, 2973 (2022). 139. T.T.D.Dinhetal.,“Siliconphotonicon-chipspatialheterodyne
114. L.Zhangetal.,“Ultrahigh-resolutionon-chipspectrometerwith FouriertransformspectrometerexploitingtheJacquinot’sadvan-
silicon photonic resonators,” Opto-Electron. Adv. 5, 210100 tage,” Opt. Lett. 46, 1341 (2021).
(2022). 140. D. González-Andrade et al., “Broadband Fourier-transform sil-
115. H.Xuet al.,“Breakingthe resolution-bandwidth limitof chip- icon nitride spectrometer with wide-area multiaperture input,”
scale spectrometry by harnessing a dispersion-engineered pho- Opt. Lett. 46, 4021 (2021).
tonic molecule,” Light Sci. Appl. 12, 64 (2023). 141. K. M. Yoo and R. T. Chen, “Dual-polarization bandwidth-
116. C. Sun et al., “Scalable on-chip microdisk resonator spectrom- bridgedbandpasssamplingFouriertransformspectrometerfrom
eter,” Laser Photonics Rev. 17, 2200792 (2023). visible to near-infrared on a silicon nitride platform,” ACS
117. Z.Zhangetal.,“On-chipreconstructivespectrometerbasedon Photonics 9, 2691 (2022).
parallel cascaded micro-ring resonators,” Appl. Sci. 14, 4886 142. L.Luetal.,“Lowtemperaturesensitivityon-chipFourier-trans-
(2024). formspectrometerbasedondual-layerSiN spiralwaveguides,”
|     |     |     |     |     |     |     |     |     |     |     |     | 3 4 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
118. C. Yao et al., “Chip-scale sensor for spectroscopic metrology,” Photonics Res. 11, 591 (2023).
Nat. Commun. 15, 10305 (2024). 143. X. Long et al., “High-resolution on-chip spatial heterodyne
119. A.Lietal.,“Fabrication-tolerantFouriertransformspectrometer Fouriertransformspectrometerbasedonartificialneuralnetwork
onsiliconwithbroadbandwidthandhighresolution,”Photonics and PCSBL reconstruction algorithm,” Opt. Express 31, 33608
| Res. 8, | 219 (2020). |     |     |     |     |     |     | (2023). |     |     |     |     |     |
| ------- | ----------- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- |
120. S.N. Zhenget al.,“Microring resonator-assistedFouriertrans- 144. M. N. Amin et al., “Multi-mode interference waveguide chip-
formspectrometerwithenhancedresolutionandlargebandwidth scale spectrometer,” APL Photonics 9, 100802 (2024).
in single chip solution,” Nat. Commun. 10, 2349 (2019). 145. J.Choietal.,“Inverselydesignedcompact12-channelmodede-
121. H.Chenetal.,“High-performanceandwavelength-transplantable compositionspectrometerforon-chipphotonics,”ACSPhotonics
| on-chip | Fourier | transform | spectrometer | using | MEMS | in-plane |     | 12, 1849 | (2025). |     |     |     |     |
| ------- | ------- | --------- | ------------ | ----- | ---- | -------- | --- | -------- | ------- | --- | --- | --- | --- |
reconfiguration,” Photonics Res.12, 1730(2024). 146. Y.Lietal.,“Inverse-designedlinearcoherentphotonicnetworks
122. H. Xu et al., “Scalable integrated two-dimensional Fourier- for high-resolution spectral reconstruction,” ACS Photonics 10,
| transform | spectrometry,” |     | Nat. Commun. |     | 15, 436 (2024). |     |     | 1012 | (2023). |     |     |     |     |
| --------- | -------------- | --- | ------------ | --- | --------------- | --- | --- | ---- | ------- | --- | --- | --- | --- |
123. M.PielsandD.Zibar,“Compactsiliconmultimodewaveguide 147. A. Li et al., “An integrated single-shot spectrometer with large
spectrometer with enhanced bandwidth,” Sci. Rep. 7, 43454 bandwidth-resolution ratio and wide operation temperature
| (2017). |     |     |     |     |     |     |     | range,” | PhotoniX | 4, 29 (2023). |     |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- | ------- | -------- | ------------- | --- | --- | --- |
124. C.Yaoet al.,“Integrated reconstructivespectrometer with pro- 148. Z. Zhang et al., “Single-shot on-chip diffractive speckle spec-
grammable photonic circuits,” Nat. Commun. 14, 6376 (2023). trometer with high spectral channel density,” Laser Photonics
125. H.Xuetal.,“Cavity-enhancedscalableintegratedtemporalran- Rev. 19, 2401987 (2025).
dom-speckle spectrometry,” Optica 10, 1177 (2023). 149. E. Le Coarer et al., “Wavelength-scale stationary-wave inte-
126. Z.Zhang,Y.Wang,andH.K.Tsang,“Tandemconfigurationof grated Fourier-transform spectrometry,” Nat. Photonics 1, 473
| microringsandarrayedwaveguidegratingsforahigh-resolution |     |     |     |     |     |     |     | (2007). |     |     |     |     |     |
| -------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- |
andbroadbandstationaryopticalspectrometerat860nm,”ACS 150. X.Nieetal.,“CMOS-compatiblebroadbandco-propagativesta-
Photonics 8, 1251 (2021). tionaryFouriertransformspectrometerintegratedonasiliconni-
127. T. S. Karnik et al., “High-efficiency mid-infrared InGaAs/InP tride photonics platform,” Opt. Express 25, A409 (2017).
arrayed waveguidegratings,” Opt. Express 31, 5056 (2023). 151. F.Thomasetal.,“ExpandingsamplinginaSWIFTS-Lippmann
128. J.Zhouetal.,“Mid-infraredserialmicroringresonatorarrayfor spectrometer using an electro-optic Mach-Zehnder modulator,”
real-timedetectionofvapor-phasevolatileorganiccompounds,” in Integrated Optics: Physics and Simulations II, Vol. 9516
| Anal. | Chem. 94, | 11008 | (2022). |     |     |     |     | (SPIE, | 2015), | p. 73. |     |     |     |
| ----- | --------- | ----- | ------- | --- | --- | --- | --- | ------ | ------ | ------ | --- | --- | --- |
129. Z. Cheng et al., “Generalized modular spectrometers combin- 152. M. J. Grotevent et al., “Integrated photodetectors for compact
ing a compact nanobeam microcavity and computational Fourier-transform waveguide spectrometers,” Nat. Photonics
| reconstruction,” |     | ACS | Photonics 9, | 74 (2021). |     |     |     | 17, 59 | (2023). |     |     |     |     |
| ---------------- | --- | --- | ------------ | ---------- | --- | --- | --- | ------ | ------- | --- | --- | --- | --- |
130. D. Liu et al., “Silicon photonic filters,” Microw. Opt. Technol. 153. D. Pohl et al., “An integrated broadband spectrometer on thin-
Lett. 63, 2252 (2021). film lithium niobate,” Nat. Photonics 14, 24 (2020).
131. B. Redding and H. Cao, “Using a multimode fiber as a high- 154. X. Chen et al., “Dual tunable MZIs stationary-wave inte-
resolution, low-loss spectrometer,” Opt. Lett. 37, 3384 (2012). grated Fourier transform spectrum detection,” Sensors 21,
132. W.Hartmannetal.,“Waveguide-integratedbroadbandspectrom- 2352 (2021).
eter based on tailored disorder,” Adv. Opt. Mater. 8, 1901602 155. J.Zhangetal.,“Cascadednanobeamspectrometerwithhighres-
| (2020). |     |     |     |     |     |     |     | olution | and scalability,” | Optica | 9,  | 517 (2022). |     |
| ------- | --- | --- | --- | --- | --- | --- | --- | ------- | ----------------- | ------ | --- | ----------- | --- |
(cid:129)
| Photonics | Insights |     |     |     |     | R10-22 |     |     |     |     |     | 2025 | Vol. 4(4) |
| --------- | -------- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- | ---- | --------- |

<!-- page: 23 -->

|     |     |     | Peters | et  | al.: Integrated |     | photonic | spectrometers: |     |     | a critical review |     |     |     |
| --- | --- | --- | ------ | --- | --------------- | --- | -------- | -------------- | --- | --- | ----------------- | --- | --- | --- |
Y.Zhaoetal.,“Miniaturizedcomputationalspectrometerbased D.Yietal.,“Integratedmultimodewaveguidewithphotoniclan-
| 156. |     |     |     |     |     |     |     | 179. |     |     |     |     |     |     |
| ---- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
absorption,” 11, ternforspecklespectroscopy,”IEEEJ.QuantumElectron.57,1
| on  | two-photon |     | Optica |     | 399 (2024). |     |     |     |     |     |     |     |     |     |
| --- | ---------- | --- | ------ | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
S.Zhangetal.,“Demonstrationofsiliconon-chipspectrometer
| 157. |     |     |     |     |     |     |     |     | (2020). |     |     |     |     |     |
| ---- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- |
usingaracetrackresonatorandamach-zehnderlatticefilter,”in
|     |     |     |     |     |     |     |     | 180. | M.  | Harwit | and N. J. Sloan, | Hadamard | Transform | Optics |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | ------ | ---------------- | -------- | --------- | ------ |
2024ConferenceonLasersandElectro-Optics(CLEO)(IEEE, (Academic Press, 1979).
A.Lietal.,“Aninverselydesignedintegratedspectrometerwith
| 2024), | p. 1. |     |     |     |     |     |     | 181. |     |     |     |     |     |     |
| ------ | ----- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
“On-chip reconfigurableperformanceandultra-lowpowerconsumption,”
| 158. T. | Yang et al., |     | optical | spectrometer |     | with a | tunable |     |     |     |     |     |     |     |
| ------- | ------------ | --- | ------- | ------------ | --- | ------ | ------- | --- | --- | --- | --- | --- | --- | --- |
7,
micro-ring resonator and a mach-zehnder interferometer lattice Opto-Electron. Adv. 240099 (2024).
filter,” 33, D.YiandH.K.Tsang,“High-resolutionandbroadbandtwo-stage
|     | Opt. Express |     | 639 | (2025). |         |     |     | 182. |     |                |     |     |     |     |
| --- | ------------ | --- | --- | ------- | ------- | --- | --- | ---- | --- | -------------- | --- | --- | --- | --- |
|     |              |     |     |         | “Sub-nm |     |     |      |     | spectrometer,” |     |     | 40, |     |
159. B. B. Kyotoku, L. Chen, and M. Lipson, resolution speckle J.Lightwave Technol. 7969(2022).
|     |     | micro-spectrometer,” |     |     |     |     | 18, |     |     |     | “Broadband |     |     |     |
| --- | --- | -------------------- | --- | --- | --- | --- | --- | --- | --- | --- | ---------- | --- | --- | --- |
cavity enhanced Opt. Express 102 183. C. Yao et al., picometer-scale resolution on-chip
photonics,”
| (2010).                    |     |     |     |            |                 |     |      |     | spectrometer |             | with reconfigurable |     | Light | Sci. Appl. |
| -------------------------- | --- | --- | --- | ---------- | --------------- | --- | ---- | --- | ------------ | ----------- | ------------------- | --- | ----- | ---------- |
| S.Zhengetal.,“Asingle-chip |     |     |     |            |                 |     |      |     | 12,          |             |                     |     |       |            |
| 160.                       |     |     |     | integrated | spectrometervia |     | tun- |     |              | 156 (2023). |                     |     |       |            |
ablemicroringresonatorarray,”IEEEPhotonicsJ.11,1(2019). Z.Zhangetal.,“Scalableon-chipdiffractivespecklespectrom-
184.
Z.Zhangetal.,“Integratedscanningspectrometerwithatunable eterwithhighspectralchanneldensity,”LightSci.Appl.14,130
161.
|            |           |     |        |         |           |     | grating,” |     | (2025). |     |     |     |     |     |
| ---------- | --------- | --- | ------ | ------- | --------- | --- | --------- | --- | ------- | --- | --- | --- | --- | --- |
| micro-ring | resonator |     | and an | arrayed | waveguide |     |           |     |         |     |     |     |     |     |
Photonics Res. 10, A74 (2022). 185. S.-W.Wangetal.,“Conceptofahigh-resolutionminiaturespec-
162. L. Zhang et al., “Silicon photonic spectrometer with multiple trometer using an integrated filter array,” Opt. Lett. 32, 632
| customizedwavelengthbands,”PhotonicsRes.12,1016(2024). |     |     |     |     |     |     |     |     | (2007). |     |     |     |     |     |
| ------------------------------------------------------ | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- |
163. L.Jin,M.Li,andJ.-J.He,“Highly-sensitivesilicon-on-insulator 186. J.BaoandM.G.Bawendi,“Acolloidalquantumdotspectrom-
sensorbasedontwocascadedmicro-ringresonatorswithvernier eter,” Nature 523, 67 (2015).
effect,” Opt. Commun. 284, 156 (2011). 187. J. K. Poon et al., “Silicon photonics for the visible and near-
164. P.Sanatietal.,“Label-freebiosensorarraycomprisedofVernier infrared spectrum,” Adv. Opt. Photonics 16, 1 (2024).
microringresonatorand3×3opticalcoupler,”Eur.Phys.J.Plus 188. V.Singhetal.,“Mid-infraredmaterialsanddevicesonaSiplat-
135, 1 (2020). formforopticalsensing,”Sci.Technol.Adv.Mater.15,014603
| 165. M. | Fujita and | T. Baba, | “Proposal | and | finite-difference |     | time- |     | (2014). |     |     |     |     |     |
| ------- | ---------- | -------- | --------- | --- | ----------------- | --- | ----- | --- | ------- | --- | --- | --- | --- | --- |
domain simulation of whispering gallery mode microgear cav- 189. D.T.Spenceretal.,“Integratedwaveguidecoupledsi3n4reso-
ity,” IEEE J. Quantum Electron. 37, 1253 (2001). nators in the ultrahigh-Q regime,” Optica 1, 153 (2014).
166. H. Xu et al., “Integrated single-resonator spectrometer beyond 190. P. Cheben et al., Echelle and Arrayed Waveguide Gratings for
the free-spectral-range limit,” ACS Photonics 10, 654 (2023). WDM and Spectral Analysis, Vol. 6 (SPIE, 2008).
167. J.Li,D.-F.Lu,andZ.-M.Qi,“MiniatureFouriertransformspec- 191. W. Bogaerts et al., “Silicon microring resonators,” Laser
trometerbasedonwavelengthdependenceofhalf-wavevoltage Photonics Rev. 6, 47 (2012).
of a LiNbO waveguide interferometer,” Opt. Lett. 39, 3923 192. D.M.Kitaetal.,“High-performanceandscalableon-chipdigital
3
(2014). Fouriertransform spectroscopy [supplementary material],” Nat.
168. H. Yao et al., “On-chip Fouriertransform spectrometer on thin Commun. 9, 4405 (2018).
film lithium niobate,” J. Lightwave Technol. 42, 6850 (2024). 193. A.Herrero-Bermelloetal.,“Temperaturedependencemitigation
169. M. C. Souza et al., “Fourier transform spectrometer on silicon instationaryFourier-transformon-chipspectrometers,”Opt.Lett.
| with | thermo-optic |     | non-linearity | and | dispersion | correction,” |     |     | 42, | 2239 (2017). |     |     |     |     |
| ---- | ------------ | --- | ------------- | --- | ---------- | ------------ | --- | --- | --- | ------------ | --- | --- | --- | --- |
Nat. Commun. 9, 665 (2018). 194. D. Melati et al., “Athermal echelle grating filter in silicon-on-
170. M.Montesinos-Ballesteretal.,“On-chipFourier-transformspec- insulator using a temperature-synchronized input,” Opt.
trometer based on spatial heterodyning tuned by thermo-optic Express 26, 28651 (2018).
effect,” Sci. Rep. 9, 14633 (2019). 195. A.HänselandM.J.Heck,“Opportunitiesforphotonicintegrated
171. C. Wei et al., “Mid-infrared SOI waveguide thermo-optic circuits in optical gas sensors,” J. Phys. 2, 012002 (2020).
Fourier-transform spectrometer,” in Silicon Photonics XVIII, 196. K.B.Beć,J.Grabska,andC.W.Huck,“Near-infraredspectros-
Vol. 12426 (SPIE, 2023), p. 82. copy in bio-applications,” Molecules 25, 2948 (2020).
172. A.Fathyetal.,“On-chipparallelFouriertransformspectrometer 197. D.Sanchezetal.,“Waveguide-enhancedRamansensorsforbio-
for broadband selective infrared spectral sensing,” Microsyst. process monitoring,” in Emerging Applications in Silicon
Nanoeng. 6, 10 (2020). Photonics IV, Vol. 12794 (SPIE, 2023), p. 32.
173. A.LiandY.Fainman,“IntegratedsiliconFouriertransformspec- 198. D.Sanchezetal.,“WaveguideRamansensingforchemicalde-
trometerwithbroadbandwidthandultra-highresolution,”Laser tectioninindustrialprocesses,”inOpticalFiberCommunication
Photonics Rev. 15, 2000358 (2021). Conference (Optica Publishing Group, 2024), p. M4B–3.
174. R.A.Sorefetal.,“On-chipdigitalFourier-transformspectrom- 199. W.R.deAraujoetal.,“Portableanalyticalplatformsforforensic
eter using a thermo-optical Michelson grating interferometer,” chemistry: a review,” Anal. Chim. Acta 1034, 1 (2018).
J. Lightwave Technol. 36, 5160 (2018). 200. M.C.Estevez,M.Alvarez,andL.M.Lechuga,“Integratedop-
175. F. Pavanello et al., “Broadband digital Fourier transform spec- tical devices for lab-on-a-chip biosensing applications,” Laser
trometerforon-chipwavelengthmonitoringinthe2.3-μmwave- Photonics Rev. 6, 463 (2012).
length range,” IEEE Photonics J. 11, 1 (2019). 201. A. Z. Subramanian et al., “Silicon and silicon nitride photonic
176. D.M.Kita,C.Ríos,andJ.Hu,“Performanceoptimizationstrat- circuits for spectroscopic sensing on-a-chip,” Photonics Res.
| egiesfornanophotonicdigitalFouriertransformspectrometers,” |     |     |     |     |     |     |     |     | 3,  | B47 (2015). |     |     |     |     |
| ---------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----------- | --- | --- | --- | --- |
in Fourier Transform Spectroscopy (Optica Publishing Group, 202. M. R. Bryan et al., “Biosensing with silicon nitride microring
2019), p. FTu4B–5. resonators integrated with an on-chip filter bank spectrometer,”
177. J. Du et al., “High-resolution on-chip Fourier transform spec- ACS Sens. 8, 739 (2023).
trometer based on cascaded optical switches,” Opt. Lett. 47, 203. K. M. Yoo et al., “Lab-on-a-chip optical biosensor platform: a
218 (2022). micro-ring resonator integrated with a near-infrared Fourier
178. H.Sun,Q.Qiao,C.Leeetal.,“Chip-scalemid-infrareddigital- transform spectrometer,” Opt. Lett. 48, 5371 (2023).
ized computational spectrometer powered by silicon photonics 204. Z.Hanetal.,“On-chipmid-infraredgasdetectionusingchalco-
MEMS technology,” Photonics Nanostruct. Fundam. Appl. 58, genide glass waveguide,” Appl. Phys. Lett. 108, 141106
| 101231 | (2024). |     |     |     |     |     |     |     | (2016). |     |     |     |     |     |
| ------ | ------- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- |
(cid:129)
| Photonics | Insights |     |     |     |     |     | R10-23 |     |     |     |     |     | 2025 | Vol. 4(4) |
| --------- | -------- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- | ---- | --------- |

<!-- page: 24 -->

|     |     |     | Peters | et  | al.: Integrated | photonic | spectrometers: |     | a   | critical review |     |     |     |
| --- | --- | --- | ------ | --- | --------------- | -------- | -------------- | --- | --- | --------------- | --- | --- | --- |
M.S.LuchanskyandR.C.Bailey,“High-Qopticalsensorsfor B.Akcaetal.,“Miniaturespectrometerandbeamsplitterforan
| 205. |     |     |     |     |     |     | 228. |     |     |     |     |     |     |
| ---- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
chemicalandbiologicalanalysis,”Anal.Chem.84,793(2012). chip,”
|                                                         |     |     |     |     |     |     |     | optical | coherence | tomography | on a silicon | Opt.   | Express |
| ------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | ------- | --------- | ---------- | ------------ | ------ | ------- |
| A.Dhakaletal.,“Evanescentexcitationandcollectionofspon- |     |     |     |     |     |     |     | 21,     |           |            |              |        |         |
| 206.                                                    |     |     |     |     |     |     |     | 16648   | (2013).   |            |              |        |         |
|                                                         |     |     |     |     |     |     |     |         |           | “On-chip   |              | line,” |         |
taneousRamanspectrausingsiliconnitridenanophotonicwave- 229. X. Ji et al., tunable photonic delay APL
| guides,” |      | 39,           |              |     |     |     |     |           | 4,                |                |            |     |     |
| -------- | ---- | ------------- | ------------ | --- | --- | --- | --- | --------- | ----------------- | -------------- | ---------- | --- | --- |
|          | Opt. | Lett.         | 4025 (2014). |     |     |     |     | Photonics |                   | 090803 (2019). |            |     |     |
|          |      | “Nanophotonic |              |     |     |     |     |           | “Millimeter-scale |                | chip–based |     |     |
207. A. Dhakal et al., waveguide enhanced Raman 230. X. Ji et al., supercontinuum gen-
submonolayers,” 3, erationforopticalcoherencetomography,”Sci.Adv.7,eabg8869
| spectroscopy |         | of biological |     |     |     | ACS Photonics |     |         |     |         |     |     |     |
| ------------ | ------- | ------------- | --- | --- | --- | ------------- | --- | ------- | --- | ------- | --- | --- | --- |
| 2141         | (2016). |               |     |     |     |               |     | (2021). |     |         |     |     |     |
|              |         |               |     | “A  |     |               |     |         |     | “Toward |     |     |     |
208. D. M. Kita, J. Michon, and J. Hu, packaged, fiber-coupled 231. B. I. Akca et al., spectral-domain optical coherence
|     |     |     |     |     |     | sensor,” |     |     |     | chip,” |     |     |     |
| --- | --- | --- | --- | --- | --- | -------- | --- | --- | --- | ------ | --- | --- | --- |
waveguide-enhanced Raman spectroscopic Opt. tomography on a IEEE J. Sel. Top. Quantum Electron.
|         | 28, |               |     |     |     |     |     | 18,  |         |     |     |     |     |
| ------- | --- | ------------- | --- | --- | --- | --- | --- | ---- | ------- | --- | --- | --- | --- |
| Express |     | 14963 (2020). |     |     |     |     |     | 1223 | (2011). |     |     |     |     |
J.Michon,D.Kita,andJ.Hu,“Sensitivitycomparisonoffree- V.D.Nguyenetal.,“Spectraldomainopticalcoherencetomog-
| 209. |     |     |     |     |     |     | 232. |     |     |     |     |     |     |
| ---- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
spaceandwaveguideRamanforbulksensing,”JOSAB37,2012 raphyimagingwithanintegratedopticsspectrometer,”Opt.Lett.
36,
| (2020). |     |     |     |     |     |     |     | 1293 | (2011). |     |     |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- | ---- | ------- | --- | --- | --- | --- |
T.Huetal.,“Siliconphotonicplatformsformid-infraredappli- R.M.Ruisetal.,“Decreasingthesizeofaspectraldomainop-
| 210.      |           |      |     |     |     |     | 233. |     |     |     |     |     |     |
| --------- | --------- | ---- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
| cations,” | Photonics | Res. | 5,  |     |     |     |      |     |     |     |     |     |     |
417 (2017). ticalcoherencetomographysystemwithcascadedarrayedwave-
211. L. Ranno et al., “Crown ether decorated silicon photonics for guidegratingsinaphotonicintegratedcircuit,”IEEEJ.Sel.Top.
safeguarding against lead poisoning,” Nat. Commun. 15, 3820 Quantum Electron. 25, 1 (2018).
(2024). 234. A.Agneteretal.,“CMOSoptoelectronicspectrometerbasedon
212. “Creativecommonsattribution4.0InternationalPublicLicense,” photonic integrated circuit for in vivo 3D optical coherence
https://creativecommons.org/licenses/by/4.0/ (Date accessed: tomography,” PhotoniX 5, 31 (2024).
April 2nd, 2025). 235. P.Gatkine,S.Veilleux,andM.Dagenais,“Astrophotonicspec-
213. L.Tombezetal.,“Methaneabsorptionspectroscopyonasilicon trographs,” Appl. Sci. 9, 290 (2019).
photonic chip,” Optica 4, 1322 (2017). 236. S. Minardi, R. Harris, and L. Labadie, “Astrophotonics:
214. Z. Dong et al., “Optical performance monitoring: a review of astronomy and modern optics,” Astron. Astrophys. Rev. 29, 6
| current | and | future technologies,” |     | J.  | Lightwave | Technol. | 34, | (2021). |     |     |     |     |     |
| ------- | --- | --------------------- | --- | --- | --------- | -------- | --- | ------- | --- | --- | --- | --- | --- |
525 (2015). 237. J.Bland-HawthornandA.Horton,“Instrumentswithoutoptics:
215. M. Svaluto Moreolo et al., “Synergy of photonic technologies an integrated photonic spectrograph,” in Ground-based and
and software-defined networking in the hyperconnectivity Airborne Instrumentation for Astronomy, Vol. 6269 (SPIE,
| era,” | J. Lightwave | Technol. | 37, | 3902 | (2019). |     |     | 2006), | p. 224. |     |     |     |     |
| ----- | ------------ | -------- | --- | ---- | ------- | --- | --- | ------ | ------- | --- | --- | --- | --- |
216. R.Casellasetal.,“Photonicdeviceprogrammabilityinsupport 238. S.ShaklanandF.Roddier,“Couplingstarlightintosingle-mode
of autonomous optical networks,” J. Opt. Commun. Netw. 16, fiber optics,” Appl. Opt. 27, 2334 (1988).
D53 (2024). 239. N.Jovanovicetal.,“Efficientlyfeedingsingle-modefiberpho-
217. L.Velascoetal.,“Monitoringanddataanalyticsforopticalnet- tonic spectrographs with an extreme adaptive optics system:
working:benefits,architectures,andusecases,”IEEENetw.33, on-sky characterization and preliminary spectroscopy,” in
100 (2019). Ground-based and Airborne Instrumentation for Astronomy
218. D. Wang et al., “Digital twin of optical networks: a review of VI, Vol. 9908 (SPIE, 2016), p. 196.
recent advances and future trends,” J. Lightwave Technol. 42, 240. J. Bland-Hawthorn and S. G. Leon-Saval, “Astrophotonics:
4233 (2024). molding the flow of light in astronomical instruments,” Opt.
219. V.I.Tolstikhinetal.,“Monolithicallyintegratedopticalchannel Express 25, 15549 (2017).
monitor for DWDM transmission systems,” J. Lightwave 241. N.Cvetojevicetal.,“Characterizationandon-skydemonstration
Technol. 22, 146 (2004). of an integrated photonic spectrograph for astronomy,” Opt.
220. T.Ohyamaetal.,“CompactAWG-basedopticalchannelmonitor Express 17, 18643 (2009).
(OCM)formulti-degreeROADM,”inLEOS2007-IEEELasers 242. N. Cvetojevic et al., “Developing arrayed waveguide grating
and Electro-Optics Society Annual Meeting Conference spectrographs for multi-object astronomical spectroscopy,”
Proceedings (IEEE, 2007), p. 167. Opt. Express 20, 2062 (2012).
221. A.Amranietal.,“Performancemonitorforall-opticalnetworks 243. P.Fellgett,“I.-lesprincipesgénérauxdesméthodesnouvellesen
based on homodyne spectroscopy,” IEEE Photonics Technol. spectroscopie interférentielle - A propos de la théorie du
Lett. 12, 1564 (2000). spectromètre interférentiel multiplex,” J. Phys. Radium 19,
| 222. M. | Hasan et | al., “High-resolution |     | SiN | spectrometer: | architec- |     | 187 (1958). |     |     |     |     |     |
| ------- | -------- | --------------------- | --- | --- | ------------- | --------- | --- | ----------- | --- | --- | --- | --- | --- |
|         |          |                       |     | 3   | 4             |           |     |             |     |     |     |     |     |
ture & virtual channel synthesis and experimental demonstra- 244. G.Chenetal.,“High-speedphotodetectorsonsiliconphotonics
tion,” Opt. Express 32, 8697 (2024). platform for optical interconnect,” Laser Photonics Rev. 16,
223. M.Boudaetal.,“Accuratepredictionofqualityoftransmission 2200117 (2022).
basedonadynamicallyconfigurableopticalimpairmentmodel,” 245. C. Liu et al., “Silicon/2D-material photodetectors: from near-
J. Opt. Commun. Netw. 10, A102 (2018). infrared to mid-infrared,” Light Sci. Appl. 10, 123 (2021).
224. W.DrexlerandJ.G.Fujimoto,OpticalCoherenceTomography: 246. J. Michel, J. Liu, and L. C. Kimerling, “High-performance
Technology and Applications (Springer, 2015). Ge-on-Si photodetectors,” Nat. Photonics 4, 527 (2010).
225. E. A.Ranket al.,“Toward optical coherence tomography ona 247. F.Ceccarelli,G.Acconcia,A.Gulinattietal.,“Recentadvances
chip: in vivo three-dimensional human retinal imaging using and future perspectives of single-photon avalanche diodes for
photonic integrated circuit-based arrayed waveguide gratings,” quantum photonics applications,” Adv. Quantum Technol. 4,
| Light | Sci. Appl. | 10, 6 | (2021). |     |     |     |     | 2000102 | (2021). |     |     |     |     |
| ----- | ---------- | ----- | ------- | --- | --- | --- | --- | ------- | ------- | --- | --- | --- | --- |
226. E.A.Ranketal.,“Miniaturizingopticalcoherencetomography,” 248. N.Naetal.,“Roomtemperatureoperationofgermanium–silicon
Translational Biophotonics 4, e202100007 (2022). single-photon avalanche diode,” Nature 627, 295 (2024).
227. G. Yurtsever et al., “Integrated photonic circuit in silicon on 249. A.Govdelietal.,“Room-temperaturewaveguide-coupledsilicon
insulator for Fourier domain optical coherence tomography,” single-photonavalanchediodes,”npjNanophotonics1,2(2024).
in Optical Coherence Tomography and Coherence Domain 250. M.Choetal.,“EffectiveleakagecurrentreductioninGaNultra-
Optical Methods in Biomedicine XIV, Vol. 7554 (SPIE, 2010), violetavalanchephotodiodeswithanion-implantationisolation
p. 140. method,” IEEE Trans. Electron Devices 68, 2759 (2021).
(cid:129)
| Photonics | Insights |     |     |     |     |     | R10-24 |     |     |     |     | 2025 | Vol. 4(4) |
| --------- | -------- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | ---- | --------- |

<!-- page: 25 -->

|     |     |     | Peters et   | al.: Integrated | photonic spectrometers: |     | a critical | review |     |     |     |
| --- | --- | --- | ----------- | --------------- | ----------------------- | --- | ---------- | ------ | --- | --- | --- |
|     |     |     | “Integrated |                 |                         |     |            | “Novel |     |     |     |
251. S. Yanikgonul et al., avalanche photodetectors for 255. C.-H. Fann et al., parallel digital optical computing
|     | light,” |     | 12, |     |     |     |     |     | AI,” |     |     |
| --- | ------- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- |
visible Nat. Commun. 1834 (2021). system (DOC) for generative in 2024 IEEE International
B.WangandJ.Mu,“High-speedSi-Geavalanchephotodiodes,”
| 252.     |     |           |     |     |      | Electron                                               | Devices Meeting | (IEDM) | (IEEE, | 2024), p. 1. |     |
| -------- | --- | --------- | --- | --- | ---- | ------------------------------------------------------ | --------------- | ------ | ------ | ------------ | --- |
|          | 3,  |           |     |     |      | C.Adamopoulosetal.,“Lab-on-chipforeveryone:Introducing |                 |        |        |              |     |
| PhotoniX |     | 8 (2022). |     |     | 256. |                                                        |                 |        |        |              |     |
Y.Alimietal.,“InSbavalanchephotodiodesonGaAssubstrates
253. an electronic-photonic platform for multiparametric biosensing
|     |     | detection,” |     |     | 67, |     |     | processes,” |     |     |     |
| --- | --- | ----------- | --- | --- | --- | --- | --- | ----------- | --- | --- | --- |
for mid-infrared IEEE Trans. Electron Devices using standard CMOS IEEE Open J. Solid-State
1,
| 179 | (2019). |     |     |     |     | Circuits | Soc. 198 | (2021). |     |     |     |
| --- | ------- | --- | --- | --- | --- | -------- | -------- | ------- | --- | --- | --- |
D.Chenetal.,“Photon-trapping-enhancedavalanchephotodiodes K.D.Hakkeletal.,“Integratednear-infraredspectralsensing,”
| 254. |     |                |     |     | 257. |     |     |     |     |     |     |
| ---- | --- | -------------- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
|      |     | applications,” |     | 17, |      |     | 13, |     |     |     |     |
for mid-infrared Nat.Photonics 594 (2023). Nat. Commun. 103 (2022).
(cid:129)
| Photonics | Insights |     |     |     | R10-25 |     |     |     |     | 2025 | Vol. 4(4) |
| --------- | -------- | --- | --- | --- | ------ | --- | --- | --- | --- | ---- | --------- |
