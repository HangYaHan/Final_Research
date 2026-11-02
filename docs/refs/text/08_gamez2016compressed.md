# 08 Compressed sensing in spectroscopy for chemical analysis

- PDF: `docs/refs/papers/08_gamez_2016_compressed_sensing_spectroscopy.pdf`
- Authors: Gamez, Gerardo
- Year: 2016
- Venue: Journal of Analytical Atomic Spectrometry
- DOI: 10.1039/C6JA00262E

<!-- page: 1 -->

Volume 31 Number 11 November 2016 Pages 2103–2348

JAAS

Journal of Analytical Atomic Spectrometry
www.rsc.org/jaas

Themed issue: 2016 International Glow Discharge Spectroscopy Symposium

ISSN 0267-9477

TUTORIAL REVIEW
Gerardo Gamez
Compressed sensing in spectroscopy for chemical analysis

<!-- page: 2 -->

JAAS

TUTORIAL REVIEW

Cite this: J. Anal. At. Spectrom., 2016,
31, 2165

Received 19th July 2016
Accepted 5th September 2016

DOI: 10.1039/c6ja00262e

Compressed sensing in spectroscopy for chemical
analysis

Gerardo Gamez

Analytical chemists are instilled with the Shannon–Nyquist theorem for measuring practices: the sampling
frequency must be greater than two times the frequency of the signal of interest to avoid misrepresentation.

Furthermore, chemical analysis techniques keep evolving to yield increasing amounts of information

resulting in greater demands in data collection, data analysis and computer memory. This leads to typical

practices of performing software data compression. In addition, techniques that require increases in

spatial frequency of array detectors typically lead to expensive hardware solutions. Over the past ten

years, compressed sensing has presented a sampling paradigm shift. The main idea is to perform

compression during data acquisition which leads to several advantages, including faster analysis time and
availability of cost eﬀective alternatives to array detectors. In this short review, a summary of the main
concepts of compressed sensing are presented. In addition, selected examples of compressed sensing

www.rsc.org/jaas

applications in spectrochemical analysis are used to showcase its advantages and potential.

Introduction

Spectroscopists, and metrologists in general, are tasked with
measuring analog signals. On the other hand, computational
systems are digital and this means that one must sample the
analog signal to transform it into digital form for storage and
processing. The trick is to sample in such a way as to be able to
faithfully reconstruct the signal of interest. Here enters the

Texas Tech University, Department of Chemistry and Biochemistry, Lubbock, TX
79409-41061, USA. E-mail: Gerardo.gamez@ttu.edu

Gerardo Gamez obtained his
B.Sc. and M.S. in Chemistry at
the University of Texas at El Paso
with Prof. Gardea-Torresdey. He
obtained his PhD in Analytical
Chemistry at Indiana University-
Bloomington with Prof. Hieje.
He performed postdoctoral work
at ETH Zurich with Prof. Zenobi
and later became a Scientist at
EMPA Thun. In 2013 he joined
the faculty at Texas Tech Uni-
versity's Department of Chem-
istry and Biochemistry. His research is focused on plasma-based
high-throughput elemental mapping and ambient desorption/ioni-
zation MS sources, as well as plasma fundamental studies. He has
co-authored >50 publications, received the Payling award and JAAS
Emerging Investigator Lectureship.

Shannon–Nyquist sampling theorem which states that the
minimum sampling rate should be higher than twice the
frequency of the signal of interest.1 This has been the dogma for
quite some time now.

There are several issues associated with such practice. The
rst issue is that the amount of data collected can be quite
daunting, especially when several dimensions are monitored.
Such is the case for hyperspectral imaging, where the signal
intensity is followed along the spatial x, y, z dimensions, the
spectral l dimension, and even the temporal dimension.2 Such
le sizes pose a burden in terms of available computer memory.
The second issue is that of array detectors and cost. The
tendency is to try to acquire an image with a wide eld-of-view
and at a high resolution which means that more elements are
needed in an array detector. This is typically translated into
prohibitive hardware costs. However, even when one has
enough computer memory and hardware resources to meet the
rst two issues mentioned above, there is a third issue: time.
Such highly dimensional signals take an increasing amount of
time for data collection, processing and analysis.

The issues of computer memory burden as well as data
processing and data analysis time can be improved through
data compression practices. Data compression can be under-
taken because not all elements of such data contain relevant
information. An example of data compression is when a picture
taken with a consumer point-and-shoot camera is saved in JPEG
format instead of as a RAW data le.3 The diﬀerence is hardly
discernible to the naked eye, yet the le sizes are much smaller.
In this case, the data is said to be sparse, and if not perfectly
sparse then compressible, which means that most of the
signicant
information is contained in a few elements.

This journal is © The Royal Society of Chemistry 2016

J. Anal. At. Spectrom., 2016, 31, 2165–2174 | 2165

Published on 07 September 2016Licence and permissions

<!-- page: 3 -->

JAAS

Tutorial Review

However, if not all data elements contain relevant information,
would it not be better to only collect those elements with the
important part of the signal? This is where compressed sensing
(CS) comes in. In CS, the compression is performed during the
signal acquisition, thus alleviating the issues mentioned above.
Several decades before compressed sensing came to be
known as such, radio astronomers4 and seismic explorers5 were
able to beat the limitation imposed by the Shannon–Nyquist
theorem. In the case of the geological experiments it involved
sending a seismic pulse from the surface to the sub-surface and
measuring the reected pulse generated at the underground
layer boundaries with sensors at the surface. In principle, the
convoluted observed information is not suﬃcient to recreate
the shape of the layers in a unique way. Nevertheless, geologists
realized that subsurface layers are mostly homogeneous with
very few interfaces where the reected pulses are generated,
thus a sparse spike train. It was this awareness of the signal
sparsity that allowed undersampled reconstruction. In a similar
way, in the mid-2000s, researchers showed they could recon-
struct magnetic resonance images uniquely from under-
sampled data.6 This work inspired Candes, Romberg and Tao,7,8
as well as Donoho,9 to publish the papers that have made
compressed sensing such a hot topic.

Only a decade has passed since these CS framework manu-
scripts were published but compressed sensing has exploded
into many diﬀerent elds,
including geology, medicine,
astronomy, etc. This review is not meant to be comprehensive,
but only a tutorial
through
a conceptual view followed by a presentation of some applica-
tions in spectroscopy relevant to chemical analysis. Several
excellent reviews and materials are available for further
reading,6–15 some of which oﬀer a more rigorous mathematical
description of the subject7–9,16 and describe applications in
other elds.

introduction to the subject

Compressed sensing: a conceptual
view
Group sampling and the case of the counterfeit gold coin

A quick look at group sampling will allow us to get a more
intuitive understanding of how can one obtain the information
of interest without being bound by the Shannon–Nyquist limits.
In this case there is a collection of eight gold coins but one of
them is a counterfeit. In principle, we would have to weigh each
coin to identify the bad one. However, the task is to identify the
bad one through its weight diﬀerence while making as few
weighings as possible. This can be achieved by weighing the
coins in groups because we know how much a genuine gold
coin should weigh. The coins can be weighed in groups of four
and, with the right combinations, only three weighings are
required. In the rst measurement coins 1, 2, 3, and 4 are
weighed simultaneously, in the second measurement, coins 1,
2, 5, and 6, and in the third measurement, coins 1, 3, 5, and 7. If
none of the measurements give the expected, or correct, weight
then we know coin 1 is counterfeit because it was the only coin
if all
included in all

three measurements. Conversely,

measurements yield the correct weight we can conclude coin 8
is the counterfeit coin because it was not included in any
measurement. If only the rst measurement is incorrect then
coin 4 is counterfeit because it was only included in that
measurement. The same logic applies to the second or third
measurements to identify coin 6 or coin 7, respectively, as
counterfeit. If the rst and second measurements are incorrect
but not the third it means that coin 2 is counterfeit because it
was the only coin included in the rst two measurements. A
similar concept applies to coin 3 with measurements one and
three, as well as coin 5 with measurements two and three.

