# 02 Reconstructive spectrometers: hardware miniaturization and computational reconstruction

- PDF: `docs/refs/papers/02_zhang_2025_reconstructive_spectrometers.pdf`
- Authors: Zhang, Yiru; Yang, Enbo; Yoon, Hoon Hahn; Cheng, Qixiang; Sun, Zhipei; Hasan, Tawfique; Cai, Weiwei
- Year: 2025
- Venue: eLight
- DOI: 10.1186/s43593-025-00101-0

<!-- page: 1 -->

Zhang et al. eLight            (2025) 5:23
https://doi.org/10.1186/s43593-025-00101-0

REVIEW

elight.springeropen.com

Open Access

Reconstructive spectrometers: hardware
miniaturization and computational
reconstruction
Yiru Zhang1†, Enbo Yang1†, Hoon Hahn Yoon2, Qixiang Cheng3,4, Zhipei Sun5,6*, Tawfique Hasan7* and
Weiwei Cai1*

Abstract
Spectrometers serve as indispensable analytical tools across chemistry, materials science, environmental monitor-
ing, medical diagnostics, and beyond. The emergence of reconstructive spectrometers represents a transformative
leap in spectral analysis, combining miniaturized encoding hardware with advanced computational algorithms
to revolutionize conventional approaches. These devices encode unknown spectral data into measurable signals,
for which sophisticated algorithms then decode to reconstruct the original spectrum with high fidelity—all achieved
within an ultra-compact footprint. In this review, we first establish the mathematical foundations governing spectral
encoding and decoding. We then provide a detailed analysis of encoding strategy and state-of-the-art decoding
techniques, followed by recent breakthroughs in hardware design for optimized spectral reconstruction systems.
Finally, we address key challenges and future opportunities, offering insights into how reconstructive spectrometers
may redefine spectroscopy beyond traditional laboratory settings.

Keywords  Decoding algorithms, Inverse design, Joint optimization, Miniaturization, Reconstructive spectrometers

†Yiru Zhang and Enbo Yang contributed equally to this work.

*Correspondence:
Zhipei Sun
zhipei.sun@aalto.fi
Tawfique Hasan
th270@cam.ac.uk
Weiwei Cai
cweiwei@sjtu.edu.cn
1 Key Lab of Education Ministry for Power Machinery and Engineering,
School of Mechanical Engineering, Shanghai Jiao Tong University,
Shanghai 200240, China
2 Department of Semiconductor Engineering, Gwangju Institute
of Science and Technology, Gwangju 61005, Republic of Korea
3 Department of Engineering, University of Cambridge, Cambridge CB2
1PZ, UK
4 GlitterinTech Limited, Xuzhou 221007, China
5 Department of Electronics and Nanoengineering, Aalto University,
02150 Espoo, Finland
6 QTF Centre of Excellence, Department of Applied Physics, Aalto
University, 00076 Aalto, Finland
7 Cambridge Graphene Centre, University of Cambridge, Cambridge CB3
0FA, UK

1  Introduction
Spectrometers  are  sophisticated  analytical  instruments
designed  to  measure  the  interaction  of  light  with  mat-
ter  across  diverse  ranges  of  wavelengths.  Traditional
spectrometers  disperse  light  into  its  component  wave-
lengths to provide detailed information such as chemical
composition,  molecular  structure,  and  surface  texture.
These  devices  play  a  pivotal  role  in  numerous  scientific
disciplines and industries, serving as indispensable tools
for  chemical  analysis,  materials  characterization,  envi-
ronmental  monitoring,  and  biomedical  diagnostics  [1,
2]. However, they typically have large form factors, com-
plex  and  cumbersome  designs,  and  are  expensive,  lim-
iting  their  accessibility  and  application  scopes.  Recent
advancements  in  miniaturization  and  computational
capabilities  have  enabled  the  development  of  compact,
portable,  and  cost-effective  spectrometers,  which  offer
the  advantage  of  portability  while  achieving  competi-
tive  performance  such  as  high  resolution  and  accuracy.

© The Author(s) 2025. Open Access  This article is licensed under a Creative Commons Attribution 4.0 International License, which
permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the
original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or
other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line
to the material. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory
regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this
licence, visit http:// creat iveco mmons. org/ licen ses/ by/4. 0/.

<!-- page: 2 -->

Zhang et al. eLight            (2025) 5:23

Page 2 of 24

These  miniaturized  versions  not  only  expand  the  reach
of  spectroscopic  techniques  to  field-based,  real-time
applications, but also open opportunities for integration
into consumer electronics and handheld devices, thereby
unlocking  significant  market  potential  and  enabling
broader adoption across diverse sectors [3–8].

In  the  realm  of  miniaturized  spectrometers,  many
innovative designs have emerged, each leveraging unique
principles  to  achieve  compactness  while  maintaining
competitive  performance  in  targeted  application  sce-
narios.  These  designs  can  be  broadly  categorized  into
four main types: miniaturized dispersive optics, narrow-
band  filter  systems,  Fourier  transform  interferometers,
and  reconstructive  spectrometers  [9].  Among  these,  the
reconstructive approach stands out as particularly prom-
ising. It typically comprises a hardware encoder (e.g., an
array  of  detectors  with  distinct  spectral  responses)  and
an  algorithmic  decoder,  where  the  former  compresses
and encodes the spectral information into digital signals,
while the latter recovers the unknown spectrum from the
recorded  signals  [10].  By  harnessing  the  power  of  mod-
ern  computational  techniques,  including  compressive
sensing and machine learning, reconstructive spectrome-
ters can achieve good performance, such as high spectral
resolution and accuracy, while maintaining a small physi-
cal footprint [11–15].

On the other hand,  recent  advances in  nanophotonics
and materials science have enabled the creation of highly
efficient  and  compact  detectors.  These  detectors  can  be
engineered  to  have  specific  spectral  responses,  allowing
for  precise  and  reliable  spectral  decoding.  For  example,
a composition-gradient alloyed semiconductor nanowire
can be divided into multiple sections, each with a slightly
different alloy composition, resulting in varying spectral
responses  along  its  length  [16].  Another  notable  break-
through  is  the  application  of  tunable  photodetectors  in
spectrometers. Through thermal or electrical tuning, the
spectral response can be modulated on a single detector,
utilizing materials such as black phosphorus [17], van der
Waals  (vdW)  junctions  [18–21]  and  p–n  junctions  [22,
23], thereby advancing miniaturization toward the reali-
zation  of  a  spectrometer-on-a-pixel.  Building  on  these
innovations,  the  performance  of  reconstructive  spec-
trometers is influenced by two key factors: the design of
the  hardware  encoder,  and  the  effective  implementation
of the algorithmic decoder. We next examine these criti-
cal components in sequence.

First,  the  hardware  encoder,  which  can  be  a  tunable
spectral  component  [17–23]  or  an  array  of  modulating
elements  [24–28]  with  distinctive  spectral  responses,
is  crucial  for  capturing  the  necessary  information  for
spectral  reconstruction.  Minimizing  the  correlation
[24]  between  the  spectral  responses  of  the  detectors  is

advantageous,  as  it  maximizes  the  diversity  of  detec-
tion  outcomes.  Furthermore,  the  design  and  fabrication
of  these  detectors  must  be  optimized  to  balance  perfor-
mance  metrics  including  resolution,  spectral  range,  and
sensitivity  within  miniaturization  constraints  [25–30].
However, manufacturing processes are inherently subject
to  fabrication  tolerances  and  process  variations,  which
can  affect  the  performance  of  the  detectors  [31,  32].  To
address  this,  researchers  simulate  potential  deviations
introduced  during  the  actual  manufacturing  phase,  nar-
rowing  the  gap  between  design  and  real  devices.  Addi-
tionally,  the  employment  of  techniques  such  as  adjoint
sensitivity  analysis  [33]  allows  researchers  to  assess  the
sensitivity  of  target  performance  to  design  parameters
and  proactively  eliminate  structures  that  are  highly  sen-
sitive to these variations. This approach ensures that the
designed encoder exhibits a certain degree of robustness
to  fabrication  uncertainties,  thereby  enabling  consist-
ent and reliable spectral reconstruction even under less-
than-ideal fabrication conditions.

Second, the algorithmic decoder is responsible for pro-
cessing the raw signals collected by the hardware encoder
and  approximating  the  original  spectrum.  This  involves
solving  a  complex  inverse  problem,  typically  formulated
as a linear equation system. Machine learning techniques,
particularly  deep  learning  algorithms,  have  shown  great
promise  in  enhancing  the  accuracy  and  robustness  of
spectral  reconstruction  [34–38].  These  algorithms  can
learn  intricate  patterns  from  large  datasets  and  possess
exceptional  computational  efficiency,  thereby  standing
out as excellent candidates for decoders. To enhance the
generalization  capability  of  the  model,  embedding  prior
physical  information  (e.g.,  through  physics-informed
learning  [39])  within  the  decoding  algorithm  has  been
considered  as  a  strategy  to  reduce  the  over-reliance  on
training  data  and  also  minimizes  unnecessary  computa-
tions  towards  unphysical  solutions,  thereby  improving
the  efficiency,  accuracy,  and  robustness  of  the  model.
To  facilitate  the  deployment  of  decoding  algorithms  on
mobile  platforms,  the  development  of  lightweight  algo-
rithmic models has also drawn significant attention [40].

researchers  can

By  optimizing  both  the  hardware  encoder  and  the
algorithmic  decoder,
significantly
enhance  the  performance  of  reconstructive  spectrom-
eters.  However,  the  true  potential  of  these  systems  lies
in  the  joint  optimization  of  these  two  components.  The
hardware  encoder  and  the  algorithmic  decoder  are  not
independent  entities;  rather,  they  function  synergisti-
cally  to  achieve  high-resolution  and  accurate  spectral
reconstruction.  The  interplay  of  these  components  dic-
tates  overall  system  performance,  making  coordinated
hardware-software  co-design  essential  for  the  develop-
ment  of  next-generation  spectrometers.  This  synergy

<!-- page: 3 -->

Zhang et al. eLight            (2025) 5:23

Page 3 of 24

is  particularly  strengthened  by  recent  advances  in  deep
learning,  which  enable  simultaneous  learning  of  physi-
cal  parameters  of  the  encoder  schemes  and  decoding
algorithms.  After  training  on  datasets,  such  models
can  generate  a  fully  matched  encoder  and  decoder  pair,
exhibiting excellent spectral reconstruction performance
and  possessing  superior  tolerance  to  uncertainties  such
as manufacturing errors and measurement noise.

Distinct  from  prior  comprehensive  review  [9]  that
centered  on  all  miniaturized  spectrometers,  and  build-
ing  upon  previous  studies  that  predominantly  focused
on  the  decoder  [41,  42],  this  review  provides  a  unique
perspective  by  emphasizing  the  joint  hardware-algo-
rithm  optimization  in  reconstructive  spectrometers,  as
well  as  the  emerging  role  of  low-dimensional  materials
and  structures.  We  start  by  outlining  the  fundamentals,
including  mathematical  models,  and  various  encoding
strategies.  Next,  we  examine  decoding  algorithms,  cov-
ering  iterative  reconstruction  and  deep  learning-based
rapid inversion. We then explore encoder design, includ-
ing  forward  modeling,  inverse  design,  and  end-to-end
system design. Finally, we conclude with a summary and
future perspectives.

2   Fundamentals of reconstructive spectrometers
2.1   Mathematical models for encoding and decoding

The signal generated at the detector upon light incidence
can be described mathematically as:

I =

(cid:31)2
∫
(cid:31)1

R((cid:31)) · S((cid:31))d(cid:31),

(1)

I

(cid:31)
 ;

R((cid:31)) represents the spectral response under a spe-
where
cific wavelength
 the corresponding measured signal,
S((cid:31))  the  input  light  intensity  at  λ.  The  upper  and
and
lower  limits  of  integration  define  the  wavelength  range
of  the  detector.  This  equation  essentially  describes  an
encoding  process  in  which  spectral  information  is  con-
R((cid:31))
verted  into  light  intensity.  It  should  be  noted  that
may depend on the input light intensity due to, for exam-
ple,  nonlinear  effects  of  optical  elements  preceding  the
detector  or  the  saturation  effects  of  the  detector  itself
[22]. However, such cases are rarely reported and are not
the  focus  of  this  review.  Equation  (1)  can  be  discretized
and expressed in a matrix form as:

I = R · S.

(2)

R

S

Here,

I
  and

  represents  the  response  matrix  with  dimen-
sions  m × n.
  are  the  vectors  with  dimensions  m
and  n,  respectively.  Unlike  conventional  methods  that
directly measure the intensity of each wavelength, recon-
structive  spectroscopic  devices  aim  to  recover  the  spec-
tral information with fewer measurements, leading to an

R

R

underdetermined  equation  system  for  compressed  sam-
pling  (m < n).  To  form  the  response  matrix
 ,  two  gen-
eral  ways  are  space  domain  sampling  and  time  domain
sampling,  with  rows  of
  corresponding  to  the  spectral
modulation  from  multiple  channels  and  multiple  states
with one channel, respectively. The key to the successful
reconstruction  from  limited  sampling  with  a  compres-
sion  ratio  of  n/m,  which  appears  to  violate  the  Nyquist
sampling theorem, lies in the sparsity of the spectral sig-
nal. This implies that the target spectrum comprises only
a few significant wavelength components as described by:

S = ϕα,

α

(3)
S
 represents the spectrum, ϕ the orthogonal basis
where
in  which  the  spectrum  is  sparse  (note,  it  can  also  be  an
identity matrix), and
 the weight coefficient vector. The
transformed  domain  mentioned  here  can  be  intuitively
interpreted as a set of designed sparse bases, i.e., the col-
umns of the transformed matrix. In other words, a linear
combination  of  a  small  subset  of  these  bases  can  repre-
sent  the  unknown  spectrum.  Therefore,  we  can  recover
spectral information with fewer measurements based on
compressive  sensing  (CS)  theory,  thereby  establishing  a
framework  for  designing  efficient  decoders  that  exploit
sparsity in the transformed domain.

Reconstructive  spectrometers  operate  through  three
sequential  stages:  calibration,  measurement,  and  recon-
struction (Fig. 1). The process begins with calibrating the
spectral response of the encoder to establish the critical
response  matrix  R,  achieved  by  exposing  the  device  to
light with known spectral profiles (Fig. 1a). During meas-
urement  (Fig.  1b),  unknown  spectrum  of  light  is  irradi-
ated  onto  the  detectors,  and  the  corresponding  output
signal  I  is  captured.  Finally,  in  the  reconstruction  stage
(Fig. 1c), the input spectrum is recovered by solving the
linear  system
  (Eq.  2),  where  S  represents  the
reconstructed spectrum. This inversion process leverages
the pre-calibrated matrix R and measured signal I, effec-
tively  translating  compressive  measurements  into  high-
fidelity spectral data through sparse encoding principles.

I = R · S

2.2   Encoding strategy

