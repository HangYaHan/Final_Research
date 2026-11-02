# 15 Miniature computational spectrometer with a plasmonic nanoparticles-in-cavity microfilter array

- PDF: `docs/refs/papers/15_zhang_2024_plasmonic_nanoparticles_microfilter_array.pdf`
- Authors: Zhang, Yangxi; Zhang, Sheng; Wu, Hao; Wang, Jinhui; Lin, Guang; Zhang, A. Ping
- Year: 2024
- Venue: Nature Communications
- DOI: 10.1038/s41467-024-47487-y

<!-- page: 1 -->

Article

https://doi.org/10.1038/s41467-024-47487-y

Miniature computational spectrometer with
a plasmonic nanoparticles-in-cavity
microﬁlter array

Received: 11 April 2023

Accepted: 3 April 2024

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

Yangxi Zhang 1,4, Sheng Zhang 2,4, Hao Wu 1, Jinhui Wang 1,
Guang Lin 2,3 & A. Ping Zhang 1

Optical spectrometers are essential tools for analysing light‒matter interac-
tions, but conventional spectrometers can be complicated and bulky.
Recently, efforts have been made to develop miniaturized spectrometers.
However, it is challenging to overcome the trade-off between miniaturizing
size and retaining performance. Here, we present a complementary metal
oxide semiconductor image sensor-based miniature computational spectro-
meter using a plasmonic nanoparticles-in-cavity microﬁlter array. Size-
controlled silver nanoparticles are directly printed into cavity-length-varying
Fabry‒Pérot microcavities, which leverage strong coupling between the loca-
lized surface plasmon resonance of the silver nanoparticles and the Fabry‒
Pérot microcavity to regulate the transmission spectra and realize large-scale
arrayed spectrum-disparate microﬁlters. Supported by a machine learning-
based training process, the miniature computational spectrometer uses arti-
ﬁcial intelligence and was demonstrated to measure visible-light spectra at
subnanometre resolution. The high scalability of the technological approaches
shown here may facilitate the development of high-performance miniature
optical spectrometers for extensive applications.

The optical spectrum carries essential information of a light beam;
various optical spectroscopy technologies have been developed as
powerful characterization and measurement tools, such for studying
the structures of atoms and molecules, analyzing material composi-
tions, and remotely sensing distant targets such as satellite imaging
and astronomical observation1–5. Traditional spectrometers are bulky
and highly sophisticated instruments that are only suited for
laboratory-based use. Dispersive elements, such as diffraction grat-
ings, are typically used to discriminate light components of different
wavelengths for spectral measurement and analysis1,2. These spectro-
meters are bulky because of the use of relatively large sizes of these
dispersive components and their corresponding need for mechanical
movement or rotation for resolving wavelengths. Alternatively, tun-
able optical ﬁlters or scanning-form interferometers may be used6,7.

For instance, Fourier transform spectrometers (FTSs) based on
Michelson interferometers are widely utilized in infrared spectroscopy
testing and measurement8,9. However, the use of a Michelson inter-
leads to bulky and long
ferometer with a movable mirror
response times.

and

small,

low-cost,

Recently, to unlock new spectroscopy applications for on-site
measurement and portable tools, many efforts have been invested in
developing
computational
spectrometers1,2. In computational spectrometers, incident light is
sampled by a wavelength-selective component, and the sampled light
spectrum is reconstructed from the measured optical response of
photosensors. Such computational spectrometers fully leverage the
high computing power of microprocessors. With sophisticated spec-
trum reconstruction algorithms, the spectral resolving ability of

easy-to-use

1Photonics Research Institute, Department of Electrical and Electronic Engineering, The Hong Kong Polytechnic University, Kowloon, Hong Kong SAR, China.
2Department of Mathematics, Purdue University, West Lafayette, IN, USA. 3School of Mechanical Engineering, Purdue University, West Lafayette, IN, USA.
4These authors contributed equally: Yangxi Zhang, Sheng Zhang.

e-mail: guanglin@purdue.edu; azhang@polyu.edu.hk

Nature Communications |

 (2024) 15:3807

1

<!-- page: 2 -->

Article

https://doi.org/10.1038/s41467-024-47487-y

Fig. 1 | Schematics of the working principle of a miniature computational
spectrometer and its plasmonic nanoparticles-in-cavity microﬁlters. The top
section illustrates the working principle of our proposed miniature computational
spectrometer, while the bottom section shows the cross-section of the plasmonic

microﬁlter array, in which both the size of AgNPs and the length of FP cavities are
designed to create a large-scale spectrum-disparate microﬁlter array. A more
detailed diagram of the spectrum reconstruction algorithm is shown in the Sup-
plementary Information.

spectrometers can be greatly improved, e.g., by enabling a commercial
RGB image sensor with only three broadband color ﬁlters for effective
spectrum measurement10,11 and decreasing the orthogonal require-
ment of wavelength-selective components in spectrometer construc-
tion. Therefore, many types of photonic technologies, such as thin-ﬁlm
optical ﬁlters12, perovskite ﬁlm13, single nanowire and superconducting
nanowire14,15, tunable van der Waals junction16, folded digital meta-
lenses17,
integrated photonic chips18,19, and wavelength-selective
photodetector13,20, have been used as computational spectrometers
for integrated chip-size spectrometers.

In particular, complementary metal oxide semiconductor (CMOS)
or charge-coupled device (CCD) image sensor-based miniature spec-
trometers have been widely considered the most viable candidates for
resolving the tradeoff between miniaturizing size and retaining per-
formance. They offer the capability of integrating millions (and even
tens of millions) of photosensors while being very compact and robust;
additionally, they have been widely tested in smartphones and lab-on-
a-chip systems. Similar to how encoding capacity can be increased by
the length of coding, the resolution of such CMOS/CCD image sensor-
based computational spectrometers can be efﬁciently enhanced by
increasing the number of spectrum-disparate ﬁlters. Therefore,
developing miniature spectrometers by devising optical microﬁlter
arrays with many spectrum-disparate elements and spectrum recon-
struction algorithms has recently come to the forefront. Many types of
microﬁlters, such as quantum dots21,22, photonic crystals23–26, plas-
monic encoders27, plasmonic rainbow chips28, metamaterials6,11,15,29,30,
liquid crystals31, random structures32,33, multilayer ﬁlm ﬁlters and
interference ﬁlters12,34–38, and 3D-printed microoptics39, have been
demonstrated to be useful for computational spectrometry. Multilayer
ﬁlm ﬁlters have good ﬂexibility in tailoring optical spectral
responses12,36,37. However, their fabrication processes using many steps
of deposition/patterning are less scalable in the fabrication of large-
scale distinct ﬁlter arrays. Nanophotonic methods that realize the
optical responses of nanostructures via material and geometric
nanoengineering have become among the most promising approa-
in which the
ches. For instance, plasmonic 2D chirped gratings,

rainbow trapping effect is utilized to split wavelengths40, have been
used to construct a dual-function computational spectrometer for
simultaneous spectroscopic and polarimetric analysis. However, the
optical transmittance of such metallic 2D chirped gratings is low; thus,
computational spectrometers can operate in reﬂection mode only,
which may limit further miniaturization for portable applications.
Metamaterial/metasurface structures have also been used to fabricate
optical microﬁlter arrays for computational spectrometers6,11, and very
promising results with subnanometer spectral resolution have been
demonstrated29,30. However, such nanophotonic ﬁlters usually require
the use of either e-beam lithography (EBL) or nanoimprinting with EBL-
fabricated nanotemplates to fabricate many ultraﬁne structures at the
nanometer scale. These nanofabrication processes are very time-
consuming and expensive and thus limit the total number of manu-
facturable spectrum-disparate microﬁlters. Therefore,
innovative
designs are still needed to alleviate the dependence of nanophotonic
microﬁlters on nanometer-scale geometry to enable the fabrication of
very large-scale arrayed spectrum-disparate microﬁlters for high-
performance computational spectrometers.

In this paper, we present an artiﬁcial intelligence (AI)-empowered
miniature spectrometer based on a highly scalable plasmonic
nanoparticles-in-cavity microﬁlter array to resolve the above-
mentioned challenges. As shown in Fig. 1, the plasmonic microﬁlter
array is used to sample incident light before the light beam is detected
by a digital image sensor. The image data carry spectral information
about the incident light and can be used to reconstruct the spectrum
of incident light via algorithms. The plasmonic nanoparticles-in-cavity
structure, in which both the length of the Fabry‒Pérot (FP) interfero-
metric microcavity and the size of the silver nanoparticles (AgNPs) can
be precisely tailored, is designed to harness the transmission spectra
of the microﬁlters. Owing to the strong coupling between the FP
resonance and the localized surface plasmon resonance or Mie reso-
nance of AgNPs, such a structure greatly enhances the spectral diver-
sity to develop large-scale arrayed optical disparate microﬁlters.
Moreover, a digital ultraviolet exposure-based fabrication technology
was established to directly print both size-controlled AgNPs and

Nature Communications |

 (2024) 15:3807

2

<!-- page: 3 -->

Article

https://doi.org/10.1038/s41467-024-47487-y

length-varying FP cavities to ensure the high scalability of the plas-
monic microﬁlter array. Leveraging a machine learning-based training
process, the AI-empowered miniature spectrometer with a plasmonic
microﬁlter array of more than a thousand spectrum-disparate micro-
ﬁlters was demonstrated to measure visible-light spectra at sub-
nanometer resolution.