One might argue that three group measurements compared
to eight individual ones (probably less if the counterfeit coin is
weighed early) is not a signicant improvement. Nevertheless,
what if there were 1000 coins or more? Then the advantages are
very clear. Something else to note is that in the above situation it
was known beforehand that there was one counterfeit coin,
which allowed the design of the measurement combinations, or
matrix. What if there were several counterfeit coins? In this
case, the best way to decide which coin will be included in what
measurement is randomly and independently. This would be
analogous to ipping each coin to decide if it is going to be
included in that measurement. The importance of such practice
is that it gives equal probability to each component of being
measured.

Reconstructing the signal

In the 8 coin example it is intuitive to see how to identify the
counterfeit coin from the measurement matrix. Nevertheless,
with a thousand coins it is not so clear. Typically, one is used to
solving problems that are determined, that is, systems with the
same number of independent equations and unknowns. When
the problem is determined it is certain to have a unique solu-
tion. This would be the case when each coin is measured
separately in the above example or when obtaining a 256 (cid:1) 256
picture image by measuring each pixel individually from the
65 536 array.

On the other hand, compressed sensing systems are by
nature underdetermined which means there are less equations
in comparison to the number of unknowns. Aer all, the
purpose is to get the relevant information from less measure-
ments. At rst glance, however, the problem seems insur-
mountable, if there are not enough measurements then there
are not enough restrictions on the system which results in an
innite number of solutions. How, then, was it possible to solve
the 8 coin example above? The answer is sparsity. In the 8 coin
example it was known a priori that there was only one coun-
terfeit coin, which allowed inferring, or reconstructing, the
original signal from the measurement matrix. This can be better
illustrated by writing out the measurement matrix (f) and
applying it to the sample, or coin, matrix (X) to obtain a result-
ing weights matrix (b), or b ¼ fX. The f matrix is known from
the experiment design and the b matrix is known from the
measurements performed. The task is to reconstruct the orig-
inal signal, or in this case the X matrix. It is clear from Fig. 1 that
the sparsity restriction of only one counterfeit coin leads to

2166 | J. Anal. At. Spectrom., 2016, 31, 2165–2174

This journal is © The Royal Society of Chemistry 2016

<!-- page: 4 -->

| TutorialReview |     |     |     |     |     |     |     |     |     | JAAS |
| -------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |
Fig.1 Matrixrepresentationforfindingasinglecounterfeitgoldcoinamong8goldcoins.Eachrowofthemeasurementmatrixfrepresents
acombinationofcoinstobeweighed.Eachelementofarowinfdeterminesifthe1stcoin,2ndcoin,3rdcoin,etc.,willbeincluded(1)inthat
measurementornot(0).Eachrowoftheresultingweightsmatrixbdenotestheweightofthecorrespondingcombinationofcoins,orrow,inf.X
isthesamplematrixandeachrowstandsforadifferentcoin.Inthesamplematrix,adeviationfromthenominalgoldcoinweightisdenotedwith
a1andtheabsenceofadeviationwitha0.Inthiscase,theresultingweightsmatrixbshowsadeviationonlyinthefirstmeasurement,thus,itis
clearthatthe4thcoinisthecounterfeitonebecauseitisonlyincludedinthefirstmeasurementandweknowapriorithatthereisonlyone
counterfeitgoldcoin.
a unique solution of the X matrix. Thus, sparsity is a very information can be contained within a few elements upon
powerful restriction for obtaining a unique solution to under- processing with, for example, a discrete cosine transform.
determinedsystems. Selectingonlythoseelementsforreconstructingtheimageisat
theheartofjpeglecompression(Fig.2).
| Then     | again, not all    | signals | of interestare | originally | sparse.    |     |     |     |     |     |
| -------- | ----------------- | ------- | -------------- | ---------- | ---------- | --- | --- | --- | --- | --- |
| Take for | example a complex | wave    | signal         | which is   | very dense |     |     |     |     |     |
whenplottedasafunctionoftime.Nevertheless,suchsignals l 1 -Normminimization,unitcircles&sparsity
canberepresentedinadifferentbasis,ordomain,wherethey
|            |                 |      |            |          |        | The unique | solution to  | the X matrix | in Fig. 1 is intuitive | at  |
| ---------- | --------------- | ---- | ---------- | -------- | ------ | ---------- | ------------ | ------------ | ---------------------- | --- |
| are sparse | (Fig. 2). Thus, | upon | subjecting | the wave | signal | in         |              |              |                        |     |
|            |                 |      |            |          |        | a glance   | but when one | has many     | more coins, or pixels  | to  |
questiontoaFouriertransformitbecomesclearthatthesignal
measure,thenanalgorithmtoreachtheuniquesolutionhasto
| is sparse | in the frequency | domain. | The | same can | be said for |     |     |     |     |     |
| --------- | ---------------- | ------- | --- | -------- | ----------- | --- | --- | --- | --- | --- |
befollowed.Thereareseveralwaystodoit,forexample,onecan
imageswhichmayappearverydenseoriginallybutmostofthe take a brute force approach and attempt all potential answers
Fig.2 Signalswhicharenotsparseintheiroriginalbasiscanbesparsewhenrepresentedinanotherbasis.(Top)Acomplexsignalwaveformthat
variesasafunctionoftimeissparseinthefrequencydomain.(Bottom)Anoriginallydenseimagecanberepresentedinadifferentbasisthrough
adiscretecosinetransform(DCT).AveryaccuratereconstructionoftheimagebyinverseDCTwithonlythecomponents$10showsthatthe
imageishighlycompressible.BothexampleswerecompletedwithMatlabsoftwareandtheincludedsampleautumn.tifimage.
Thisjournalis©TheRoyalSocietyofChemistry2016 J.Anal.At.Spectrom.,2016,31,2165–2174 | 2167

<!-- page: 5 -->