Compressed  sensing  theory  dictates  that  an  effective
spectral  response  must  exhibit  two  essential  character-
istics:  (1)  sufficient  randomness  and  spectral  variability,
manifested  through  narrow  autocorrelation  bandwidth
(as  quantified  by  the  FWHM  of  the  signal’s  self-similar-
ity  profile),  and  (2)  minimal  cross-correlation  (i.e.,  low
inter-channel  similarity)  between  spectral  channels  [43,
44]. This allows each encoder to capture adequate infor-
mation  in  the  wavelength  domain  and  ensures  a  high
degree  of  independence  between  different  channels,
thereby  achieving  sufficient  sampling  while  improving

<!-- page: 4 -->

Zhang et al. eLight            (2025) 5:23

Page 4 of 24

aa

bb

Scatteringholes

Photo-
detectors

PCslab

Detected signal
（of known inputs）

Electrodes

CCD/CMOS
sensor

Encoder
elements

Photo-
detectors

Detected signal II
（of unknown input）

RR
ii jj
…

R11

R1n

vdWh

Waveguide

II = R • SR • S

cc

y
t
i
s
n
e
t
n
I

Rm1

…

Rmn
Response matrix RR

Reconstructed spectrum SS

λ

Fig. 1  Schematic of the working principle of computational spectrometers. a Learning process (also known as the calibration process). Various
optical elements act as encoders. The response matrix R of the encoders is measured via diverse known spectra. b Measurement process. The
output signal I is detected under an unknown incident light. c Reconstructed spectral information S by computational methods with the data
obtained in the above two processes

reconstruction accuracy. In addition, an ideal encoder is
expected  to  exhibit  sufficient  measurement  bandwidth,
robust  resistance  to  measurement  noise  (reflected  by
a  low  condition  number  of  the  response  matrix),  and
high  efficiency  in  utilizing  optical  energy.  These  charac-
teristics  ensure  superior  performance  of  spectrometers
in terms of sensitivity, stability, and dynamic range. It is
important  to  note  that  the  field  of  spectrometers  cur-
rently lacks a rigorous framework for evaluating encoder
performance. On one hand, performance metrics related
to  the  response  matrix,  such  as  correlation  coefficients
between  matrix  rows,  are  insufficient  to  fully  assess  the
capability  of  the  encoder  to  reconstruct  unknown  spec-
tral features [45]. On the other hand, certain parameters,
such  as  dynamic  range,  are  challenging  to  characterize
using the response matrix alone. Therefore, establishing a
standardized quantitative framework to describe the per-
formance of spectrometers represents a critical issue that
needs to be addressed in the future.

In  recent  years,  researchers  have  developed  various
photonic  structures  with  sophisticated  spectral  modu-
lation  to  explore  encoding  schemes  for  reconstructive
spectrometers.  Based  on  different  encoding  strategies,
we  categorize  the  mainstream  miniature  reconstructive
spectrometers into four groups: (i) interference, (ii) scat-
tering, (iii) diffraction, and (iv) band-gap modulation.

2.2.1   Interference

Various optical interference elements have been demon-
strated as effective encoders for reconstructive spectrom-
eters,  including  multilayer  thin-film  (MTF)  filters  [25,
46,  47],  Fabry-Pérot  (FP)  filters  [27,  48,  49],  waveguides
[31,  50],  microring  resonators  (MRRs)  [15,  51–55],  and
Mach–Zehnder  interferometers  (MZIs)  [52,  56],  etc.
These components achieve complex spectral modulation
by  exploiting  constructive  and  destructive  interference
between  reflected  and  transmitted  light  at  engineered
material  interfaces.  The  transmittance  of  MTFs,  spe-
cifically, is fundamentally determined by the wavelength
and angle of incident light, as well as the designed thick-
ness  and  material  composition  of  each  layer  (e.g.,  air/
alternating  layers  of  silicon  nitride  and  silicon  dioxide/
glass  substrate,  as  shown  in  Fig.  2a). The  spectral  diver-
sity is engineered through lithographic patterning. While
maintaining uniform material composition across layers,
photoresist  masks  enable  selective  layer  deposition  or
etching to create spatially varying configurations [25, 46].
This structural modulation alters optical path differences,
thereby  generating  tailored  spectral  responses.  Recent
advancements  demonstrate  that  integrating  MTFs  with
metasurfaces  can  synergistically  enhance  spectral  con-
trol  through  hybrid  interference-diffraction  effects  [57].
In  contrast,  FP  systems  derive  their  spectral  tuning

<!-- page: 5 -->

Zhang et al. eLight            (2025) 5:23

Page 5 of 24

Fig. 2  Interference optical elements of miniaturized reconstructive spectrometers. a Membrane system of MTF structure with fixed thickness,
and b membrane system of F–P structure with gradient thickness. c A compact spectrometer based on a spiral waveguide. d Schematic of a single
micro-ring resonator spectrometer and the calculated transmission responses of the dual modes. e Schematic of a programmable spectrometer
using multiple unbalanced MZI stages and its working principle. b Reprinted from ref. [49] with permission from ACS. c Reprinted from ref. [31]
with permission under CC BY 4.0. d Adapted from ref. [53] with permission under CC BY 4.0. e Adapted from ref. [56] with permission under CC
BY 4.0

capability  primarily  from  precise  thickness  control  of
individual dielectric or polymer layers (Fig. 2b).

Photonic  structures  with  higher  quality  factors  (Q),
such  as  waveguides  [31,  50],  MRRs  [15,  51–55],  and
MZIs  [52,  56],  are  mainly  fabricated  on  silicon-on-insu-
lator  (SOI)  or  silicon  nitride  (SiN)  platforms,  with  SOI
providing  a  superior  index  contrast  and  a  smaller  foot-
print  while  SiN  provides  better  stability  against  tem-
perature  fluctuations.  Emerging  functional  substrates
like  thin-film  lithium  niobate  are  also  gaining  attention
[58,  59].  These  structures  typically  exploit  the  sensitiv-
ity  of  the  optical  path  difference  (OPD)  to  wavelength,
thereby  causing  light  of  different  wavelengths  to  inter-
fere  and  produce  distinct  detection  signals.  In  multi-
mode waveguides, the characteristic interference pattern
emerges  from  modal  interactions,  enabling  the  recon-
struction  of  the  spectrum.  Therefore,  the  waveguide  is
usually designed with a stratified structure [44] or helical

geometry [31] to ensure adequate optical path length dif-
ference over a certain wavelength range within a compact
device  (Fig.  2c).  However,  the  resulting  elongated  opti-
cal  path  and  curved  structure  of  the  multimode  wave-
guides also introduce a certain level of loss. Alternatively,
a single MRR supporting dual-mode resonances offers a
more  compact  solution  [53],  with  resonant  wavelengths
adjustable through thermal regulation (Fig. 2d). To cover
a broader spectrum with high efficiency, an MRR with a
larger free spectral range [54] or a cascade arrangement
of  MRRs  [51,  52]  can  be  employed.  Similarly,  MZIs  can
also  modify  the  optical  path  length  through  thermal  or
electrical  tuning.  By  cascading  MZI  optical  switches,
it  is  possible  to  freely  switch  the  optical  path  length,
thereby  achieving  an  exponential  increase  in  sampling
channels  within  a  compact  footprint  [51,  56]  (Fig.  2e).
Another  class  of  high-Q  spectral  response,  character-
ized by significant disorder and high sensitivity to initial

<!-- page: 6 -->

Zhang et al. eLight            (2025) 5:23

Page 6 of 24

conditions, has emerged as a highly promising approach
arising  from  the  “chaotic  behavior”  generated  by  multi-
mode mixing and cavity resonance effects. This response
can  be  realized  through  dense  waveguide  arrays  [60],
where  thermally  tuned  temporal  speckle  overcomes  the
limitations  of  traditional  spatial  modes  and  breaks  the
capacity  constraints  of  multimode  interference;  through
heteronuclear  photonic  molecule  systems  [61],  in  which
mode hybridization and spatial symmetry breaking ena-
ble  whispering-gallery  modes  interfering,  generating
disordered  supermodes  that  suppress  spectral  periodic-
ity  and  synergistically  achieve  ultra-high  resolution  and
large  bandwidth;  and  additionally,  chaotic  cavity  struc-
tures  employing  boundaries  shaped  as  Pascal’s  limaçons
[62], etc. Collectively, these approaches advance compu-
tational  spectrometers  towards  becoming  “smaller  and
more comprehensive”.

The  aforementioned  structures  also  present  certain
challenges.  While  reconstructive  spectrometers  based
on filter arrays and Fabry-Perot cavities have matured in
their processes and are easily integrated with CMOS [63],
the  sensitivity  to  incident  light  angles  can  significantly
impact  spectrometer  performance.  The  angular  sensi-
tivity  undoubtedly  elevates  the  precision  requirements
of  optical  paths  during  calibration  processes,  inevitably
introducing  extraneous  errors  in  practical  applications.
The filter configurations inherently induce a certain loss
in light flux for detection systems, consequently affecting
system  dynamic  range  and  sensitivity.  Furthermore,  the
alignment  of  the  filter  with  the  photodetector  imposes
additional  manufacturing  complexities,
introducing
spatial  crosstalk  to  spectrometer  systems.  However,
for  spectral  imaging,  especially  in  systems  operating  at
video-level  imaging  rates,  filter-based  reconstructive
spectrometers  still  retain  advantages  in  cost  and  system
configuration.

On-chip  spectrometers  based  on  structures  such  as
waveguides,  MZIs,  and  MRRs  are  poised  to  become
a  significant  branch  of  reconstructive  spectrometers.
These  spectrometers  can  integrate  various  components
within a single chip and are compatible with the mature
CMOS technologies [64]. Furthermore, through on-chip
switching networks, the spectrometers can achieve active
optical  path  configuration  rather  than  spectral  split-
ting.  However,  these  increasingly  sophisticated  on-chip
interconnections  lead  to  higher  power  consumption.  In
certain compact on-chip configurations, the loss of opti-
cal  power  within  components,  as  well  as  the  crosstalk
between  different  components,  introduces  additional
complexity  to  the  calibration  of  the  devices  (e.g.,  neces-
sitating additional measurements of coupling coefficients
between components). Moreover, for electro-optic mod-
ulation,  the  availability  of  suitable  materials  is  relatively

limited, which adds to the cost of device fabrication, and
also imposes certain constraints on the operational spec-
tral range.

2.2.2   Scattering

In contrast to meticulously designed structures, disorders
can  also  be  harnessed  in  developing  miniaturized  spec-
trometers.  The  fundamental  mechanism  of  these  spec-
trometers relies on light traversing a scattering medium,
which facilitates effective mode mixing by shortening the
mean free path of light transport. Therefore, the scatter-
ing  medium  creates  complex  and  quantifiable  light  pat-
terns (modes). In this context, disorders are intentionally
introduced  in  the  encoder  to  amplify  scattering  effects
(Fig. 3a). As shown in Fig. 3b, broadband light enters the
tailored  structure,  for  instance,  air  holes,  where  strong
scattering  fosters  an  exceptionally  efficient  blending  of
photon  modes  within  a  confined  space  [32,  65–67].  As
the  light  propagates  through  the  disordered  scattering
medium,  it  produces  a  distinct  pattern  with  a  unique
wavelength-dependent  intensity  distribution  at  the  out-
put,  which  can  subsequently  be  utilized  for  reconstruc-
tion  purposes  (Fig.  3c).  Nevertheless,  spectrometers
based  on  disordered  scattering  typically  require  a  sub-
stantial  scattering  area. This  limitation  can  be  mitigated
by  integrating  an  inverse-designed  mode  decomposer,
which can direct specific modes of the incident light into
their designated ports to achieve efficient mode redirec-
tion [66] (Fig. 3d).

While  intense  scattering  promotes  highly  efficient
mode  mixing  within  a  compact  area,  minimizing  light
scattering  leakage  to  combat  decreased  transmission
remains  challenging.  On  one  hand,  the  enhancement  of
resolution necessitates an increase in the OPD of the sys-
tem; on the other hand, larger OPD can lead to increased
scattering  losses  in  the  out-of-plane  direction,  thereby
limiting  the  sensitivity.  Previous  literature  has  demon-
strated that compared to fully random disordered struc-
tures,  the  introduction  of  partially  random  structures
can mitigate out-of-plane scattering, allowing more light
to  reach  the  detectors  [66].  Furthermore,  the  stochastic
nature  of  scattering  structures  raises  the  bar  for  manu-
facturing stability and reproducibility, posing a hurdle for
large-scale  production.  Random  structures  may  exhibit
heightened  sensitivity  to  interference  and  noise  [32],
thus maintaining environmental stability during the cal-
ibration  phase  is  also  a  pertinent  issue  that  needs  to  be
addressed.

2.2.3   Diffraction

As is for diffractive elements, periodic nano- and micro-
structures exhibit exceptional dimensional compactness,
which  is  crucial  for  miniaturizing  spectral  devices.  The

<!-- page: 7 -->

Zhang et al. eLight            (2025) 5:23

Page 7 of 24

Fig. 3  Scattering optical elements of miniaturized reconstructive spectrometers. a A random scattering spectrometer. b Scanning electron
microscope (SEM) images of a random scattering structure. c The transmission matrix of the random scattering spectrometer. d Definition
of the inverse-designed mode decomposer and the simulated electric field intensity profile of the spectrometer. a Reprinted from ref. [65]
with permission under CC BY 4.0. b, c Reprinted from ref. [32]with permission from Springer Nature. d Reprinted from ref. [66] with permission
from John Wiley and Sons

Bragg diffraction in photonic crystals (PC) and the engi-
neered diffraction in metasurfaces both require precisely
patterned  nanostructures,  which  enable  comprehensive
control  of  light’s  amplitude,  phase,  polarization,  and
orbital  angular  momentum  [68].  In  these  devices,  PCs
facilitate the coupling of free-incidence light with lateral
propagation  modes,  leveraging  periodic  nanostructures
to enhance light path reflection [69, 70] (Fig. 4a). Adjust-
ments to lattice constants and apertures alter the trajec-
tory  and  reflection  of  light,  leading  to  complex  optical
phenomena  such  as  transverse  light  bouncing  [71],  lon-
gitudinal Fabry-Pérot resonances [72], guided resonances
[73], and Fano interference [74], collectively contributing
to the richness of spectral characteristics.

In  the  context  of  metasurfaces,  light  modulation  is
achieved  by  varying  the  material,  geometry,  size,  and
period  of  the  periodic  patterns.  Existing  research  has
showcased  a  diverse  array  of  metasurface  patterns,