Results
Plasmonic nanoparticles-in-cavity microﬁlter array
Microcavity plasmonics with strong coupling between optical micro-
cavities and plasmons have recently emerged as tools for tailoring the
optical responses of photonic structures41,42. Here, we incorporate
AgNPs into an FP microcavity to harness the strong coupling between
FP resonance and Mie resonance for the creation of large-scale arrayed
microﬁlters with different transmission spectra. When considering a
layer of random and dense AgNPs, diffraction orders resulting from a
periodic lattice of scatterers can be neglected43,44. The corresponding
reﬂection and transmission can be expressed as functions of fre-
quency, which is known as Mie resonance. For small AgNPs, the
reﬂection from such an AgNP layer is weak. When AgNPs are located at
one of the antinodes of the FP mode, the strong coupling in the cavity
leads to Rabi splitting, which can be expressed as41,43,44:

r

1
λ

±

=

1
λ

0

1 ±

!

ﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃ
2πV
AL

ð1Þ

where λ0 is the wavelength matched between the plasmonic resonance
and the FP cavity mode, λ+ and λ− are the split resonant peak positions,
V is the effective scatter volume, A is the unit cell area, and L is the
equivalent length of the FP cavity. This reveals that a high-density
metal nanoparticle layer is favorable for large Rabi splitting, and the
splitting magnitude is inversely proportional to the square root of the
cavity length. When the AgNP layer is at the center of the cavity, odd
modes of the FP cavity interact with the plasmons of the Mie
resonance; when the AgNP layer is at other positions, even modes
may also interact with plasmons. For longer etalon lengths L and high-
order modes, the splitting effect is reduced. Notably, as the
concomitant on-resonance quasistatic polarizability of Mie resonance
can far exceed the polarizability attained by a single dipole scatter41,45,
a low-Q Mie resonance of AgNPs can also lead to strong coupling.

Considering such coupling mechanisms, we design a plasmonic
nanoparticles-in-cavity microﬁlter to make large-scale arrayed thin-
ﬁlm microﬁlters with different transmission spectra, as shown in Fig. 1.
In this design, a photopolymer layer together with two silver nano-
layers is used to form FP microcavities; therefore, the length of FP
microcavities can be precisely tailored by dynamic UV exposure
technology. Moreover, with the incorporation of a titanium dioxide
photocatalytic nanolayer, these size-controlled AgNPs can be directly
printed by precision photoreduction technology46,47, avoiding the use
of expensive nanofabrication processes such as EBL. In contrast to
microﬁlters engineered by either FP microcavity length or AgNP size
alone, combinations of n FP microcavity lengths and m AgNP sizes can
provide n × m different microﬁlters and thus endow such thin-ﬁlm
microﬁlter devices with high scalability for high-resolution broadband
computational spectrometers.

Figure 2 shows the simulation results of the transmission spectra
of these plasmonic nanoparticles-in-cavity microﬁlters. The thickness
of the two silver mirror layers is optimized to 25 nm to balance the
transmission and the resonance strength of the FP cavity. The thick-
nesses of the SiO2 protective layer and TiO2 photocatalytic layer, which
form the space between the AgNPs and the bottom Ag mirror, are set
to 43.5 nm and 10 nm, respectively. Figure 2a(i–iii) shows the trans-
mission spectra of the plasmonic microﬁlters when the thickness of the
photopolymer layer is 250, 320, or 400 nm. In the 250 nm case (see
Fig. 2a(i)), when the AgNP diameter increases, a redshift of the 2nd FP

peak can be observed, even though the 2nd FP peak (500–600 nm) is
not exactly at the position of the plasmonic resonance mode
(~400 nm). In the 320 nm case (see Fig. 2a(ii)), when the AgNP diameter
increases, a typical Rabi splitting of the 3rd FP peak can be observed at
wavelengths ranging from 400 to 450 nm, as this coincides with the
plasmonic resonance mode. A redshift of the 2nd FP peak at
600–700 nm can also be observed. In the 400 nm case (see Fig. 2a(iii)),
when the AgNP diameter increases, the 2nd FP peak and the 3rd FP
peak both redshift, while the 4th FP peak blueshifts. These results show
that the introduction of AgNPs directly causes Rabi splitting and also
causes a Rabi splitting-like opposite shift to FP modes on two sides of
the plasmonic resonance mode, even if those sides are far from the
plasmonic resonance frequency near 400 nm, such that the response
can effectively cover the visible spectrum. Notably, these shifts are not
caused by the unidirectional equivalent cavity length change but
rather by the coupling of the two resonant systems, thus resulting in
opposite shift directions.

Figure 2b(i, ii) shows the transmission spectra of the plasmonic
microﬁlters when the average diameters of the AgNPs are 10 nm and
8 nm, respectively, while the thickness of the photopolymer layer
changes from 260 to 350 nm. With the movement of the FP peaks
according to the change in cavity length, another typical phenomenon
of strong coupling, anticrossing, can be observed in the movement of
the Rabi splitting peaks (i.e., the FP− peak with its peak wavelength λ−
and the FP+ peak with its peak wavelength λ+), as shown in Fig. 2c.

More detailed numerical simulation results are provided in
Fig. 2d, e. Figure 2d shows the transmission spectrum of the total
microﬁlter structure when the diameter of the AgNPs changes from 0
to 60 nm, and the thickness of the photopolymer is ﬁxed at 200, 300,
and 400 nm. Figure 2e shows the transmission spectrum of the total
microﬁlter structure when the thickness of the photopolymer layer
changes from 50 to 500 nm, and the diameter of the AgNPs is ﬁxed at
0, 10, or 20 nm. These results demonstrate that changing the thickness
of the photopolymer layer (the length of the FP cavity) and the size of
the AgNPs, both exhibit clear modulatory effects on the overall spec-
tral response of the strong coupling structure, which can realize a
spectral variety of ﬁlters.

Fabrication and characterization of the plasmonic
microﬁlter array
The fabrication of such a plasmonic microﬁlter array includes ﬁve
steps: sputtering deposition of silver and SiO2 nanolayers (acting as a
bottom mirror and protective layer, respectively); sol-gel spin coating
of the TiO2 nanolayer; direct printing of size-controlled AgNPs;
grayscale patterning and nanoscale thickness tuning of polymer FP
cavities; and sputtering deposition of silver and SiO2 nanolayers (act-
ing as a top mirror and protective layer, respectively), as shown in
Fig. 3a. Two critical steps of the fabrication process are direct printing
of size-controlled AgNPs and nanoscale thickness tuning of the poly-
mer FP cavity, which are the keys to achieving a large-scale spectrum-
disparate microﬁlter array.

Recently, we developed a precision photoreduction technology
to additively print size-controlled AgNPs or gold nanoparticles
(AuNPs) using a digital UV exposure technique for plasmonic
applications46,47. With the use of an opaque substrate with a silver
mirror layer (for FP microcavities), however, previous printing pro-
cesses cannot be directly applied, as the UV light must illuminate the
TiO2 photocatalytic layer through the silver salt solution instead of
through the bottom SiO2 substrate side. There were two challenges
associated with this technique: (i) UV light may directly trigger
unwanted photoreduction reactions in silver salt solution; (ii) the
scattering of UV light may increase with the growth of AgNPs, and the
resulting UV pattern may become too blurry to print a well-deﬁned
micropattern of AgNPs. To overcome these challenges, we modiﬁed
the previous material formulation. Ethylene glycol was used to replace

Nature Communications |

 (2024) 15:3807

3

<!-- page: 4 -->

Article

https://doi.org/10.1038/s41467-024-47487-y

Fig. 2 | Numerical simulation results of plasmonic nanoparticles-in-cavity
spectrum-disparate microﬁlters. a Rabi splitting and opposing wavelength shift
phenomena: (i–iii) the transmission spectra of the microﬁlters with different sizes
of AgNPs when the thickness of the photopolymer layer(t) is 250, 320, and 400 nm,
respectively. b Wavelength shifts caused by the change of photopolymer layer
thickness: (i, ii) the transmission spectra of the microﬁlters with different thick-
nesses of the photopolymer layer when the diameter of AgNPs(d) is 10 and 8 nm,

respectively. c Anti-crossing phenomenon, based on the peak wavelength data
from (b(ii)). d Modulation effect of AgNP size on the transmission spectra of total
microﬁlter structure: (i–iii) the transmission spectra of the microﬁlters whose
photopolymer layer has the thickness of 200, 300, and 400 nm, respectively.
e Modulation effect of polymer layer thickness on the transmission spectra of total
microﬁlter structure: (i–iii) the transmission spectra of the microﬁlters with 0, 10,
and 20 nm AgNP diameters, respectively.

water and glucose to act as both a solvent and reducing agent. The
previously used additive PVP was removed from the solution. Experi-
ments revealed that such an adjustment can slightly lower the activity
of the silver salt solution and thus enhance the stability of the printing
process. Figure 3b shows SEM images of the printed AgNPs, from

which one can see that AgNPs of different sizes with diameters ranging
from 0 to 50 nm are printed through the control of the UV expo-
sure dose.

To rapidly fabricate polymer cavity length-varying FP micro-
cavities, a digital grayscale photopolymerization technology, as shown

Nature Communications |

 (2024) 15:3807

4

<!-- page: 5 -->