| JAAS |     |     |     |     |     |     |     |     |     |     |     | TutorialReview |     |
| ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | -------------- | --- |
¼ fX
untilthecorrectoneisfound.Thisapproach,however,isvery radius. The task is to have the b line intersect with the
impractical and consumes an exceedingly long time. For “l -ball”attheminimuml -normwhichisattheaxis,whereone
|     |     |     |     |     |     |     |     | p   |     | p   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
example,ifsomeonesays“Iamthinkingofanumberbetween1
ofthetwoxcomponentsiszero.Thisisclearlythecasewiththe
and100,whatisit?”Itwouldtakeanaverageof50tries(N/2)if l -norm but, again, minimization becomes a computationally
0
oneweretoguessindividualnumbers.Abetterwaytodoitis intractableproblem.Ontheotherhand,itisalsoclearthatthe
withagameof“20questions”whereonecanaskifthenumber ¼ fX “l -ball”
|     |     |     |     |     |     |     |     | b   | line does | not intersect | the | at the | axis which |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --------- | ------------- | --- | ------ | ---------- |
2
isgreaterthan50anddependingontheansweronecanadapt meansitwillnotgivethesparsestl -norm.Consequently,one
2
“l -ball”
the next question until the correct number is found. This can turn to the l 1 -norm.12,14,16,17 The 1 is anisotropic in
approach would take log N questions, or (cid:3)7 for our 100 asimilarwaytothe“l -ball”suchthattheverticeslieattheaxis.
|     |     |     | 2   |     |     |     |     |     |     | 0   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
numberexampleabove.10Here,theapproachtondtheunique Thus,thereisaveryhighprobabilitythatl -normminimization
1
bebrieyintroduced
solution that will is called l -norm mini- willyieldthesamesolutionasthel -normminimization.Thisis
|     |     |     |     |     |     | 1   |     |     |     |     | 0   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
mization which has virtually become analogous with verypowerfulbecausethereareseveralalgorithmstominimize
|     |     |     |     |     |     | “20 | questions” |     |     |     |     | asefficientasaleast |     |
| --- | --- | --- | --- | --- | --- | --- | ---------- | --- | --- | --- | --- | ------------------- | --- |
compressed sensing. It is similar to the the l 1 -normand, eventhoughthis isnot
approachbutitisnon-adaptivetomakeitrelevantinpractice. squaresminimization,theyhavegottentothepointwhereitis
A norm is a quantity that describes the size of a vector, or practical to work with thousands of measurements.18 In addi-
matrix,invectorspace.Thel p -normofxis: tion, such recovery algorithms are able to give very good
vffiffiffiffiffiffiffiffiffiffiffiffiffiffiffi
u approximations even when the signal is not perfectly sparse.8
uXN
|     |     |     |     | tp  | p   |     |     |                                                      |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------------------------------------------------- | --- | --- | --- | --- | --- |
|     |     | kx  | k¼  | x   |     |     |     | Furthermore,evenwhenthesignalisperturbedbyerrorthere |     |     |     |     |     |
|     |     |     | p   |     | i   |     |     |                                                      |     |     |     |     |     |
aremeanstorecoverthesignalsuchthattherecoveryerroris
i¼1
comparabletotheerrorinthemeasurement.19
The l 0 -norm is of interest because it will yield the total Challenges in compressed sensing
| number | of non-zero | elements |     | in x | given that | any | non-zero |     |     |     |     |     |     |
| ------ | ----------- | -------- | --- | ---- | ---------- | --- | -------- | --- | --- | --- | --- | --- | --- |
elementtothezerothpowerwillresultinone.Technically,the
Oneofthechallengesincompressedsensingisthatofdynamic
l -normisnotanormbutthatisoutsidethescopeofthisreview range. Going back to the counterfeit gold coin example,
0
| so fornow | the nomenclature |     | will | bekept | for | clarity | purposes. |           |         |          |             |          |           |
| --------- | ---------------- | --- | ---- | ------ | --- | ------- | --------- | --------- | ------- | -------- | ----------- | -------- | --------- |
|           |                  |     |      |        |     |         |           | a smaller | dynamic | range is | needed when | weighing | the coins |
Going back to our 8 coin example in Fig. 1 it is clear that the individuallyasopposedtoweighingcombinationsoffourcoins.
| uniquesolutionisfoundbyminimizingthel |     |     |     |     |     | -normofX,i.e.its |     |          |     |                   |         |      |                |
| ------------------------------------- | --- | --- | --- | --- | --- | ---------------- | --- | -------- | --- | ----------------- | ------- | ---- | -------------- |
|                                       |     |     |     |     |     | 0                |     | This may | not | be such a problem | in this | case | but it quickly |
totalnumberofnon-zeroelements,againbecauseofthespar-
|     |     |     |     |     |     |     |     | becomes | an issue | when trying | to obtain | a megapixel | spectral |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- | -------- | ----------- | --------- | ----------- | -------- |
sity restriction. The drawback of using the l -norm is that its image through compressed sensing approaches. Most
0
minimizationisregardedascomputationallyintractable,orNP-
measurementsofrandomcombinationswillgivevaluescloseto
hard, if the system is large, which basically means it is too an average but some will give much higher or much lower
| complextosolve.16,17Ontheothersideofthespectrumisthel |     |     |     |     |     |     |     | -   |     |     |     |     |     |
| ----------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2 values.Ifalltherandomcombinationsaretobeincludedwithin
| norm minimization, |     | which | is  | the very | well | established | least |     |     |     |     |     |     |
| ------------------ | --- | ----- | --- | -------- | ---- | ----------- | ----- | --- | --- | --- | --- | --- | --- |
thedynamicrangeofthedetectorthenthebit-depthwilllimit
squaresminimizationapproach.Inthiscase,minimizationcan the ability to distinguish the differences between the values
beperformedveryefficiently,unfortunatelyitrarelyleadstothe
|     |     |     |     |     |     |     |     | around | the average. | One way | to get around | this | is to zoom-in |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | ------------ | ------- | ------------- | ---- | ------------- |
solution.12,14,16
sparsest, or in this case correct, One can get aroundtheaveragesuchthatthemuchhigherandlowervalues
a conceptual view of this by looking at the geometric repre- are outside the measuring window (i.e. saturated). Then, one
sentationofthelineincludingallthepossiblesolutionstob¼
|                                              |          |       |     |       |         |                   |            | can either                                            | reject | the saturated | measurements | or            | factor them |
| -------------------------------------------- | -------- | ----- | --- | ----- | ------- | ----------------- | ---------- | ----------------------------------------------------- | ------ | ------------- | ------------ | ------------- | ----------- |
| fXandhowitintersectswiththetwo-dimensional“l |          |       |     |       |         |                   | -ball”,or  |                                                       |        |               |              |               |             |
|                                              |          |       |     |       |         |                   | p          | intotherecoveryalgorithm.20Oneofthereasonsthisworksis |        |               |              |               |             |
| forXwithonlytwocomponents(Fig.3).The“l       |          |       |     |       |         | -ball”containsall |            |                                                       |        |               |              |               |             |
|                                              |          |       |     |       |         | p                 |            | because                                               | each   | measurement   | carries      | approximately | equal       |
| equivalent                                   | l -norms | which | are | equal | or less | than              | the “ball” |                                                       |        |               |              |               |             |
|                                              | p        |       |     |       |         |                   |            | amountofinformation.                                  |        |               |              |               |             |
Fig.3 Simplifiedgeometricrepresentationofthelp-normminimizationwherethedottedlineincludingallthepossiblesolutionstob¼fX
intersectswithdifferenttwo-dimensionallp-balls.Itisclearthatthel -normminimizationwouldyieldthesparsestandcorrectsolutionasshown
0
bytheintersectionattheaxis(minimumnumberofnon-zeroelements)butthisisanintractablecomputationalproblem.Thel -normmini-
2
mization(ballshapeobtainedfromEuclideangeometry)isveryefficientcomputationallybutdoesnotyieldthesparsestsolutionasshownbythe
intersectionawayfromtheaxis.Nevertheless,thel-balldoeshaveitsapexalongtheaxis(ballshapeobtainedfromtaxi-cabgeometry)thusl-
|     |     |     |     |     |     | 1   |     |     |     |     |     |     | 1   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
normminimizationwillyieldthesparsestsolutionthatcanbecomputed.
2168 | J.Anal.At.Spectrom.,2016,31,2165–2174 Thisjournalis©TheRoyalSocietyofChemistry2016

<!-- page: 6 -->