including  cross-bars  [11,  26],  square  [26],  freeform-
shaped patterns [28] and other geometries. Furthermore,
integrating  active  metasurfaces,  such  as  incorporating
liquid  crystal  [11,  75],  multiple  quantum  well  structures
[76]  and  phase  change  materials  [77],  could  also  allow
encoders with tunable spectral features to capture more
information from light (Fig. 4b) [28, 78]. Based on diverse
tuning principles, such as electrical [11], thermal [79, 80],
optical  [81,  82],  mechanical  [83],  or  chemical  modula-
tions [84], tunable metasurfaces can adjust their spectral
characteristics.  This  enables  spectrometers  to  be  more
flexible  for  measurement  tasks  like  switching  detection
wavelengths  across  broad  bands  or  dynamically  capture
and  enhance  specific  spectral  features  in  spectral  moni-
toring.  The  dynamic  response  of  tunable  metasurfaces
offers  possibilities  for  multi-scenario  spectral  detection.
Additionally,  their  miniaturized  and  highly  integrated

<!-- page: 8 -->

| Zhang et al. eLight            (2025) 5:23  |     |     |     |     | Page 8 of 24 |     |
| ------------------------------------------- | --- | --- | --- | --- | ------------ | --- |
Fig. 4 Diffractive optical elements of miniaturized reconstructive spectrometers. a PC with different geometric characteristics
and the corresponding spectral responses. b Metasurface combined with external field-induced responsivity. c Ultra-simple diffractive structures
comprising solely arbitrarily shaped pinhole. a Adapted from ref. [69] with permission under CC BY 4.0. b Adapted from [11] with permission
from Springer Nature. c Adapted from ref. [86] with permission under CC BY 4.0
nature makes it promising to incorporate them into port- comprising solely an arbitrarily shaped pinhole [86, 87],
| able spectrometers.  |                           |                       | see Fig. 4c. |     |     |     |
| -------------------- | ------------------------- | --------------------- | ------------ | --- | --- | --- |
| With  the            | powerful  light  field    | modulation  capabili- |              |     |     |     |
| ties,  metasurfaces  | enable  multidimensional  | control               |              |     |     |     |
2.2.4  Band‑gap modulation
and detection, offering viable solutions for the parallel
measurement of spectra, spatial, polarization, and other  Low-dimensional  materials,  including  zero-dimen-
| dimensions.  | However,  metasurfaces  | may  demonstrate  |     |     |     |     |
| ------------ | ----------------------- | ----------------- | --- | --- | --- | --- |
sional quantum dots (QDs), one-dimensional transverse
sensitivity to the angle, potentially impacting spectrom- nanowires, and two-dimensional materials (2DMs), have
eter performance [38]. Therefore, precise control over  garnered significant attention in spectrometry as their
incident light angles during the calibration phase is cru- bandgaps can be engineered by compositional or struc-
| cial. Furthermore, in high-speed modulation detection  |     |     | tural changes. |     |     |     |
| ------------------------------------------------------ | --- | --- | -------------- | --- | --- | --- |
scenarios, it is essential to fully consider the effects of
|     |     |     | In  2015,  Bao  | and  Bawendi  | [88]  demonstrated  | the  |
| --- | --- | --- | --------------- | ------------- | ------------------- | ---- |
modulation rates and device response times. In addi- potential of colloidal quantum dots (CQDs) for spec-
tion, tunable devices still encounter challenges such as  trometer  applications  by  precisely  engineering  their
longevity, stability, and tuning range [85]. When integrat- absorption  properties  through  composition,  size,  and
ing these devices into spectrometer systems, the com- shape control (Fig. 5a). While their work significantly
plexity and cost of manufacturing are also significant.
advanced the field and popularized computational spec-
Considering the complexities associated with the fabri- trometer designs based on low-dimensional materials,
cation of high-precision nanophotonic structures, stud- this approach still required an external detector array,
ies have also adopted ultra-simple diffractive structures  limiting further miniaturization [89–92].

<!-- page: 9 -->

Zhang et al. eLight            (2025) 5:23

Page 9 of 24

In  2019,  Yang  et  al.  [16]  demonstrated  a  nanowire
(NW)-based  spectrometer  in  which  the  detector  itself
possessed
inherent  spectral  modulation  capabilities
(Fig.  5b).  The  compositionally  graded  NW  incorporated
38  distinct  units  along  its  axis,  each  exhibiting  tailored
spectral  response,  thereby  eliminating  the  need  for  a
separate  modulation  component  or  external  detector
array.  Further  miniaturization  requires  a  single  detec-
tor  capable  of  generating  multiple  spectral  modulation
functions, eliminating the need for detector arrays while
maintaining  reconstruction  accuracy.  Following  this
principle,  2DM-based  spectrometers  with  time  domain
sampling  (i.e.,  from  multiple  states  with  one  channel)
have  emerged  as  a  viable  solution.  This  approach  has
been  realized  through  three  distinct  photodetector  con-
figurations: mono-2DM [17, 93] (Fig. 5c), twisted bilayer
2DM  [94]  (Fig.  5d),  and  van  der  Waals  heterostructures
[18–20,  95,  96]  (Fig.  5e). These  systems  electrically  tune
spectral  response  by  leveraging  phenomena  such  as  the
Stark effect in black phosphorus (BP), the moiré superlat-
tice effect in twisted bilayer graphene, and the transport-
mediated  photocurrent  assisted  by  interlayer  excitons
or  the  inelastic  band-to-band  tunneling  in  heterojunc-
tions.  The  principle  behind  2DM-based  spectrometers
involves  the  modulation  of  energy  band  structures  and
photoresponse  by  applying  an  external  electric  field.

Furthermore,  leveraging  the  non-volatile  optoelectronic
memory effect [97] induced by interface trap states in van
der  Waals  heterostructures  (vdWHs),  researchers  have
developed functional devices that may enable the integra-
tion of spectral sensing, storage, and processing modules
[21]. These innovations continue to push the boundaries
of
low-dimensional  ultra-miniaturized  spectrometry
toward the realization of spectrometer-on-a-pixel.

In  practical  applications,  tunable  reconstructive
spectrometers  offer  certain  advantages  and  disad-
vantages  over  spatially  arrayed  reconstructive  spec-
trometers.  For  the  latter,  the  angular  sensitivity  and
polarization  sensitivity  of  certain  devices  increase  the
precision requirements of the calibration setup, adding
to  the  calibration  cost.  Additionally,  spatial  misalign-
ment  of  components  and  the  diffraction  effect  intro-
duce  spatial  crosstalk,  which  is  also  an  issue  for  such
systems. In contrast, tunable reconstructive spectrom-
eters, with their single-detector architecture, eliminate
the influence of spatial crosstalk and enable the devel-
opment  of  more  compact  spectral  detection  systems.
However,  the  similarity  of  spectral  responses  across
different tuning states may undermine the reconstruc-
tion  accuracy.  Furthermore,  such  devices  encounter
higher operational overhead to maintain system stabil-
ity  under  dynamic  environmental  conditions  and  face

Fig. 5  Band-gap tunable optical elements of miniaturized reconstructive spectrometers. a CQDs and the transmittance curves varying
with components. b Real-color photoluminescence (PL) image and corresponding spectra of gradient NW. 2DM composed by c mono-2DM, d
twist bilayer 2DM, and e vdWH. a Adapted from Ref. [90] with permission under CC BY 4.0. b Adapted from ref. [16] with permission from AAAS.
c Reprinted from Ref. [17] with permission from Springer Nature. d Reprinted from Ref. [94] with permission from Springer Nature. e Reprinted
from Ref. [18] with permission from AAAS

<!-- page: 10 -->

Zhang et al. eLight            (2025) 5:23

Page 10 of 24

significant  challenges  in  large-scale  manufacturing.
For  example,  in  spectral  devices  utilizing  BP,  which  is
a material prone to degradation in ambient conditions,
the  narrow  bandgap  and  long-range  carrier  interac-
tions  impose  stringent  constraints  on  operating  tem-
perature [17].

2.3   Decoding algorithm

Intuitively,  Eq.  (2)  can  be  solved  with  direct  matrix
inversion  or  via  least  squares  fitting.  In  practice,  the
inversion  problem  formulated  above  is  typically  ill-
posed [9], rendering the naive solution noise-sensitive
and  unstable.  The  underdetermined  linear  equation
system  aims  to  increase  the  compression  ratio,  which
demands  the  development  of  new  spectral  recovery
algorithms  [16,  18,  19].  Recent  proposals  in  the  lit-
erature  include  iterative  and  neural  network-based
methods for precise, high-compression spectral recon-
struction [98, 99].

2.3.1   Iterative reconstruction algorithms

Due to the underdetermined nature of Eq. (2), the inver-
sion  process  is  typically  transformed  into  the  following
optimization problem:

min
S

�RS − I�2

2 + γ L(S)

(4)

R

S
 ,

Here,

I
 are consistent with their definitions in
 , and
Eq.  (2),  and γ  is  a  regularization  parameter  that  can  be
determined  by  the  L-curve  criterion  [100]  or  the  gener-
alized cross-validation method [101]. As a regularization

L

term,
 is used to enforce prior knowledge into the sought
spectrum,  thereby  improving  the  solution  of  the  inverse
problem.  For  example,  total  variation  (TV)  [102]  or  the
 L2 norm (Tikhonov norm) [103] can help to smooth the
reconstructed  results,  the  nuclear  norm  can  promote
low-rank  [104]  solutions,  and  the   L1  norm,   Lp  norm
(0 < p < 1)  or  TV  can  encourage  sparsity  in  the  solutions
[105]. Table 1 summarizes several widely used algorithms
based  on  Eq.  (4),  highlighting  their  key  characteristics
and  applicable  scenarios.  Thus,  we  can  carefully  choose
the regularization term to embed desired characteristics
and  improve  the  accuracy  of  the  reconstructed  spec-
trum  [106,  107].  For  instance,  in  fluorescence  spectros-
copy  or  the  detection  of  quantum  dots,  which  exhibit
smooth  spectral  characteristics,  the  introduction  of   L2
regularization  proves  to  be  effective  [108];  In  chemical
molecular  detection,  where  certain  gas  molecules  pos-
sess sharp absorption peaks, TV regularization is a suit-
able choice; In hyperspectral imaging tasks, the non-local
similarity of spectral images introduce low-rank proper-
ties, making regularizations such as nuclear norm highly
recommended.  It  should  also  be  noted  that  in  scenarios
demanding real-time detection, algorithms characterized
by  greater  simplicity  and  computational  speed  exhibit
distinct  advantages,  whereas  in  the  presence  of  signifi-
cant measurement noise, the robustness of the algorithm
emerges  as  a  critical  evaluation  metric.  Although  we  do
not  delve  into  algorithmic  variants  or  advanced  modifi-
cations,  incorporating  application-specific  spectral  pri-
ors  into  reconstruction  algorithms  is  a  critical  approach
to  strengthening  the  connection  between  algorithm  and
spectrometer performance.

Table 1  Commonly used algorithms for spectral reconstruction tasks. D is a prior constraint matrix such as a difference operator or a
smoothing matrix, among others. D1 denotes the first-order difference operator

Algorithm

Pseudoinverse

LASSO

Tikhonov

Elastic-Net

Quadratic variation

General Tikhonov

Total variation

Fused LASSO

Elastic-D1

General form

(� RS − I�2
2)

min
S

(� RS − I�2

2 + γ1�S�1)

min
S

(� RS − I�2
(� RS − I�2
(� RS − I�2
(� RS − I�2

2 + γ2�S�2
2)
2 + γ1�S�1 + γ2�S�2
2)
2 + γ1�D1S�2
2)
2 + γ1�DS�2
2)

min
S
min
S
min
S
min
S

2 + γ1�D1S�1(cid:30)

S (cid:31)� RS − I�2
min
(� RS − I�2
(� RS − I�2

min
S
min
S
+γ2�S�2

2 + γ3�D1S�2
2)

2 + γ1�S�1 + γ2�D1S�1)
2 + γ1�S�1

Characteristic

High demands on the properties of matrix R
Sensitive to noise

Effective for sparse signal
Strong robustness against noise

Effective for smooth and continuous broadband signals

Effective for sparse and continuously smooth signals

Conducive to Gaussian-like signal reconstruction

Signal-dependent D selection
Enhanced universality

Effective for piecewise smooth signals
Preserving edge information

Effective for smooth signal with certain sparsity

Suitable for complex mixed signals with diverse characteristics

<!-- page: 11 -->

Zhang et al. eLight            (2025) 5:23

Page 11 of 24

Besides,  we  can  obtain  the  sparse  representation  of
by  selecting  an  appropriate  sparse  basis  and  combining
Eqs. (3) and (4). Then, the optimization problem defined
in Eq. (4) can be converted to:
�Rϕα − I�2
2 + γ L(α).

min
α

S

(5)

Common  sparse  bases,  such  as  Gaussian  bases,  have
proven  to  be  effective  for  spectral  reconstruction.  How-
ever,  the  limited  flexibility  of  these  pre-defined  sparse
bases  may  hinder  the  reconstruction  performance,  par-
ticularly for more complex and uncommon spectral data.
Therefore,  some  data-driven  methods,  like  dictionary
learning  [109],  have  been  proposed,  which  support  the
customization  of  sparse  bases  from  the  existing  train-
ing data. Once the sparse bases and regularization terms
are determined, the optimization problem Eq. (5) can be
solved  using  iterative  algorithms  such  as  greedy  [110–
113] and convex optimization [114–116] algorithms.

Note  that  nearly  all  the  algorithms  mentioned  above
belong  to  iterative  reconstruction  algorithms,  and  their
intricate  iterative  nature  requires  enormous  computa-
tional resources, preventing their use in scenarios requir-
ing  rapid  or  even  real-time  spectral  sensing.  Although
dictionary  learning  has  shown  improvement  in  recon-
struction  speed,  it  is  essentially  a  linear  model,  which
may  be  insufficient  to  capture  the  complex  nonlinear
characteristics and variations in spectral data. A nonlin-
ear and computationally efficient model is more appeal-
ing, and the neural network introduced in the following
subsection is well-suited for this purpose.

2.3.2   Rapid inversion via deep learning algorithms

A  neural  network  is  an  assembly  of  layered  mathemati-
cal  operations  that  mimics  the  structure  and  function-
ality  of  biological  neural  networks.  It  consists  of  a  large
number  of  interconnected  artificial  neurons,  which  are
mathematical  functions  that  take  one  or  more  input
values,  perform  a  non-linear  operation  on  the  weighted
sum of these inputs, and produce an output value. Dur-
ing  the  training  stage,  the  input  data  is  encoded  by  the
neural network during forward propagation, and the net-
work  continuously  updates  its  parameters  through  the
backpropagation  process  by  minimizing  a  loss  function,
finally  allowing  it  to  perform  tasks  accurately  according
to  requirements.  The  loss  function  typically  represents
the deviation between the output of the network and the
expected  output  (ground  truth).  Additional  regulariza-
tion  terms  can  be  incorporated  to  impose  constraints
on the output data which is similar to the case in Eq. (4).
Despite  the  requirement  for  large-scale  training  data
and extensive computational resources during the train-
ing phase, the neural network enables rapid and accurate

reconstruction of spectral information once the training
is finalized.