| Article |     |     |     | https://doi.org/10.1038/s41467-024-47487-y |     |
| ------- | --- | --- | --- | ------------------------------------------ | --- |
a
Sputtering
|            |     |                    | Gray-scaleexposure | Development |     |
| ---------- | --- | ------------------ | ------------------ | ----------- | --- |
| Sputtering |     | Gray-scaleexposure |                    |             |     |
Spin-coating
|     |     | AgNPs | Photopolymer | Photopolymer |     |
| --- | --- | ----- | ------------ | ------------ | --- |
TiO layer
| Ag/SiO 2 layer | 2   |     |     |     |     |
| -------------- | --- | --- | --- | --- | --- |
| i              | ii  | iii |     | iv  | v   |
Heating
| b   |     |     | c   |     |     |
| --- | --- | --- | --- | --- | --- |
| i   | ii  | iii | i   | ii  | iii |
308.4 nm
146.1 nm
77.9nm
| iv  | v   | vi    |     |     |       |
| --- | --- | ----- | --- | --- | ----- |
|     |     | 200nm |     |     | 200nm |
d
| i   |     | ii  |     | iii |     |
| --- | --- | --- | --- | --- | --- |
v
iv
|     |     | iv  |     | v   |     |
| --- | --- | --- | --- | --- | --- |
iii
ii
400 μm 40 μm
Fig.3|Fabricationofplasmonicnanoparticles-in-cavitymicrofilterarray. imagesofprintedAgNPs.cSEMimagesofthecross-sectionsofthefabricated
aSchematicsoffabricationprocesses:(i)sputteringofAg/SiO layers;(ii)spin polymerthickness-tunedFPmicrocavities.dTransmissiveopticalimagesofthe
2
coatingofTiO2nanolayer;(iii)directprintingofsize-controlledAgNPs;(iv)grays- fabricatedplasmonicmicrofilterarray:(i)thewholesampleimagewith1152
calepatterningofpolymerFPcavities;(v)sputteringofAg/SiO2layers.bSEM microfilters;(ii-v)partiallyenlargedimagesofeightmicrofilters.
inFig.S1,wasdevelopedtoenablerapidmicrometer-scalepatterning Notably, both fabrication techniques are based on digital
andultrafinenanometer-scalethicknesstuningofphotopolymerfilms. ultraviolet exposure technology using a digital micromirror array
More specifically, an oxygen inhibition mechanism of free-radical (DMD). A high-speed DMD has a switching time of less than one
polymerizationisusedincombinationwithgrayscaleopticalexposure millisecond, which enables ultrafast, parallel modulation of UV
totailorthepolymerizationofthepolymerintheverticaldirection. exposuredosesatdifferenttargetpositions.ThesizeoftheAgNPs
Oxygeninhibitionleadstoaninductionperiodandcansignificantly andthethicknessoftheFPmicrocavitiescanberapidlyandfinely
polymerization48–50.
slow For the dipentaerythritol hexaacrylate tailored via precision photoreduction and grayscale photo-
film
(DPHA) with a thickness of hundred nanometers used in our polymerization,respectively,tofabricatethedesignedlarge-scale
experiments,thediffusionofoxygenfromtheairtothefilmresultsina disparate microfilter array. Figure 3d shows a fabricated sample
gradientofoxygeninhibitionintheverticaldirection.UVlightcanbe withatotalof1152microfilters.Thesizeofeachmicrofilterelement
exponentially absorbed in the same direction. Consequently, poly- is38.1μm×38.1μm,whilethetotalsizeofthemicrofilterarrayis
merizationmayinitiatefromthebottomandextendtothetopofthe 2.914mm×2.690mm.Thecolorofthetransmissiveopticalmicro-
photopolymer film, and the degree of polymerization in the scope images of the fabricated microfilters periodically change
uppersectionwillberelativelylowerthanthatinthebottomsection. from blue to red according to the tuning of the fabrication para-
meters,whichrevealsthegreatflexibilityofsuchprecisionphoto-
Inthefollowingdevelopmentprocess,oligomerswithalowdegreeof
polymerizationmaybedissolvedbythesolvent.Afterdevelopment, reduction and digital greyscale photopolymerization combined
thepolymerfilmisfurtherbakedatarelativelyhightemperature(at fabrication processes. Additional intermediate results during the
120°Cfor2h)toevaporatethesolventandachieveastablenanofilm. production process can be found in Fig. S2a, b, and additional
Thereactivityandviscosityofthemonomer,theconcentrationofthe fabricatedmicrofiltersamplescanbeseeninFig.S2c.
photoinitiator, and the intensity of the UV light were optimized to Themeasuredtransmissionopticalspectraofthefabricatedlarge-
| flexibly |     |     |     | microfilters |     |
| -------- | --- | --- | --- | ------------ | --- |
tune the thickness of the micropatterned polymer at the scale arrayed plasmonic are shown in Fig. 4. Figure 4a
microfilter
nanoscale.Typicalcross-sectionalSEMimagesofthefabricatedpho- shows that such a plasmonic array provides high-density
topolymernanofilmswithdifferentthicknessesareshowninFig.3c. transmissionspectralpeaks,i.e.,2436transmissionpeaks,rangingfrom
5
| NatureCommunications|(        2024)1  | 5:3807  |     |     |     |     |
| ------------------------------------- | ------- | --- | --- | --- | --- |

<!-- page: 6 -->

Article

https://doi.org/10.1038/s41467-024-47487-y

Fig. 4 | Measured spectra of the fabricated plasmonic nanoparticles-in-cavity
microﬁlters. a Transmission spectra of all elements of the fabricated microﬁlter
array. b Distribution of the peak wavelengths of all elements of the fabricated
microﬁlter array. c Typical transmission spectra of microﬁlter elements: i-ix, the
transmission spectra of the microﬁlters whose photopolymer layer has the
thickness of ~240, ~280, ~310, ~330, ~370, ~410, ~430, ~450, and ~480 nm,

respectively. d Typical Rabi splitting and peak wavelength shifts in reﬂection and
transmission spectra: (i, ii) the reﬂection and transmission spectra of a microﬁlter
whose photopolymer layer has a thickness of ~60 nm; (iii, iv) the reﬂection and
transmission spectra of a microﬁlter whose photopolymer layer has a thickness
of ~310 nm.

425 to 850 nm. The full widths at half-maximum (FWHMs) of those
transmission spectral peaks range from 12.2 to 88.3 nm, with an average
value of 23.8 nm. The wavelength and transmittance distributions of
these spectral peaks are shown in Fig. 4b. Typically, measured trans-
mission spectra are given in Fig. 4c, which shows that these microﬁlters
have sharp transmission peaks varying in the wavelength range from
400 to 900 nm. The peak density distributions and estimated ideal
spectral resolving abilities of the fabricated plasmonic microﬁlters are
shown in Fig. S3.

Moreover, Rabi splitting, which was predicted via numerical
simulation, was observed in the measured reﬂection and transmis-
sion spectra in the short wavelength region. When the cavity length
is short, a broad resonance peak of the 1st-order FP mode appears in
the wavelength range of visible light. With the increasing size of the
AgNPs, clear spectral splitting was observed at approximately
400–600 nm in both the reﬂection and transmission spectra, as
shown in Fig. 4d(i, ii). However, the depth of the transmission dip
caused by Rabi splitting is not as deep as that in the numerical
simulation results, which may be attributed to the variation in the
size of the printed AgNPs. When the cavity length becomes

relatively longer, the resonance spectral peaks of the 2nd- and 3rd-
order FP modes enter the visible light range (see Fig. 4d(iii) and 4-
d(iv)). For this case, the resonance spectral peak of the 3rd FP mode
shows Rabi splitting because its resonance wavelength is close to
that of plasmonic AgNPs, while the resonance spectral peak of the
2nd FP mode remains in a longer wavelength region and may shift to
a longer wavelength with increasing size.

The polarization dependence of these plasmonic microﬁlters was
measured with a polarization-switchable input light beam, as shown in
Fig. S4. The transmittance of plasmonic microﬁlters changes minimally
when the polarization of the linearly polarized input light varies from 0
to 180°. The measured polarization dependence is approximately
0.086 dB, which indicates that the computational spectrometer is not
sensitive to the polarization of the input light. The cross-correlation
coefﬁcients and their statistical distributions in the transmission
spectra of the fabricated plasmonic microﬁlters are presented in
Fig. S5. The majority (~70.6%) of the cross-correlation coefﬁcients are
between 0.2 and 0.6. This result signiﬁes the necessity of the use of the
AI method for spectrum reconstruction in our computational
spectrometer.

Nature Communications |

 (2024) 15:3807

6

<!-- page: 7 -->