| TutorialReview |     |     |     |     |     |     |     |     |     |     |     | JAAS |
| -------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |
Anotherchallengeiswhenthesignalisshot-noise,orPois- entrance slit on a spectrograph (Fig. 4b). The result will be
sonnoise,limited.Forexample,ithasbeenshownthatinthis a “stack” of spatially encoded images which are shied by
casetheerrorbounddecreasesasthenumberofsensorsgoes wavelength according to the dispersion factor of the spectro-
down for an image of xed intensity.21 This may be counter graphandmeasuredsimultaneously(orintegrated)bythearray
intuitive at rst but no so much considering the analogous detector.ThespectralimagescanthenberecoveredthroughCS
situationofmultiplexadvantageturningintoadisadvantagein algorithms.Themainadvantageisthatseveralspectralimages
shot-noiselimitedsituations. can be obtained with a single camera shot, although objects
withabundantspectralandspatialfeaturesneedmultipleshots
|              |            |         |     |         |     |         | for a faithful | reconstruction.   |     | Nevertheless,       | it is | still more  |
| ------------ | ---------- | ------- | --- | ------- | --- | ------- | -------------- | ----------------- | --- | ------------------- | ----- | ----------- |
| Selected     | compressed |         |     | sensing |     | designs |                |                   |     |                     |       |             |
|              |            |         |     |         |     |         | amenable       | to time sensitive |     | situations compared | to    | the single- |
| for spectral |            | imaging |     |         |     |         |                |                   |     |                     |       |             |
pixelapproach.Ontheotherhand,itrequiresanarraydetector
whichmaybeprohibitivelyexpensiveinsomesituations.
Singlepixelcameras
| One of the | most | prominent | designs | for | compressed | sensing |     |     |     |     |     |     |
| ---------- | ---- | --------- | ------- | --- | ---------- | ------- | --- | --- | --- | --- | --- | --- |
spectralimagingisthesinglepixelcamera.22,23Here,anobject Selected examples of CS in analytical
is imaged ontoa digitalmicromirror device (DMD). The DMD spectrometry
| can then | sequentially | reect | pseudorandom |     | combinations |     | of  |     |     |     |     |     |
| -------- | ------------ | ------ | ------------ | --- | ------------ | --- | --- | --- | --- | --- | --- | --- |
bundles of light from the image onto a detector consisting of EversincetheseminalpaperbyCandes,Romberg,andTaoin
asinglesensor(Fig.4a).Finally,recoveryoftheoriginalimage 2006,7 there have been a lot of applications reported on
canbeperformedbyusingtheknownmeasurementmatrixand compressedsensingregardingimagingandspectroscopy.Table
|     |     |     |     |     |     |     |     |     | different |     |     | beneted |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- | --- | -------- |
data. The advantage is that one can circumvent the need for 1 shows many of the techniques that have
prohibitively expensive, or non-existing in some spectral from CS approaches. It is evident that there are few studies
regions,arraydetectorswhileminimizingthetimepenaltiesof where atomic spectroscopy or elemental analysis has taken
pixel-by-pixel scanning, or whisker broom, approaches. Never- advantageofCSbuttheyhavedemonstratedthatthepotential
theless,asequenceofmeasurementsisstillneededforrecon- gains are superb. Here, several of these studies will be
struction such that some time sensitive applications may be described, together with some examples from molecular spec-
outsideofthecapabilitiesofthisdesign.Severalembodiments troscopy, with the aim of giving the reader a sense of the
nowincludenotjustspatialencoding,asdescribedabove,but possibilities and advantages but this is not meant to be an
| also spectral | encoding | and/or | a one | dimensional |     | sensor | array exhaustivelist. |     |     |     |     |     |
| ------------- | -------- | ------ | ----- | ----------- | --- | ------ | --------------------- | --- | --- | --- | --- | --- |
formulti-spectralimagingapplications. The advantages of CS are uniquely harnessed by multidi-
mensionalspectroscopyforchemicalanalysis,evenwhenthese
|     |     |     |     |     |     |     | are not multiple | spatial | dimensions. | A great | example | of CS in |
| --- | --- | --- | --- | --- | --- | --- | ---------------- | ------- | ----------- | ------- | ------- | -------- |
Codedapertures
atomicspectroscopywouldbetheworkofAspuru-Guziketal.36
Another approach to compressed sensing spectral imaging is uorescence 87Rb
|     |     |     |     |     |     |     | with phase-modulation |     | two-dimensional |     |     | of  |
| --- | --- | --- | --- | --- | --- | --- | --------------------- | --- | --------------- | --- | --- | --- |
throughtheuseofcodedapertures.Acodedaperturesnapshot
vapor.Inthis2Dultrafastspectroscopytechniquethesampleis
| spectral | imager (CASSI) | spatially    |     | encodes | the image | before | it            |          |          |                  |     |           |
| -------- | -------------- | ------------ | --- | ------- | --------- | ------ | ------------- | -------- | -------- | ---------------- | --- | --------- |
|          |                |              |     |         |           |        | excited using | a series | of laser | pulses separated | by  | coherence |
| passes   | through        | a dispersive |     | element | onto      | an     | array         |          |          |                  |     |           |
times,populationtimes,andmeasurementtimes.Theauthors
| detector.15,24,25 | Basically, |     | the coded | aperture |     | replaces | the                                                       |     |     |     |     |     |
| ----------------- | ---------- | --- | --------- | -------- | --- | -------- | --------------------------------------------------------- | --- | --- | --- | --- | --- |
|                   |            |     |           |          |     |          | Table1 Selectedexamplesofimagingandspectroscopytechniques |     |     |     |     |     |
benefitingfromcompressedsensing
X-raydiffraction26,27
X-rayuorescencespectroscopy28
Laserinducedbreakdownspectroscopy29,30
Fluorescencespectroscopy31–36
Bioluminescencespectroscopy37
Ramanspectroscopy38–43
Infraredspectroscopy44–51
Sumfrequencygenerationspectroscopy52,53
Terahertzspectroscopy54–57
Multidimensionalnuclearmagneticresonance58,59
Magneticresonanceimaging60–66
Electronmicroscopy67–71
Electronenergylossspectroscopy72,73
Fig.4 Typicalarchitecturesforcompressedsensingspectralimaging. Atomicforcemicroscopy74–79
Inthesingle-pixelcamera(A)asequenceofpseudo-randombinary Heliumatomscattering80
masksencodetheimagesuchthataseriesofcombinationsoflight Super-resolutionimaging81–88
bundles arrive at the single-pixel detector. In the coded aperture Confocalmicroscopy89–91
approach (B) a single aperture replaces the entrance slit on Massspectrometry92–96
aspectrograph.
Thisjournalis©TheRoyalSocietyofChemistry2016 J.Anal.At.Spectrom.,2016,31,2165–2174 | 2169

<!-- page: 7 -->