In  the  task  of  spectral  reconstruction,  Multilayer  Per-
ceptron  and  Convolutional  Neural  Networks  (CNNs)
have  been  widely  applied.  While  purely  data-driven
methods are prone to overfitting, incorporating domain-
specific  constraints  can  mitigate  unphysical  solutions
and  improve  computational  efficiency.  Therefore,  incor-
porating  a  physical  model  for  preprocessing  the  meas-
urements  [89,  117,  118]  or  introducing  regularization
terms in the loss function [119] is often a more effective
strategy.  In  addition,  due  to  the  scarcity  of  large-scale
spectral  datasets,  small-data  learning  theory  [120]  and
the unfolded networks, also known as the plug-and-play
framework [121–123], may also provide important direc-
tions  for  future  development  of  spectral  reconstruction
techniques  [124,  125].  In  spectral  reconstruction  tasks
involving  image  processing,  network  architectures  such
as  U-Net  [119,  126]  and  Transformers  [98,  127]  have
achieved  outstanding  results  due  to  their  excellent  fea-
ture  extraction  capabilities.  Moreover,  a  new  concept
called ‘neural spectral fields’ (NSF) has recently been pro-
posed  to  reconstruct  the  spectrum  [23].  The  proposed
method is implemented on a spectrometer platform with
bandgap modulation. In their work, the authors trained a
feature extractor to capture deep features from the meas-
ured current–voltage curves. These curves exhibit unique
variations  based  on  the  characteristics  of  the  spectrum,
such as specific turning points or distinctive shapes, ena-
bling the extraction of features that represent the spectral
properties. The extracted features, combined with wave-
length  information  encoded  through  positional  encod-
ing,  are  then  fed  into  a  multilayer  perceptron,  which
decodes  the  input  into  a  continuous  spectral  function.
Finally, the reconstructed spectrum is refined by impos-
ing  physical  constraints  to  ensure  accuracy.  Compared
with  traditional  spectral  reconstruction  algorithms,
which produce discrete spectrum, the NSF could gener-
ate continuous spectral functions, giving it an advantage
in high-resolution spectral reconstruction. Moreover, the
feature  extractor  and  physical  constraints  enhance  the
model’s  generalization  beyond  purely  data-driven  algo-
rithms and boost the accuracy of spectral reconstruction.
Many  of  the  aforementioned  models,  despite  their  good
performance  in  reconstruction,  are  relatively  complex
and  difficult  to  support  on  portable  devices.  To  achieve
computational  resource  deployment  on  such  platforms,
a lightweight model based on binarization, BiSRNet [40],
may be a viable solution.

<!-- page: 12 -->

Zhang et al. eLight            (2025) 5:23

Page 12 of 24

3   Design of encoders
As a critical determinant of spectral reconstruction qual-
ity,  encoder  design  remains  a  central  optimization  chal-
lenge  in  miniaturized  spectrometers.  The  ideal  encoder
must simultaneously satisfy two requirements: (1) estab-
lishing  orthogonal  spectral  response  patterns  to  maxi-
mize  information  encoding  capacity,  and  (2)  translating
the designed response characteristics into physically real-
izable devices. These requirements have directed research
efforts  into  two  complementary  approaches:  forward
modeling  (predicting  spectral  responses  from  known
device  parameters,  e.g.,  structure  and  composition)  and
inverse  design  (deriving  optimal  structures  for  target
spectral responses). Although these two approaches have
not yet been widely adopted in spectrometer design, they
have been extensively applied in the design and response
prediction  of  various  photonic  structure.  Given  their
exceptional  capability  to  establish  structure-response
relationships, we posit that these techniques can be read-
ily adapted to spectrometer design. While comprehensive
reviews  have  thoroughly  documented  these  method-
ologies and their recent implementations [128–137], our
discussion  is  confined  to  their  fundamental  conceptual
principles,  aiming  to  provide  insights  for  spectrometer
design.

Moreover,  the  performance  of  a  reconstructive  spec-
trometer  depends  not  only  on  the  spectral  response
matrix  (determined  by  the  hardware  encoder)  but  also
on  the  inversion  algorithm.  This  dual  dependency  sig-
nificantly  increases  the  complexity  and  workload  of
designing  a  spectrometer  system  compared  to  focusing
on  just  one  of  these  components.  The  emerging  end-
to-end  design  paradigm  [34]  offers  particular  promise
by  co-optimizing  physical  encoder  configurations  with
algorithmic  reconstruction  processes
through  uni-
fied  computational  frameworks.  This  holistic  approach
addresses  the  fundamental  challenge  of  aligning  hard-
ware  capabilities  with  computational  requirements,
a  critical  alignment  often  overlooked  in  component-
focused  designs.  Notably,  despite  its  transformative
potential  for  spectrometer  development,  current  litera-
ture lacks substantive discussions on end-to-end system
optimization  strategies,  a  gap  this  review  specifically
aims to address through subsequent analysis.

3.1   Forward modeling

Forward modeling typically involves predicting the opti-
cal  characteristics  of  a  given  photonic  structure,  with
a  special  focus  on  spectral  response  properties.  Due  to
the intricate light-matter interactions, this mapping pro-
cess  often  necessitates  complex  numerical  simulations.
In  conventional  methods  such  as  finite-element  method
[138, 139], finite difference time domain method (FDTD)

[140], rigorous coupled wave analysis (RCWA) [141, 142],
and transfer matrix method (TMM) [143, 144], the calcu-
lation  process  is  typically  time-consuming.  Fortunately,
the  development  of  neural  networks  has  significantly
enhanced  the  efficiency  of  forward  modeling.  By  incor-
porating  the  physical  parameters  of  the  device  or  the
images of each unit cell in periodic structures as inputs,
neural  networks  can  serve  as  surrogate  models  to  pre-
dict  the  device’s  optical  responses  (such  as  absorption/
transmission  spectra)  and  compare  them  against  prede-
fined labels. Subsequently, through backpropagation, the
network  parameters  are  updated,  thereby  enabling  the
trained neural network to predict the optical response of
a given device.

Figure  6  presents  a  study  that  predicts  the  absorp-
tion  spectrum  of  plasmonic  structures  from  their  2D
images  [145].  By  flattening  the  3D  structure  and  com-
bining  CNNs  with  recurrent  neural  networks  (RNNs),
the trained surrogate model can output predictions with
high  accuracy.  In  addition,  the  surrogate  model  is  also
capable of predicting transmission and reflection spectra
[146], as well as inferring spectral information of similar
structures [147]. It can even uncover the impact weights
of  structural  parameters  on  the  response  [148]  and  the
latent  design  space  [149].  Surrogate  models  may  not
completely  surpass  traditional  Maxwell  solvers  in  terms
of accuracy, but they typically exhibit excellent predictive
accuracy and computational speed [145, 150, 151]. There-
fore, in specific design tasks, forward modeling based on
neural networks offers a superior choice.

However,  generating  large-scale  training  data  through
numerical  simulation  is  time-consuming,  and  the  accu-
racy and robustness of the model largely depend on the
training  data’s  quality.  Physics-Informed  Neural  Net-
works  (PINNs),  as  a  type  of  neural  network  for  solv-
ing  nonlinear  partial  differential  equations,  may  offer  a
potential solution [39, 152, 153]. By incorporating physi-
cal laws into the loss function, PINNs can learn the phys-
ical constraints between structure and response, thereby
enabling  the  development  of  models  with  greater  gen-
eralization  capabilities  using  fewer  training  data.  Con-
sidering the inherent demand for training data in neural
networks and the challenges associated with model con-
vergence  during  the  training  process,  publicly  available
datasets or surrogate models are highly beneficial for for-
ward modeling [131, 135, 137].

3.2   Inverse design

Inverse  design  is  an  increasingly  popular  approach  in
the  field  of  nanophotonics  and  photonic  device  design.
Contrary  to  forward  modeling,  the  inverse  design  aims
to  generate  the  desired  device  structures  with  tailored
optical  responses.  This  approach  often  functions  as  an

<!-- page: 13 -->

Zhang et al. eLight            (2025) 5:23

Page 13 of 24

Fig. 6  Forward modeling of various neural network architectures. Image processing can predict the absorption curve from the 2D image of a given
structure. The figure illustrates two distinct structures serving as inputs to neural networks, resulting in different absorption curves, where the neural
networks are a combination of CNN and RNN. Reprinted from Ref. [145] with permission under CC BY 4.0

inverse  modeling  tool,  establishing  a  direct  mapping
between  target  optical  behaviors  and  the  correspond-
ing device architectures. In addition, when metrics such
as  efficiency  are  prioritized,  inverse  design  enables  an
objective-driven  framework  for  structural  refinement.
This  framework  iteratively  adjusts  design  parameters  to
ensure  the  figure  of  merit  (FOM)  meets  the  predefined
performance targets [44, 154–156].

3.2.1   Inverse modeling

In  the  context  of  forward  modeling,  the  response  cor-
responding  to  a  nanostructure  can  be  determined  by
solving  Maxwell’s  equations  using  numerical  meth-
ods. Conversely, in inverse modeling, the mapping from
response to nanostructures is often a complex, nonlinear
transformation without explicit guiding equations. Neu-
ral  networks,  however,  can  learn  this  implicit  nonlinear
mapping  in  a  data-driven  manner,  making  them  a  pow-
erful  tool  for  inverse  modeling.  A  common  challenge  in
inverse  modeling  is  the  one-to-many  problem,  where  a
single optical response may correspond to multiple struc-
tures. This  ambiguity  can  lead  to  difficulties  in  converg-
ing  the  inverse  model.  Initially,  this  issue  was  addressed
by combining forward modeling and inverse design in a
tandem  architecture  [29],  where  the  structural  param-
eters  generated  by  the  inverse  network  were  fed  into  a
pre-trained forward network to obtain predicted optical
responses (see Fig. 7a, b). The loss function was defined
as  the  mean  square  error  between  input  and  output

responses,  effectively  addressing  the  non-convergence
issue  by  circumventing  the  non-uniqueness  of  photonic
structures.  As  research  has  progressed,  various  genera-
tive  models,  including  generative  adversarial  networks
(GANs)  [157–159],  have  been  implemented  in  inverse
modeling,  demonstrating  promising  performance  in  the
prediction and generation of structures.

Generative  Adversarial  Networks  are  generative  mod-
els comprising a generator and a discriminator. The gen-
erator  aims  to  produce  new  samples  that  resemble  real
data, while the discriminator tries to distinguish between
samples  created  by  the  generator  and  real  data.  These
two models are trained in an adversarial manner, allow-
ing the generator to continuously improve the quality of
the produced samples, while the discriminator enhances
its  ability  to  discriminate  between  real  and  generated
samples.  Ultimately,  the  generator  is  capable  of  produc-
ing  highly  realistic  samples  that  are  difficult  for  the  dis-
criminator  to  distinguish  [159,  161,  162].  In  the  context
of  designing  metasurfaces  [157],  a  GANs-based  system
includes a Generator, Critic, and Simulator, as illustrated
in  Fig.  7c. The  Generator  takes  the  target  spectrum  and
noise  as  inputs  to  produce  the  desired  geometric  pat-
terns. The  Critic  and  Simulator  then  evaluate  these  pat-
terns to measure both the distribution distance between
the  generated  and  real  patterns  and  the  discrepancy
between the spectral response of the generated structure
and  the  input  spectrum.  The  network  is  subsequently
optimized  by  minimizing  the  outputs  of  the  critic  and

<!-- page: 14 -->

Zhang et al. eLight            (2025) 5:23

Page 14 of 24

Fig. 7  Schemes of inverse modeling. a tandem network for solving the one-to-many problem. b Deep-learning-assisted inverse design of core–
shell nanoparticles. c Generative model for inverse design of metasurfaces. d The data generated by the generator can be fed back to the neural
networks for retraining. a Reprinted from Ref. [29] with permission from ACS. b Reprinted from Ref. [160] with permission under CC BY 4.0. c
Reprinted from [157] with permission from ACS. d Reprinted from [159] with permission from ACS

simulator,  ultimately  enabling  the  direct  generation  of
structures from the specified spectrum. Furthermore, the
patterns  generated  by  the  generator  can  serve  as  addi-
tional  training  data  after  topological  refinement,  reduc-
ing  the  dependence  of  the  neural  network  on  training
datasets, as shown in Fig. 7d. In addition to GANs, varia-
tional autoencoders, as another type of generative model,
have also achieved promising results in inverse modeling
[163].

3.2.2   Inverse design for device optimization

When optimizing device structure, the primary goal is to
ensure  that  the  FOM  of  the  designed  device  aligns  with
predetermined  performance  specifications.  This  design
approach, paradoxically, operates in a forward direction:
it  initiates  by  calculating  the  FOM  of  an  existing  struc-
ture and then iteratively adjusts the structural parameters
according to the FOM, until the final structure meets the
desired criteria.

To  accomplish  this,  two  primary  strategies  exist.
Firstly,  evolutionary  algorithms  such  as  genetic  algo-
rithms [164] or particle swarm optimization (PSO) [165]
can  be  employed,  progressively  refining  the  candidate
designs  through  evolutionary  iterations.  Genetic  algo-
rithm  is  a  typical  heuristic  method  that  simulates  the
biological  evolution  process  to  randomly  test  and  itera-
tively  optimize  the  initial  distribution  of  solution  space,

gradually  refining  the  solutions  to  the  problem.  Particle
swarm  optimization  is  an  optimization  algorithm  based
on  swarm  intelligence,  possessing  strong  global  search
capabilities  and  fast  convergence  rates.  Due  to  the  high
computational cost of solving Maxwell’s equations, these
methods  require  testing  a  large  number  of  solutions  to
find satisfactory optimization results, thus incurring sig-
nificant computational overhead. Alternatively, gradient-
based  optimization  methods,  such  as  adjoint  method
[130] or level set methods [166], could be used to utilize
the  gradients  of  the  FOM  with  respect  to  device  struc-
tural  parameters  to  guide  parameter  optimization.  The
level set algorithm is a numerical method based on par-
tial  differential  equations,  used  to  describe  the  contour
changes  of  objects  with  respect  to  specified  variables.
The  adjoint  method,  by  solving  the  adjoint  equation,
can  compute  the  derivatives  of  all  design  parameters
regardless  of  their  quantity,  thus  transforming  complex
multivariable optimization problems into a more compu-
tationally efficient form.

For the inverse design of photonic devices, the follow-
ing steps are typically used: firstly, it is essential to define
the  FOM  based  on  requirements,  such  as  maximizing
transmittance  or  minimizing  losses.  Subsequently,  the
device  model  is  constructed.  On  one  hand,  the  device
structure needs to be modeled and initialized, which can
be  described  with  a  few  parameters  to  fully  determine

<!-- page: 15 -->

Zhang et al. eLight            (2025) 5:23

Page 15 of 24