| Article |     |     |     |     |     |     |     |     | https://doi.org/10.1038/s41467-024-47487-y |     |     |     |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- | --- | ------------------------------------------ | --- | --- | --- | --- | --- |
|         |     |     |     |     |     |     |     |     | c                                          |     | L   |     |     |     |
AI-empoweredminiaturecomputationalspectrometer The hyperparameter is used for norm regularization of the
|     |     |     |     |     |     |     |     |     | 2   |     | 2   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
A machine-learning-based AI method was established to enable the parameter vector w. This hyperparameter is also used in ridge
spectrometer to use a large-scale plasmonic microfilter array to regression52.L normregularizationreducesnoiseandaddsstabilityto
2
reconstructthespectrumofaninputlightbeamfromtheCMOSimage thealgorithmwhenthetrainingdataarehighlycorrelated.Whenlarge-
output. Suppose that there are m microfilters and n training data scalearrayedmicrofilterswithweakspectralorthogonalityareusedin
points that are the pairs of input light spectra and CMOS outputs: ourcomputationalspectrometer,thetrainingprocessproducesmany
(x,y),j=1,…,n.Aninputlightspectrumx(λ)isafunctionthatmaps
j j j similaroutputimages.Numerically,thistrendcausestheleast-square
eachwavelengthλtotheintensityofthelightatthatwavelength.When
|     |     |     |     |     |     | regression |     | problem | in Eq. | (4) | to be ill-posed, |     | resulting | in non- |
| --- | --- | --- | --- | --- | --- | ---------- | --- | ------- | ------ | --- | ---------------- | --- | --------- | ------- |
a microfilter array of m elements is used, we have a CMOS image identifiability and overfitting. A corresponding solution is to use L
2
outputwithmeffectivepixelvaluesy =[y ,…,y j,m]Tforeachinput normregularizationbysettingc >0,whichrestrictslargecomponents
|     |     |     | j   | j,1 |     |     |     |     |     | 2   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
lightspectrumxj.Foranewunknowninputlightspectrumxe(λ),the of the parameter vector w and thus has a smoothing effecton the
problemishowtoreconstructxeðλÞfromtheCMOSoutputỹ=[ỹ ,…, solution. From the optimization perspective, the quadratic penalty
1
ỹ m]T.Toachieveefficientspectrumreconstruction,weassumethati)
|     |     |     |     |     |     | term                                     | in the | loss | function | (Eq. | (5)) results                  | in  | a strongly | convex |
| --- | --- | --- | --- | --- | --- | ---------------------------------------- | ------ | ---- | -------- | ---- | ----------------------------- | --- | ---------- | ------ |
|     |     |     |     |     |     | function53;e.g.,thematrix∇2Loss(cid:4)2c |        |      |          |      | Iispositivesemidefiniteforall |     |            |        |
thetrainingdata,i.e.,theinputsinglenarrow-peaklightspectra,are 2
sufficientandii)thereconstructiontargetisacontinuousspectrum,
elementsexceptasubsetofzeromeasurements,whichendowsthe
whichfacilitatestheuseofdenoisingmethodssuchasLASSO,ridge algorithmwithmanyadvantages,suchas(i)auniqueglobalminimum
regression,totalvariation(TV),andquadraticvariation(QV). withoutotherlocalminimaand(ii)fastconvergence.
Toensuretheeffectivenessofthetrainingprocess,weapplya Thehyperparameterc leadstothetermTV,whichoftenappears
3,1
series of single-narrow-peak light spectra generated by a tunable infusedLASSO22,54,55toenhancethelocalconstancyofthecoefficient
monochromatorastrainingdata.Then,anyinputlightspectrumxecan profile.Inourcontext,thisapproachencouragestheresponsivenessof
be effectively constructed by a linear combination of such training thereconstructed lightspectrumsuchthatitreactsquicklywhena
lightspectraxjas: major change in intensity is detected across the wavelength while
|     |     |     |     |     |     | otherwise |     | maintaining | stability. |     | This process | preserves |     | more edge |
| --- | --- | --- | --- | --- | --- | --------- | --- | ----------- | ---------- | --- | ------------ | --------- | --- | --------- |
Xn
|     |     |           |          |     |     | information, |     | such | assquarewave-like |     | outputs.The |     | hyperparameter |     |
| --- | --- | --------- | -------- | --- | --- | ------------ | --- | ---- | ----------------- | --- | ----------- | --- | -------------- | --- |
|     |     | x~ðλ Þffi | w jxj ðλ | Þ,  | ð2Þ |              |     |      |                   |     |             |     |                |     |
i i c promotescontinuityand smoothness ofthe reconstructed light
|     |     |     | j=1 |     |     | 4,  | 1        |           |           |     |        |               |     |             |
| --- | --- | --- | --- | --- | --- | --- | -------- | --------- | --------- | --- | ------ | ------------- | --- | ----------- |
|     |     |     |     |     |     | sp  | e ctrum. | This term | is called | QV  | in the | literature56. | In  | the present |
whereλ context, this approach facilitates Gaussian-wave-like outputs. The
iarethediscretizedwavelengthsundermonitoringbyacali-
|     |     |     |     |     |     | hyperparametersc |     |     | (p≥2) |     |     |     |     | c (q≥2) |
| --- | --- | --- | --- | --- | --- | ---------------- | --- | --- | ----- | --- | --- | --- | --- | ------- |
brationspectrometer.BecausetheCMOSsensortypicallyhasalinear 3,p control variants of TV, while 4,q
responsetoinputlight,i.e.,ylinearlydependsonx,therelationship
controlvariantsofQV.TheyintroducelargerstepsizesinTVandQV
betweentheCMOSoutputsỹandyjcanbederivedfromEq.(2)as: andshouldbesetaccordingtothespacingoftheinputlightspectrain
training.Inpractice,onlyafewofthosetermsareneeded,withthe
|     |     |     | Xn      |     |     | othertermssetto0. |          |     |         |          |           |            |     |            |
| --- | --- | --- | ------- | --- | --- | ----------------- | -------- | --- | ------- | -------- | --------- | ---------- | --- | ---------- |
|     |     | y~≈ | w jyj : |     | ð3Þ |                   |          |     |         |          |           |            |     |            |
|     |     |     |         |     |     |                   | Notably, | our | machine | learning | algorithm | represents |     | a general- |
j=1
|     |     |     |     |     |     | ization | of  | various | algorithms, | such | as least | squares, | LASSO, | ridge |
| --- | --- | --- | --- | --- | --- | ------- | --- | ------- | ----------- | ---- | -------- | -------- | ------ | ----- |
Equivalently regression,elasticnet,fusedLASSO,TV,andQV,andthusourmodel
2 3 2 32 3 adaptstodifferentpracticalcasesbyusingdifferenthyperparameters.
|     |     | ~y y | (cid:3) (cid:3) (cid:3) y |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | ---- | ------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
n w W h e n c = c = c 3,p = c ,q = 0 ( p ≥ 1 , q ≥ 1) , th e o p tim iz a ti on r e d u c e s to
|     | 6   | 1 7 6 1 ,1 |     | ,1 7 6 17 |     |     | 1   | 2   | 4   |     |     |     |     |     |
| --- | --- | ---------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
6 . . 7 6 . . . . . . 7 6 . . 7 lea s t sq u ar e s . W h en c = c = c = 0 ( p ≥ 1, q ≥ 1), t h e op t i m i z at io n
|     | 4   | . 5≈ 4 . | .   | . 5 4 . 5 | ð4Þ |     |               |          | 2         | 3 ,p 4 ,q |          |          |             |                    |
| --- | --- | -------- | --- | --------- | --- | --- | ------------- | -------- | --------- | --------- | -------- | -------- | ----------- | ------------------ |
|     |     |          |     |           |     | b e | c o m e s L A | S SO . W | h e n c = | c =       | c = 0 (p | ≥ 1, q ≥ | 1 ), t he o | p ti m iz a t i on |
|     |     | ~y       |     |           |     |     |               |          | 1         | 3 , p     | 4 ,q     |          |             |                    |
m y 1,m (cid:3)(cid:3)(cid:3) y n,m w n in v o l ve s r id g e re g re s s io n . W h e n c = c = 0 (p ≥ 1 , q ≥ 1) , th e o p t i m i-
|     |     |     |     |     |     |     |     |     |     |     | 3 ,p 4,q |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | -------- | --- | --- | --- |
zationappearsasanelasticnet,whichisthecombinationofLASSOand
Therefore,theproblemoffindingw j,wherej=1,….,n,forthe ridgeregression53.Whenc =c 3,p=c 4,q=0(p≥2,q≥1),theoptimiza-
2
|     |     |     |     |     |     | tioncomestobefusedLASSO.Whenc |     |     |     |     | =c  | =c 3,p=c | 4,q=0(p≥2,q≥1), |     |
| --- | --- | --- | --- | --- | --- | ----------------------------- | --- | --- | --- | --- | --- | -------- | --------------- | --- |
spectrum construction is transformed into solving the following 1 2
optimizationproblem: the optimization is TV. When c =c =c 3,p=c 4,q=0 (p≥1, q≥2), the
|     |     |     |     |     |     |                                                            |     |     |     | 1   | 2   |     |     |     |
| --- | --- | --- | --- | --- | --- | ---------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | optimizationisQV.Generally,thelargerthehyperparameters(c,c |     |     |     |     |     |     |     | ,   |
|     |     |     | !   |     |     |                                                            |     |     |     |     |     |     |     | 1 2 |
Xm Xn 2 Xn Xn c , a n d c q) a r e, t h e m o r e r o b u st t h e m et h o d is to n o i s e .N e ve r th el e ss ,
| MinimizeLossðw | ,(cid:3)(cid:3)(cid:3),w | Þ= ~y | (cid:4) w y | +c jw j+c | w2  | 3 ,p | 4 , |     |     |     |     |     |     |     |
| -------------- | ------------------------ | ----- | ----------- | --------- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
1 n k j j,k 1 j 2 j b e c a u s e t h e u s e o f t o o la r g e h y p e r p ar am e t e rs m ay fi l t e r ou t w e ak a n d
|     |     |     | j=1 | j=1 j=1 |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
k=1 sharp signals, proper selection of hyperparameters is important for
|     |     | Xn(cid:4)1 | Xn          | Xn(cid:4)1 Xn |             |     |     |     |     |     |     |     |     |     |
| --- | --- | ---------- | ----------- | ------------- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | c          | jw (cid:4)w | j+ c          | ðw (cid:4)w | Þ2, |     |     |     |     |     |     |     |     |
+ 3,p j j(cid:4)p 4,q j j(cid:4)q computational spectrometers to simultaneously contain noise and
|     |     | p=1 | j=p+1 | q=1 j=q+1 |     |          |          |     |             |     |                     |     |             |     |
| --- | --- | --- | ----- | --------- | --- | -------- | -------- | --- | ----------- | --- | ------------------- | --- | ----------- | --- |
|     |     |     |       |           |     | maintain | spectral |     | resolution. | In  | the implementation, |     | CVXPY57,58, | an  |
ð5Þ
|     |     |     |     |     |     | open-source                |     | Python | package | for | convex               | optimization | problems, | is         |
| --- | --- | --- | --- | --- | --- | -------------------------- | --- | ------ | ------- | --- | -------------------- | ------------ | --------- | ---------- |
|     |     |     |     |     |     | usedtodeterminetheoptimalw |     |        |         |     | j.Withthecalculatedw |              |           | j,theinput |
wherec ,c ,c 3,p,andc 4,qarenonnegativehyperparameters.Thefirst lightspectrumxe(λ)canbereconstructedbyusingthetraininglight
1 2
termisaleast-squarestermusedtominimizethediscrepancybetween spectrax j(λ),asshowninEq.(2).Adiagramofourmachinelearning-
thecalculatedCMOSresponseofthereconstructedspectrumandthe basedspectrumreconstructionprocedureisshowninFigureS6.
measuredCMOSreadings.Thelastfourtermsareregularizationterms In our experiments, a tunable optical monochromator with a
usedtodenoiseandensuretherobustnessofthemachinelearning broadband halogen tungsten lightsource(WDG15-Z,BeijingOptical
algorithm. Century Instrument Co., Ltd., China), a xenon lamp light source
Thehyperparameterc influencestheL normoftheparameter (BBZM-3,AnhuiBobeiLightingElectricalApplianceFactory,China),a
|     |     | 1   |     | 1   |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
vector w and induces its sparsity such that w has fewer nonzero monochrome camera (ASI178MM camera, Suzhou ZWO CO., LTD.,
components.Thishyperparameterisalsoknownastheleastabsolute China)witha14-bitCMOSimagesensorwith3096×2080pixels(Sony
shrinkage and selection operator (LASSO)51. In the context of our IMX178 sensor, Sony Group Corporation, Japan), and a commercial
spectrumreconstruction,alargerc
1 promotessparserreconstruction optical spectrometer (USB4000, Ocean Optics, USA) were used to
|     |     |     | filtered |     |     |     |     |     |     |     |     | plasmonicmicrofilter |     |     |
| --- | --- | --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | -------------------- | --- | --- |
(for example, low intensities are out as noise,resulting in a construct a setup for training and testing the
narrow-peaklightspectrumwithzerointensityatmostwavelengths). array-basedcomputationalspectrometer,asshowninFigureS7.For
7
| NatureCommunications|(        2024)1  |     |     | 5:3807  |     |     |     |     |     |     |     |     |     |     |     |
| ------------------------------------- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