| JAAS   |                       |     |      |        |          |           |            |     |     |     |     |     |     | TutorialReview |     |
| ------ | --------------------- | --- | ---- | ------ | -------- | --------- | ---------- | --- | --- | --- | --- | --- | --- | -------------- | --- |
| showed | how using             | the | same | sample | data     | they were | able       | to  |     |     |     |     |     |                |     |
| obtain | an order-of-magnitude |     |      | better | spectral |           | resolution |     |     |     |     |     |     |                |     |
throughuniformgridsamplingCS(Fig.5).Conversely,theyalso
showthatitispossibletogetsimilarspectralresolutionusing
lessthan5%ofthesampleddatabutwithrandomsamplingin
thetimedomain.Kubarychandco-workersalsoappliedCSto
| multi-dimensional |     | spectroscopy |          | but        | in this | case 2D-IR.45 | They      |     |     |     |     |     |     |     |     |
| ----------------- | --- | ------------ | -------- | ---------- | ------- | ------------- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
| show that         | the | typical      | features | of a 2D-IR | system  | can           | be repro- |     |     |     |     |     |     |     |     |
ducedwiththeCSapproachinlessthan1/16thofthetime.Itis
| worth noting |     | that for | many | FT spectroscopy |     | techniques | the |     |     |     |     |     |     |     |     |
| ------------ | --- | -------- | ---- | --------------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Nyquistsamplingtheoremappliedtotime-domaindigitization
| determines | maximum |     | observable | frequency |     | rather | than reso- |     |     |     |     |     |     |     |     |
| ---------- | ------- | --- | ---------- | --------- | --- | ------ | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
lution.Amorerecentexampleofcompressedsensingappliedto
multidimensionalspectroscopyisthesingle-pointarrayrecon-
| struction | by spatial |     | encoding | (SPARSE) | approach |     | by Harel |                                                            |     |     |     |     |     |     |     |
| --------- | ---------- | --- | -------- | -------- | -------- | --- | -------- | ---------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- |
|           |            |     |          |          |          |     |          | Fig.6 3DelementalmapofanAucore/Agshellnanoparticleobtained |     |     |     |     |     |     |     |
etal.97 via HAAD STEM compressedsensing tomography. Only five projec-
AnotherexampleofCSinelementalanalysisistheworkof tionswereneededtoreconstructtheimage.Thenanoparticleshadan
al.68 average length of (35.3 (cid:4) 4.6) nm and width of (20.4 (cid:4) 1.9) nm.
| Bals et | where | they | achieve | 3D elemental |     | mapping | at the |     |     |     |     |     |     |     |     |
| ------- | ----- | ---- | ------- | ------------ | --- | ------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
AdaptedwithpermissionfromBalsetal.68Copyright(2016)American
atomicscale.Theauthorsimplementhigh-angleannulardark-
ChemicalSociety.
| eld (HAADF) |     | scanning | transmission |     | electron |     | microscopy |        |       |               |       |           |         |     |        |
| ------------ | --- | -------- | ------------ | --- | -------- | --- | ---------- | ------ | ----- | ------------- | ----- | --------- | ------- | --- | ------ |
|              |     |          |              |     |          |     |            | (STEM) | where | the projected | image | intensity | depends |     | on the |
materialthicknessandtheatomicnumber.Takingadvantageof
|     |     |     |     |     |     |     |     | compressed  | sensing | tomography |     | and         | statistical | parameter    |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------- | ------- | ---------- | --- | ----------- | ----------- | ------------ | --- |
|     |     |     |     |     |     |     |     | estimation, | they    | were able  | to  | reconstruct | the         | 3D elemental |     |
compositionofanAu/Agcoreshellnanoparticle(Fig.6)withas
littleas5orthogonalprojections.
|     |     |     |     |     |     |     |     | Imaging | of  | laser induced |     | breakdown | plasmas | has | also |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | ------------- | --- | --------- | ------- | --- | ---- |
benetedfromcompressedsensingapproaches.Mochizukiand
co-workers30demonstratetheuseofanultra-high-speedmulti-
|     |     |     |     |     |     |     |     | aperture | CMOS | compressed | sensing | imager | on  | LIBS plasmas. |     |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | ---- | ---------- | ------- | ------ | --- | ------------- | --- |
Thisimagingarchitectureisinterestingtoexamine,basically,it
featuresa5(cid:1)3aperturearraywhereeachapertureconsistsof
|     |     |     |     |     |     |     |     | a lens which      | projects | an      | image    | onto a | CMOS        | sub-region. | The      |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------------- | -------- | ------- | -------- | ------ | ----------- | ----------- | -------- |
|     |     |     |     |     |     |     |     | binary modulation |          | of each | aperture | is     | implemented |             | in time, |
suchthatthecapturedimagesaretemporally-multiplexed.This
|     |     |     |     |     |     |     |     | approach | allows | single-shot | burst-readout |     | image | acquisition |     |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | ------ | ----------- | ------------- | --- | ----- | ----------- | --- |
ratesof200Mfps.Theauthorsobservetheevolutionofalaser
inducedbreakdownplasmainairandshowthedevelopmentof
|     |     |     |     |     |     |     |     | a primary | and | secondary | plasma | under | their operating |     | condi- |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- | --------- | ------ | ----- | --------------- | --- | ------ |
tions(Fig.7).
|     |     |     |     |     |     |     |     | In 2006,        | Brady | et al.     | implemented   | a   | coded | aperture | optical |
| --- | --- | --- | --- | --- | --- | --- | --- | --------------- | ----- | ---------- | ------------- | --- | ----- | -------- | ------- |
|     |     |     |     |     |     |     |     | spectrograph.42 |       | The binary | (open/closed) |     | 2D    | pattern  | on the  |
aperturebasedonHadamardS-matricesallowedreconstruction
fromthespectralprojectionsonthefocalplanearraydetector.
Theincreasedlightthroughputduetothesizeoftheaperture
|     |     |     |     |     |     |     |     | (1.73 mm | (cid:1) 4.32 | mm) results |     | in a signal-to-noise |     | increase | of  |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | ------------ | ----------- | --- | -------------------- | --- | -------- | --- |
(N/2)0.5whereNreferstotheHadamardmatrixorder.Thelarge
codedaperturealsoallowsforbettercouplingoflargeetendue,
|     |     |     |     |     |     |     |     | i.e. geometric | extent, | sources. |     | They show | a proof-of-principle |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | -------------- | ------- | -------- | --- | --------- | -------------------- | --- | --- |
spectrawiththeatomicemissionofanargonlampandmoveon
Fig. 5 Phase-modulation two-dimensional fluorescence of 87Rb toperformaRamanspectroscopyquantitativestudyofethanol
vaporvia2DdiscreteFouriertransform,2Dcompressedsensingwith
|         |                |     |        |            |         |     |             | in tissue. | In another | interesting |             | example, | Ben-Amotz      |     | and co- |
| ------- | -------------- | --- | ------ | ---------- | ------- | --- | ----------- | ---------- | ---------- | ----------- | ----------- | -------- | -------------- | --- | ------- |
| uniform | grid sampling, |     | and 2D | compressed | sensing |     | with random |            |            |             |             |          |                |     |         |
|         |                |     |        |            |         |     |             | authors40  | designed   | and         | implemented |          | a multivariate |     | hyper-  |
sampling.ThebetterspectralresolutionwithCStechniquesisevident.
|     |     |     |     |     |     |     |     | spectral | Raman | imager. | In their | design, | the collected |     | Raman |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | ----- | ------- | -------- | ------- | ------------- | --- | ----- |
AdaptedwithpermissionfromAspuru-Guziketal.36Copyright(2012)
AmericanChemicalSociety. scattering passes through a volume-phase holographic (VPH)
2170 | J.Anal.At.Spectrom.,2016,31,2165–2174 Thisjournalis©TheRoyalSocietyofChemistry2016

<!-- page: 8 -->

| TutorialReview |     |     |     |     |     |     |     |     |     |     |     | JAAS |
| -------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |
Fig.7 Ultra-high-speedmulti-apertureCMOScompressedsensingimageronLIBSplasmas.Animageframerateof200Mfpswasachievedwith
theCSapproach.ReprintedwithpermissionfromMochizukietal.30Copyright(2015)IEEE.
grating onto a liquid-crystal based reective spatial light electron impact ionization mass spectra of ethanol, acetone,
reected
modulator (SLM) such that the spatial/spectral enco- andargon(Fig.8).Anincreaseinthroughputby3.5timeswas
dedlightcomesbackthroughtheVPHgratingandisdirected observedwiththe2Dcodedapertureaccompaniedwitha1.3(cid:1)
by a beam splitter to single-pixel sensor. The programmable to 1.4(cid:1) loss in resolution. On the other hand, a similar
lter throughputincrease(3.5(cid:1))withatypicalslitwouldcomewith
| optical | can | then | be used | to  | circumvent | expensive | array |     |     |     |     |     |
| ------- | --- | ---- | ------- | --- | ---------- | --------- | ----- | --- | --- | --- | --- | --- |
detectors or to pre-train lter functions to look for specic anequivalentlossinresolution(3.5(cid:1)).
analyteswhichmakesthechemicalimagingmuchfaster(>1ms
perpixelimage).
Baldelliandco-workers52haveusedcompressedsensingfor
sumfrequencygenerationhyperspectralmicroscopy.InSFGthe
| non-linear   | optical     | interaction   |             | between        | a            | visible laser | and an      |     |     |     |     |     |
| ------------ | ----------- | ------------- | ----------- | -------------- | ------------ | ------------- | ----------- | --- | --- | --- | --- | --- |
| infrared     | laser       | on a          | sample      | surface        | is utilized. |               | Advantages  |     |     |     |     |     |
| include      | the ability | to            | obtain      | the surface    | chemical     |               | information |     |     |     |     |     |
| provided     | by IR       | but collected |             | at visible     | wavelengths. |               | In their    |     |     |     |     |     |
| work, the    | authors     | encode        | the         | visible        | laser        | with a        | sequence    | of  |     |     |     |     |
| pseudorandom |             | patterns      | via         | a digital      | micromirror  |               | device. The |     |     |     |     |     |
| signal is    | then        | collected     | with        | a spectrograph |              | and           | the image   |     |     |     |     |     |
| recovered    | through     | CS            | algorithms. |                | The authors  | report        | hyper-      |     |     |     |     |     |
spectralimagesrecoveredwithacquisitioninahofthetime
comparedtotypicalmethods.
| Glass        | et al.   | have reported |        | the use   | of 1D93  | and         | 2D96 coded  |     |     |     |     |     |
| ------------ | -------- | ------------- | ------ | --------- | -------- | ----------- | ----------- | --- | --- | --- | --- | --- |
| apertures    | for mass | spectrometry. |        |           | In their | 2D S-matrix | coded       |     |     |     |     |     |
| aperture     | work,    | they          | use a  | 90-degree | magnetic |             | sector mass |     |     |     |     |     |
| spectrometer | with     | a             | 0.45 T | magnet    | and      | an array    | detector    |     |     |     |     |     |
Fig.8 Ionimagesfrommagneticsectorspectrographwithatypical
| comprised | of         | a micro      | channel | plate,   | phosphor |            | screen and  |                   |                   |             |                       |                   |
| --------- | ---------- | ------------ | ------- | -------- | -------- | ---------- | ----------- | ----------------- | ----------------- | ----------- | --------------------- | ----------------- |
|           |            |              |         |          |          |            |             | entrance          | slit (a) compared | to a 2D     | coded aperture        | (b). The corre-   |
| camera.   | The mass   | spectrometer |         | features |          | a large    | uniform ion |                   |                   |             |                       |                   |
|           |            |              |         |          |          |            |             | spondingrecovered | spectra(c)        | shows       | the better            | S/N for the coded |
| ux and   | a magnetic | sector       | with    | a wide   | gap      | and better | able        | to                |                   |             |                       |                   |
|           |            |              |         |          |          |            |             | aperture          | (S – 15) vs. the  | normal slit | (slit – 3). Reprinted | from Glass        |
eld
preserve homogeneity. They show proof-of-principle etal.96withpermissionofSpringer.
Thisjournalis©TheRoyalSocietyofChemistry2016 J.Anal.At.Spectrom.,2016,31,2165–2174 | 2171