the  device  configuration,  or  the  geometric  shape  can  be
converted  into  pixel-like  elements  to  enhance  design
flexibility. On the other hand, it is essential to model the
interaction  between  the  light  field  and  the  device,  cal-
culate the FOM based on the physical model, and itera-
tively  optimize the FOM using algorithms, continuously
updating  design  parameters  until  meeting  the  require-
ments.  Besides,  considering  the  feasibility  of  the  device,
employing  quantization  algorithms  to  regularize  the
device structure or using convolution filters to blur small
structural  features  are  effective  strategies  [136],  despite
inevitably  influencing  the  FOM.  In  the  design  of  recon-
structive  spectrometers,  the  performance  often  necessi-
tates the evaluation through computing the responses of
a set of devices (or different states of one device), leading
to  higher  computational  complexity.  Furthermore,  the
lack of a comprehensive evaluation system for such spec-
trometers poses a challenge for defining the FOM.

In the work of on-chip spectrometers [44], the inverse
design  of  stratified  waveguide  filters  was  accomplished
using PSO. By utilizing the autocorrelation of individual
filter  responses  and  cross-correlation  between  different
filters  as  the  FOM  for  optimization,  their  design  meth-
odology enables the generation of a minimally correlated
filter  set.  This  approach  effectively  suppresses  spectral
crosstalk  between  adjacent  channels,  thereby  enhanc-
ing  the  overall  spectral  resolution  of  the  system.  Simi-
lar  approaches  have  also  been  applied  in  reconstructive
spectrometers  enabled  by  a  film  encoder  [167].  For  the
inverse  design  of  spectrometers  relying  on  scattering
from  disorders  [66],  Maxwell’s  equations  are  employed
as  physical  constraints  for  structure  generation.  After
determining  the  characteristic  modes  of  the  output
port,  structures  that  meet  the  constraints  are  iteratively
screened,  ultimately  yielding  a  solution  that  satisfies  the
requirements.  Despite  the  relative  scarcity  of  inverse
design  of  spectrometers  based  on  gradient-based  meth-
ods,  related  methodologies  have  been  applied  to  design
other  photonic  devices,  including  metasurfaces  [168–
170],  metalenses  [171],  waveguides  [172]  and  photonic
crystal structures [173].

The  evolutionary  algorithms  are  capable  of  compre-
hensively  exploring  the  solution  space,  thereby  holding
the  promise  of  finding  the  global  optimum.  However,
this  comes  at  the  cost  of  a  longer  optimization  pro-
cess.  For  gradient-based  optimization  algorithms,  the
adjoint  method  facilitates  the  computation  of  gradients,
enhancing  computational  efficiency.  Yet,  the
inher-
ent  nature  of  gradient  algorithms  makes  them  prone  to
converging  to  local  optima.  Both  methodologies  iterate
in  a  loop  through  forward  modeling,  ultimately  accom-
plishing inverse design. Thus the speed of forward mod-
eling  largely  dictates  the  computational  speed  of  the

algorithms. Currently, there are relatively few reports on
the inverse design of spectrometers, likely due to compu-
tational complexity. Therefore, training a neural network
as  a  surrogate  model  for  the  forward  process  to  reduce
the  computational  resource  required  in  each  iteration
would be beneficial for inverse design.

3.3   End‑to‑end design for spectrum system

In previous discussions, the encoder and backend recon-
struction algorithms (i.e., the decoder) were regarded as
separate  entities.  Although  CS  theory  establishes  a  con-
ceptual  bridge  between  the  two,  the  algorithms  them-
selves  have  not  been  directly  considered  during  the
device optimization process, leading to obstacles towards
achieving encoder-decoder coupling.

The  end-to-end  design  paradigm  is  highly  dependent
on  neural  networks,  which  can  comprehensively  model
task scenarios and leverage backpropagation to optimize
various  components  of  the  system.  This  approach  has
been widely adopted in the field of computational optics
[34–37].  For  reconstructive  spectrometers,  end-to-end
design necessitates the construction of a physical model
based  on  the  encoding  process,  as  well  as  the  develop-
ment  of  a  forward  model  to  predict  spectral  responses
from  device  structure  and  a  decoder  to  reconstruct  the
spectrum, as shown in Fig. 8a. Ensuring the entire model
is differentiable or at least allowing for gradient compu-
tation  is  crucial  for  effective  backpropagation.  During
training,  known  spectra  are  fed  into  the  neural  network
as  inputs.  These  spectra  are  encoded  according  to  the
spectral  responses  generated  by  the  device  structure,
and  then  reconstructed  through  the  decoder.  By  evalu-
ating the discrepancies between the reconstructed spec-
tra and the original inputs, a loss function is formulated.
Through  backpropagation,  this  process  simultaneously
optimizes  both  the  decoder  parameters  and  the  device
structure,  enhancing  overall  performance.  Compared  to
inverse design, this approach minimizes reliance on heu-
ristic  tuning  of  the  FOM  and  explores  optimal  design
configurations within a larger solution space.

This  integrated  co-optimization  fundamentally  differs
from  inverse  design  approaches,  where  hardware  struc-
tures and software algorithms are developed sequentially
rather than concurrently. The difference between the two
lies in the fact that in end-to-end design, the optical ele-
ment  structure  undergoes  updates  during  backpropaga-
tion, which in turn modifies the spectral response based
on structural changes. This ensures the iterative updates
of  the  spectral  response  are  always  constrained  by  the
physical structure during the training process. Within the
sequential design paradigm, a series of spectral response
functions  with  desirable  properties  can  be  designed
based  on  the  orthogonality  of  the  spectral  response.

<!-- page: 16 -->

Zhang et al. eLight            (2025) 5:23

Page 16 of 24

Fig. 8  End-to-end design for spectrum system. a Schematic of the parameter constrained spectral encoder and decoder design framework. b
End-to-end design framework which can consider different incident angles. Under this framework, the SFP filter array and the decoder are jointly
designed. c Schematic of trainable coupled resonance layer in d-ALFRED. a Reprinted from Ref. [174] with permission from John Wiley and Sons. b
Reprinted from Ref. [38] with permission from OSA. c Reprinted from Ref. [175] with permission under CC BY 4.0

However, the structures obtained by inverse design based
on these spectral responses may not be physically realiza-
ble. In other words, it is difficult to judge the feasibility of
the generated structures through their spectral response
alone.  By  restricting  the  range  of  variation  of  structural
parameters  or  adding  other  structural  constraints,  for
example, limitations or tolerances of the fabrication pro-
cess,  end-to-end  design  can  ensure  structural  feasibil-
ity, although this may inevitably lead to some loss to the
spectral orthogonality.

In constructing an end-to-end network forward model,
there  is  a  significant  reliance  on  the  nonlinear  mapping
capacities  of  neural  networks.  As  mentioned  earlier,
this  imposes  stringent  requirements  on  the  quantity
and  quality  of  the  training  data.  To  address  this  prob-
lem, incorporating physical information into the forward
model  can  alleviate  the  heavy  demand  for  data  volume
while simultaneously mitigating overfitting issues. Physi-
cal  models  of  relatively  simple  structures,  such  as  MTF

can  be  directly  embedded  into  the  forward  model.  An
encoded  filter  composed  of  a  superposition  Fabry-Pérot
(SFP)  resonance  cavity  with  the  learning  of  the  param-
eters of the SFP encoder and neural network decoder in
an end-to-end manner was presented in Fig. 8b [38]. By
incorporating the TMM in the encoding layer, the spec-
tral transmittance of the filter structure can be computed
directly using analytical equations, removing the need for
a large dataset of structure-transmittance pairs.

Designing  metasurfaces  poses  unique  challenges  due
to the non-differentiable nature of the mapping between
structure  and  spectral  response,  increasing  the  integra-
tion  complexity  of  physical  information  while  main-
taining  differentiability  for  backpropagation.  Recent
developments  like  d-ALFRED  [175]  have  helped  by
embedding  differentiable  coupled-mode  equations,
allowing neural networks to learn the mapping between
metasurface  structures  and  spectral  response  (see
Fig. 8c), and facilitating the prediction of responses from

<!-- page: 17 -->

Zhang et al. eLight            (2025) 5:23

Page 17 of 24

structural  parameters.  Other  methods,  including  the
incorporation  of  automatic  differentiation  within  Max-
well solvers (such as FDTD, RCWA) or the improvement
of adjoint methods to solve for gradients [170, 176–178]
can achieve differentiability in the backpropagation, facil-
itating end-to-end design for spectrum systems.

The  core  of  end-to-end  design  lies  in  establishing  a
differentiable  forward  model,  particularly  the  mapping
from  structure  to  spectral  properties.  Thus,  techniques
like PINNs used in forward modeling can be adapted for
this purpose. Furthermore, the availability of large-scale,
open-access datasets correlating metamaterial structures
with  spectral  responses  [129,  137]  could  dramatically
accelerate  research  by  reducing  reliance  on  computa-
tional or experimental data generation.

Recent studies have begun to focus on integrating auto-
mated  differentiation  with  the  finite  element  method,
thereby  achieving  efficient,  differentiable  solvers  for
Maxwell’s  equations  [170–172,  176–179].  It  is  worth
mentioning that the use of the adjoint method to calcu-
late gradients for backpropagation in photonics may not
be  advantageous  in  the  end-to  end  design  of  spectrom-
eter  systems. The  adjoint  method  involves  an  additional
electromagnetic  simulation  to  obtain  the  gradients  of
the FOM with respect to various input structural param-
eters.  This  approach  is  typically  applicable  when  there
are  numerous  design  parameters  as  inputs  and  a  single
scalar FOM as output [180]. However, once the number
of output parameters increases, as in the case of spectral
responses across multiple channels in a spectrometer sys-
tem,  the  computational  cost  associated  with  the  adjoint
method becomes prohibitively expensive.

Beyond  computational  bottlenecks,  another  criti-
cal  challenge  in  end-to-end  design  lies  in  bridging  the
gap  between  simulation  and  fabrication.  Zheng  et  al.
[181] introduce the concept of neural lithography, which
simulators
integrates  pre-trained  photolithography
into  optical  design  frameworks  to  address  deviations
between  idealized  and  practical  lithographic  processes.
By  employing  data-driven  methodologies,  fabrication
feasibility  constraints  allow  for  more  precise  simulation
during  the  design  phase,  achieving  the  development  of
comprehensive  and  intelligent  end-to-end  design  sys-
tems.  However,  larger  dataset  requirements,  increased
sensitivity to data noise, and insufficient theoretical foun-
dations  remain  critical  obstacles.  Despite  the  numerous
challenges  outlined  above,  end-to-end  design  offers  an
intuitive  and  powerful  solution  for  future  spectrometer
design, offering significant guidance for bridging the gap
between simulation and real-world scenarios.

4   Conclusions and outlook
Recent  advancements
in  miniaturized  spectroscopic
systems  have  revolutionized  traditional  spectral  analy-
sis  paradigms.  This  review  synthesizes  interdisciplinary
progress  in  reconstructive  miniaturized  spectrometers,
encompassing  mathematical
frameworks,  hardware
innovations, and end-to-end design strategies that unify
optical encoding with computational reconstruction. We
began by establishing the mathematical framework. Four
distinct  encoding  strategies  spanning  interference,  scat-
tering,  diffraction,  and  band-gap  modulation  were  ana-
lyzed, highlighting their unique mechanisms for spectral
modulation  and  trade-offs  in  resolution,  sensitivity,  and
fabrication  complexity.  Innovations  in  decoding  algo-
rithms, particularly deep learning-based rapid inversion,
were discussed as key enablers of high-accuracy spectral
recovery  under  constrained  computational  resources.
Equally  transformative  is  the  emerging  paradigm  of
end-to-end  encoder-decoder  co-design.  By  implement-
ing differentiable physical models within neural network
frameworks,  researchers  can  achieve  joint  optimization
of spectral modulation elements and reconstruction algo-
rithms  with  algorithmic  robustness.  Collectively,  these
advances are driving the transition from bulky benchtop
systems to ultra-compact, field-deployable spectrometers
capable of real-time, high-fidelity spectral analysis across
diverse applications.

It  should  also  be  noted  that  comprehensive  perfor-
mance  evaluation  requires  consideration  of  multiple
parameters,  including  bandwidth,  sensitivity,  dynamic
range, and long-term stability. While reconstructive spec-
trometers excel in miniaturization and cost-effectiveness,
their performance characteristics may vary across differ-
ent  operational  contexts  and  are  typically  optimized  for
specific  use  cases.  In  recent  years,  an  increasing  num-
ber  of  novel  designs  have  been  proposed  to  address  the
inherent trade-offs among physical size, resolution, band-
width,  and  spectral  channel  density  in  computational
spectrometers, yielding successful outcomes [60–62, 182,
183]. The concurrent reduction in footprint and enhance-
ment  in  resolution  with  wider  bandwidth  demonstrate
that  these  devices  can  achieve  some  performance  met-
rics (e.g., resolution) comparable to that of conventional
systems in targeted scenarios while occupying orders-of-
magnitude smaller scales as illustrated in Fig. 9a.

In  Fig.  9b  we  present  a  timeline  of  key  breakthroughs
over the past 5 years, highlighting the rapid advancement
in  this  field.  The  evolution  of  spectrometer  technology
has  increasingly  emphasized  tunability  and  reconfigur-
ability as essential features for compact, high-resolution,
and  versatile  spectral  sensing.  This  is  achieved  through
strategies  that  enable  dynamic  spectral  control  without
relying  on  fixed  optical  components.  Electrical  tuning

<!-- page: 18 -->

Zhang et al. eLight            (2025) 5:23

Page 18 of 24

of material properties plays a key role, as seen in van der
Waals  junctions  such  as  MoS₂/WSe₂  heterostructures,
where  gate-tunable  interlayer  transport  enables  sub-
nanometer resolution from 405 to 845 nm [18]. Similarly,
black phosphorus photodetectors use the Stark effect for
electrically controlled bandgap tuning in the mid-infrared

(2–9  μm)  [17].  Photonic  circuit  reprogramming  offers
another  pathway,  exemplified  by  Mach–Zehnder  inter-
ferometer  networks  integrated  with  micro-ring  resona-
tors,  which  use  thermo-optic  tuning  to  achieve  30  pm
resolution over a 115 nm bandwidth [51].

Fig. 9  The progress of reconstructive spectrometers in recent years. a Comparative analysis of resolution, bandwidth, footprint, and detector
characteristics in miniaturized reconstructive spectrometers. The plotted data encompass both devices (color-coded) and reference (numbered
in parentheses). Footprint measurements are restricted to optical components essential for light resolution and detection, excluding auxiliary
elements such as electronic circuitry or external packaging. Note that the bandwidths for [52, 64, 65] (covered by the data points) are 12 nm,
350 nm, and 15 nm respectively. b Timeline illustrating key breakthroughs for reconstructive spectral systems over the past 5 years. Images are
reprinted from refs. [17, 51, 61, 93, 99, 182, 185] with permission from Springer Nature, Ref. [66] with permission from John Wiley and Sons, Ref. [18]
with permission from AAAS, and Ref. [75] with permission under CC BY 4.0

<!-- page: 19 -->

Zhang et al. eLight            (2025) 5:23

Page 19 of 24