<!-- page: 8 -->

| Article |         |     |     |       |     |     |       |     |     | https://doi.org/10.1038/s41467-024-47487-y |     |     |       |     |
| ------- | ------- | --- | --- | ----- | --- | --- | ----- | --- | --- | ------------------------------------------ | --- | --- | ----- | --- |
| a       |         |     |     |       |     |     |       |     | b   |                                            |     |     |       |     |
|         | i Input |     | ii  | Input |     | iii | Input |     | i   | Input                                      |     | ii  | Input |     |
Reconstructed Reconstructed Reconstructed Reconstructed Reconstructed
| ytisnetnI |     |     | ytisnetnI |     |     | ytisnetnI |     |     | ytisnetnI |     |     | ytisnetnI |     |     |
| --------- | --- | --- | --------- | --- | --- | --------- | --- | --- | --------- | --- | --- | --------- | --- | --- |
0.8 nm
1.0 nm
|     | 447 | 450 | 453 547 | 550 | 553 | 647 | 650 | 653 | 546 | 549 | 552 | 546 | 549 | 552 |
| --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Wavelength (nm) Wavelength (nm) Wavelength (nm) Wavelength (nm) Wavelength (nm)
| c   |     |     |     |     |     |     |     | d   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
)mn( rorrE htgnelevaW kaeP
|     | 1.0 |     |     |     |     |     |     | 2.0 |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
)mn( MHWF
|     | 0.5  |     |                 |         |     |     |     | 1.5 |     |     |                 |     |     |     |
| --- | ---- | --- | --------------- | ------- | --- | --- | --- | --- | --- | --- | --------------- | --- | --- | --- |
|     | 0.0  |     |                 |         |     |     |     | 1.0 |     |     |                 |     |     |     |
|     | -0.5 |     |                 |         |     |     |     | 0.5 |     |     |                 |     |     |     |
|     | -1.0 |     |                 |         |     |     |     | 0.0 |     |     |                 |     |     |     |
|     | 400  | 450 | 500             | 550 600 | 650 | 700 |     | 400 | 450 | 500 | 550             | 600 | 650 | 700 |
|     |      |     | Wavelength (nm) |         |     |     |     |     |     |     | Wavelength (nm) |     |     |     |
e
|           | i   | Input         |           | ii  | Input         |     |           | iii | Input         |     |           | iv  | Input         |     |
| --------- | --- | ------------- | --------- | --- | ------------- | --- | --------- | --- | ------------- | --- | --------- | --- | ------------- | --- |
|           |     | Reconstructed |           |     | Reconstructed |     |           |     | Reconstructed |     |           |     | Reconstructed |     |
| ytisnetnI |     |               | ytisnetnI |     |               |     | ytisnetnI |     |               |     | ytisnetnI |     |               |     |
550 600 650 700 550 600 650 700 550 600 650 700 550 600 650 700
Wavelength (nm) Wavelength (nm) Wavelength (nm) Wavelength (nm)
Fig.5|Testingresultsoftheminiaturecomputationalspectrometer.aTesting peakwavelengthsofthereconstructedspectrafornarrowsingle-peakspectrum
resultsforsingle-peakspectruminputs:(i–iii)thepeakwavelengthsofinputsingle- inputs.dTheFWHMsofthereconstructedspectrafornarrowsingle-peakspectrum
peakspectraare~450,~550,and~650nm,respectively.bTestingresultsfordual- inputs.eTestingresultsforsomebroadbandinputspectra:(i–iv)thebandwidthsof
peakspectruminputs:(i,ii)thewavelengthseparationsofinputdual-peakspectra thebroadbandinputspectraare~85,~40,~37,and~22nm,respectively.
are0.8,and1.0nm,respectively.cTheroot-mean-squareerrors(RMSEs)ofthe
easeofinstallation,the fabricated microfilterarray wasnot directly time-elongated exposure of two quickly generated adjacent single-
attachedtotheCMOSimagesensorbutwasinsteadinstalledonthe peak light spectra. Figure 5b shows that the spectrometer can dis-
imagingpositionofalens(DTCM110-16.6,VICOTechnologyCo.,Ltd., criminatetwoadjacentspectralpeakswithawavelengthseparationof
China)thatcanclearlyprojectthelightpatternpassingthroughthe ~0.8nm.Furthertestingofthespectrometer’sperformanceoverthe
microfilterarrayontotheCMOSimagesensor.Thelightoutputfrom
wholevisiblerangewasconductedbysweepingsuchsingle-peaklight
the tuneable monochromator is divided into two light beams by a spectraoverwavelengthsrangingfrom395nmto725nmwithastepof
beamsplitter.Onelightbeamismonitoredbyacommercialspectro- 0.2nm.Figure5cshowstheroot-mean-squareerrors(RMSEs)ofthe
meter to obtain x j, while the other light beam passes through the peakwavelengthsofthemeasuredspectra.Figure5cshowsthatthe
microfilter array, and the resulting light pattern generated by the spectrometer can measure peak wavelengths accurately over the
microfilterarrayisrecordedbythemonochromaticcameratoobtain whole testing wavelength range (i.e., 395–725nm), and its error is
y j.Thesemonochromeimagesthataremeasuredbythecamera,where approximately0.03nm.TheresultsofthemeasuredFWHMsofthe
thedarkfieldandbiasresponsewerecarefullycorrectedtoenhance
|     |     |     |     |     |     |     | peak | wavelengths |     | of the spectra |     | are shown | in Fig. | 5d. The average |
| --- | --- | --- | --- | --- | --- | --- | ---- | ----------- | --- | -------------- | --- | --------- | ------- | --------------- |
thesignal-to-noiseratio(SNR),werepretreatedwithpixelbinningand valueoftheFWHMsis0.65nm,whichisclosetotheFWHMofthe
datafilteringfornoisereduction.Typicalimagedataafterdenoising inputspectrum,i.e.,0.54nm.
processesforspectralreconstructionareshowninFig.S8. The ability of the spectrometer to measure broadband light
Figure 5 shows the test results of the computational optical spectra with asymmetric profiles was also tested. Here, the light
spectrometer,inwhichthecontrolhyperparametersc,c ,c ,c c spectrawere generated byusing the broadband lightsourceofthe
|     |     |     |     |     | 1 2 3,1 | 3,5, | 3,9, |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | ------- | ---- | ---- | --- | --- | --- | --- | --- | --- | --- |
andc intheobjectivefunction(Eq.(5))are600,0.1,0.1,0.02,0.05 monochromatortogetherwithafewbandpassfilters.Forfasttraining
4,1
| and0.06,respectively.Theotherhyperparameters,i.e.,c |     |                                              |     |     | 3,p(p=2,3,4, |     |     |              |     |                  |     |     |         |                  |
| --------------------------------------------------- | --- | -------------------------------------------- | --- | --- | ------------ | --- | --- | ------------ | --- | ---------------- | --- | --- | ------- | ---------------- |
|                                                     |     |                                              |     |     |              |     | and | measurement, |     | the spectrometer |     | was | trained | with a series of |
| 6,7,8,orp≥10)andc                                   |     | 4,q(q≥2),areallzero.Inthefirstgroupoftests,a |     |     |              |     |     |              |     |                  |     |     |         |                  |
broadersingle-peakspectrawithanaverageFWHMof~8.6nm.Cor-
seriesofsingle-peaklightspectrawithafullwidthathalfmaximum respondingly, the best suitable control parameters for spectrum
(FWHM) of ~0.54nm was used fortraining and testing the spectro- reconstruction were altered to c =1.41×105, c =1.4, c =1.09×107,
|     |     |     |     |     |     |     |     |     |     |     | 1   |     | 2   | 3,1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
meter. As shown in Fig. 5a, the computational spectrometer can c =1.14×105,c =4.6and c =4000.Theotherhyperparameters
|     |     |     |     |     |     |     | 3,5 |     | 3,9 |     | 4,1 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
measurepeakwavelengthsverywellatwavelengthsof450,550,and areallzero.TheresultingspectralreconstructionsareshowninFig.5e.
650nm. However, the spectral profile reconstructed at the short Thespectrometercanmeasureandreconstructbroadbandspectraof
differentprofileswell,andsmoothorabruptchangesinthespectral
wavelengthof650nmisslightlywiderthantheinputlightspectrum,
andbetterresultsareachievedatwavelengthsof450and550nm.The curveswerereconstructed.Forthefourinputspectraundertest,the
spectrum-resolvingabilityofthespectrometerwastestedbyusinga cosinesimilaritiesoftheirreconstructedspectraare0.9981,0.9958,
8
| NatureCommunications|(        2024)1  |     |     | 5:3807  |     |     |     |     |     |     |     |     |     |     |     |
| ------------------------------------- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

<!-- page: 9 -->

Article

https://doi.org/10.1038/s41467-024-47487-y

0.9941, and 0.9983. Additional test results for the measurement of
more broadband light spectra from OLEDs are given in Fig. S9. Another
test of the measurement of narrowband and broadband input spectra
using the same set of narrowband single-peak training spectra is shown
in Fig. S10. These results show that spectrometers can generally
measure various input spectra with different proﬁles.

Discussion
Because of their large number of photosensors, CMOS/CCD camera-
based computational spectrometers are widely regarded as among the
most promising tools for achieving next-generation high-performance
miniature/portable optical spectrometers. To achieve high resolution
for such a computational spectrometer, the ﬁrst step is to construct a
thin-ﬁlm transmissive spectrum-disparate microﬁlter array with high-
density distinct spectral peaks or/and valleys. Here, we present a
plasmonic nanoparticles-in-cavity microﬁlter array that provides a
near-perfect solution to this challenge. Two independent parameters,
i.e., the size of the AgNPs and the length of the FP cavity, can be
harnessed to tune the transmission spectra of the microﬁlters. Com-
pared to the scheme using pure FP cavity-based microﬁlters (i.e.,
without plasmonic nanoparticles)35, this approach can efﬁciently
increase the number of spectrum-disparate microﬁlters and thereby
solve the challenge of ultrahigh-precision nanofabrication of a large
number of different cavity lengths within a micrometer-scale thin ﬁlm.
Compared to the scheme using pure plasmonic nanoparticles (i.e.,
without FP microcavities), this approach can greatly enhance the
spectral tailoring ability and avoid the tough requirement of the pre-
cise engineering of individual plasmonic nanostructures for the fab-
rication
plasmonic
microﬁlter array.

spectrum-disparate

large-scale

of

a

We experimentally demonstrated that both the size and length of
the FP cavity of AgNPs can be precisely tailored by computer-
controlled dynamic UV exposure technology. The light pixels of the
UV light pattern are grouped to work parallelly in the patterning of
microﬁlter elements, while the exposure dose, which is typically con-
trolled according to the exposure time, is utilized to regulate nano-
particle size and tailor cavity length in the printing of AgNPs and the FP
cavity, respectively. Due to implementing such a unique fabrication
strategy, the proposed computational spectrometer has an important
advantage, i.e., high scalability, over other previously reported meth-
ods (see the comparison in Table S1) and thus has great potential in the
development of practical miniature computational spectrometers.

An evaluation of the critical role of the microﬁlter number in
enhancing the spectrometer resolution is presented in Fig. S11. Here,
two groups of single-narrow-peak light spectra with FWHMs of 0.61
and 0.44 nm were used to train and test a computational spectrometer
based on a plasmonic microﬁlter array of 1440 elements, after which a
portion of the CMOS outputs corresponding to a certain amount of
microﬁlters were sequentially extracted for spectrum reconstruction.
The achievable spectral resolution, represented by the achieved
FWHM of the reconstructed spectral peaks, is dramatically enhanced
with increasing microﬁlter number when the total number of ﬁlters is
less than ~500. The increase in the number of microﬁlters gradually
decreases when the total number of microﬁlters is greater than ~500,
and this contribution becomes negligible until the total number of
microﬁlters reaches ~1152 (for the case trained and tested with single-
peak spectra with a FWHM of 0.44 nm) or ~1440 (for the case trained
and tested with single-peak spectra with a FWHM of 0.61 nm).

The second most signiﬁcant factor that may limit the perfor-
mance of computational spectrometers, such as resolution, is the
efﬁciency of spectrum reconstruction algorithms and the training
dataset. Figures S12 and S13 present a comparison of the perfor-
mances of different algorithms, including ridge, TV, LASSO, and our
hybrid algorithm, on the reconstruction of spectra. Here, a series of
single-peak input spectra with an average FWHM of 0.44 nm over the

wavelength range from 580 to 680 nm were used for training and
testing. Compared with the results obtained by the LASSO, ridge, and
TV algorithms, the ridge algorithm performed better in terms of peak
wavelength error (Fig. S12(a–c)), while the LASSO algorithm had
relatively better performance in terms of the FWHM (Fig. S13(a–c)).
Inspired by these results, we developed a hybrid algorithm that is
similar to LASSO (i.e., c1 = 600, c2 = 0.1, c3,1 = 0.1, c3,5 = 0.02, c3,9 = 0.05
and c4,1 = 0.06 in Eq. (5); the other hyperparameters are all zero.) for
spectrum reconstruction. With these optimized parameters, the
hybrid algorithm can achieve an average FWHM of 0.48 nm, which is
highly consistent with the FWHM of the input spectrum. The RMSE
between the input and reconstructed peak wavelengths is 0.018 nm,
which also indicates the high accuracy of the spectrometer in terms
of spectrum reconstruction.

A spectrometer trained with narrower input spectra also exhibited
better performance in resolving two adjacent spectral peaks, as shown
in Fig. S14. The spectrometer can resolve two spectral peaks well with a
wavelength separation of 0.6 nm. This result is better than that
achieved by the spectrometer trained with the input spectra with 0.54-
nm wide input spectra, whose resolvable wavelength separation is
~0.8 nm, as shown in Fig. 5b(i). Using the spectral peak density infor-
mation given in Fig. S3, the ultimate resolution of the computational
spectrometer can be optimistically estimated to be 0.15–0.3 nm, which
indicates that the performance of such a computational spectrometer
may be further improved if a better reconstruction algorithm and
training method are adopted.

Another remarkable factor that may limit the performance of
computational spectrometers is noise, such as system errors and/or
measurement noise, because the spectral reconstruction problem of a
computational spectrometer is typically a seriously ill-conditioned
system of equations whose solution is sensitive to perturbations
coming from various types of noises59,60. To assess the susceptibility of
the computational spectrometer to noise, we intentionally loosened
the image data denoising process and then tested the effect of noise
levels, in terms of the root mean square error (RMSE), on the achiev-
able resolution. Figure S15 shows the corresponding test results for
single-narrow-peak inputs with a spectral width of ~0.61 nm in the
range of 527–725 nm. The achievable spectral resolution was enhanced
from 2.16 to 0.71 nm when the RMSE was decreased from 3.13% to
0.31%. This noise-susceptible result is in line with those of previously
reported computational spectrometers21,22.

To demonstrate its potential applications, a smartphone-based
computational spectrometer was constructed using a plasmonic
microﬁlter array and assembled as shown in Fig. S16a. One can see that
such a plasmonic microﬁlter array is very compatible with a smart-
phone because it makes full use of its image sensor and computing
power to make portable computational spectrometers. The pre-
liminary results obtained with the spectrometer are shown in Fig. S16b.
One can see that the portable spectrometer can very well measure the
broadband light spectrum with a bandwidth of ~50 nm. However, its
performance in measuring narrow spectral peaks needs further
improvement, which may be attributed to the relatively low contrast of
the image sensor.

Therefore, to further improve the performance of computational
spectrometers, especially in terms of spectral resolution, one needs to
further improve the fabrication processes, e.g., increase the uniformity
of AgNPs, to create better-quality plasmonic microﬁlter arrays with
high-density spectral peaks or/and valleys uniformly distributed
among elements; additionally, a better spectrum reconstruction
algorithm that is less sensitive to noise should be pursued. The
monochromator-based training setup can be further upgraded to
provide narrower bandwidth light spectra for training high-resolution
spectrometers. In addition, a better image sensor with high contrast
and a highly linear response is also needed for pursuing the ultimate
performance of computational spectrometers. To further pursue a

Nature Communications |

 (2024) 15:3807

9

<!-- page: 10 -->

Article

https://doi.org/10.1038/s41467-024-47487-y

broader range of applications, we can choose differential material
platforms to fabricate FP microcavities with more distinct cavity
lengths and to print different plasmonic nanoparticles, e.g., gold
nanoparticles (AuNPs), with Mie resonance wavelengths that are
longer than that of AgNPs, to construct a plasmonic microﬁlter array
for high-resolution broadband computational spectrometers.

An AI-empowered high-resolution computational spectrometer
based on a CMOS image sensor has been presented for measuring the
input spectra of visible light. A plasmonic nanoparticles-in-cavity
microﬁlter with strong coupling between the localized surface plas-
mon resonance of AgNPs and an optical FP microcavity was devised to
ﬂexibly regulate the transmission spectra by tuning the size and length
of the FP microcavity for the creation of a large-scale scalable optical
disparate microﬁlter array. Moreover, digital UV lithography-based
fabrication processes have been established to fabricate a designed
plasmonic microﬁlter array in which both the AgNP size and FP cavity
length are precisely tuned by a computer-controlled dynamic UV
exposure technique. A plasmonic microﬁlter array with 1152 elements
was fabricated for integration with a commercial CMOS image sensor
to construct a miniature computational spectrometer. With a machine
learning-based training process, an AI-empowered miniature spectro-
meter has been demonstrated to measure different input spectra at an
average spectral resolution of 0.65 nm over the whole visible light
range. Such a highly scalable plasmonic microﬁlter array may pave the
way for the development of high-performance miniature computa-
tional spectrometers for many applications, such as portable skin
health monitoring and spectral imaging devices.

Methods
Materials
Silver nitrate, ethylene glycol, and titanium (IV) butoxide (97%) were
purchased from Sigma Aldrich, Inc., USA. Shenzhen Huashi Technol-
ogy Co., Ltd., China, provided nitric acid solution (1 mol/L aqueous
solution). Shanghai Guangyi Chemical Co., Ltd., China, supplied
dipentaerythritol hexaacrylate (DPHA) acrylate resin (Easepi 7300).
The photoinitiator ethyl (2,4,6-trimethylbenzoyl)phenylphosphinate
(TPO-L) was purchased from CNBM (Chengdu) Optoelectronic Mate-
rials Co., Ltd., China. The FC 4432 ﬂuorocarbon surfactant was pur-
chased from 3 M Co., USA. Isopropyl alcohol (IPA) and acetone were
obtained from Anaqua Chemicals Supply, Inc., Ltd., USA. The Donghai
County Zhongzheng Quartz Products Factory, China, provided quartz
sheets with a thickness of 1 mm. All the materials were used as received
without further puriﬁcation. Deionized (DI) water with a resistance of
18 MΩ·cm was used in all the experiments.

Sputtering of silver and silica nanolayers
The quartz substrates were cleaned using DI water, IPA, and acetone in
an ultrasonic cleaner and then subjected to high-power plasma treat-
ment for 300 seconds using a plasma cleaner (PDC-002-HP, Harrick
Plasma, USA). After cleaning and treatment, the substrates were
coated with an Ag/SiO2 thin ﬁlm using a sputtering system (Denton
Vacuum, USA) with Ag and SiO2 sputtering targets. The sputtering
process was carried out with the following parameters: DC 50 W/Ar
30 sccm for the Ag layer (with a deposition rate of ~10.5 nm/min) and
RF 200 W/Ar 30 sccm for the SiO2 layer (with a deposition rate of
~3.3 nm/min).

Sol-gel spin coating of the titanium dioxide nanolayer
Titanium (IV) butoxide was diluted with IPA to afford a 2 wt% solution.
Then, 1 mol/L nitric acid aqueous solution was added at a volume ratio
of 1:100. The ﬁnal solution was then spin-coated on a quartz substrate
capped with silver/silica nanolayers. The process consisted of spin
coating at 500 rpm for 6 s followed by centrifugation at 3000 rpm for
30 s. The substrates were then baked at 110 °C for 10 min to remove the
solvent and convert titanate to TiO2 through hydrolysis in air.

Direct printing of size-controlled AgNPs by precision
photoreduction
A homemade trough was made of glass slide and coverslip to contain a
2% solution of silver nitrate in ethylene glycol. The quartz substrate
spin-coated with a titanium dioxide nanolayer was then placed inside
the glass trough for the printing of size-controlled AgNPs. From top to
bottom, the structure has multiple layers, including the coverslip, the
silver salt solution, and the quartz substrate. UV light irradiated the
TiO2 nanolayer on the quartz substrate through the coverslip and silver
salt solution.

An in-house digital UV lithography setup built with a 365-nm UV
light-emitting diode and a digital micromirror device (DMD) with
1920 × 1080 pixels (DLi6500, Texas Instruments, USA) was used to
print the size-controlled AgNPs. Grayscale image data were loaded to
the DMD to generate dynamic light patterns. The optical resolution of
the system is approximately 297 nm, and its highest illumination
1803 mW cm−2. The typical exposure time was
intensity is
1–60 seconds. After the exposure process, the quartz substrate printed
with AgNPs was rinsed sequentially with DI water and IPA and ﬁnally
dried with a nitrogen gun.

Printing of polymer FP cavities by digital grayscale photo-
polymerization technology
Easepi 7300 DPHA acrylate resin was mixed with 2% TPO-L photo-
initiator. After diluting IPA to a 30 wt% concentration, 0.2 wt% of the FC
4432 ﬂuorocarbon surfactant was added. The substrate was ultra-
sonically cleaned and then spin-coated with the photopolymer solu-
tion using a two-step spin coating process, i.e., 500 rpm for 6 s and
2000 rpm for 30 s. After spin coating, the substrate was baked on a hot
plate at 80 °C for 2 min to remove the solvent and ensure proper
adhesion of the photopolymer. Greyscale UV exposure was performed
by using the same in-house digital UV lithography setup used in the
printing of size-controlled AgNPs. The typical exposure time was
1 ~ 10 seconds. After exposure, the sample was developed by using
acetone and IPA and ﬁnally dried by using a nitrogen gun.

Numerical simulation
The spectral responses of the plasmonic nanoparticles-in-cavity
microﬁlters were numerically simulated by using the commercial
software COMSOL Multiphysics. AgNPs were modeled as periodic
arrays in a square lattice. A linearly polarized plane wave was used as
excitation light to illuminate the nanoparticles-in-cavity structure at
normal incidence from the side of the quartz substrate.

Spectrometer characterization and testing
Optical color images of the plasmonic microﬁlters were taken by using
a commercial metallurgical microscope (L3203, Guangzhou LISS
Optical Instrument Co., Ltd., China) and a camera (A7R2, Sony Group
Corporation, Japan). Field-emission scanning electron microscopy
(MAIA3, TESCAN, Czech) was used to obtain microscopy images of the
microﬁlter samples. The transmission and reﬂection optical spectra of
the samples were measured by using UV‒Vis optical ﬁber spectro-
meters (USB650 and USB4000, Ocean Optics, USA) with a 50x
objective installed on a metallurgical microscope (L3203, Guangzhou
LISS Optical Instrument Co., Ltd., China).

In addition to the custom-made plasmonic microﬁlter array, a
C-mount bitelecentric lens (DTCM110-16.6; VICO Technology Co., Ltd.,
China) and a CMOS monocolour image camera (ASI178MM; integrated
with a Sony IMX178 sensor and 14-bit apparent diffusion coefﬁcient
(ADC)) were used to construct the computational spectrometer. The
spectrum-tunable light sources used in the training and testing of the
computational spectrometer were a tungsten halogen lamp plus a
grating-based monochromator (WDG15-Z, Beijing Optical Century
Instrument Co., Ltd., China) and a xenon lamp light source (BBZM-3,
Anhui Bobei Lighting Electrical Appliance Factory, China).

Nature Communications |

 (2024) 15:3807

10

<!-- page: 11 -->

Article

https://doi.org/10.1038/s41467-024-47487-y

Reporting summary
Further information on research design is available in the Nature
Portfolio Reporting Summary linked to this article.

23. Kim, S. H., Park, H. S., Choi, J. H., Shim, J. W. & Yang, S. M. Inte-

gration of colloidal photonic crystals toward miniaturized spectro-
meters. Adv. Mater. 22, 946–950 (2010).

Data availability
Source data are provided in this paper.

Code availability
The codes that support the ﬁndings of this study are available in
[repository name e.g., “ﬁgshare”] with the identiﬁer(s) [data DOI].

References
1.

Yang, Z., Albrow-Owen, T., Cai, W. & Hasan, T. Miniaturization of
optical spectrometers. Science 371, eabe0722 (2021).
Li, A. et al. Advances in cost-effective integrated spectrometers.
Light Sci. Appl. 11, 174 (2022).

2.

3. Cheng, R. et al. Broadband on-chip single-photon spectrometer.

Nat. Commun. 10, 4104 (2019).

4. Malara, P. et al. A self-operating broadband spectrometer on a

5.

6.

7.

droplet. Nat. Commun. 11, 2263 (2020).
Faraji-Dana, M. et al. Compact folded metasurface spectrometer.
Nat. Commun. 9, 4196 (2018).
Kang, S. et al. Ultra‐narrowband metamaterial absorbers for high
spectral resolution infrared spectroscopy. Adv. Opt. Mater. 7,
1801236 (2019).
Emadi, A., Wu, H., de Graaf, G. & Wolffenbuttel, R. Design and
implementation of a sub-nm resolution microspectrometer
based on a Linear-Variable Optical Filter. Opt. Express 20,
489–507 (2012).

8. Chai, J. et al. Review of MEMS based Fourier transform spectro-

meters. Micromachines 11, 214 (2020).

9. Sabry, Y. M. et al. Ultra-compact MEMS FTIR spectrometer. Next-
Generation Spectroscopic Technologies X. (SPIE, 2017). p. 63–70
(2017).

10. Huang, L., Luo, R., Liu, X. & Hao, X. Spectral imaging with deep

learning. Light Sci. Appl. 11, 61 (2022).

11. Hua, X. et al. Ultra-compact snapshot spectral light-ﬁeld imaging.

Nat. Commun. 13, 2732 (2022).

24. Wang, Z. et al. Single-shot on-chip spectral sensors based on

photonic crystal slabs. Nat. Commun. 10, 1020 (2019).

25. Xiao, Y. et al. Superconducting single-photon spectrometer with

3d-printed photonic-crystal ﬁlters. ACS Photonics 9,
3450–3456 (2022).

26. Zhu, Y., Lei, X., Wang, K. X. & Yu, Z. Compact CMOS spectral sensor

for the visible spectrum. Photonics Res 7, 961–966 (2019).

27. Brown, C. et al. Neural network-based on-chip spectroscopy using a
scalable plasmonic encoder. ACS Nano 15, 6305–6315 (2021).
28. Tua, D. et al. Imaging-based intelligent spectrometer on a plas-

monic rainbow chip. Nat. Commun. 14, 1902 (2023).

29. Yang, J. et al. Ultraspectral imaging based on metasurfaces with

freeform shaped meta‐atoms. Laser Photonics Rev. 16,
2100663 (2022).

30. Xiong, J. et al. Dynamic brain spectrum acquired by a real-time

ultraspectral imaging chip with reconﬁgurable metasurfaces.
Optica 9, 461–468 (2022).

31. August, Y. & Stern, A. Compressive sensing spectrometry based on

liquid crystal devices. Opt. Lett. 38, 4996–4999 (2013).

32. Redding, B., Liew, S. F., Sarma, R. & Cao, H. Compact spectrometer
based on a disordered photonic chip. Nat. Photonics 7, 746–751
(2013).

33. Kwak, Y., Park, S. M., Ku, Z., Urbas, A. & Kim, Y. L. A pearl spectro-

meter. Nano Lett. 21, 921–930 (2020).

34. Kim, C., Ni, P., Lee, K. R. & Lee, H. N. Mass production-enabled

computational spectrometers based on multilayer thin ﬁlms. Sci.
Rep. 12, 4053 (2022).

35. Xuan, Z. et al. Short‐wave infrared chip‐spectrometer by using laser

direct‐writing grayscale lithography. Adv. Opt. Mater. 10,
2200284 (2022).

36. Wen, J. et al. Deep learning-based miniaturized all-dielectric ultra-
compact ﬁlm spectrometer. ACS Photonics 10, 225–233 (2022).
37. Yako, M. et al. Video-rate hyperspectral camera based on a CMOS-
compatible random array of Fabry–Pérot ﬁlters. Nat. Photonics 17,
218–223 (2023).

12. Zhang, W. et al. Deeply learned broadband encoding stochastic

38. Huang, E., Ma, Q. & Liu, Z. Etalon array reconstructive spectrometry.

hyperspectral imaging. Light Sci. Appl. 10, 108 (2021).

Sci. Rep. 7, 40693 (2017).

13. Guo, L. et al. A single‐dot perovskite spectrometer. Adv. Mater. 34,

39. Toulouse, A., Drozella, J., Thiele, S., Giessen, H. & Herkommer, A.

2200221 (2022).

14. Yang, Z. et al. Single-nanowire spectrometers. Science 365,

1017–1020 (2019).

15. Zheng, J. et al. Photon counting reconstructive spectrometer

combining metasurfaces and superconducting nanowire single-
photon detectors. Photonics Res. 11, 234–244 (2023).

16. Yoon, H. H. et al. Miniaturized spectrometers with a tunable van der

Waals junction. Science 378, 296–299 (2022).

17. Zhang, Z. et al. Folded digital meta-lenses for on-chip spectro-

meter. Nano Lett. 23, 3459–3466 (2023).

18. Li, Y. et al. Inverse-designed linear coherent photonic networks for

high-resolution spectral reconstruction. ACS Photonics 10,
1012–1018 (2023).

19. Xu, H., Qin, Y., Hu, G. & Tsang, H. K. Integrated single-resonator

spectrometer beyond the free-spectral-range limit. ACS Photonics
10, 654–666 (2023).

20. Yuan, S., Naveh, D., Watanabe, K., Taniguchi, T. & Xia, F. A

wavelength-scale black phosphorus spectrometer. Nat. Photonics
15, 601–607 (2021).

21. Bao, J. & Bawendi, M. G. A colloidal quantum dot spectrometer.

Nature 523, 67–70 (2015).

22. Zhu, X. et al. Broadband perovskite quantum dot spectrometer

beyond human visual resolution. Light Sci. Appl. 9, 73
(2020).

3D-printed miniature spectrometer for the visible range with a 100×
100 μm 2 footprint. Light Adv. Manuf. 2, 20–30 (2021).

40. Tsakmakidis, K. L., Boardman, A. D. & Hess, O. Trapped rainbow’

storage of light in metamaterials. Nature 450, 397–401 (2007).
41. Berkhout, A., Wolterink, T. A. & Koenderink, A. F. Strong coupling to

generate complex birefringence: metasurface in the middle eta-
lons. ACS Photonics 7, 2799–2806 (2020).

42. Ameling, R. & Giessen, H. Microcavity plasmonics: strong coupling

of photonic cavities and plasmons. Laser Photonics Rev. 7,
141–169 (2013).

43. Berkhout, A. & Koenderink, A. F. A simple transfer-matrix model for
metasurface multilayer systems. Nanophotonics 9, 3985–4007
(2020).

44. Berkhout, A. & Koenderink, A. F. Perfect absorption and phase sin-
gularities in plasmon antenna array etalons. ACS Photonics 6,
2917–2925 (2019).

45. Zhu, Y. et al. Vacuum Rabi splitting as a feature of linear-dispersion
theory: analysis and experimental observations. Phys. Rev. Lett. 64,
2499 (1990).

46. Zhang, Y. et al. Ultrafast light-controlled growth of silver nano-
particles for direct plasmonic color printing. ACS Nano 12,
9913–9921 (2018).

47. Zhang, Y., Liang, Z., Zhang, A. P. & Tam, H. Y. Direct printing of

micropatterned plasmonic substrates of size‐controlled gold

Nature Communications |

 (2024) 15:3807

11

<!-- page: 12 -->

Article

https://doi.org/10.1038/s41467-024-47487-y

nanoparticles by precision photoreduction. Adv. Opt. Mater. 9,
2001368 (2021).

48. Tumbleston, J. R. et al. Continuous liquid interface production of 3D

objects. Science 347, 1349–1352 (2015).

49. Christmann, J., Allonas, X., Ley, C., Ibrahim, A. & Croutxé‐Barghorn,
C. Triazine‐based type‐II photoinitiating system for free radical
photopolymerization: mechanism, efﬁciency, and modeling. Mac-
romol. Chem. Phys. 218, 1600597 (2017).

50. Christmann, J., Ley, C., Allonas, X., Ibrahim, A. & Croutxé-Barghorn,
C. Experimental and theoretical investigations of free radical pho-
topolymerization: Inhibition and termination reactions. Polymer
160, 254–264 (2019).

51. Tibshirani, R. Regression shrinkage and selection via the lasso. J. R.

Stat. Soc. B 58, 267–288 (1996).

52. Hoerl, A. E. & Kennard, R. W. Ridge regression: applications to
nonorthogonal problems. Technometrics 12, 69–82 (1970).
53. Zou, H. & Hastie, T. Regularization and variable selection via the

elastic net. J. R. Stat. Soc. B 67, 301–320 (2005).

54. Tibshirani, R., Saunders, M., Rosset, S., Zhu, J. & Knight, K. Sparsity

computational spectrometers. Y.Z. conducted the numerical simulation
and optimization. Y.Z. and H.W. fabricated the plasmonic microﬁlter
array. Y.Z. and J.W. constructed the spectrometer training setup. S.Z.
and G.L. designed the machine learning algorithms. S.Z. and Y.Z.
developed the codes for spectrum reconstruction. Y.Z., S.Z., G.L. and
A.P.Z. analyzed the data and wrote the original draft. All the authors
contributed to reviewing and editing the paper.

Competing interests
The authors declare no competing interests.

Additional information
Supplementary information The online version contains
supplementary material available at
https://doi.org/10.1038/s41467-024-47487-y.

Correspondence and requests for materials should be addressed to
Guang Lin or A. Ping Zhang.

and smoothness via the fused lasso. J. R. Stat. Soc. B 67,
91–108 (2005).

55. Rinaldo, A. Properties and reﬁnements of the fused lasso. Ann. Stat.

Peer review information Nature Communications thanks the anon-
ymous reviewer(s) for their contribution to the peer review of this work.
A peer review ﬁle is available.

37, 2922–2952 (2009).

56. Karandikar, R. L. & Rao, B. On quadratic variation of martingales.

Proc. Math. Sci. 124, 457–469 (2014).

Reprints and permissions information is available at
http://www.nature.com/reprints

57. Agrawal, A., Verschueren, R., Diamond, S. & Boyd, S. A rewriting
system for convex optimization problems. J. Control Decis. 5,
42–60 (2018).

58. Diamond, S. & Boyd, S. CVXPY: a Python-embedded modeling
language for convex optimization. J. Mach. Learn. Res. 17,
2909–2913 (2016).

59. Neumaier, A. Solving ill-conditioned and singular linear systems: a

tutorial on regularization. SIAM Rev. 40, 636–666 (1998).

60. Tirer, T. & Giryes, R. Back-projection based ﬁdelity term for ill-posed

linear inverse problems. IEEE Trans. Image Process. 29,
6164–6179 (2020).

Acknowledgements
This work was fully supported by a grant from the Research Grants Council
of the Hong Kong Special Administrative Region (Grant No. 15208120).
G.L. gratefully acknowledges the support of the National Science Foun-
dation (DMS-2053746, DMS-2134209, ECCS-2328241, and OAC-2311848).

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

Author contributions
A.P.Z. and G.L. directed the research and acquired the project funding.
Y.Z. and A.P.Z. conceived the plasmonic microﬁlter array for

© The Author(s) 2024

Nature Communications |

 (2024) 15:3807

12