<!-- page: 9 -->

| JAAS |     |     |     |     |     |     |     |     |     |     |     |     | TutorialReview |     |
| ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | -------------- | --- |
Furthermore, CS has been shown to be advantageous with 7 E.J.Candes,J.RombergandT.Tao,IEEETrans.Inf.Theory,
regardstodatamining.Forexample,Griffinetal.29considered 2006,52,489–509.
benets
the of using compressed sensing for spectroscopic 8 E.J.Candes,J.K.RombergandT.Tao,Communicationson
classication of laser induced breakdown spectroscopy data. PureandAppliedMathematics,2006,59,1207–1223.
They compare CS versus other approaches of LIBS materials 9 D.L.Donoho,IEEETrans.Inf.Theory,2006,52,1289–1306.
identication
such as principal component analysis or partial 10 D. Mackenzie, What's Happening in the Mathematical
leastsquares.Oneoftheirmainobservationsisthatthesignal Sciences,2009,vol.7,pp.114–127.
classied,
obtained via CS techniques is inherently thus one 11 D. J. Holland and L. F. Gladden, Angew. Chem., Int. Ed.,
does not need to reconstruct the signal prior to classication. 2014,53,13330–13340.
Conversely,Conradandco-authors98developedaCSapproach 12 J.Romberg,IEEESignalProcess.Mag.,2008,25,14–20.
topickfeaturesandclassifyproteomicsmassspectraldataand 13 R.M.Willett,R.F.MarciaandJ.M.Nichols,Opt.Eng.,2011,
| improve | bio-medical |     | interpretation. |     | The sparse |     | proteomics | 50,072601. |     |     |     |     |     |     |
| ------- | ----------- | --- | --------------- | --- | ---------- | --- | ---------- | ---------- | --- | --- | --- | --- | --- | --- |
R.G.Baraniuk,IEEESignalProcess.Mag.,2007,24,118–121.
| analysis | algorithm | was | reported | to  | perform | better | than other | 14  |     |     |     |     |     |     |
| -------- | --------- | --- | -------- | --- | ------- | ------ | ---------- | --- | --- | --- | --- | --- | --- | --- |
popularalgorithmsforthecasesstudied. 15 G.R.Arce,D.J.Brady,L.Carin,H.ArguelloandD.S.Kittle,
IEEESignalProcess.Mag.,2014,31,105–115.
K.BryanandT.Leise,SIAMRev.,2013,55,547–566.
| Conclusions |     | and | perspective |     |     |     |     | 16       |         |                |     |     |          |         |
| ----------- | --- | --- | ----------- | --- | --- | --- | --- | -------- | ------- | -------------- | --- | --- | -------- | ------- |
|             |     |     |             |     |     |     |     | 17 D. L. | Donoho, | Communications |     | on  | Pure and | Applied |
Mathematics,2006,59,797–829.
| The conceptual |     | view | of compressed |     | sensing | given | here has |     |     |     |     |     |     |     |
| -------------- | --- | ---- | ------------- | --- | ------- | ----- | -------- | --- | --- | --- | --- | --- | --- | --- |
J.A.TroppandS.J.Wright,Proc.IEEE,2010,98,948–958.
18
| served to | develop | an  | intuition | of how | it works. | Furthermore, |     |     |     |     |     |     |     |     |
| --------- | ------- | --- | --------- | ------ | --------- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
19 J.A.Tropp,IEEETrans.Inf.Theory,2006,52,1030–1051.
| selected | architecturesand |     | applications |     | have | served | todemon- |     |     |     |     |     |     |     |
| -------- | ---------------- | --- | ------------ | --- | ---- | ------ | -------- | --- | --- | --- | --- | --- | --- | --- |
strate the far-reaching and ongoing impact of compressed 20 J. N. Laska, P. T. Boufounos, M. A. Davenport and
benets R.G.Baraniuk,Appl.Comput.Harmon.Anal.,2011,31,429–443.
| sensing techniques. |     | The | CS  |     | of better | spatial/spectral |     |     |     |     |     |     |     |     |
| ------------------- | --- | --- | --- | --- | --------- | ---------------- | --- | --- | --- | --- | --- | --- | --- | --- |
21 M.Raginsky,R.M.Willett,Z.T.HarmanyandR.F.Marcia,
resolutionwithfullysampleddatasets,fasteracquisitiontimes
IEEETransSig.Process.,2010,58,3990–4002.
withundersampleddatasets,orhigherthroughputhavebeen
|     |     |     |     |     |     |     |     | 22 M. F. | Duarte, | M. A. Davenport, |     | D. Takhar, | J.  | N. Laska, |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | ------- | ---------------- | --- | ---------- | --- | --------- |
harnessedbymanytechniques(seeTable1).Inaddition,novel
CS instrument designs and implementations are constantly T.Sun,K.F.KellyandR.G.Baraniuk,IEEESignalProcess.
Mag.,2008,25,83–91.
| being reported, |     | like | a camera | with | an order-of-magnitude |     |     |     |     |     |     |     |     |     |
| --------------- | --- | ---- | -------- | ---- | --------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
23 D.Takhar,J.N.Laska,M.B.Wakin,M.E.Duarte,D.Baron,
| thinner optics,49 |             | a lens-less   |            | camera,99 | or the       | use    | of a CMOS  |               |     |             |        |            |              |              |
| ----------------- | ----------- | ------------- | ---------- | --------- | ------------ | ------ | ---------- | ------------- | --- | ----------- | ------ | ---------- | ------------ | ------------ |
|                   |             |               |            |           |              |        |            | S. Sarvotham, |     | K. E. Kelly | and    | R.         | G. Baraniuk, | in           |
| camera's          | electronics |               | to perform |           | the encoding |        | instead of |               |     |             |        |            |              |              |
|                   |             |               |            |           |              |        |            | Computational |     | Imaging IV, | ed. C. | A. Bouman, |              | E. L. Miller |
| a physical        | mask.100    | Nevertheless, |            | there     | are          | only a | few imple- |               |     |             |        |            |              |              |
andI.Pollak,2006,vol.6065,pp.6509–6509.
mentationsofCSinatomicspectroscopy,orelementalanalysis,
thustherearemanypotentialbenetstoberealizedhere.This 24 D. J. Brady and M. E. Gehm, Proceedings of SPIE - The
|     |     |     |     |     |     |     |     | International |     | Society for | Optical | Engineering, |     | Kissimmee, |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------- | --- | ----------- | ------- | ------------ | --- | ---------- |
isillustratedinapaperdescribingaCSspectralimagingsystem
FL,2006.
| implemented  | on        | plasma | optical | emission | spectroscopy |       | that is    |          |         |               |     |        |     |             |
| ------------ | --------- | ------ | ------- | -------- | ------------ | ----- | ---------- | -------- | ------- | ------------- | --- | ------ | --- | ----------- |
|              |           |        |         |          |              |       |            | 25 R. F. | Marcia, | Z. T. Harmany |     | and R. | M.  | Willett, in |
| concurrently | submitted |        | to      | this     | issue.101    | It is | clear that |          |         |               |     |        |     |             |
compressed sensing will keep growing in the eld of spec- Computational Imaging Vii, ed. C. A. Bouman, E. L. Miller
andI.Pollak,2009,vol.7246.
| trochemical | analysis |     | and | will continue |     | permeating | into |                    |     |           |        |                  |     |         |
| ----------- | -------- | --- | --- | ------------- | --- | ---------- | ---- | ------------------ | --- | --------- | ------ | ---------------- | --- | ------- |
|             |          |     |     |               |     |            |      | 26 J. A. Greenberg |     | and D. J. | Brady, | in Computational |     | Imaging |
differentareasofstudy,acceleratedbyfurtherresearchintoits
Xii,ed.C.A.BoumanandK.D.Sauer,2014,vol.9020.
currentchallenges.
|     |     |     |     |     |     |     |     | 27 J. Greenberg, |     | K. Krishnamurthy |     | and D. | Brady, | Opt. Lett., |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------------- | --- | ---------------- | --- | ------ | ------ | ----------- |
2014,39,111–114.
Acknowledgements
|     |     |     |     |     |     |     |     | 28 C. Hall, | R. G. | Acres, A. Winnett |     | and F. | Wang, | J. Instrum., |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------- | ----- | ----------------- | --- | ------ | ----- | ------------ |
2016,11,C03048.
G.GamezwouldliketoacknowledgefundingfromtheNational S.T.Griffin,E.Jacobs
|     |     |     |     |     |     |     |     | 29  |     | andO.Furxhi, |     | ProceedingsofSPIE- |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------------ | --- | ------------------ | --- | --- |
ScienceFoundationunderCHE–1610849.
|     |     |     |     |     |     |     |     | The International |     | Society | for Optical | Engineering, |     | Orlando, |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------------- | --- | ------- | ----------- | ------------ | --- | -------- |
FL,2011.
References 30 F.Mochizuki,K.Kagawa,S.I.Okihara,M.W.Seo,B.Zhang,
|     |     |     |     |     |     |     |     | T. Takasawa, |     | K. Yasutomi | and | S. Kawahito, |     | Digest of |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------ | --- | ----------- | --- | ------------ | --- | --------- |
1 R. J. Marks II, Introduction to Shannon Sampling and Technical Papers - IEEE International Solid-State Circuits
InterpolationTheory,Springer-Verlag,NewYork,1991. Conference,2015.
2 S.Lopez,T.Vladimirova,C.Gonzalez,J.Resano,D.Mozos 31 M. Dahan, Imaging Systems and Applications, ISA 2012,
andA.Plaza,Proc.IEEE,2013,101,698–722.
Monterey,CA,2012.
3 P.BuonoraandF.Liberati,D-LibMagazine,2008,14,DOI: 32 Q. Pian, R. Yao and X. Intes, Progress in Biomedical Optics
| 10.1045/july2008-buonora. |     |     |     |     |     |     |     | andImaging-ProceedingsofSPIE,2016. |     |     |     |     |     |     |
| ------------------------- | --- | --- | --- | --- | --- | --- | --- | ---------------------------------- | --- | --- | --- | --- | --- | --- |
4 J.H¨ogbom,Astron.Astrophys.,Suppl.Ser.,1974,15,417–426. 33 V.Studera,J.Bobin,M.Chahida,H.S.Mousavia,E.Candes
5 J.F.ClaerboutandF.Muir,Geophysics,1973,38,826–844. and M. Dahane, Proc. Natl. Acad. Sci. U. S. A., 2012, 109,
| B.Hayes,Am.Sci.,2009,97,276–280. |     |     |     |     |     |     |     | E1679–E1687. |     |     |     |     |     |     |
| -------------------------------- | --- | --- | --- | --- | --- | --- | --- | ------------ | --- | --- | --- | --- | --- | --- |
6
2172 | J.Anal.At.Spectrom.,2016,31,2165–2174 Thisjournalis©TheRoyalSocietyofChemistry2016