Another  focus  of  these  studies  has  been  to  overcome
the conventional trade-off between resolution and band-
width  while  achieving  extreme  miniaturization.  One
approach  achieves  this  by  leveraging  dispersion-engi-
neered mode splitting in a photonic molecule composed
of  two  coupled  microrings  [182]. This  technique  decou-
ples  wavelength  channels  across  multiple  free-spectral
ranges, enabling an ultrahigh resolution of 40 pm over a
bandwidth exceeding 100 nm, all within a compact foot-
print of only 60 × 60 μm2. Another notable advancement
introduces  an  innovative  design  based  on  an  N-body
disordered  photonic  molecule  formed  by  three  or  more
heteronuclear microdisks [61]. By exploiting chaotic elec-
tromagnetic coupling, this structure generates quasi-ran-
dom  spectral  response  matrices.  This  novel  mechanism
enables  the  system  to  transcend  the  traditional  reso-
lution-bandwidth-size  trade-off,  achieving  an  impres-
sive resolution of 8 pm across a bandwidth greater than
100 nm within an ultracompact area of just 70 × 50 μm2.

In parallel, significant efforts have been devoted to the
computational  recovery  of  multiple  dimensions  of  light
[75,  184–189].  These  additional  dimensions  can  pro-
vide  richer  and  more  comprehensive  data.  For  example,
polarization  information  can  reveal  the  orientation  and
structure  of  materials  [190,  191],  which  is  crucial  for
applications  in  materials  science,  telecommunications,
and  biomedical  imaging.  A  recent  breakthrough  dem-
onstration  using a uniform dispersive  thin  film  has ena-
bled  computational  multidimensional  sensing,  allowing
concurrent  recovery  of  polarization  and  spectral  infor-
mation  via  integrated  physical-algorithmic  design.  [99].
Continuing the trend towards miniaturization, a compact
hyperspectro-polarimetric  camera  utilizing  an  encod-
ing  metasurface  has  effectively  captured  multi-dimen-
sional  information  in  a  single  snapshot  [184].  Similarly,
a  microelectromechanical  system  (MEMS)-integrated
twisted moiré photonic crystal sensor has demonstrated
remarkable miniaturization and adaptability for dynamic
multi-dimensional  light  control  and  sensing  functions
[185].  Despite  rapid  advances,  the  transition  of  recon-
structive  spectrometers  from  laboratory  prototypes  to
industrial-scale  deployment  still  faces  several  critical
challenges.  A  key  barrier  lies  in  scalable  fabrication  and
cost-performance  trade-offs.  For  high-resolution  encod-
ers,  current  technologies  like  electron  beam  lithography
encounter significant scalability limitations primarily due
to  cost  constraints.  Efforts  to  reduce  costs  often  involve
alternative  materials  or  simplified  processes,  sometimes
at the expense of optical performance, device miniaturi-
zation,  or  long-term  reliability.  For  example,  while  deep
ultraviolet  lithography  offers  a  cost-effective  alternative,
it does so at the expense of poorer resolution. Emerging
techniques  such  as  roll-to-roll  processing  of  advanced

polymeric materials offer promising solutions, achieving
material cost reductions of over 90% [192].

At  the  design  level,  significant  technical  challenges
remain.  Minimizing  the  number  of  encoding  channels
is  crucial  to  reduce  the  dimensionality  of  the  inverse
problem  and  ease  the  computational  burden  of  spectral
reconstruction. This requires optimized optical encoding
and  the  adoption  of  efficient  compressed  sensing  strat-
egies  that  capture  maximal  spectral  information  with
minimal  measurements.  Developing  reliable  neural  net-
work-based reconstruction models is further constrained
by  the  need  for  large,  high-quality  training  datasets,
which  are  often  difficult  and  expensive  to  acquire.  Even
with  robust  models,  miniaturized  spectrometer  systems
frequently  face  restricted  data  bandwidth,  creating  bot-
tlenecks  in  transferring  and  processing  high-resolution
spectral  signals.  Addressing  these  limitations  calls  for
data-efficient  acquisition  combined  with  advanced  on-
device computation. Neuromorphic vision sensors [193],
inspired  by  biological  vision,  use  event-driven  sampling
and  in-sensor  computation  to  minimize  redundant  data
and  power  consumption,  enabling  real-time  spectral
analysis  in  compact,  energy-constrained  devices.  Addi-
tional strategies, such as near-sensor and in-sensor com-
puting  with  memristive  implementations  [194–197],
further reduce latency and energy consumption by mini-
mizing  data  transfer  between  memory  and  processing
units. Direct photocurrent-based material fingerprinting
without  full  spectral  reconstruction  [108]  offers  another
pathway  to  significantly  cut  computational  complexity
and power demand.

Commercial  success  depends  on  the  emergence
of  compelling  killer  applications  that  clearly  demon-
strate  value.  While  reconstructive  spectrometers  show
promise  in  healthcare,  environmental  monitoring,  and
industrial inspection, the technology has yet to secure a
breakthrough  use  case  to  drive  mass  adoption.  The  key
to  unlocking  its  potential  lies  in  the  consumer  market,
where economies of scale can significantly reduce costs.
If a successful application is identified, it could pave the
way  for  broader  adoption  across  other  sectors,  mak-
ing  them  much  more  accessible.  Encouraging  signs  are
emerging, as high-resolution waveguide-based spectrom-
eters enable precise molecular analysis for medical diag-
nostics, clinical-grade biomarker detection systems such
as  glucose  monitors  advance  through  validation,  and
compact  energy-efficient  designs  expand  into  consumer
health markets [198], laying the groundwork for broader
adoption in industrial and clinical settings. Notably, lead-
ing consumer electronics and smartphone manufacturers
are  already  exploring  early  implementations  of  spectral
sensing in products including in smartphones. Although
these  are  not  focused  on  spectral  measurements,  such

<!-- page: 20 -->

Zhang et al. eLight            (2025) 5:23

Page 20 of 24

devices  are  being  used  for  ambient  light  detection  to
enhance  photography,  signalling  early  interest  in  inte-
grating spectral capabilities into everyday technologies.

To  conclude,  ongoing  advancements  in  computational
decoding  schemes,  design  optimization  of  hardware
decoders, and multidimensional light recovery are paving
the  way  for  the  next  generation  of  miniaturized  recon-
structive spectrometers. Most notably, spectrometer-on-
a-pixel architectures integrated into arrays or waveguides
on monolithic chips hold particular promise. As research
continues  to  evolve,  miniaturized  spectrometers  are
expected to become increasingly sophisticated, efficient,
and application-focused, accelerating innovation across a
broad range of scientific and technological domains.

Abbreviations
2DMs
BP
BTBT
CNNs
CQDs
CS
FDTD
FOM
FP
GANs
MRRs
MTF
MZIs
NW
OPD
PC
PINNs
PSO
QDs
RCWA
RNNs
SFP
SiN
SOI
TMM
TV
vdW
vdWHs

 Two-dimensional materials
 Black phosphorus
 Band-to-band tunneling
 Convolutional Neural Networks
 Colloidal quantum dots
 Compressive sensing
 Finite difference time domain method
 Figure of merit
 Fabry-Pérot
 Generative adversarial networks
 Microring resonators
 Multilayer thin-film
 Mach–Zehnder interferometers
 Nanowire
 Optical path difference
 Photonic crystals
 Physics-Informed Neural Networks
 Particle swarm optimization
 Quantum dots
 Rigorous coupled wave analysis
 Recurrent neural networks
 Superposition Fabry-Pérot
 Silicon nitride
 Silicon-on-insulator
 Transfer matrix method
 Total variation
 Van der Waals
 Van der Waals heterostructures

Acknowledgements
This work was supported by Scientific Research Innovation Capability Support
Project for Young Faculty (ZYGXQNJSKYCXNLZCXM-E8), the National Research
Foundation of Korea (NRF) grant (RS-2024-00463154) funded by the Korean
government Ministry of Science and ICT (MSIT), and the Industrial Strategic
Technology Development Program (RS-2024-00431676) funded by the Korean
government Ministry of Trade, Industry, and Energy (MOTIE).

Author contributions
All the authors contributed to the preparation of the manuscript. Y.Z. and
E.Y. contributed equally to this work. Z.S., T.H. and W.C. conceived the initial
ideas. Y.Z. and E.Y. led the figure making and writing process. Z.S., T.H. and W.C.
supervised this work. All authors read and approved the final manuscript.

Funding
This study was funded by Scientific Research Innovation Capability Support
Project for Young Faculty (ZYGXQNJSKYCXNLZCXM-E8); National Research
Foundation of Korea (NRF) (RS-2024-00463154); Industrial Strategic Technol-
ogy Development Program (RS-2024-00431676).

Data availability
Not applicable.

Declarations

Competing interests
The authors declare no competing interests.

Received: 29 April 2025   Revised: 6 August 2025   Accepted: 8 August 2025

References

1.  N. Savage, Spectrometers. Nat. Photonics 3, 601–602 (2009)
2.  D.L. Pavia, G.M. Lampman, G.S. Kriz, J.R. Vyvyan, Introduction to spectros-

copy (Cengage Learning, Boston, 2014)

3.  C.P. Bacon, Y. Mattley, R. DeFrece, Miniature spectroscopic instrumenta-
tion: applications to biology and chemistry. Rev. Sci. Instrum. 75, 1–16
(2004)

4.  C. Baker, G.A. Escudé, H. Jones, W. Martin, Highly replicable, low-

cost, portable, general-purpose, high-resolution spectrometer with
applications in stellar studies and exoplanet science. Proc. SPIE 11117,
511–530 (2019)

5.  R.F. Wolffenbuttel, MEMS-based optical mini- and microspectrometers
for the visible and infrared spectral range. J. Micromech. Microeng. 15,
S145 (2005)

6.  V.P. Iordanov et al., Silicon thin-film UV filter for NADH fluorescence

analysis. Sensors Actuators A Phys. 97–98, 161–166 (2002)

7.  M. Ebermann et al., Tunable MEMS Fabry-Pérot filters for infrared micro-

spectrometers: a review. Proc. SPIE 9760, 64–83 (2016)

8.  C.A.T. dos Santos, M. Lopo, R.N. Páscoa, J.A. Lopes, A review on the

applications of portable near-infrared spectrometers in the agro-food
industry. Appl. Spectrosc. 67, 1215–1233 (2013)

9.  Z. Yang, T. Albrow-Owen, W. Cai, T. Hasan, Miniaturization of optical

spectrometers. Science 371, eabe0722 (2021)

  10.  S. Wen et al., Metasurface array for single-shot spectroscopic ellipsom-

etry. Light Sci. Appl. 13, 88 (2024)

  11.  G. Cai et al., Compact angle-resolved metasurface spectrometer. Nat.

Mater. 23, 71–78 (2024)

  12.  J. Zhang, X. Zhu, J. Bao, Denoising autoencoder aided spectrum recon-

struction for colloidal quantum dot spectrometers. IEEE Sens. J. 21,
6450–6458 (2020)

  13.  R. Wang et al., Compact multi-foci metalens spectrometer. Light Sci.

Appl. 12, 103 (2023)

  14.  A. Mondal, K. Debnath, Design of resolution-tunable neural network-
based integrated reconstructive spectrometer. IEEE Sens. J. 22,
2630–2636 (2022)

  15.  Z. Ding, L. Zhang, G. Wang, S. Hong, D. Dai, Algorithm-enhanced high-
resolution silicon photonic spectrometer with micro-ring resonators. J.
Lightwave Technol. 42, 3016–3021 (2024)

  16.  Z. Yang et al., Single-nanowire spectrometers. Science 365, 1017–1020

(2019)

  17.  S. Yuan, D. Naveh, K. Watanabe, T. Taniguchi, F. Xia, A wavelength-scale

black phosphorus spectrometer. Nat. Photonics 15, 601–607 (2021)
  18.  H.H. Yoon et al., Miniaturized spectrometers with a tunable van der

Waals junction. Science 378, 296–299 (2022)

  19.  M.G. Uddin et al., Broadband miniaturized spectrometers with a van der

Waals tunnel diode. Nat. Commun. 15, 571 (2024)

  20.  W. Deng et al., Electrically tunable two-dimensional heterojunctions
for miniaturized near-infrared spectrometers. Nat. Commun. 13, 4627
(2022)

  21.  G. Wu et al., Miniaturized spectrometer with intrinsic long-term image

memory. Nat. Commun. 15, 676 (2024)

  22.  R. Darweesh et al., Nonlinear self-calibrated spectrometer with single
GeSe-InSe heterojunction device. Sci. Adv. 10, eadn6028 (2024)

  23.  J. Wang et al., Single-pixel p-graded-n junction spectrometers. Nat.

Commun. 15, 1773 (2024)

<!-- page: 21 -->

Zhang et al. eLight            (2025) 5:23

Page 21 of 24

  24.  H. Zhang et al., Snapshot computational spectroscopy enabled by

  52.  Z. Zhang et al., Compact high resolution speckle spectrometer by using

deep learning. Nanophotonics 13, 4159–4168 (2024)

  25.  C. Kim, P. Ni, K.R. Lee, H.-N. Lee, Mass production-enabled computa-

tional spectrometers based on multilayer thin films. Sci. Rep. 12, 4053
(2022)

  26.  J. Xiong et al., Dynamic brain spectrum acquired by a real-time

ultraspectral imaging chip with reconfigurable metasurfaces. Optica 9,
461–468 (2022)

  27.  M. Yako et al., Video-rate hyperspectral camera based on a CMOS-com-
patible random array of Fabry-Pérot filters. Nat. Photonics 17, 218–223
(2023)

linear coherent integrated network on silicon nitride platform at 776
nm. Laser Photon. Rev. 15, 2100039 (2021)

  53.  H. Xu, Y. Qin, G. Hu, H.K. Tsang, Integrated single-resonator spectrometer
beyond the free-spectral-range limit. ACS Photonics 10, 654–666 (2023)
  54.  C. Sun et al., Integrated microring spectrometer with in-hardware com-

pressed sensing to break the resolution-bandwidth limit for general
continuous spectrum analysis. Laser Photon. Rev. 17, 2300291 (2023)
  55.  X. Chen, X. Gan, Y. Zhu, J. Zhang, On-chip micro-ring resonator array

spectrum detection system based on convex optimization algorithm.
Nanophotonics 12, 715–724 (2023)

  28.  J. Yang et al., Ultraspectral imaging based on metasurfaces with free-

  56.  C. Yao et al., Integrated reconstructive spectrometer with programma-

form shaped meta-atoms. Laser Photon. Rev. 16, 2100663 (2022)
  29.  D. Liu, Y. Tan, E. Khoram, Z. Yu, Training deep neural networks for
the inverse design of nanophotonic structures. ACS Photonics 5,
1365–1369 (2018)

ble photonic circuits. Nat. Commun. 14, 6376 (2023)

  57.  C. Hu et al., Design of a computational microspectrometer based on
metasurfaces and multilayer thin films, in 2022 Asia communication
and photonics conference, (IEEE, 2022), p.1537–1542

  30.  M.F. Duarte et al., Single-pixel imaging via compressive sampling. IEEE

  58.  Z. Chen, Z. Song, W. Cai, T. Hasan, Automatic discovery of q-BIC