<!-- page: 10 -->

| TutorialReview |     |     |     |     |     |     |     | JAAS |
| -------------- | --- | --- | --- | --- | --- | --- | --- | ---- |
34 J.Wang,C.Kuang,Y.WangandX.Liu,ZhongguoJiguang, 58 M. J. Bostock, D. J. Holland and D. Nietlispach, J. Biomol.
| 2013,40,1204003. |     |     |     |     | NMR,2012,54,15–32. |     |     |     |
| ---------------- | --- | --- | --- | --- | ------------------ | --- | --- | --- |
35 W.ZouandX.Pan,BioMedicalEngineeringOnLine,2014,13, 59 D. J. Holland, M. J. Bostock, L. F. Gladden and
| 119. |     |     |     |     | D.Nietlispach,Angew.Chem.,Int.Ed.,2011,50,6548–6551. |     |     |     |
| ---- | --- | --- | --- | --- | ---------------------------------------------------- | --- | --- | --- |
36 J. N. Sanders, S. K. Saikin, S. Mostame, X. Andrade, 60 M.Lustig,D.L.Donoho,J.M.SantosandJ.M.Pauly,IEEE
SignalProcess.Mag.,2008,25,72–82.
| J. R. Widom, | A.  | H. Marcus and | A. Aspuru-Guzik, | J. Phys. |     |     |     |     |
| ------------ | --- | ------------- | ---------------- | -------- | --- | --- | --- | --- |
Chem.Lett.,2012,3,2697–2702. 61 B. Deka and S. Datta, ACM International Conference
37 Y.Lu,X.Zhang,A.Douraghy,D.Stout,J.Tian,T.F.Chan ProceedingSeries,2014.
andA.F.Chatziioannou,Opt.Express,2009,17,8062–8080. 62 S. Geethanath, R. Reddy, A. S. Konar, S. Imam,
38 D. G. Carreno and H. A. Fuentes, Symposium of Signals, R. Sundaresan, D. R. Ramesh Babu and R. Venkatesan,
|            | Articial |                |              |         | Crit.Rev.Biomed.Eng.,2013,41,183–204.                 |     |     |     |
| ---------- | --------- | -------------- | ------------ | ------- | ----------------------------------------------------- | --- | --- | --- |
| Images and |           | Vision - 2013, | STSIVA 2013, | Bogota, |                                                       |     |     |     |
| 2013.      |           |                |              |         | 63 S.G.LingalaandM.Jacob,IEEETrans.Med.Imag.,2013,32, |     |     |     |
1132–1145.
39 A.Cocking,N.Mehta,K.ShiandZ.Liu,Opt.Express,2015,
23,24991–24996. 64 Y. Nan, Z. Yi and C. Bingxia, Proceedings - 2015 7th
40 B. M. Davis, A. J. Hemphill, D. C. Maltas, M. A. Zipper, International Conference on Information Technology in
5086–
P. Wang and D. Ben-Amotz, Anal. Chem., 2011, 83, MedicineandEducation,ITME2015,2015.
| 5092. |     |     |     |     | 65 D. S. Smith, | X. Li, R. | G. Abramson, | C. C. Quarles, |
| ----- | --- | --- | --- | --- | --------------- | --------- | ------------ | -------------- |
41 C. Jenila and A. S. Raja, Opt. Quantum Electron., 2015, 47, T. E. Yankeelov and E. B. Welch, Canc. Imag., 2013, 13,
| 3855–3862. |     |     |     |     | 633–644. |     |     |     |
| ---------- | --- | --- | --- | --- | -------- | --- | --- | --- |
42 S. T. McCain, M. E. Gehm, Y. Wang, N. P. Pitsianis and 66 J. Trzasko and A. Manduca, IEEE Trans. Med. Imag., 2009,
| D.J.Brady,Appl.Spectrosc.,2006,60,663–671. |     |     |     |     | 28,106–121. |     |     |     |
| ------------------------------------------ | --- | --- | --- | --- | ----------- | --- | --- | --- |
43 J. Monsalve, H. Vargas and H. Arguello, 2015 20th 67 H. S. Anderson, J. Ilic-Helms, B. Rohrer, J. Wheeler and
Symposium on Signal Processing, Images and Computer K. Larson, Proceedings of SPIE - The International Society
Vision,STSIVA2015-ConferenceProceedings,2015. forOpticalEngineering,Burlingame,CA,2013.
44 R.Bhargava,Appl.Spectrosc.,2012,66,1091–1120. 68 B. Goris, A. De Backer, S. Van Aert, S. G´omez-Gran˜a,
45 J.A.Dunbar,D.G.Osborne,J.M.AnnaandK.J.Kubarych, L.M.Liz-Marz´an,G.VanTendelooandS.Bals,NanoLett.,
| J.Phys.Chem.Lett.,2013,4,2489–2492. |     |     |     |     | 2013,13,4236–4241. |     |     |     |
| ----------------------------------- | --- | --- | --- | --- | ------------------ | --- | --- | --- |
46 J.R.Dupuis,M.KirbyandB.R.Cosofret,ProceedingsofSPIE 69 R. Leary, Z. Saghi, P. A. Midgley and D. J. Holland,
Ultramicroscopy,2013,131,70–91.
-TheInternationalSocietyforOpticalEngineering,2015.
47 G. Frigo, S. Brigadoi, G. Giorgi, G. Sparacino and 70 A. Al-Afeef, W. P. Cockshott, I. MacLaren and S. McVitie,
Scanning,2016,38,251–276.
| C. Narduzzi, | 2015 | IEEE International | Symposium | on  |     |     |     |     |
| ------------ | ---- | ------------------ | --------- | --- | --- | --- | --- | --- |
Medical Measurements and Applications, MeMeA 2015- 71 M. D. Guay, W. Czaja, M. A. Aronova and R. D. Leapman,
| Proceedings,2015. |     |     |     |     | Sci.Rep.,2016,6,27614. |     |     |     |
| ----------------- | --- | --- | --- | --- | ---------------------- | --- | --- | --- |
48 G. Frigo, S. Brigadoi, G. Giorgi, G. Sparacino and 72 A.H¨orl,A.Tru¨glerandU.Hohenester,ACSPhotonics,2015,
| C. Narduzzi, | IEEE | Trans. Instrum. | Meas., 2016, | 65, 1310– | 2,1429–1435. |     |     |     |
| ------------ | ---- | --------------- | ------------ | --------- | ------------ | --- | --- | --- |
Pen˜a,
| 1318. |     |     |     |     | 73 O. Nicoletti, | F. De La | R. K. Leary, | D. J. Holland, |
| ----- | --- | --- | --- | --- | ---------------- | -------- | ------------ | -------------- |
49 M.Shankar,R.Willett,N.Pitsianis,T.Schulz,R.Gibbons, C.DucatiandP.A.Midgley,Nature,2013,502,80–84.
R.T.Kolste,J.Carriere,C.Chen,D.PratherandD.Brady, 74 Y. Luo and S. B. Andersson, Nanotechnology, 2015, 26,
Appl.Opt.,2008,47,B1–B10.
505703.
50 Y. Wu, G. R. Arce and D. W. Prather, Applied Industrial 75 S. B. Andersson and L. Y. Pao, Proceedings of the American
Optics: Spectroscopy, Imaging and Metrology, AIO 2012, ControlConference,Montreal,QC,2012.
Monterey,CA,2012. 76 Y. Luo and S. B. Andersson, Proceedings of the American
51 Z.J.Zhang,L.Liu,X.R.Li,L.Gan,Y.HuangandY.C.Shen, ControlConference,2015.
IETSeminarDigest,2016. 77 B. D. Maxwell and S. B. Andersson, Proceedings of the
52 D. Zheng, L. Lu, Y. Li, K. F. Kelly and S. Baldelli, J. Phys. AmericanControlConference,Portland,OR,2014.
Chem.Lett.,2016,7,1781–1787. 78 P. S. Pedersen, J. Ostergaard and T. Larsen, 2015 IEEE
53 X. Cai, B. Hu, T. Sun, K. F. Kelly and S. Baldelli, J. Chem. Global Conference on Signal and Information Processing,
| Phys.,2011,135,194202. |     |     |     |     | GlobalSIP2015,2015. |     |     |     |
| ---------------------- | --- | --- | --- | --- | ------------------- | --- | --- | --- |
54 S. Augustin, J. Hieronymus, P. Jung and H. W. Hu¨bers, 79 B.Song,N.Xi,R.Yang,K.W.C.LaiandC.Qu,Proceedings
J.Infrared,Millimeter,TerahertzWaves,2015,36,496–512. of the IEEE Conference on Nanotechnology, Portland, OR,
| 55 D.Coltuc,ProceedingsofSPIE-TheInternationalSocietyfor |     |     |     |     | 2011. |     |     |     |
| -------------------------------------------------------- | --- | --- | --- | --- | ----- | --- | --- | --- |
OpticalEngineering,2015. 80 A.Jones,A.Tamt¨ogl,I.Calvo-Almaz´anandA.Hansen,Sci.
56 P.Duan,Y.Wang,D.Xu,C.Yan,Z.Yang,W.Xu,W.Shiand Rep.,2016,6,27776.
J.Yao,Appl.Opt.,2016,55,3670–3675.
81 S.Gazit,A.Szameit,Y.C.EldarandM.Segev,Opt.Express,
57 C. C. Nadell, C. M. Watts, J. A. Montoya, S. Krishna and 2009,17,23920–23946.
W.J.Padilla,Adv.Opt.Mater.,2016,4,66–69. 82 W. AlSaan, S. Villena, M. Vega, R. Molina and
A.K.Katsaggelos,Digit.SignalProcess.,2016,50,180–190.
Thisjournalis©TheRoyalSocietyofChemistry2016 J.Anal.At.Spectrom.,2016,31,2165–2174 | 2173