Signal Process. Mag. 25, 83–91 (2008)

  31.  B. Redding, S.F. Liew, Y. Bromberg, R. Sarma, H. Cao, Evanescently cou-
pled multimode spiral spectrometer. Optica 3, 956–962 (2016)

metasurfaces with diffusion models, in 2025 conference on lasers and
electro-optics Europe & European quantum electronics conference
(CLEO/Europe-EQEC), (IEEE, 2025)

  32.  B. Redding, S.F. Liew, R. Sarma, H. Cao, Compact spectrometer based on

  59.  Z. Song et al., Electrically tunable LN metasurfaces for computational

a disordered photonic chip. Nat. Photonics 7, 746–751 (2013)

  33.  K. Wang et al., Inverse design of digital nanophotonic devices using the

adjoint method. Photonics Res. 8, 528–533 (2020)

spectrometers, in 2025 conference on lasers and electro-optics Europe
& European quantum electronics conference (CLEO/Europe-EQEC),
(IEEE, 2025)

  34.  V. Sitzmann et al., End-to-end optimization of optics and image pro-
cessing for achromatic extended depth of field and super-resolution
imaging. ACM Trans. Graph. 37, 1–13 (2018)

  60.  H. Xu, Y. Qin, G. Hu, H.K. Tsang, Cavity-enhanced scalable integrated

temporal random-speckle spectrometry. Optica 10, 1177–1188 (2023)
  61.  Y. Zhang et al., Miniaturized disordered photonic molecule spectrom-

  35.  E. Tseng et al., Neural nano-optics for high-quality thin lens imaging.

eter. Light Sci. Appl. 14, 144 (2025)

Nat. Commun. 12, 6493 (2021)

  36.  Q. Sun, C. Wang, F. Qiang, D. Xiong, H. Wolfgang, End-to-end complex
lens design with differentiable ray tracing. ACM Trans. Graph. 40, 1–13
(2021)

  62.  Y. Zhang, C. Xu, Z. Zhao, Y. Su, X. Guo, Miniaturized chaos-assisted spec-
trometer (2025), Preprint at https:// doi. org/ 10. 48550/ arXiv. 2506. 15186
  63.  F. Tang et al., Metasurface spectrometers beyond resolution-sensitivity

constraints. Sci. Adv. 10, eadr7155 (2024)

  37.  Y. Liu, C. Zhang, T. Kou, Y. Li, J. Shen, End-to-end computational optics

  64.  Q. Qiao et al., MEMS-enabled on-chip computational mid-infrared spec-

with a singlet lens for large depth-of-field imaging. Opt. Express 29,
28530–28548 (2021)

  38.  S. Feng, Z. Wang, X. Cheng, X. Dun, Superposition Fabry-Perot filter array

for a computational hyperspectral camera. Opt. Lett. 48, 1156–1159
(2023)

  39.  M. Raissi, P. Perdikaris, G.E. Karniadakis, Physics-informed neural

networks: a deep learning framework for solving forward and inverse
problems involving nonlinear partial differential equations. J. Comput.
Phys. 378, 686–707 (2019)

  40.  Y. Cai et al, Binarized spectral compressive imaging, in Proceedings of
the 37th international conference on neural information processing
systems (2023), p. 38335–38346

trometer using silicon photonics. ACS Photonics 9, 2367–2377 (2022)
  65.  W. Hartmann et al., Waveguide-integrated broadband spectrometer
based on tailored disorder. Adv. Opt. Mater. 8, 1901602 (2020)

  66.  W. Hadibrata et al., Compact, high-resolution inverse-designed on-chip

spectrometer based on tailored disorder modes. Laser Photonics Rev.
15, 2000556 (2021)

  67.  Y. Kwak, S.M. Park, Z. Ku, A. Urbas, Y.L. Kim, A pearl spectrometer. Nano

Lett. 21, 921–930 (2020)

  68.  H.L. Wang, H.F. Ma, M. Chen, S. Sun, T.J. Cui, A reconfigurable mul-
tifunctional metasurface for full-space control of electromagnetic
waves. Adv. Funct. Mater. 31, 2100275 (2021)

  69.  Z. Wang et al., Single-shot on-chip spectral sensors based on pho-

  41.  Q. Guan, Z.H. Lim, H. Sun, J.X.Y. Chew, G. Zhou, Review of miniaturized

tonic crystal slabs. Nat. Commun. 10, 1020 (2019)

computational spectrometers. Sensors 23, 8768 (2023)

  70.  Z. Cheng et al., Generalized modular spectrometers combining a

  42.  S. Yuan et al., Geometric deep optical sensing. Science 379, eade1220

(2023)

  43.  A. Li et al., An integrated single-shot spectrometer with large

bandwidth-resolution ratio and wide operation temperature range.
PhotoniX 4, 29 (2023)

  44.  A. Li et al., An inversely designed reconstructive spectrometer on SiN

platform. Laser Photon. Rev. 18, 2301107 (2024)

  45.  Z. Cao, S. Sun, J. Wei, Y. Liu, Dispersive optical activity for spectro-polari-

metric imaging. Light Sci. Appl. 14, 90 (2025)

  46.  C. Kim, W.-B. Lee, S.K. Lee, Y.T. Lee, H.-N. Lee, Fabrication of 2D thin-film
filter-array for compressive sensing spectroscopy. Opt. Lasers Eng. 115,
53–58 (2019)

  47.  Y. Chen, Z. Fan, D. Zhang, Planar photonic chips with tailored dispersion

relations for high-efficiency spectrographic detection. ACS Photonics
10, 1608–1617 (2023)

compact nanobeam microcavity and computational reconstruction.
ACS Photon. 9, 74–81 (2021)

  71.  H. Benisty et al., Optical and confinement properties of two-dimen-
sional photonic crystals. J. Lightwave Technol. 17, 2063–2077 (1999)

  72.  N. Ismail, C.C. Kores, D. Geskus, M. Pollnau, Fabry-Pérot resona-
tor: spectral line shapes, generic and related Airy distributions,
linewidths, finesses, and performance at low or frequency-depend-
ent reflectivity. Opt. Express 24, 16366–16389 (2016)

  73.  S. Fan, J.D. Joannopoulos, Analysis of guided resonances in photonic

crystal slabs. Phys. Rev. B 65, 235112 (2002)

  74.  S. Fan, W. Suh, J.D. Joannopoulos, Temporal coupled-mode theory
for the Fano resonance in optical resonators. J. Opt. Soc. Am. A 20,
569–572 (2003)

  75.  Y. Ni et al., Computational spectropolarimetry with a tunable liquid

crystal metasurface. eLight 2, 23 (2022)

  48.  E. Huang, Q. Ma, Z. Liu, Etalon array reconstructive spectrometry. Sci.

  76.  R. Sarma et al., Broadband and efficient second-harmonic generation

Rep. 7, 40693 (2017)

  49.  J. Wen et al., Deep learning-based miniaturized all-dielectric ultracom-

pact film spectrometer. ACS Photonics 10, 225–233 (2022)

  50.  A. Li, Y. Fainman, On-chip spectrometers using stratified waveguide

filters. Nat. Commun. 12, 2704 (2021)

  51.  C. Yao et al., Broadband picometer-scale resolution on-chip spectrom-
eter with reconfigurable photonics. Light Sci. Appl. 12, 156 (2023)

from a hybrid dielectric metasurface/semiconductor quantum-well
structure. ACS Photonics 6, 1458–1465 (2019)

  77.  M.N. Julian et al., Reversible optical tuning of GeSbTe phase-change
metasurface spectral filters for mid-wave infrared imaging. Optica 7,
746–754 (2020)

  78.  J. Zheng et al., Photon counting reconstructive spectrometer com-

bining metasurfaces and superconducting nanowire single-photon
detectors. Photonics Res. 11, 234–244 (2023)

<!-- page: 22 -->

Zhang et al. eLight            (2025) 5:23

Page 22 of 24

  79.  L. Liu, L. Kang, T.S. Mayer, D.H. Werner, Hybrid metamaterials for

 108.  X. Cui et al., Miniaturized spectral sensing with a tunable optoelectronic

electrically triggered multifunctional control. Nat. Commun. 7, 13236
(2016)

  80.  J. Gu et al., Active control of electromagnetically induced transpar-
ency analogue in terahertz metamaterials. Nat. Commun. 3, 1151
(2012)

interface. Sci. Adv. 11, eado6886 (2025)

 109.  S. Zhang, Y. Dong, H. Fu, S.-L. Huang, L. Zhang, A spectral reconstruction
algorithm of miniature spectrometer based on sparse optimization and
dictionary learning. Sensors 18, 644 (2018)

 110.  S.G. Mallat, Z. Zhang, Matching pursuits with time-frequency dictionar-

  81.  J. Sautter et al., Active tuning of all-dielectric metasurfaces. ACS Nano

ies. IEEE Trans. Signal Process. 41, 3397–3415 (1993)

9, 4308–4315 (2015)

  82.  M.R. Shcherbakov et al., Ultrafast all-optical tuning of direct-gap
semiconductor metasurfaces. Nat. Commun. 8, 17 (2017)

  83.  M. Oshita, H. Takahashi, Y. Ajiki, T. Kan, Reconfigurable surface plas-

mon resonance photodetector with a MEMS deformable cantilever.
ACS Photon. 7, 673–679 (2020)

 111.  J.A. Tropp, Greed is good: Algorithmic results for sparse approximation.

IEEE Trans. Inf. Theory 50, 2231–2242 (2004)

 112.  J.A. Tropp, A.C. Gilbert, Signal recovery from random measurements

via orthogonal matching pursuit. IEEE Trans. Inf. Theory 53, 4655–4666
(2007)

 113.  W. Dai, O. Milenkovic, Subspace pursuit for compressive sensing signal

  84.  X. Duan, S. Kamin, N. Liu, Dynamic plasmonic colour display. Nat.

reconstruction. IEEE Trans. Inf. Theory 55, 2230–2249 (2009)

Commun. 8, 14606 (2017)

 114.  A. Beck, M. Teboulle, A fast iterative shrinkage-thresholding algorithm

  85.  O.A.M. Abdelraouf et al., Recent advances in tunable metasurfaces:

for linear inverse problems. SIAM J. Imaging Sci. 2, 183–202 (2009)

materials, design, and applications. ACS Nano 16, 13339–13369
(2022)

  86.  C. Chen, H. Gu, S. Liu, Ultra-simplified diffraction-based computational

spectrometer. Light Sci. Appl. 13, 9 (2024)

  87.  C. Chen, H. Gu, S. Liu, Ultra-broadband diffractive imaging with
unknown probe spectrum. Light Sci. Appl. 13, 213 (2024)

  88.  J. Bao, M.G. Bawendi, A colloidal quantum dot spectrometer. Nature

523, 67–70 (2015)

  89.  J. Zhang et al., Solver-informed neural networks for spectrum recon-
struction of colloidal quantum dot spectrometers. Opt. Express 28,
33656–33672 (2020)

  90.  X. Zhu et al., Broadband perovskite quantum dot spectrometer beyond

human visual resolution. Light Sci. Appl. 9, 73 (2020)

  91.  H. Li et al., A near-infrared miniature quantum dot spectrometer. Adv.

Opt. Mater. 9, 2100376 (2021)

  92.  W. Ma et al., Robust spectral reconstruction algorithm enables quantum
dot spectrometers with subnanometer spectral accuracy. Adv. Photon.
Nexus 3, 046009 (2024)

  93.  X. Du et al., A microspectrometer with dual-signal spectral reconstruc-

tion. Nat. Electron. 7, 984–990 (2024)

  94.  C. Ma et al., Intelligent infrared sensing enabled by tunable moiré

quantum geometry. Nature 604, 266–272 (2022)

 115.  J.M. Bioucas-Dias, M.A.T. Figueiredo, A new TwIST: two-step iterative
shrinkage/thresholding algorithms for image restoration. IEEE Trans.
Image Process. 16, 2992–3004 (2007)

 116.  A. Maleki, D.L. Donoho, Optimally tuned iterative reconstruction

algorithms for compressed sensing. IEEE J. Sel. Top. Signal Process. 4,
330–341 (2010)

 117.  C. Kim, D. Park, H.-N. Lee, Compressive sensing spectroscopy using a
residual convolutional neural network. Sensors 20, 594 (2020)

 118.  C. Kim, D. Park, H.-N. Lee, Convolutional neural networks for the

reconstruction of spectra in compressive sensing spectrometers, in
Conference on optical data science II, (2019), p. 61–66

 119.  L. Li et al., Quantization-aware deep optics for diffractive snapshot
hyperspectral imaging, in 2022 IEEE/CVF conference on computer
vision and pattern recognition (CVPR), (2022), p. 19780–19789

 120.  C.H. Lin, S.H. Huang, T.H. Lin, P.C. Wu, Metasurface-empowered snapshot

hyperspectral imaging with convex/deep small-data learning theory.
Nat. Commun. 14, 6979 (2023)

 121.  K. Zhang et al., Plug-and-play image restoration with deep denoiser

prior. IEEE Trans. Pattern Anal. Mach. Intell. 44, 6360–6376 (2022)
 122.  R. Ahmad et al., Plug-and-play methods for magnetic resonance imag-
ing: using denoisers for image recovery. IEEE Signal Process. Mag. 37,
105–116 (2020)

  95.  B. Zheng et al., Single-detector black phosphorus monolithic spectrom-

 123.  S. V. Venkatakrishnan, C. A. Bouman, B. Wohlberg, Plug-and-play priors

eter with high spectral and temporal resolution. Appl. Phys. Lett. 120,
251102 (2022)

  96.  H. Wang, S. Chen, X. Chen, Room-temperature self-powered infrared

for model based reconstruction, in 2013 IEEE global conference on
signal and Information processing, (IEEE, 2013), p. 945–948
 124.  D.S. Jeon et al., Compact snapshot hyperspectral imaging with dif-

spectrometer based on a single black phosphorus heterojunction
diode. Nano Lett. 24, 326–330 (2023)

  97.  D. Xiang et al., Two-dimensional multibit optoelectronic memory with
broadband spectrum distinction. Nat. Commun. 9, 2966 (2018)
  98.  L. Bian et al., A broadband hyperspectral image sensor with high spatio-

temporal resolution. Nature 635, 73–81 (2024)

fracted rotation. ACM Trans. Graph. 38, 117 (2019)

 125.  J. Yang et al., Deep-learning based on-chip rapid spectral imaging with

high spatial resolution. Chip 2, 100045 (2023)

 126.  X. Dun et al., Learned rotationally symmetric diffractive achromat for
full-spectrum computational imaging. Optica 7, 913–922 (2020)

 127.  Q. Cen et al., Microtaper leaky-mode spectrometer with picometer

  99.  Y. Fan et al., Dispersion-assisted high-dimensional photodetector.

resolution. eLight 3, 9 (2023)

Nature 630, 77–83 (2024)

 100.  P.C. Hansen, D.P. O’Leary, The use of the L-curve in the regularization of
discrete ill-posed problems. SIAM J. Sci. Comput. 14, 1487–1503 (1993)

 101.  G.H. Golub, M. Heath, G. Wahba, Generalized cross-validation as a
method for choosing a good ridge parameter. Technometrics 21,
215–223 (1979)

 102.  L.I. Rudin, S. Osher, E. Fatemi, Nonlinear total variation based noise

 128.  Y. Xu, X. Zhang, Y. Fu, Y. Liu, Interfacing photonics with artificial intel-
ligence: an innovative design strategy for photonic structures and
devices based on artificial neural networks. Photon. Res. 9, 135–152
(2021)

 129.  P.R. Wiecha, A. Arbouet, C. Girard, O.L. Muskens, Deep learning in nano-
photonics: inverse design and beyond. Photon. Res. 9, 182–200 (2021)
 130.  Z. Pan, X. Pan, Deep learning and adjoint method accelerated inverse

removal algorithms. Phys. D 60, 259–268 (1992)

design in photonics: a review. Photonics 10, 852 (2023)

 103.  A.E. Hoerl, R.W. Kennard, Ridge regression: biased estimation for non-

 131.  W. Ma et al., Deep learning for the design of photonic structures. Nat.

orthogonal problems. Technometrics 12, 55–67 (1970)

Photonics 15, 77–90 (2021)

 104.  J. Yang, Y.-Q. Zhao, J.C.-W. Chan, S.G. Kong, Coupled sparse denoising
and unmixing with low-rank constraint for hyperspectral image. IEEE
Trans. Geosci. Remote Sens. 54, 1818–1833 (2015)

 105.  S.S. Chen, D.L. Donoho, M.A. Saunders, Atomic decomposition by basis

pursuit. SIAM Rev. 43, 129–159 (2001)

 132.  G. Wetzstein et al., Inference in artificial intelligence with deep optics

and photonics. Nature 588, 39–47 (2020)

 133.  W. Ji et al., Recent advances in metasurface design and quantum optics
applications with machine learning, physics-informed neural networks,
and topology optimization methods. Light Sci. Appl. 12, 169 (2023)

 106.  U. Kurokawa, B.I. Choi, C.-C. Chang, Filter-based miniature spectrom-

 134.  S. Lee, C. Park, J. Rho, Mapping information and light trends of AI-

eters: spectrum reconstruction using adaptive regularization. IEEE Sens.
J. 11, 1556–1563 (2010)

enabled metaphotonics. Curr. Opin. Solid State Mater. Sci. 29, 101144
(2024)

 107.  C.-C. Chang, N.-T. Lin, U. Kurokawa, B.I. Choi, Spectrum reconstruction

 135.  M.K. Chen, X. Liu, Y. Sun, D.P. Tsai, Artificial intelligence in meta-optics.

for filter-array spectrum sensor from sparse template selection. Opt.
Eng. 50, 114402–114402 (2011)

Chem. Rev. 122, 15356–15413 (2022)

 136.  S. Molesky, Z. Lin, A.Y. Piggott, W. Jin, J. Vucković, A.W. Rodriguez, Inverse

design in nanophotonics. Nat. Photonics 12, 659–670 (2018)

<!-- page: 23 -->

Zhang et al. eLight            (2025) 5:23

Page 23 of 24

 137.  J. Jiang, M. Chen, J.A. Fan, Deep neural networks for the evaluation and
design of photonic devices. Nat. Rev. Mater. 6, 679–700 (2021)

 138.  S. Sandeep, J.-M. Jin, C. Caloz, Finite-element modeling of metasurfaces
with generalized sheet transition conditions. IEEE Trans. Antennas
Propag. 65, 2413–2420 (2017)

 162.  S. An et al., Multifunctional metasurface design with a generative adver-

sarial network. Adv. Opt. Mater. 9, 2001433 (2021)

 163.  H. Lin et al., Machine-learning-assisted inverse design of scattering
enhanced metasurface. Opt. Express 30, 3076–3088 (2022)

 164.  M. Srinivas, L.M. Patnaik, Genetic algorithms: a survey. Computer 27,

 139.  W. Yang, T. Wang, J. Mao, Adaptive edge finite element method and

17–26 (1994)

numerical design for metasurface. Comput. Phys. Commun. 292,
108858 (2023)

 140.  R.M. Joseph, A. Taflove, FDTD maxwell’s equations models for nonlinear
electrodynamics and optics. IEEE Trans. Antennas Propag. 45, 364–374
(1997)

 165.  J. Kennedy, R. Eberhart, Particle swarm optimization, in Proceedings
of ICNN’95—international conference on neural networks, (1995), p.
1942–1948

 166.  M.Y. Wang, X. Wang, D. Guo, A level set method for structural topology
optimization. Comput. Methods Appl. Mech. Eng. 192, 227–246 (2003)

 141.  M.G. Moharam, E.B. Grann, D.A. Pommet, T.K. Gaylord, Formulation for

 167.  J. Wen et al., A computational spectrometer for the visible, near, and

stable and efficient implementation of the rigorous coupled-wave
analysis of binary gratings. J. Opt. Soc. Am. A 12, 1068–1076 (1995)

mid-infrared enabled by a single-spinning film encoder. Commun. Eng.
4, 37 (2025)

 142.  M.G. Moharam, T.K. Gaylord, Rigorous coupled-wave analysis of planar-

 168.  C. Kim et al., Freeform metasurface color router for deep submicron

grating diffraction. J. Opt. Soc. Am. 71, 811–818 (1981)

pixel image sensors. Sci. Adv. 10, eadn9000 (2024)

 143.  M.C. Troparevsky, A.S. Sabau, A.R. Lupini, Z. Zhang, Transfer-matrix

formalism for the calculation of optical response in multilayer systems:
from coherent to incoherent interference. Opt. Express 18, 24715–
24721 (2010)

 144.  C.C. Katsidis, D.I. Siapkas, General transfer-matrix method for optical
multilayer systems with coherent, partially coherent, and incoherent
interference. Appl. Opt. 41, 3978–3987 (2002)
I. Sajedian, J. Kim, J. Rho, Finding the optical properties of plasmonic
structures by image processing using a combination of convolutional
neural networks and recurrent neural networks. Microsyst. Nanoeng. 5,
27 (2019)

 145.

 146.  S. Verma, S. Chugh, S. Ghosh, B.M.A. Rahman, A comprehensive deep
learning method for empirical spectral prediction and its quantitative
validation of nano-structured dimers. Sci. Rep. 13, 1129 (2023)

 147.  Y. Qu, L. Jing, Y. Shen, M. Qiu, M. Soljačić, Migrating knowledge between

physical scenarios based on artificial neural networks. ACS Photon. 6,
1168–1174 (2019)

 148.  O. Hemmatyar, S. Abdollahramezani, Y. Kiarashinejad, M. Zandehshah-
var, A. Adibi, Full color generation with fano-type resonant  HfO2
nanopillars designed by a deep-learning approach. Nanoscale 11,
21266–21274 (2019)

 149.  Y. Kiarashinejad et al., Knowledge discovery in nanophotonics using
geometric deep learning. Adv. Intell. Syst. 2, 1900132 (2020)

 150.  W. Ma, F. Cheng, Y. Liu, Deep-learning-enabled on-demand design of

chiral metamaterials. ACS Nano 12, 6326–6334 (2018)

 151.  P.R. Wiecha, O.L. Muskens, Deep learning meets nanophotonics: a

generalized accurate predictor for near fields and far fields of arbitrary
3D nanostructures. Nano Lett. 20, 329–338 (2019)

 152.  Y. Chen, L. Lu, G.E. Karniadakis, L.D. Negro, Physics-informed neural

networks for inverse problems in nano-optics and metamaterials. Opt.
Express 28, 11618–11633 (2020)

 153.  Y. Tang et al., Physics-informed recurrent neural network for time

dynamics in optical resonances. Nat. Comput. Sci. 2, 169–178 (2022)
 154.  L. Huang et al., Broadband thermal imaging using meta-optics. Nat.

Commun. 15, 1662 (2024)

 155.  A. Li et al., An inversely designed integrated spectrometer with

reconfigurable performance and ultra-low power consumption. Opto-
Electron. Adv. 7, 240099–240101 (2024)

 156.  A. Li et al., Innovative inverse-design approach for on-chip computa-

tional spectrometers: enhanced performance and reliability. Engineer-
ing 43, 81–88 (2024)

 157.  Z. Liu, D. Zhu, S.P. Rodrigues, K.-T. Lee, W. Cai, Generative model for the
inverse design of metasurfaces. Nano Lett. 18, 6570–6576 (2018)

 169.  Y. Deng, S. Ren, K. Fan, J.M. Malof, W.J. Padilla, Neural-adjoint method
for the inverse design of all-dielectric metasurfaces. Opt. Express 29,
7526–7534 (2021)

 170.  S. Colburn, A. Majumdar, Inverse design and flexible parameterization
of meta-optics using algorithmic differentiation. Commun. Phys. 4, 65
(2021)

 171.  X. Zu, X. Sun, W. Yan, W.E.I. Sha, M. Qiu, Fast and efficient inverse design
framework for multifunctional metalenses. Laser Photon. Rev. 19,
2400886 (2025)

 172.  C. Yeung et al., Enhancing adjoint optimization-based photonic inverse
design with explainable machine learning. ACS Photonics 9, 1577–1585
(2022)

 173.  W. Wang et al., Inverse design of photonic crystal filters with arbitrary
correlation and size for accurate spectrum reconstruction. Appl. Opt.
62, 1907–1914 (2023)

 174.  H. Song et al., Deep-learned broadband encoding stochastic filters
for computational spectroscopic instruments. Adv. Theory Simul. 4,
2000299 (2021)

 175.  M. Makarenko et al., Real-time hyperspectral imaging in hardware via
trained metasurface encoders, in 2022 IEEE/CVF conference on com-
puter vision and pattern recognition (CVPR), (2022), p. 12692–12702

 176.  P. Gómez, H.H. Toftevaag, T. Bogen-Storø, D.A. van Egmond, J.M. Llorens,
Neural inverse design of nanostructures (NIDN). Sci. Rep. 12, 22160
(2022)

 177.  S. Hooten et al., Automatic differentiation accelerated shape optimiza-
tion approaches to photonic inverse design in FDFD/FDTD. Laser
Photon. Rev. 19, 2301199 (2025)

 178.  S. Ren, W.J. Padilla, J. Malof, Benchmarking deep inverse models over

time, and the neural-adjoint method, in Advances in neural information
processing systems (NIPS). (Curran Associates, 2020), pp.38–48
 179.  L. Pilozzi, F.A. Farrelly, G. Marcucci, C. Conti, Machine learning inverse
problem for topological photonics. Commun. Phys. 1, 57 (2018)

 180.  T.W. Hughes, I.A.D. Williamson, M. Minkov, S. Fan, Forward-mode dif-

ferentiation of Maxwell’s equations. ACS Photonics 6, 3010–3016 (2019)

 181.  C. Zheng, G. Zhao, P. So, Close the design-to-manufacturing gap in
computational optics with a ‘Real2Sim’ learned two-photon neural
lithography simulator, in SIGGRAPH Asia (ACM, 2023), p. 1–9

 182.  H. Xu, Y. Qin, G. Hu, H.K. Tsang, Breaking the resolution-bandwidth limit

of chip-scale spectrometry by harnessing a dispersion-engineered
photonic molecule. Light Sci. Appl. 12, 64 (2023)

 183.  Z. Zhang, S. Xiao, Q. Song, K. Xu, Scalable on-chip diffractive speckle
spectrometer with high spectral channel density. Light Sci. Appl. 14,
130 (2025)

 158.  S. So, J. Rho, Designing nanophotonic structures using conditional

 184.  L. Zhang et al., Real-time machine learning-enhanced hyperspectro-

deep convolutional generative adversarial networks. Nanophotonics 8,
1255–1261 (2019)

polarimetric imaging via an encoding metasurface. Sci. Adv. 10,
eadp5192 (2024)

 159.  J. Jiang et al., Free-form diffractive metagrating design based on gen-
erative adversarial networks. ACS Nano 13, 8872–8878 (2019)
 160.  S. So, J. Mun, J. Rho, Simultaneous inverse design of materials and

structures via deep learning: demonstration of dipole resonance engi-
neering using core-shell nanoparticles. ACS Appl. Mater. Interfaces 11,
24264–24268 (2019)

 185.  H. Tang et al., An adaptive moiré sensor for spectro-polarimetric hyper-

imaging. Nat. Photonics 19, 463–470 (2025)

 186.  W. Cai, Z. Yang, Z. Sun, T. Hasan, Simple yet powerful. Nat. Photonics 18,

651–653 (2024)

 187.  H. Jiang et al., Metasurface-enabled broadband multidimensional

photodetectors. Nat. Commun. 15, 8347 (2024)

 161.  C. Yeung et al., Global inverse design across multiple photonic structure

 188.  S. Zhu et al., Harnessing disordered photonics via multi-task learning

classes using generative deep learning. Adv. Opt. Mater. 9, 2100548
(2021)

towards intelligent four-dimensional light field sensors. PhotoniX 4, 26
(2023)

<!-- page: 24 -->

Zhang et al. eLight            (2025) 5:23

Page 24 of 24

 189.  S. Zhang et al., Broadband detection of multiple spin and orbital angu-
lar momenta via dielectric metasurface. Laser Photon. Rev. 14, 2000062
(2020)

 190.  H.-Y. Hou et al., Recent progress of polarization-sensitive perovskite

photodetectors. Adv. Funct. Mater. 32, 2209324 (2022)

 191.  B. Xu, N. Mao, Y. Zhao, L. Tong, J. Zhang, Polarized raman spectroscopy

for determining crystallographic orientation of low-dimensional materi-
als. J. Phys. Chem. Lett. 12, 7442–7452 (2021)

 192.  G. Zhang et al., Stress-engineered ultra-broadband spectrometers. Sci.

Adv. 11, eadu4225 (2025)

 193.  Z. Xi et al., Retina-like neuromorphic visual sensor for sensing broad-
spectrum ultraviolet light. Adv. Opt. Mater. 12, 2402193 (2024)
 194.  Z. Wang et al., Fully memristive neural networks for pattern classifica-

tion with unsupervised learning. Nat. Electron. 1, 137–145 (2018)

 195.  P. Yao et al., Fully hardware-implemented memristor convolutional

neural network. Nature 577, 641–646 (2020)

 196.  Y. Zhong et al., A memristor-based analogue reservoir computing sys-

tem for real-time and power-efficient signal processing. Nat. Electron. 5,
672–681 (2022)

 197.  F. Zhou, Y. Chai, Near-sensor and in-sensor computing. Nat. Electron. 3,

664–671 (2020)

 198.  S. Kerman et al., Scalable miniature on-chip fourier transform spectrom-

eter for Raman spectroscopy. Light Sci. Appl. 14, 208 (2025)