<!-- page: 11 -->

JAAS

Tutorial Review

83 Y. Mao, Y. Wang, J. Zhou and H. Jia, Infrared Phys. Technol.,

2016, 76, 735–739.

84 R. F. Marcia and R. M. Willett, ICASSP, IEEE International
Conference on Acoustics, Speech and Signal Processing -
Proceedings, Las Vegas, NV, 2008.

85 Z. Pan, J. Yu, H. Huang, S. Hu, A. Zhang, H. Ma and W. Sun,
IEEE Transactions on Geoscience and Remote Sensing, 2013,
51, 4864–4876.

93 E. X. Chen, Z. E. Russell, J. J. Amsden, S. D. Wolter,
R. M. Danell, C. B. Parker, B. R. Stoner, M. E. Gehm,
J. T. Glass and D. J. Brady, J. Am. Soc. Mass Spectrom.,
2015, 26, 1633–1640.

94 J. X. Liu and Q. S. Sun, Proceedings - 2012 9th International
Conference on Fuzzy Systems and Knowledge Discovery,
FSKD 2012, Chongqing, 2012.

95 J. X. Liu and Q. S. Sun, IET Signal Processing, 2013, 7, 201–

86 Y. Sun, G. Gu, X. Sui and Y. Liu, IEEE Photonics J., 2016, 8,

209.

6900112.

87 Y. Sun, X. Sui, G. Gu, Y. Liu and S. Xu, IEEE Photonics J.,

2016, 8, 6900508.

88 S. Zhang, G. Dong and G. Kuang, IEEE Journal of Selected
Topics in Applied Earth Observations and Remote Sensing,
2016, 9, 2184–2196.

89 R. Horisaki, Y. Tampa and J. Tanida, Computational Optical

Sensing and Imaging, COSI 2012, Monterey, CA, 2012.

90 P. Ye, J. L. Paredes, G. R. Arce, Y. Wu, C. Chen and
D. W. Prather, ICASSP, IEEE International Conference on
Acoustics, Speech and Signal Processing - Proceedings,
Taipei, 2009.

91 P. Ye, J. L. Paredes, Y. Wu, C. Chen, G. R. Arce and
D. W. Prather, Proceedings of SPIE - The International
Society for Optical Engineering, San Jose, CA, 2009.

92 B. Andreas, D. Patrick, T. Dennis, A. Theodore and M. Peter,

Inverse Problems, 2013, 29, 125015.

96 Z. E. Russell, E. X. Chen, J. J. Amsden, S. D. Wolter,
R. M. Danell, C. B. Parker, B. R. Stoner, M. E. Gehm,
D. J. Brady and J. T. Glass, J. Am. Soc. Mass Spectrom.,
2015, 26, 248–256.

97 A. P. Spencer, B. Spokoyny, S. Ray, F. Sarvari and E. Harel,

Nat. Commun., 2016, 7, 10434.

98 T. Conrad, M. Genzel, N. Cvetkovic, N. Wulkow, A. Leichtle,
J. Vybiral, G. Kutyniok and C. Schutte, arXiv:1506.03620,
2015.

99 G. Huang, H. Jiang, K. Matthews and P. Wilford, in 2013
20th IEEE International Conference on Image Processing,
2013, pp. 2101–2105.

100 R. Robucci, J. D. Gray, L. K. Chiu, J. Romberg and P. Hasler,

Proc. IEEE, 2010, 98, 1089–1101.

101 J. Usala, A. Maag, T. Nelis and G. Gamez, Compressed
Sensing Spectral Imaging for Plasma Optical Emission
Spectroscopy, J. Anal. At. Spectrom.(submitted).

2174 | J. Anal. At. Spectrom., 2016, 31, 2165–2174

This journal is © The Royal Society of Chemistry 2016
