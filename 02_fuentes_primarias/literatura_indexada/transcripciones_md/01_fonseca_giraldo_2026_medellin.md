# Spatial Sorting, Not Displacement: Short-Term Rentals and Long-Term Rents in Medellín (Fonseca Galvis & Giraldo Palomino, 2026)

> **Archivo fuente:** ../raw/Vol._26_numero_3-_Vniversitas_Economica.pdf | **Páginas:** 38

---

## Página 1

ISSN 2539-102X    (En Línea)

Vol. 26 No. 3                                           Documento de Trabajo en Economía

Spatial sorting, not displacement: short-term rentals and
long-term rents in Medellín

Ángela Fonseca Galvis
Andrés Felipe Giraldo Palomino

3
septiembre de 2026

                      Facultad de Ciencias Económicas y
Administrativas Departamento de Economía

---

## Página 2

Serie: Documentos de Trabajo en Economía
Periodicidad continua

P.  Arturo Sosa Abascal, S. J.
Gran Canciller

P.  Hernann Rodríguez Osorio, S. J.
Vice-Gran Canciller

P. Luis Fernando Múnera Congote, S.J.
Rector de la Universidad

María Adelaida Farah Quijano
Vicerrectora Académica

P.  Libardo Valderrama, S. J.
Vicerrector del Medio Universitario

Víctor Manuel Sierra
Vicerrector Administrativo

Andrés Rosas Wulfers
Vicerrector de Extensión y Relaciones Interinstitucionales

Astrid Liliana Sánchez Mejía
Vicerrectora de Investigación

Jairo Cifuentes Madrid
Secretario General

Luz Karime Abadía Alvarado
Decana de Facultad Ciencias Económicas y Administrativas

Cesar Andrés Mantilla Ribero
  Director Departamento de Economía

  Ignacio Penagos Montoya
Director Carrera de Economía

  Ángela María Fonseca Galvis
  Directora de Posgrados en Economía

 Gabriel Lubo Cárdenas
 Secretario de Facultad

 La serie de Documentos de Trabajo Vniversitas Económica es publicada para   difusión y discusión. Estos trabajos no han sido
sometidos a evaluación por pares para su publicación en esta serie. Los contenidos son responsabilidad exclusiva de los autores y no
comprometen a la Facultad de Ciencias Económicas y Administrativas ni a la Pontificia Universidad Javeriana.

---

## Página 3

Spatial sorting, not displacement: short-term rentals and
long-term rents in Medellín∗
Ángela Fonseca Galvis†
Andrés Giraldo‡
Working version – September 16, 2026
Abstract
We estimate the causal effect of short-term rental (STR) penetration on long-term rental prices
and rental supply in Medellín, using an annual city-block panel that combines two independent
rental records with Airbnb listing counts. The raw correlation between STR intensity and rents
(≈0.12) vanishes once neighborhood fixed effects are added and disappears once STR activity is
instrumented with a shift-share (Bartik) instrument that interacts a predetermined 2014 land-
use-mix index with city-wide tourism demand shocks (international arrivals, online searches,
the exchange rate). The estimated causal effect on long-term rents is small and, under weak-
instrument-robust inference, never a positive premium; it is statistically indistinguishable from
zero in the broad-coverage record and, at most, a slight negative in the high-stratum one — and
over-identification tests (adding distance to a pre-existing landmark) do not reject instrument
validity. On the supply side, co-movement dominates over displacement in the broad-coverage
record, while a valid over-identified specification in the high-stratum record points to a bounded
contraction that we treat as suggestive rather than conclusive, given restricted coverage and the
gap between published listings and available stock. Attributing the recent rise in rents specifically
to STR finds no empirical support.
Keywords: short-term rentals, Airbnb, rental prices, housing supply, shift-share instrument,
Medellín.
JEL: R31, R21, L83, R52.
1
Introduction
Short-term rental (STR) use has grown rapidly in tourist cities, and with them a recurring worry:
that owners withdraw dwellings from the residential market to place them in short-term tourist
∗We thank Mariana Gómez for excellent research assistance. Funding, data and disclosure. This research was
supported in part by a consultancy contract between Pontificia Universidad Javeriana and Airbnb Latin America,
which provided a significant share of the funding. The short-term rental activity data used to construct the treatment
variable were provided by Airbnb.
The two long-term rental datasets were purchased by the authors from two
Colombian real-estate-information firms that have no interest in the outcome of this study; to preserve confidentiality
we refer to the datasets by the acronyms BAE4-6 (a field-verified street rental-notice database, strata 4–6) and BPPI
(a real-estate-portal listings database). Airbnb had no role in the research question, empirical design, estimation or
interpretation. The views are the authors’ alone. The authors are solely responsible for the content, including any
errors and omissions.
†Pontificia Universidad Javeriana. Email: a_fonseca@javeriana.edu.co.
‡Pontificia Universidad Javeriana. Email: a.giraldo@javeriana.edu.co.
1

---

## Página 4

accommodation, pushing long-term rents up and the resident housing stock down. Concurrently,
there has been an increase in rent prices in recent years, this increase has reduced the gap between
the prices in Bogotá and Medellín in some neighborhoods (Galvis-Aponte et al., 2025; Estrada Gar-
cía, 2025). The city is revising its Land Use Plan (Plan de Ordenamiento Territorial, POT) with
provisions that explicitly contemplate regulating short-term rentals, justifying this on their concern
for the supposed effect of STR activity on rental prices. Any such restriction should rest on evidence
about how much, and through which channels, STR activity affects the long-term market. This
paper estimates the causal effect of STR penetration on two outcomes of that market in Medellín:
the rental price per square meter and the supply of housing available for long-term residential rental.
We measure STR activity with Airbnb listings, the most complete source available.
The central obstacle is that STR activity does not appear at random on the map. Hosts list
their properties where tourist demand is: central, mixed-use, well-connected, service-rich blocks,
which already command high rents for reasons that have little to do with short-term rental. So the
fact that blocks with more STR also command higher rents proves nothing about causation: it may
simply settle where rents were already expensive. Separating the real effect of STR from this spatial
sorting of listings is the problem that organizes the paper.
Our research design has three elements. We assemble an annual panel at the manzana (cadastral-
block) level, the finest geographic unit available, that combines two independent sources of rental
prices with complementary socioeconomic coverage: a field-verified listings database with a price-
confirmation step (BAE4-6; strata 4–6, 2015–2025) and a web-scraped portal-listings database
(BPPI; all strata 1–6, 2021–2025), both geocoded to the block.1 To identify the causal effect we
use a shift-share (Bartik) instrument that interacts each block’s predetermined 2014 land-use mix,
fixed before STR penetration and varying within neighborhoods, with city-wide tourism demand
shocks. And, less common for this design, we make the identifying assumption testable: we pair the
shift-share with distance to a pre-existing cultural landmark (Plaza Botero) as an over-identifying
instrument, and we use three independent shifters (international arrivals, online searches, and the
COP/USD exchange rate) so that validity is checked with over-identification tests rather than as-
sumed.
Our main results can be described as follows. The raw elasticity of rents with respect to STR
intensity is about 0.12; it almost entirely vanishes once we compare blocks within the same neighbor-
hood and disappears once STR activity is instrumented. The causal effect on rent per m2 is small and
statistically indistinguishable from zero in both records, holds when total rent replaces rent per m2,
and is robust across all three shifters; the over-identification tests do not reject validity. This null
is informative rather than merely imprecise: the weak-instrument-robust (Anderson–Rubin) 95%
confidence set for the rent elasticity is [−0.14, 0.14] in the broad-coverage record and [−0.24, 0.01] in
the high-stratum record. Both contain zero and rule out a large positive price premium, so the data
set aside an economically meaningful effect rather than merely failing to detect one. The reading
1We examine spillovers to neighboring blocks explicitly in Section 5.5.
The neighborhood fixed effects do not
control for such spillovers; they difference out any component operating at the neighborhood scale, so we estimate the
spillover directly with a spatial specification. Those (preliminary) results do not overturn the main findings.
2

---

## Página 5

is that the strong observed association is spatial sorting, not displacement: STR settles in blocks
whose rents were already high, and exerts no measurable causal pressure on them. On supply the
evidence is mixed: co-movement dominates over displacement in the broad-coverage record, while a
valid over-identified specification in the high-stratum record points to a bounded contraction that
we treat as suggestive rather than conclusive, because the outcome is a count of published listings
rather than the available housing stock. The policy implication is direct: attributing the recent rise
in Medellín’s rents specifically to short-term rentals finds no empirical support in these data.
These estimates sit at the low end of a literature that finds effects ranging from small in the
United States to moderate in Barcelona; Section 1.1 reviews it in detail. Relative to this body
of work we make three contributions. First, causal evidence for an intermediate Latin American
city, a setting absent from the causal literature, where the closest local work is descriptive; our
estimates lie at or below the low end of the international range. Second, a credible and testable
causal design: because we pair the shift-share with an independent-family landmark instrument, the
exclusion restriction becomes a hypothesis we can test rather than assume; the contribution is the
credibility of the answer in this setting, not a refinement of shift-share methods. Third, a two-source,
block-level design that separates a divergence of coverage from one of measurement, together with
a transparent diagnosis of why listing counts are an inadequate proxy for effective supply, itself a
contribution to how this question can and cannot be answered with platform data.
The rest of the paper is organized as follows.
Section 2 provides institutional background;
Section 3 the data; Section 4 the empirical strategy; Section 5 the results; Section 6 discusses
mechanisms and interpretation; and Section 7 concludes.
1.1
Related literature
This paper connects to four strands of research: the reduced-form estimation of short-term rental
(STR) effects on housing prices and rents; the evaluation of STR regulation; the welfare analysis of
home-sharing; and the econometrics of shift-share identification on which our design rests. We close
by placing the study in the Latin American and Colombian context.
STR and housing prices and rents.
A first, now sizable, literature estimates the effect of STR
activity on residential prices and rents, typically finding effects that range from small to moderate.
For the United States, Barron et al. (2021) exploit nationwide zip-code-level variation and instrument
STR penetration with an interaction between a location’s touristic appeal and Airbnb’s aggregate
diffusion, estimating that a 1% increase in listings raises rents by about 0.018% and house prices
somewhat more. Horn and Merante (2017) find a small positive effect on asking rents in Boston, and
Koster et al. (2021) exploit the staggered adoption of home-sharing ordinances across Los Angeles
County to identify effects on prices and rents of around 2%; Chen et al. (2022) exploit an Airbnb
policy capping the number of properties a single host may operate in a city as a quasi-experiment,
and find that curtailing home-sharing lowered long-term rents and house values by about 3%. In
Europe, García-López et al. (2020) document substantially larger effects for Barcelona, concentrated
3

---

## Página 6

in the most exposed and central neighborhoods, while Duso et al. (2024) find small positive effects
on asking rents in Berlin. The recurring pattern in this literature, a strong raw correlation that
shrinks sharply once fine geography and plausibly exogenous variation are used, is the empirical
regularity our design is built to confront; our estimates lie at the low end of this range and, for the
causal margin, are statistically indistinguishable from zero.
Regulation and enforcement.
A second strand evaluates the effects of regulating or banning
STR, with the recurring lesson that what a city can observe and enforce, more than the nominal
rule, determines outcomes (Gyódi et al., 2025; Garz and Schneider, 2023; Jin et al., 2024). We relate
to this literature for an empirical point that bears on our measurement argument, that separating
genuine displacement from turnover or coverage change requires observability the current data lack,
which is what motivates the caution in Section 6.2.
Welfare and sorting.
A third strand moves beyond reduced-form price effects to quantities and
sorting. Most relevant to us, Almagro and Domínguez-Iino (2025), using Amsterdam data, show that
tourist demand reshapes not only rents but the endogenous amenity mix and the spatial sorting of
residents—precisely the quantity-and-sorting margin that our listing-count data measure with most
error, and that motivates the caution in Section 6.2.
Shift-share identification.
Our identification rests on a shift-share (Bartik) instrument (Bartik,
1991), an established method that we apply rather than extend. We follow the modern econometric
literature that formalizes when such instruments are valid: Goldsmith-Pinkham et al. (2020) show
that a shift-share estimator can be read as a weighted combination of just-identified estimators,
one per exposure share, so that identification can rest on the exogeneity of the predetermined
shares—the interpretation closest to our design, in which the 2014 land-use mix is the exposure;
Borusyak et al. (2022) and Adaõ et al. (2019) develop the complementary shocks-based route and
the corresponding inference, which informs our use of three independent aggregate shifters and our
emphasis on their convergence. We adopt the diagnostics recommended by this literature. Because
a single shift-share leaves the exclusion restriction untestable, we pair the land-use-mix instrument
with an independent-family landmark instrument (distance to Plaza Botero) so that exclusion can
be subjected to an over-identification test rather than assumed, a design choice made in the interest
of credibility, not a refinement of the method.
Latin American context and the determinants of rents.
Causal evidence on the impact
of STR use is concentrated in the United States and Europe; intermediate Latin American cities
are under-represented. For Colombia, Galvis-Aponte et al. (2025) document disparities in urban
rental prices across cities, including Medellín, and Heredia Barbosa and Cifuentes Vásquez (2024)
provide a descriptive, cross-sectional hedonic analysis for Colombian cities; neither studies STR
causally. More broadly, the rise in rents that motivates the policy debate is, in the urban literature,
attributed to structural forces our design does not estimate: the elasticity of housing supply and the
4

---

## Página 7

geographic and regulatory constraints that shape it (Saiz, 2010), alongside migration and household
formation. We are careful, throughout, to treat these as plausible determinants rather than estimated
effects. Finally, a largely qualitative strand in urban studies frames STR through a “rent gap” and
touristification lens (Wachsmuth and Weisler, 2018); our contribution is complementary, providing
the causal price-and-quantity estimates that this literature generally does not.
2
Institutional background
From a city of owners to a city of renters.
Over a single decade Medellín’s tenure structure
shifted sharply: between 2015 and 2024 owner-occupancy fell from 60.1% to 47.2% of households
while renting rose from 35.9% to 45%, leaving the rental market almost as large as the owner market
(see figure 1).2 Dwellings are classified into six socioeconomic strata (estratos 1–6) assigned at the
block level, a classification that structures the market and that we use as a control and a dimension
of heterogeneity; renting is the majority tenure in popular comunas such as La Candelaria, Manrique
and Guayabal, and the minority, but far more expensive, tenure in El Poblado and Laureles. Rents
rose faster than national inflation over the period and have exceeded the national rate consistently
since 2023, placing Medellín among the most expensive rental markets in the country; listing-based
prices for strata 4–6 show a break toward faster growth from 2022, led by El Poblado, Laureles and
Envigado. Central to our empirical approach is a second institutional fact: there is no comprehensive
administrative registry of long-term rental contracts. The market is observed almost entirely through
listings posted by owners and agencies, which is why we assemble two independent listing sources
and why, as Section 6.2 explains, the supply margin is intrinsically harder to measure than the price
margin.
Demand pressures.
Several forces push households toward the rental market simultaneously,
which in turn increases the demand for rental housing and increases prices. These forces are: a
demographic transition toward smaller households (average household size fell from just above four
persons in 2016 to about three and a half by 2024, with declines in every stratum)3, tighter conditions
for buying (the 2023 interest-rate shock4, labor informality), and Medellín’s growing insertion into
international mobility circuits. The last is the one closest to this paper. Medellín received 1.2 million
foreign tourists through the José María Córdova airport in 2025, a historical record (+12.4% year-
on-year).5 The policy debate, however, hinges on which visitors compete for long-term residential
housing. Conventional short-stay tourists, where short-term is classified as stays under 30 days and
have an average stay of around five nights, are largely absorbed by hotel infrastructure, hotels are
2The information in this section is taken from the Quality of Life Survey (Encuesta de Calidad de Vida) for
Medellín, Administrative National Department of Statistics (DANE), Medellín’s cadastre, Migración Colombia, and
the databases we describe below.
3DANE, Encuesta de Calidad de Vida (ECV), 2015–2024, Medellín/AMVA; also Medellín Cómo Vamos, Informe
de vivienda (MCV, 2025)
4Superfinanciera, via datos.gov.co
5El
Colombiano
(2026),
“Récord
histórico
rompe
Medellín
en
turismo”
—
https://www.elcolombiano.com/medellin/record-historico-rompe-medellin-en-turismo-BA33331330.
5

---

## Página 8

Figure 1: Housing tenure in Medellín, 2015–2024
under 10% of registered providers but hold 67% of rooms, at 69% occupancy in 2024.6 The segment
that overlaps with the long-term market (stays of 30 or more days) is that of digital nomads and
remote workers, whose stays average 180–200 days and who number roughly 8,000 per month,
seeking furnished apartments and monthly rentals in the same central and well-connected zones (El
Poblado, Laureles, Provenza, the extended center) as resident households. STR activity has grown
significantly in recent years, tourism dwellings registered in the National Tourism Registry (RNT)
in Medellín have grown 123% between 2022 and 2025. This is a measure of the number of dwellings
registered, not necessarily of the total number of actual dwellings.7 For our purposes, the salient
fact is spatial: STR activity concentrates in exactly the central, mixed-use, amenity-rich blocks that
already command the highest rents, the concentration that generates the identification problem,
since this activity clusters where rents were already high and rising.
An inelastic supply.
The adjustment to these demand pressures falls disproportionately on rents
because supply responds slowly.
The narrow geography of the Aburrá valley, the regulation of
non-mitigable high-risk zones, and land scarcity limit horizontal expansion; and housing-production
capacity has contracted markedly. Housing permits per 100,000 inhabitants fell from 121 in 2015 to
6Portafolio
(2025),
“Medellín
subió
su
turismo
23%
en
2024:
la
vivienda
turística
y
los
retos
de
2025” — https://www.portafolio.co/economia/regiones/medellin-subio-su-turismo-23-en-2024-la-vivienda-turistica-y-
los-retos-de-2025-628363
7Viceministry of Tourism, National Tourism Registry, https://portucolombia.mincit.gov.co/tematicas/registro-
nacional-de-turismo-rnt-1
6

---

## Página 9

64 in 2024 in Medellín (−47%) and from about 144 to 65 in the metropolitan area (−55%), even
as household formation rose.8 New construction is skewed toward non-social-housing (No VIS) and
larger units, precisely as households shrink, so that rental, the more flexible margin, absorbs the
pressure. These are structural determinants of rents that our design does not estimate; we set them
out here so that the causal question this paper does answer, the marginal effect of short-term rentals,
is understood against the backdrop of the forces that plausibly dominate the level and trend of rents.
Land-use regulation and the POT.
Land use in Medellín is governed by the Land Use Plan
(Plan de Ordenamiento Territorial, POT), adopted as Acuerdo 48 of 2014, which assigns each block
a land-use category, residential, commercial, mixed, at a sub-neighborhood scale. Two properties
make it central to our identification. It is predetermined: the 2014 classification was fixed before
STR reached economic relevance, so it cannot be a response to the STR activity. And it varies
within neighborhoods, which is what allows the land-use-mix exposure in our shift-share instrument
to survive neighborhood fixed effects (Section 4). The POT is now in its medium-term revision
(2025–2026), a process that for the first time contemplates specific rules for short-term/tourist
accommodation. This is the concrete policy backdrop: any restriction adopted on the premise that
short-term rentals drive up rents or crowd out long-term supply should rest on causal evidence about
whether they do, evidence the revision has so far lacked, and that this paper provides.
3
Data and variable construction
We build an annual panel at the level of the manzana (DANE cadastral block), the finest geo-
graphic unit in the census, for urban Medellín and, in some specifications, the wider Aburrá Valley
metropolitan area. The panel combines a block-level measure of STR activity with two independent
records of long-term rental prices and quantities, together with the ingredients of the identifica-
tion strategy (a predetermined land-use-mix exposure and city-wide tourism-demand series). The
two rental records are proprietary and were licensed from commercial providers under confidential-
ity terms; to preserve their anonymity we refer to them by the acronyms used in our companion
descriptive brief, BAE4-6 (a field-verified street-listing record covering strata 4–6, 2015–2025) and
BPPI (a web-scraped real-estate-portal record covering all strata, 2021–2025).
3.1
Treatment: short-term rental intensity
STR activity is measured from a block-level dataset of active Airbnb listings. For each block-year
we take the average number of active listings; blocks with no STR presence are assigned zero. We
normalize by the housing stock (dwellings per block, 2018 Census) and take logs:
STRit = 100 × listingsit
dwellingsi
,
xit = ln
 1 + STRit

(1)
8Authors’ calculations based on DANE housing construction license data (VIS/No VIS series by municipality),
interpolated and extrapolated to build a consolidated AMVA series, as DANE does not publish one directly; 2025
figures are demographic projections
7

---

## Página 10

The ln(1 + ·) transformation accommodates the large mass of zero-listing blocks and lets the co-
efficient be read as an elasticity. Airbnb listings are the most complete available proxy for STR
activity.
3.2
Rental prices and quantities
The two records are independent samples of the same market with complementary coverage, which is
central to our design. BAE4-6 is compiled from field visits in which staff record rental notices posted
in windows and confirm each price by telephone; it is accurate but narrow, concentrated in the formal
high-stratum segment (strata 4–6) and spanning 2015–2025. BPPI is web-scraped from several real-
estate portals; it is broader, all strata, 1–6, but noisier, and covers the shorter 2021–2025 window. In
both records, addresses are geocoded (Google Maps API for BAE4-6; latitude–longitude for BPPI)
and assigned to blocks through a spatial join. At the individual-listing level we compute the price
per square meter as the monthly rent divided by floor (or built) area; for BPPI we winsorize the
price per m2 at the 1st and 99th percentiles within neighborhood before aggregating, to remove local
outliers without collapsing cross-area variation.9 We then collapse to the block level by averaging
the price per m2 across listings, and record the count of geocoded listings in each block.
3.3
Long-term rental supply
For supply we use two block-level measures. The relative measure is listings per 100 dwellings; the
absolute measure is the log count of listings, entered with a control for the log number of dwellings,
which avoids sharing a denominator with the treatment. Listings are counted separately in each
record to avoid duplication. Both measures are counts of posted listings rather than the stock of
housing effectively available for long-term rental, a gap we discuss in Section 6.2; it is the reason the
supply margin is measured with more error than the price margin.
A convention specific to this margin: because the absence of a listing is informative — the
record observed no long-term rental in that block-year, rather than a missing value — both supply
measures, and the supply regressions, are defined over the full universe of urban Medellín blocks, with
unobserved block-years coded zero. One implication is that for the shorter-coverage record (BPPI,
2021–2025), block-years before 2021 enter as zeros, so BPPI’s supply is described and estimated over
the full 2015–2025 panel rather than over its coverage window.
3.4
Identification inputs: land-use mix, tourism shifters and controls
The cross-sectional exposure mi is each block’s land-use-mixture level under the 2014 POT, an
ordinal index taking the values 0 (unclassified), 1 (low), 2 (medium), and 3 (high). It condenses
the POT’s four official mixture categories—low mixture of residential predominance, medium mix-
ture of neighborhood support, high economic mixture in transition, and high mixture of economic
9Winsorization trims observations below the 1st and above the 99th percentile. BAE4-6 requires no such trimming:
its price-confirmation step already yields a plausible range.
8

---

## Página 11

predominance—into three intensity levels, merging the two high-mixture categories into “high”;
blocks the POT does not classify take the value 0.10
It is predetermined with respect to STR,
time-invariant over the sample, and varies within neighborhoods, so it survives neighborhood fixed
effects.
3.5
Descriptive statistics
Tables 1–4 summarize the two samples. STR activity is highly concentrated: the median block has
few or no listings, while a handful of central mixed-use blocks concentrate many. Rents per m2 are
higher and more dispersed in BPPI, consistent with its broader socioeconomic coverage, and the two
records overlap on a common set of block-years (strata 4–6, 2021–2025) that we exploit throughout
to separate a divergence of coverage from one of measurement.
4
Empirical strategy
4.1
Estimating equation and the identification problem
Our estimating equation is
yit = β xit + w′
itγ + δt + αn(i) + εit,
(2)
where yit is the log outcome (rent per m2 or long-term rental supply) in block i and year t,
xit = ln(1 + STRit) is log STR intensity, wit are hedonic controls, and δt and αn(i) are year and
neighborhood fixed effects; standard errors are clustered by neighborhood. Section 5.1 reports pro-
gressively saturated versions of (2).
Because αn(i) confines identification to within-neighborhood variation, β is a within-neighborhood
effect: any spillover of STR onto nearby blocks that operates at the neighborhood scale is differenced
out by the fixed effect rather than estimated. We assess the magnitude of such spillovers directly in
Section 5.5.
Fixed-effects OLS does not identify β as a causal effect, because xit is correlated with the
within-neighborhood, over-time component of εit through three channels. First and foremost, spatial
sorting: hosts list where short-term tourist demand is high, which coincides with blocks that are
becoming more attractive, such as a corridor that turns fashionable, or an improvement in perceived
safety, and that push up long-term rents for reasons unrelated to STR. Neighborhood fixed effects
absorb the time-invariant part of this local appeal but not the block-specific, time-varying part,
which is exactly the variation the estimator uses. Second, reverse causality: rents and STR are
jointly determined, since the level and trajectory of long-term rents shape the relative profitability
of short- versus long-term letting, this concern is most acute in the supply equation, where the
10Municipality of Medellín, Plan de Ordenamiento Territorial, Acuerdo 48 de 2014. The two high-mixture categories
are combined because both denote economically dominant mixed use; the index enters the instrument linearly, as an
intensity ranking.
9

---

## Página 12

listing decision responds mechanically to relative prices. Third, measurement error: STR intensity
is built from listing counts (subject to duplicate, inactive, seasonal and mis-geocoded listings) over
a single-year census denominator, which attenuates β toward zero if classical and biases it in an
undetermined direction if it is correlated with database coverage.
All three imply Cov(xit, εit) ̸= 0, and the sorting channel in particular biases OLS upward,
consistent with the descriptive collapse of the raw elasticity documented in Section 5.1. We isolate
the exogenous variation in STR intensity with a shift-share instrument, and we make the identi-
fying assumption testable by pairing it with an independent-family landmark instrument. A valid
instrument zit must be relevant (Cov(zit, xit) ̸= 0, checked with the cluster-robust Kleibergen–Paap
first-stage F) and satisfy the exclusion restriction (Cov(zit, εit) = 0, which a single instrument can-
not test but an over-identified model can, through the Hansen J statistic). Two-stage least squares
uses only the instrument-induced variation in xit to estimate β.
4.2
Shift-share instrument
The main instrument follows the shift-share (or Bartik) logic, combining a predetermined cross-
sectional measure of where STR activity tends to locate (the share, or exposure) with an aggregate
time shock to tourism demand (the shift). The cross-sectional component is the ordinal land-use-
mixture level mi ∈{0, 1, 2, 3} assigned to each block by the 2014 Land Use Plan (POT), described
in Section 3. It is predetermined (fixed in 2014, before STR reached economic relevance, so not
a response to STR activity), time-invariant over the sample, and it varies at a sub-neighborhood
scale, which is the critical property: it allows the instrument to survive the neighborhood fixed
effects in (2). The economic rationale behind using this variable is that higher-mix blocks, where
residential, commercial and service uses coexist, are more attractive to short-term guests and absorb
proportionally more STR activity when tourist demand rises.
The time component is a shock to short-term accommodation demand common to the whole city.
We use three independent shifters to verify the result does not depend on any one in particular: inter-
national arrivals through Medellín’s airport, the Google Trends search index for “Medellín Airbnb,”
and the nominal COP/USD exchange rate. All three are city-level aggregates with no block-specific
information; absent fixed effects they would be collinear with year effects, so all identifying variation
comes from their interaction with predetermined exposure. The instrument is zit = mi × St, where
mi is the land-use mix of block i and St the aggregate shifter in year t. Identification compares two
blocks in the same neighborhood that differ in predetermined mix as the common tourism shock
evolves: the higher-mix block mechanically attracts more STR activity when tourism rises, and we
ask whether its rent moves differentially. Because mi is fixed and St is common, the interaction is
not a response to the block’s own rent trajectory, which neutralizes the three channels above.
4.3
Over-identification and validity: distance to Plaza Botero
A single shift-share leaves the exclusion restriction untestable. We therefore add a second, independent-
family instrument, the inverse distance from each block to Plaza Botero, interacted with the arrivals
10

---

## Página 13

shifter, zBotero
it
= At/disti(Botero), which over-identifies the model and turns exclusion into a testable
hypothesis. Plaza Botero is a cultural landmark of the historic centre consolidated in 2004 (prede-
termined with respect to STR) that shifts tourist demand without, in principle, affecting long-term
residential rents through another channel.
The choice of landmark is disciplined by the test itself. We also tried distance to Parque Lleras
and to Comuna 13, and both fail: Parque Lleras is the core of the STR market and of the city’s
nightlife, so proximity captures a direct channel of tourist capitalisation into rents independent of
STR, and Comuna 13 is itself a major destination. Used as over-identification partners, both are
rejected by the Hansen test (with p close to zero) while the coefficient rises, despite a strong first
stage. Being predetermined is thus necessary but not sufficient. Plaza Botero, outside the STR core,
is the only landmark that passes over-identification (Hansen does not reject, p ≈0.75–0.79 for rents
in BPPI; Table 28), which is why we use it only as a partner to the land-use-mix instrument.
One caveat follows from this selection. Because Plaza Botero was retained after Parque Lleras
and Comuna 13 were rejected, the Hansen p-value we report is conditional on that choice and is
not the same object as an over-identification test of an instrument fixed ex ante; a specification
search of this kind can in principle understate the true rejection probability. Two features limit the
concern. First, the rent conclusion does not depend on the landmark: the point estimate is read from
the just-identified land-use-mix instrument (KP F ≈12–13), which does not use Botero, and the
weak-instrument-robust Anderson–Rubin set from that same instrument (final column of Table 21)
is Botero-free as well and delivers the same qualitative conclusion (no positive price premium);
the landmark therefore enters only to render the exclusion restriction testable, not to identify the
effect.
Second, the candidate landmarks were screened on a design property, the excludability
of a predetermined landmark, and not on the outcome, and we report the rejected candidates
transparently rather than only the one that survives.
We assess the two conditions jointly. Relevance is checked with the cluster-robust Kleibergen–
Paap first-stage F (a value around or above 10 indicates the instrument is not weak); exclusion,
in the over-identified models, with the Hansen J test, whose null is the validity of the instruments
(a high p-value is favourable). A credible estimate combines a strong first stage with a Hansen
test that does not reject. We caution that a high Hansen p-value does not make valid a weak first
stage, nor two instruments that share the same bias —which is why combining a shift-share with an
independent landmark, from different families, is more informative than combining two shift-shares
built on the same exposure.
5
Results
We present the evidence in three steps: the descriptive association between STR intensity and the
outcomes and how it collapses under fixed effects (Section 5.1); the first stage of the shift-share
instrument (Section 5.2); and the instrumented causal effects on rents (Section 5.3) and on supply
(Section 5.4).
11

---

## Página 14

5.1
Spatial sorting: descriptive evidence
We first estimate (2) by OLS, progressively saturating the model with year effects and then spatial
fixed effects of increasing granularity (comuna, neighborhood and, at the extreme, block), with hedo-
nic controls and neighborhood-clustered standard errors. The addition of each fixed effect amounts
to increasingly comparing “more comparable" units: with neighborhood effects, β no longer com-
pares an expensive central block with a cheap peripheral one but two blocks in the same neighborhood
that differ in how much STR they host. If the coefficient collapses as geography tightens, the raw
correlation came from where STR locates, not from an effect on rents. Figure 2 shows the two series
growing in parallel; the question is how much of that co-movement survives.
Figure 2: Evolution of STR and rents
Rents.
The pattern is the signature of spatial sorting (Tables 5 and 6). The raw elasticity of rent
per m2 is large and highly significant in both records (0.124 in BAE4-6, 0.125 in BPPI) and collapses
as geography tightens. In the high-stratum record (BAE4-6) it is already indistinguishable from zero
at the neighborhood level and exactly zero with block effects. In the broad-coverage record (BPPI)
a small positive effect (≈1%) survives to the neighborhood level and is extinguished only with block
fixed effects, an order of magnitude below comparable estimates for Barcelona (García-López et al.,
2020). On the common set of block-years present in both records the two agree: the coefficient is
0.005 (BAE4-6) and 0.009 (BPPI), neither is significant (Table 9). The divergence in the full samples
is therefore one of coverage — BPPI observes strata 1–3 that BAE4-6 does not — not of source.
Supply.
For the supply of rental units, the descriptive pattern is markedly asymmetric across
records. In BPPI the association between STR and relative supply is positive and significant in all
12

---

## Página 15

specifications and does not collapse with geography (Tables 11 and 13); in BAE4-6 it collapses to
zero from the neighborhood level onward (Tables 10 and 12). Yet on the common ground the two
again agree on a positive coefficient, significant at 1% (0.138 in BAE4-6, 0.182 in BPPI; Table 15),
robust to hedonic controls (Table 16). As with rents, the divergence reflects coverage rather than
source: the positive association is concentrated in BPPI’s broad segment. These coefficients remain
descriptive; moving to a causal effect requires variation in STR unrelated to the contemporaneous
evolution of the outcome, which the shift-share instrument provides. The positive coefficients, where
both STR listings and long-term rental listings increase together, would go along the same lines as
Xu and Xu (2021), where STR growth stimulates residential renovation and retail investment.
5.2
First stage
Table 19 reports the first stage: the regression of STR intensity, ln(1+Airbnb per 100 dwellings), on
the shift-share instrument, separately for each database and each of the three shifters, with year and
neighborhood fixed effects and the full set of hedonic controls. In every just-identified column the
shift-share enters positive and significant at the 1% level: blocks with a higher predetermined 2014
land-use mix absorb proportionally more STR activity as city-wide tourism demand rises, which is
the mechanism the design relies on. Instrument relevance is adequate: the cluster-robust Kleibergen–
Paap F is around 13 in the broad-coverage record (BPPI: 13.1, 12.9, 12.5 for arrivals, Google Trends
and the exchange rate) and around 10–12 in the high-stratum record (BAE4-6: 11.9, 11.9, 9.8); only
the exchange-rate shifter in BAE4-6 falls marginally below the conventional threshold of 10. The
partial R2 of the excluded instrument is modest but non-trivial (0.008–0.020), as expected for a
single predetermined interaction net of a saturated fixed-effects structure.
Adding the inverse-distance-to-Plaza-Botero instrument (column 4) tells a deliberate story: the
landmark has a weak first stage of its own — its loading is small and statistically insignificant in
both records (0.0011, s.e. 0.0010 in BAE4-6; −0.0003, s.e. 0.0002 in BPPI) — and adding it lowers
the joint KP F to 5.6 (BAE4-6) and 7.1 (BPPI). We therefore do not use Botero to gain precision;
its role is exclusively to over-identify the model so that the exclusion restriction becomes testable
through the Hansen J statistic. The point estimate of the price effect is read from the single-shift-
share columns, where the first stage is strong (KP F ≈12). Because the over-identified specification
has a first stage below the conventional threshold, inference for the rent coefficient there is based on
weak-instrument-robust Anderson–Rubin confidence sets (Section 5.5), which are valid regardless of
instrument strength and, for rents, contain zero while excluding large positive effects (Table 21).
Shift-share diagnostics.
Because identification with a small number of aggregate shifters rests
on the exogeneity of the instrument’s components, we report in Appendix Table 20 the Rotemberg
weights that decompose the combined shift-share into the contribution of each shifter (Goldsmith-
Pinkham et al., 2020), for the two first stages we interpret causally: the rent equation in the
broad-coverage record and the relative-supply equation in the high-stratum record. Three features
are reassuring, and they hold in both equations. First, all weights are positive, that is, no component
13

---

## Página 16

enters with a sign-reversing weight, and identification is carried by international arrivals (ˆα ≈0.55)
and online searches (ˆα ≈0.45), with the exchange rate contributing negligibly (ˆα = 0.002); the
shifter whose exclusion restriction is most open to question, the exchange rate, thus carries essentially
no identifying weight, so neither conclusion is exposed to that assumption. Second, the just-identified
estimate attached to each high-weight shifter is stable within each equation: near zero for rents
(ˆβ = 0.006 for arrivals, 0.008 for searches) and uniformly negative for supply (ˆβ between −0.135
and −0.149).
Third, the displacement signal on supply is therefore not an artifact of a single
instrument. The canonical across-shares decomposition of Goldsmith-Pinkham et al. (2020) does
not apply here, since exposure is a single predetermined land-use-mix index rather than a vector
of many shares; the exercise verifies instead that no single shifter drives identification and that no
component carries a perverse weight.
5.3
The causal effect on rents
Once STR intensity is instrumented, the causal effect on long-term rents is small and, under weak-
instrument-robust inference, statistically indistinguishable from zero in both records (Tables 24
and 25; summarized in Tables 26, 27 and 28). In BPPI, the estimate using land-use mix inter-
acted with arrivals and the full controls is 0.006 (KP F = 13.1); adding Plaza Botero as an over-
identification partner yields 0.002 (s.e. 0.040), with Hansen p = 0.79. In BAE4-6 the point estimate
is small and negative (−0.077 with mix and arrivals, and −0.065, s.e. 0.034, Hansen p = 0.34, in
the over-identified column), marginally significant at the 10% level. Whether this small negative
is distinguishable from zero depends on the instrument set: the weak over-identified specification
(KP F = 5.6) gives an Anderson–Rubin set of [−0.24, 0.01] that includes zero, while the stronger,
Botero-free just-identified instrument (KP F ≈12.5) gives [−0.17, −0.01], which marginally excludes
it (Table 21). What is common across specifications, and what matters for our question, is that the
high-stratum rent effect is at most a small negative and never a positive premium. We therefore
treat it as, at most, weak evidence of a slight decline, and read the robust conclusion in both records
as the absence of any positive price effect.
The result is robust to the shifter. The just-identified estimates with each of the three shift-
shares (Tables 26 and 27) and their over-identified counterparts paired with Botero (Table 28) all
deliver the same near-zero magnitude (in BPPI, 0.002, 0.004 and 0.009, each with Hansen p ≥0.70).
The finding also holds when total rent controlling for size replaces rent per m2 (Tables 31 and 32):
the over-identified estimates are −0.061 (BAE4-6, Hansen p = 0.28) and −0.007 (BPPI, Hansen
p = 0.68), with the same qualitative reading as their per-m2 counterparts, so the conclusion does
not depend on the normalization. In every case, the large, significant coefficients of the uncontrolled
columns disappear once the comparison is made within neighborhoods, exactly the pattern sorting
predicts.
The over-identified price columns rest on a weak first stage (KP F = 7.1 in BPPI, 5.6 in BAE4-6),
because Botero is weak on its own. The reference for the point estimate is therefore the single-shift-
share column (KP F ≈12–13), and the Botero combination is reported chiefly for its exclusion test;
14

---

## Página 17

inference on the rent coefficient is based on the weak-IV-robust Anderson–Rubin sets of Section 5.5,
which contain zero in both records.
IV versus OLS.
The instrumented coefficient is near zero in BPPI and marginally negative in
BAE4-6, in neither of the two estimations is there a positive premium. This has a precise reading in
light of the three channels of Section 4.1: had spatial sorting inflated a positive effect, instrumenting,
which removes that variation, would have driven the coefficient down from OLS toward or below
zero, which is exactly what we observe. No positive causal price effect of STR survives once sorting
is purged.
5.4
The causal effect on supply
The supply evidence is asymmetric across records and must be read carefully (Tables 35–38).
In BAE4-6 the instrument is strong (KP F = 20.2 for relative and 21.1 for absolute supply, and
higher in the just-identified columns), over-identification is valid, and the coefficient is negative
and significant: −0.168 for relative supply (Hansen p = 0.23) and −0.197 for absolute supply
with a dwellings control (Hansen p = 0.76), implying a reduction of the order of 20% in the count
of long-term listings. The negative sign appears only once the within-neighborhood comparison is
imposed, the uncontrolled columns are positive, and it persists across all three shifters (Table 39:
−0.200 arrivals, −0.192 Google Trends, −0.328 exchange rate). It also survives weak-instrument-
robust inference: the Anderson–Rubin sets exclude zero and are entirely negative ([−0.31, −0.06]
relative, [−0.34, −0.08] absolute; Table 21). Of the two measures, absolute supply is cleaner: it
breaks the dwellings denominator shared with the treatment and is the specification whose Hansen
test fails to reject by the widest margin.
In BPPI, by contrast, the instrumented supply coefficients are implausibly large (2.228 relative
and 1.318 absolute in the over-identified column) and the over-identification test is rejected under
all three shifters (Hansen p ≤0.024); correspondingly, the Anderson–Rubin set is empty (Table 21).
These estimates are not interpretable as causal effects, and we draw no conclusion from them.
An important qualification.
The BAE4-6 result is the strongest evidence of displacement the
paper produces, and it should nonetheless be read as suggestive rather than conclusive, for three
reasons. First, it is confined to strata 4–6 and contradicts the positive co-movement in the broad-
coverage record. Second, the sample restrictions that equalize the two records materially weaken
the first stage, so they cannot causally adjudicate between the two. Third, and most important, the
instrumented outcome is a count of published listings rather than the stock of housing available for
long-term rental; as Section 6.2 explains, that gap is a non-classical measurement error capable of
flipping signs and inflating magnitudes, and it is precisely what the disagreement between the two
records displays. On balance the evidence points to co-movement in dynamic blocks rather than to
systematic displacement, with a nuance of possible conversion confined to the formal high-stratum
segment.
15

---

## Página 18

5.5
Robustness and additional evidence
We report the following robustness checks.
Weak-IV-robust inference.
Because the over-identified rent first stage is weak (KP F ≈6 −7),
we report Anderson–Rubin confidence sets, valid regardless of instrument strength (Table 21). For
rent per m2 the 95% AR set is [−0.24, 0.01] in BAE4-6 and [−0.14, 0.14] in BPPI; both contain zero
and exclude large positive premia, so the price null is not an artifact of weak instruments. The
supply channel confirms the asymmetry under the same robust inference: in BAE4-6 the AR sets
exclude zero and are entirely negative ([−0.31, −0.06] relative, [−0.34, −0.08] absolute), whereas in
BPPI the AR set is empty, the weak-IV-robust counterpart of the rejected over-identification test,
which is why the BPPI supply estimates are not interpretable.
Spatial spillovers.
Because the neighborhood fixed effects in (2) compare blocks within the same
neighborhood, they difference out any spillover operating at the neighborhood scale: if STR on one
block raised rents on adjacent blocks in the same neighborhood, that common component would be
absorbed and the coefficient attenuated. To assess this directly rather than assume the fixed effects
handle it, we estimate a spatial (SLX / spatial shift-share) specification that adds neighbors’ STR
intensity, the spatial lag of xit, as a second endogenous regressor, instrumented with the spatial
lag of the shift-share, sweeping the neighbor definition over 250 m, 500 m and 1 km bands, with
Conley spatial-HAC standard errors and, because the second endogenous term weakens the first
stage, weak-instrument-robust Anderson–Rubin confidence sets (Tables 22 and 23; these results are
preliminary). For rents the own coefficient is essentially unchanged by the spatial term and the
neighbors’ coefficient is small and insignificant at every bandwidth in both records; the AR set for
the rent spillover is tight and centered on zero at the 500 m and 1 km bands (BAE4-6 [−0.20, 0.25]
and [−0.10, 0.20]; BPPI [−0.15, 0.20] and [−0.25, 0.20]), excluding any economically meaningful
positive spillover, so the within-neighborhood price null is not masking a neighborhood-scale effect.
For supply the pattern mirrors the main results: in BAE4-6 the own contraction persists with
no detectable neighbor spillover, while in BPPI the supply instruments fail over-identification and
and the AR set collapses (empty at the 1 km bandwidth). Fully capturing capitalization at the
neighborhood scale would require removing the neighborhood fixed effects, which reintroduces the
spatial-sorting bias the design exists to remove; we therefore read this as a robustness check that
bounds the role of spillovers rather than as a separate estimate of them.
6
Mechanisms and interpretation
6.1
Discussion
Reconciling the supply contraction with the price null.
A natural question is why a solid
contraction in high-stratum long-term supply is not accompanied by upward pressure on the price
of the remaining units. In our estimates the answer is one of precision, not of a genuine zero: the
16

---

## Página 19

price first stage in this segment is considerably weaker than the supply first stage (Kleibergen–Paap
F ≈5.6 against F ≈21), so the price coefficient is estimated too imprecisely to detect a moderate
effect. This is precisely why price inference relies on the Anderson–Rubin set, which rules out a
large positive premium but does not exclude economically relevant values (Table 21). We therefore
read the price result in this segment as a weak-identification outcome compatible with a small price
response, rather than as evidence that a supply contraction leaves prices unchanged.
The supply channel deserves monitoring, not alarm.
The only causal signal of a contraction
in long-term supply appears in the high-stratum record. As documented in Section 5.4, that signal
is statistically solid (it survives all three shifters, with strong first stages and a Hansen test that
does not reject) but its scope is narrow: it is confined to strata 4–6 and is contradicted by the
co-movement that dominates in the broad-coverage record. What prevents treating it as conclusive
is not statistical fragility but the coverage of the record and the gap between published listings and
available stock. The implication is monitoring: track long-term supply in the high strata and in
areas of greatest STR penetration, while recognizing that the current evidence does not justify a
general intervention on supply.
Scope.
These conclusions concern the causal effect of STR on rents and long-term supply, at the
margin and over the period studied. They connect to that estimand alone, and not to the many
other dimensions along which short-term rentals interact with urban life, which lie outside our design
and our data. The contribution is to delimit rigorously what can and cannot be causally attributed
to short-term rentals in Medellín’s long-term rental market.
6.2
Why supply is inconclusive: a measurement problem
The most fragile result in the paper is the supply channel, and the most likely cause is not the
absence of an effect but the measurement of the supply variable. What we observe is the count of
long-term rental listings per block, in two records (BAE4-6 and BPPI), not the stock of housing
available for long-term rental. That gap introduces several problems. Counting listings measures
market activity, not availability: a block may record fewer listings because of genuine conversion to
short-term rental, but also because properties were rented quickly, because turnover was lower that
year, or because the record’s coverage changed: in the field-verified record (BAE4-6), for instance,
the information comes from neighborhood walk-throughs recording notices posted in windows, so
a change of route changes coverage. This is a non-classical measurement error that can flip the
sign and inflate the magnitude, exactly the pattern between BPPI (implausible coefficients, +1 to
+2) and BAE4-6 (moderate and negative). We observe neither conversions nor vacancy: the ideal
outcome variable is the net flow of units leaving (or moving into) the long-term market, which a
listing count does not measure. Coverage is selective and the relative measure shares the dwellings
denominator with the treatment, an artifact the absolute specification mitigates.
This limitation is acknowledged in the empirical literature and in policy practice: the most
17

---

## Página 20

credible quasi-experimental studies rely on registry data or zoning discontinuities, precisely because
scraped listing data are inadequate for measuring displacement. Barcelona is illustrative: the clarity
of rules and the allocation of enforcement resources were decisive, more than the regulatory approach
itself (Gyódi et al., 2025); an “Airbnb tax” in Norway had no significant effect on supply or prices,
attributed to weak enforcement (Garz and Schneider, 2023); and in Chicago listings fell most sharply
after a data-sharing agreement with the platform (Jin et al., 2024). Without unit-level administrative
data, and the capacity to enforce, the effect on supply is difficult to measure and to regulate.
7
Conclusions
We analyze more than 15,000 city blocks in Medellín between 2015 and 2025, combining two inde-
pendent records of rental prices with block-level short-term rental (STR) activity, to ask whether
STR penetration has raised long-term rents and reduced long-term supply. The raw positive asso-
ciation between STR intensity and rents does not survive the comparison of blocks within the same
neighborhood, and it disappears once STR is instrumented with a shift-share that isolates variation
driven by city-wide tourism shocks. The causal effect on long-term rents is statistically indistin-
guishable from zero (across both records, alternative measures of STR presence, all three demand
shifters, and whether the outcome is rent per square meter or total rent). The strong observed
correlation is spatial sorting, not displacement.11
On supply the evidence is mixed. The high-stratum record (BAE4-6) shows a bounded, statisti-
cally solid contraction in long-term listings; the broad-coverage record (BPPI) shows the opposite,
and its instruments fail the over-identification test. On the common ground of blocks both records
observe, the two agree on a positive association, which points to coverage rather than source as the
origin of the divergence. We read this as co-movement in dynamic blocks — STR and formal rental
expanding together where a block becomes more attractive — with a nuance of possible conversion
confined to the formal high-stratum segment, and we treat that signal as suggestive rather than
conclusive because the outcome is a count of published listings, not the stock of housing available
for long-term rental.
The rise in Medellín’s rents is therefore not, on this evidence, attributable specifically to short-
term rentals. Rents respond to broader structural forces (residential demand and household forma-
tion, migration, land and construction constraints, financing conditions, and contract indexation)
that this paper does not estimate and that remain hypotheses; what the evidence establishes is
which candidate can be set aside.
The paper’s main limitations stem from data availability. Although we have very good measures
of short-term rental activity, our data on the long-term rental market are partial. Our data set
draws from two sources: online postings, which span all income strata but likely underrepresent
lower-income areas of the city, and a data set compiled from field visits recording rental notices
11The Anderson–Rubin set for the broad-coverage rent equation, approximately [−0.14, 0.14], encompasses the small
elasticities reported in the U.S. literature (Barron, Kung and Proserpio; Horn and Merante; Koster et al.) and excludes
only the larger estimates found for Barcelona.
18

---

## Página 21

posted on windows, which covers exclusively higher-income areas. As a result, our price estimates
represent a city-wide average and may mask heterogeneity in the least-represented segments (strata
1–2). Similarly, our supply outcome measures listings rather than available stock, so it captures a
proxy for the supply of rental housing rather than the supply itself. Additionally, the time window
is too short to capture slow adjustment through new construction, the informal rental market is
not observed, and the analysis predates the pending revision of the Land Use Plan, after which the
market may behave differently.
A restriction on STR justified as a measure to curb rising rents finds no support in this evidence; if
affordability is the concern, the effective levers lie in expanding supply and accommodating demand,
not in restricting an activity whose causal price effect is null. The possible conversion of housing
toward the short-term market warrants monitoring rather than a blanket intervention, and, above
all, better measurement: distinguishing genuine displacement from joint growth would require unit-
level, georeferenced records (a registry of long-term contracts and platform activity) that the city
does not yet have.
References
Adaõ, R., Kolesár, M. and Morales, E. (2019). Shift-share designs: Theory and inference.
Quarterly Journal of Economics, 134 (4), 1949–2010.
Almagro, M. and Domínguez-Iino, T. (2025). Location sorting and endogenous amenities: Ev-
idence from amsterdam. Econometrica, 93 (3), 1031–1071.
Barron, K., Kung, E. and Proserpio, D. (2021). The effect of home-sharing on house prices
and rents: Evidence from Airbnb. Marketing Science, 40 (1), 23–47.
Bartik, T. J. (1991). Who Benefits from State and Local Economic Development Policies? Kala-
mazoo, MI: W.E. Upjohn Institute for Employment Research.
Borusyak, K., Hull, P. and Jaravel, X. (2022). Quasi-experimental shift-share research designs.
Review of Economic Studies, 89 (1), 181–213.
Chen, W., Wei, Z. and Xie, K. (2022). The battle for homes: How does home sharing disrupt
local residential markets? Management Science, 68 (12), 8589–8612.
Duso, T., Michelsen, C., Schaefer, M. and Tran, K. D. (2024). Airbnb and rental markets:
Evidence from Berlin. Regional Science and Urban Economics, 106, 104007.
Estrada García, F. (2025). Arrendamiento de vivienda: ¿es más costoso en medellín que en
bogotá o se cerró la brecha? La Lonja – El Gremio Inmobiliario de Medellín y Antioquia.
Galvis-Aponte, L. A., Ortega-Arrieta, A. I. and Rivera-Zárate, A. M. (2025). Dispari-
dades regionales en los precios de arrendamiento de vivienda urbana en Colombia: una evaluación
empírica. Tech. rep., Banco de la Republica de Colombia.
19

---

## Página 22

García-López, M.-A., Jofre-Monseny, J., Martínez-Mazza, R. and Segú, M. (2020). Do
short-term rental platforms affect housing markets? Evidence from Airbnb in Barcelona. Journal
of Urban Economics, 119, 103278.
Garz, M. and Schneider, A. (2023). Taxation of short-term rentals: Evidence from the introduc-
tion of the “Airbnb tax” in norway. Economics Letters, 226, 111120.
Goldsmith-Pinkham, P., Sorkin, I. and Swift, H. (2020). Bartik instruments: What, when,
why, and how. American Economic Review, 110 (8), 2586–2624.
Gyódi, K., Mazur, J. and Cocola-Gant, A. (2025). Barcelona as a case study for the effective-
ness of short-term rental market regulations. Cities, 162, 105915.
Heredia Barbosa, A. and Cifuentes Vásquez, F. (2024). Factores determinantes del precio
de arriendo de viviendas en ciudades colombianas: un enfoque de modelos hedónicos. Trabajo de
grado, Universidad EAFIT.
Horn, K. and Merante, M. (2017). Is home sharing driving up rents? Evidence from Airbnb in
Boston. Journal of Housing Economics, 38, 14–24.
Jin, G. Z., Wagman, L. and Zhong, M. (2024). The effects of short-term rental regulation:
Insights from Chicago. International Journal of Industrial Organization, 96, 103087.
Koster, H. R. A., van Ommeren, J. and Volkhausen, N. (2021). Short-term rentals and
the housing market: Quasi-experimental evidence from Airbnb in Los Angeles. Journal of Urban
Economics, 124, 103356.
Saiz, A. (2010). The geographic determinants of housing supply. The Quarterly Journal of Eco-
nomics, 125 (3), 1253–1296.
Wachsmuth, D. and Weisler, A. (2018). Airbnb and the rent gap: Gentrification through the
sharing economy. Environment and Planning A, 50 (6), 1147–1170.
Xu, M. and Xu, Y. (2021). What happens when airbnb comes to the neighborhood: The impact of
home-sharing on neighborhood investment. Regional Science and Urban Economics, 88, 103670.
Appendix: replication files
The analysis is implemented in Stata SE. The main do-files are: database construction and progres-
sive OLS (baseline and BPPI); descriptive statistics and comparison of sources; causal identification
(land-use-mix instruments); progressive IV for rents and supply; shift-share with the exchange rate
(TRM); and absolute supply with a dwellings control.
20

---

## Página 23

Appendix: construction of the spatial instruments
The spatial specification in Section 5.5 adds neighbors’ STR intensity to (2) and instruments both
own and neighbors’ intensity. The instruments are built in four steps.
Step 1: spatial weight matrix. Geography is fixed over the sample, so the neighbor structure is
defined once, cross-sectionally, over blocks. For a bandwidth d ∈{250, 500, 1000} meters, block i’s
neighbors are the blocks within d of its centroid, each given equal, row-normalized weight,
wij =



1/ni(d),
0 < dist(i, j) ≤d,
0,
otherwise,
ni(d) = #{ j : 0 < dist(i, j) ≤d },
wii = 0,
where dist(i, j) is the great-circle distance between block centroids. As a robustness variant we also
use k-nearest neighbors.
Step 2: spatial lag.
For any block-level variable vjt, its spatial lag is the neighbor-weighted
average, (Wv)it = P
j wijvjt, in the same year t. The second endogenous regressor is the spatial lag
of own STR intensity, (Wx)it, that is, the average intensity of block i’s neighbors.
Step 3: spatial instruments. We do not construct new instruments by hand; we spatially lag
the existing ones. Let zit = miSt be the shift-share instrument, with mi the predetermined 2014
land-use mix and St a city-wide shifter. Because St is common to all blocks in year t, it factors out
of the neighbor average:
(Wz)it =
X
j
wij mjSt =
 X
j
wijmj

St = (Wm)i St.
The spatial lag of the shift-share is therefore neighbors’ predetermined exposure interacted with
the same aggregate shifter, exactly the shift-share one would build for neighbors’ STR. The same
operation applied to the Plaza Botero instrument yields its spatial counterpart.
Step 4: estimation. The structural equation is
yit = β xit + θ (Wx)it + w′
itγ + δt + αn(i) + εit,
(3)
estimated by 2SLS with the four instruments { miSt, zBotero
i
, (Wm)iSt, (WzBotero)i } for the two
endogenous regressors xit and (Wx)it. Separating θ from β requires that own exposure mi and
neighbors’ exposure (Wm)i not be collinear; because land use is spatially autocorrelated they are
strongly correlated, which weakens the first stage and is why inference relies on weak-instrument-
robust Anderson–Rubin sets. Standard errors are Conley spatial-HAC with a 1 km cutoff.
Results tables
This section gathers the project’s main tables, in the order in which the results are presented. The
values come from the Stata SE estimations.
21

---

## Página 24

Table 1: Descriptive statistics — BAE4-6 sample (urban Medellín, 2015–2025)
N
Mean
Std. dev.
Median
Min.
Max.
Rent/m2 (COP) — relative
5306
21453.24
9314.92
19414.27
4318.18
77205.88
Monthly rent (COP) — absolute
5306
2050524.86
1329731.08
1673214.29
400000.00
25000000
Area (m2)
5306
102.55
55.83
89.00
18.00
653
Bedrooms
5301
2.73
0.93
2.91
0.00
12.50
Parking spaces
5300
0.81
0.59
1.00
0.00
9.00
DANE block stratum (1–6)
5306
4.58
0.93
5.00
1.00
6.00
Active Airbnb listings (mean)
5306
3.26
7.83
1.00
0.00
131.58
Airbnb listings per 100 dwellingsa
5306
7.78
106.60
0.81
0.00
5033.33
Dwellings in the block
5306
156.11
206.77
88.00
1.00
1916.00
Gastronomy establishmentsb
3176
0.01
0.08
0.00
0.00
1.00
Tourism establishmentsb
3176
0.20
0.66
0.00
0.00
8.00
Health services providers
5306
1.61
10.85
0.00
0.00
313.00
a Extreme values reflect a small-denominator effect (blocks with 1–3 census dwellings), not a data error; only 37
obs. (0.03%) exceed 1,000. STR intensity enters as ln(1+·), which compresses these values, and price estimates
are robust to winsorizing or excluding low-dwelling blocks.
b The gastronomy and tourism establishment counts are drawn from the Ministry of Commerce, Industry and
Tourism (MinCIT) and include only establishments with an assigned National Tourism Registry (RNT); they
are available from 2019 onward, which explains the lower N. Because only RNT-registered venues are counted,
the per-block figures reflect tourism-registered establishments rather than the full density of dining or tourism
businesses, and are correspondingly low.
Table 2: Long-term supply — BAE4-6 (urban Medellín, 2015–2025)
N
Mean
Std. dev.
Median
Min.
Max.
Supply: no. of rentals (absolute)
143506
0.13
1.13
0.00
0.00
55.00
Supply: rentals per 100 dwellings
143506
0.25
7.28
0.00
0.00
1700.00
Notes. Supply is described over the full universe of urban Medellín blocks (manzanas with
dwellings > 0), the same sample the supply regressions use; a block-year with no observed
listing is coded zero rather than missing.
BAE4-6 spans 2015–2025.
The relative-supply
maximum reflects a few small-denominator (low-dwelling, commercial) blocks; the supply re-
gressions winsorize the rate at the 99th percentile, so these values do not drive the estimates.
Table 3: Descriptive statistics — BPPI sample (urban Medellín, 2021–2025)
N
Mean
Std. dev.
Median
Min.
Max.
Rent/m2 (COP) — relative
15780
28316.49
11357.40
26111.11
6000.00
114649.68
Monthly rent (COP) — absolute
15780
2794802.32
2663460.69
1989166.67
350000.00
50000000
Area (m2)
15780
98.51
72.18
78.33
15.00
1500
Bedrooms
15724
2.79
1.12
2.83
1.00
23
Bathrooms
15736
1.97
0.97
2.00
1.00
23
Parking spaces
8311
1.28
0.96
1.00
1.00
64
DANE block stratum (1–6)
15779
3.54
1.19
3.00
1.00
6
Active Airbnb listings (mean)
15780
2.73
8.17
0.00
0.00
180
Airbnb listings per 100 dwellingsa
15780
9.28
87.47
0.00
0.00
5033.33
Dwellings in the block
15780
109.98
140.28
75.00
1.00
1916
Gastronomy establishmentsb
15780
0.01
0.09
0.00
0.00
2
Tourism establishmentsb
15780
0.13
0.57
0.00
0.00
11
Health services providers
15780
1.15
11.77
0.00
0.00
546
a Extreme values reflect a small-denominator effect (blocks with 1–3 census dwellings), not a data error; only 37
obs. (0.03%) exceed 1,000. STR intensity enters as ln(1+·), which compresses these values, and price estimates
are robust to winsorizing or excluding low-dwelling blocks.
b The gastronomy and tourism establishment counts are drawn from the Ministry of Commerce, Industry and
Tourism (MinCIT) and include only establishments with an assigned National Tourism Registry (RNT), available
from 2019 onward. Only RNT-registered venues are counted, so the per-block figures reflect tourism-registered
establishments rather than the full density of such businesses.
22

---

## Página 25

Table 4: Long-term supply — BPPI (urban Medellín, 2021–2025)
N
Mean
Std. dev.
Median
Min.
Max.
Supply: no. of rentals (absolute)
143506
0.98
9.96
0.00
0.00
856
Supply: rentals per 100 dwellings
143506
2.90
90.80
0.00
0.00
19400
Notes. Supply is described over the full universe of urban Medellín blocks (manzanas with
dwellings > 0), the same sample the supply regressions use; a block-year with no observed
listing is coded zero rather than missing. Because BPPI covers 2021–2025, block-years before
2021 enter as zeros, so the supply N spans the full 2015–2025 panel rather than BPPI’s cov-
erage window. The relative-supply maximum reflects a few small-denominator (low-dwelling,
commercial) blocks; the supply regressions winsorize the rate at the 99th percentile, so these
values do not drive the estimates.
Table 5: STR and rent per m2 — Medellín 2015–2025 (BAE4-6 database)
OLS
+Year
+Comuna
+Neighborhood
+Hedonic
+Amenities
+Block
ln(1 + Airbnb per 100 dwellings)
0.124∗∗∗
0.026∗∗
-0.004
-0.005
0.003
0.001
0.000
(0.016)
(0.012)
(0.010)
(0.007)
(0.005)
(0.006)
(0.007)
ln(area)
-0.305∗∗∗
-0.288∗∗∗
-0.308∗∗∗
(0.019)
(0.024)
(0.017)
ln(bedrooms)
-0.081∗∗∗
-0.084∗∗∗
-0.046∗∗
(0.022)
(0.028)
(0.019)
ln(parking)
0.066∗∗∗
0.054∗∗∗
0.036∗∗∗
(0.012)
(0.013)
(0.009)
ln(gastronomy)
-0.131
(0.082)
ln(tourism)
0.014
(0.017)
ln(providers)
0.006
(0.009)
Obs.
5019
5019
5019
5001
3940
2388
4085
R²
0.094
0.528
0.600
0.647
0.799
0.767
0.874
Year FE
No
Yes
Yes
Yes
Yes
Yes
Yes
Comuna FE
No
No
Yes
Yes
Neighborhood FE
No
No
No
Yes
Yes
Yes
Block FE
No
No
No
No
Yes
Controls
—
—
—
—
Hedonic
Hedonic + amenities
Hedonic
Standard errors in parentheses
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
23

---

## Página 26

Table 6: STR and rent per m2 — Medellín 2021–2025 (BPPI database)
OLS
+Year
+Comuna
+Neighborhood
+Hedonic
+Amenities
+Block
ln(1 + Airbnb per 100 dwellings)
0.125∗∗∗
0.120∗∗∗
0.030∗∗∗
0.017∗∗∗
0.012∗∗∗
0.010∗∗∗
-0.003
(0.007)
(0.008)
(0.005)
(0.004)
(0.003)
(0.003)
(0.006)
ln(area)
-0.260∗∗∗
-0.260∗∗∗
-0.231∗∗∗
(0.018)
(0.018)
(0.018)
ln(bedrooms)
-0.221∗∗∗
-0.220∗∗∗
-0.136∗∗∗
(0.025)
(0.025)
(0.022)
ln(bathrooms)
0.254∗∗∗
0.254∗∗∗
0.098∗∗∗
(0.024)
(0.024)
(0.022)
ln(parking)
0.181∗∗∗
0.180∗∗∗
0.123∗∗∗
(0.017)
(0.017)
(0.017)
ln(gastronomy)
0.088∗∗∗
(0.030)
ln(tourism)
0.017
(0.012)
ln(providers)
0.006
(0.005)
Obs.
14616
14616
14616
14601
7525
7525
6913
R²
0.151
0.222
0.398
0.479
0.587
0.588
0.811
Year FE
No
Yes
Yes
Yes
Yes
Yes
Yes
Comuna FE
No
No
Yes
Yes
Neighborhood FE
No
No
No
Yes
Yes
Yes
Block FE
No
No
No
No
Yes
Controls
—
—
—
—
Hedonic
Hedonic + amenities
Hedonic
Standard errors in parentheses
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 7: Robustness — rent/m2, BAE4-6
Level
Alt. source
ln(1+list)
Dummy
AMVA
Excl. C14
ln(1 + Airbnb per 100 dwellings)
0.003
0.017∗∗∗
0.003
0.005
(0.005)
(0.004)
(0.005)
(0.006)
ln(1 + Airbnb listings)
0.009∗
(0.006)
Block has ≥1 Airbnb listing
0.018∗
(0.010)
Obs.
3940
15228
3940
3940
3940
3304
R²
0.882
0.401
0.800
0.800
0.799
0.800
Standard errors in parentheses
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
24

---

## Página 27

Table 8: Robustness — rent/m2, BPPI
Level
ln(1+list)
Dummy
Excl. C14
2018–25
No winsor.
Strata 4–6
ln(1 + Airbnb per 100 dwellings)
0.008∗∗
0.011∗∗∗
0.012∗∗∗
0.013∗∗∗
0.010∗∗∗
(0.003)
(0.004)
(0.003)
(0.003)
(0.004)
ln(1 + Airbnb listings)
0.020∗∗∗
(0.004)
Block has ≥1 Airbnb listing
0.018∗∗∗
(0.007)
Obs.
7525
7525
7525
6510
7728
7532
5225
R²
0.845
0.588
0.587
0.495
0.586
0.532
0.631
Standard errors in parentheses
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 9: Same blocks and years, two sources — source vs. coverage
BAE4-6
BPPI
ln(1 + Airbnb per 100 dwellings)
0.005
0.009
(0.010)
(0.008)
Obs.
1343
1343
R²
0.449
0.484
Standard errors in parentheses
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 10: Rentals per 100 dwellings (BAE4-6) — progressive OLS
+Year
+Comuna
+Neighborhood
+Controls
+Block
ln(1+Airbnb per 100 dwellings)
0.072∗∗∗
0.016∗∗
0.002
-0.002
-0.018∗∗∗
(0.013)
(0.008)
(0.006)
(0.005)
(0.003)
Obs.
129800
129800
129800
127083
143506
R²
0.038
0.141
0.367
0.381
0.623
Standard errors in parentheses
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 11: Rentals per 100 dwellings (BPPI) — progressive OLS
+Year
+Comuna
+Neighborhood
+Controls
+Block
ln(1+Airbnb per 100 dwellings)
0.327∗∗∗
0.242∗∗∗
0.247∗∗∗
0.243∗∗∗
0.348∗∗∗
(0.025)
(0.017)
(0.013)
(0.013)
(0.012)
Obs.
129800
129800
129800
127083
143506
R²
0.296
0.341
0.366
0.371
0.436
Standard errors in parentheses
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
25

---

## Página 28

Table 12: Rentals (absolute) controlling for dwellings (BAE4-6) — progressive OLS
OLS
+Year
+Neighborhood
+Dwellings
+Controls
ln(1+Airbnb per 100 dwellings)
0.068∗∗∗
0.070∗∗∗
-0.003
-0.000
-0.005
(0.012)
(0.013)
(0.006)
(0.006)
(0.005)
ln(dwellings in the block)
0.026∗∗∗
0.025∗∗∗
(0.005)
(0.005)
Obs.
127083
127083
127083
127083
127083
R²
0.027
0.032
0.334
0.343
0.356
Standard errors in parentheses
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 13: Rentals (absolute) controlling for dwellings (BPPI) — progressive OLS
OLS
+Year
+Neighborhood
+Dwellings
+Controls
ln(1+Airbnb per 100 dwellings)
0.307∗∗∗
0.269∗∗∗
0.199∗∗∗
0.208∗∗∗
0.202∗∗∗
(0.032)
(0.029)
(0.015)
(0.014)
(0.013)
ln(dwellings in the block)
0.075∗∗∗
0.072∗∗∗
(0.005)
(0.005)
Obs.
127083
127083
127083
127083
127083
R²
0.125
0.270
0.355
0.372
0.375
Standard errors in parentheses
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 14: Relative supply — columns comparable to the rent/m2 regression
Gal. all
Gal. rent
BPPI all
BPPI rent
ln(1+Airbnb per 100 dwellings)
-0.002
0.080∗∗∗
0.213∗∗∗
0.139∗∗∗
(0.005)
(0.011)
(0.011)
(0.012)
Obs.
127083
3940
57765
7532
R²
0.381
0.356
0.455
0.428
Sample
All
Rent sample
All 21–25
Rent sample
Standard errors in parentheses
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 15: Comparison across databases, common sample 2021–2025: rent and relative supply
Rent Gal.
Rent BPPI
Supply Gal.
Supply BPPI
ln(1+Airbnb per 100 dwellings)
0.005
0.011
0.138∗∗∗
0.182∗∗∗
(0.010)
(0.009)
(0.019)
(0.026)
Obs.
1343
1343
1343
1343
R²
0.449
0.483
0.348
0.543
Outcome
Rent/m2
Rent/m2
Supply/100 dw.
Supply/100 dw.
Standard errors in parentheses
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
26

---

## Página 29

Table 16: Comparison across databases with hedonic controls (common sample)
Rent Gal.
Rent BPPI
Supply Gal.
Supply BPPI
ln(1+Airbnb per 100 dwellings)
0.014
0.013
0.121∗∗∗
0.164∗∗∗
(0.009)
(0.010)
(0.020)
(0.026)
Obs.
1037
1159
1037
1159
R²
0.705
0.555
0.472
0.574
Standard errors in parentheses
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 17: Rent-style robustness for relative supply (rent sample)
BPPI base
Excl. C14
AMVA
Strata 4–6
Gal. base
ln(1+Airbnb per 100 dwellings)
0.139∗∗∗
0.129∗∗∗
0.139∗∗∗
0.134∗∗∗
0.080∗∗∗
(0.012)
(0.015)
(0.012)
(0.014)
(0.011)
Obs.
7532
6516
7532
5229
3940
R²
0.428
0.381
0.428
0.416
0.356
Standard errors in parentheses
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 18: Robustness — relative supply
Level Gal.
Level BPPI
Cnt+lnDw Gal.
Cnt+lnDw BPPI
Trim Gal.
Trim BPPI
Cov. Gal.
Cov. BPPI
ln(1+Airbnb per 100 dwellings)
0.000
1.729∗∗∗
-0.005
0.202∗∗∗
-0.005
0.222∗∗∗
-0.002
0.223∗∗∗
(0.011)
(0.097)
(0.005)
(0.013)
(0.005)
(0.014)
(0.005)
(0.012)
ln(dwellings)
0.024∗∗∗
0.075∗∗∗
(0.005)
(0.005)
Obs.
127083
127083
127083
127083
127048
126734
127083
92424
R²
0.341
0.276
0.356
0.375
0.384
0.358
0.381
0.391
Standard errors in parentheses
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
27

---

## Página 30

Table 19: First stage: STR intensity on the shift-share instruments
(1)
(2)
(3)
(4)
mix×Arr
mix×GT
mix×TRM
mix×Arr + Botero
Panel A. BAE4-6 (strata 4–6, 2015–2025)
Mix × arrivals
0.0003∗∗∗
0.0002∗∗∗
(0.0001)
(0.0001)
Mix × Google Trends
0.0004∗∗∗
(0.0001)
Mix × TRM
0.0389∗∗∗
(0.0124)
1/dist Botero × arrivals
0.0011
(0.0010)
Observations
3940
3940
3940
3940
KP F
11.9
11.9
9.8
5.6
Partial R2
0.017
0.020
0.015
0.019
Panel B. BPPI (strata 1–6, 2021–2025)
Mix × arrivals
0.0001∗∗∗
0.0001∗∗∗
(0.0000)
(0.0000)
Mix × Google Trends
0.0002∗∗∗
(0.0000)
Mix × TRM
0.0272∗∗∗
(0.0077)
1/dist Botero × arrivals
-0.0003
(0.0002)
Observations
7492
7492
7492
7492
KP F
13.1
12.9
12.5
7.1
Partial R2
0.008
0.008
0.008
0.009
Notes.
Dependent variable: ln(1 + Airbnb listings per 100 dwellings).
Each column
reports the first stage of the shift-share instrument indicated in the header; columns
(1)–(3) are just-identified (a single instrument), column (4) adds the over-identifying
instrument (inverse distance to Plaza Botero × arrivals). All columns include year and
neighborhood fixed effects and the full set of hedonic controls. Standard errors clustered
by neighborhood in parentheses.
KP F is the cluster-robust Kleibergen–Paap first-
stage F; partial R2 is the within-fixed-effects partial R2 of the excluded instrument(s).
Instruments enter on their native scales (arrivals and TRM in thousands), so coefficient
magnitudes are not comparable across columns.
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
28

---

## Página 31

Table 20: Rotemberg weights: contribution of each shifter to identification
Shifter (component of the shift-share)
Rotemberg weight ˆαk
Just-id. ˆβk
Panel A. Rent per m2, BPPI (strata 1–6)
International arrivals (mi× arrivals)
0.573
0.006
Online searches (mi× Google Trends)
0.425
0.008
Exchange rate (mi× TRM)
0.002
0.013
Sum of weights / negative weights
1.000
0 of 3
P
k ˆαk ˆβk (combined instrument)
0.007
Panel B. Relative supply, BAE4-6 (strata 4–6)
International arrivals (mi× arrivals)
0.551
−0.149
Online searches (mi× Google Trends)
0.447
−0.141
Exchange rate (mi× TRM)
0.002
−0.135
Sum of weights / negative weights
1.000
0 of 3
P
k ˆαk ˆβk (combined instrument)
−0.146
Notes. Rotemberg-weight decomposition of the combined shift-share instrument (sum
of the three shifter interactions) following Goldsmith-Pinkham et al. (2020), for the
two first stages the paper interprets causally: the rent-per-m2 equation in the broad-
coverage record (Panel A) and the relative-supply equation in the high-stratum record
(Panel B). ˆαk is the weight component k receives in the combined instrument (it depends
on the first stage, not on the outcome); ˆβk is the just-identified 2SLS estimate using
component k alone.
Both are computed after partialling out year and neighborhood
fixed effects and the controls (Panel B additionally controls for ln dwellings). All weights
are positive, so no component enters with a sign-reversing weight. P
k ˆαk ˆβk reproduces
the just-identified estimate of the combined instrument.
The canonical across-shares
decomposition of Goldsmith-Pinkham et al. (2020) does not apply, since exposure is a
single predetermined land-use-mix index rather than a vector of many shares; the exercise
instead verifies that no single shifter drives identification.
Table 21: Weak-instrument-robust inference: Anderson–Rubin confidence sets
Outcome
2SLS (over-id)
KP F
AR 95% set (over-id)
AR 95% set (mix only)
Panel A. BAE4-6 (strata 4–6, 2015–2025)
Rent per m2
−0.065
5.6
[−0.24, 0.01]
[−0.17, −0.01]
Total rent
−0.061
5.6
[−0.24, 0.01]
[−0.16, 0.00]
Relative supply
−0.168
20.2
[−0.31, −0.06]
[−0.51, 0.02]
Absolute supply
−0.197
21.1
[−0.34, −0.08]
[−0.57, −0.03]
Panel B. BPPI (strata 1–6, 2021–2025)
Rent per m2
0.002
7.1
[−0.14, 0.14]
[−0.10, 0.10]
Total rent
−0.007
7.1
[−0.16, 0.13]
[−0.11, 0.09]
Relative supply
2.228
20.2
∅
[1.63, 2.84]
Absolute supply
1.318
21.1
∅
[0.91, 1.71]
Notes.
The over-identified columns use land-use-mix × arrivals and inverse distance to
Plaza Botero × arrivals, with year and neighborhood fixed effects, the full control set, and
neighborhood-clustered standard errors; the 2SLS estimate and KP F shown are for that
specification. AR = Anderson–Rubin weak-instrument-robust 95% confidence set, valid re-
gardless of first-stage strength. The final column reports the AR set from the land-use-mix
× arrivals instrument alone (just-identified, hence Botero-free); its first stage is stronger (KP
F ≈12–13 for rents). Because that model is just-identified, no over-identification test applies,
so the empty sets in the over-identified BPPI supply rows do not recur there. An empty over-
identified set arises when the over-identifying restriction is decisively rejected. ∅: empty set;
∞: set censored at the grid boundary.
29

---

## Página 32

Table 22: Spatial spillovers: robustness to the neighbor bandwidth
Neighbor bandwidth
250 m
500 m
1 km
Panel A. BAE4-6 (strata 4–6)
Rent per m2
Own STR β
-0.063
-0.057∗
-0.051∗
( 0.042)
( 0.034)
( 0.031)
Neighbors’ STR θ
0.049
0.049
0.007
( 0.085)
( 0.065)
( 0.044)
KP first-stage F
3.4
2.6
3.1
Hansen p
0.63
0.56
0.71
Observations
3573
3573
3573
Relative supply (long-term listings / 100 dwellings)
Own STR β
-0.228
-0.230∗
-0.200
( 0.153)
( 0.136)
( 0.132)
Neighbors’ STR θ
0.125
0.179
0.080
( 0.163)
( 0.154)
( 0.190)
KP first-stage F
3.4
7.9
5.3
Hansen p
0.66
0.56
0.43
Observations
22462
22462
22462
Panel B. BPPI (all strata)
Rent per m2
Own STR β
-0.022
0.006
0.012
( 0.046)
( 0.043)
( 0.046)
Neighbors’ STR θ
0.043
0.014
0.024
( 0.063)
( 0.058)
( 0.078)
KP first-stage F
3.3
2.8
3.7
Hansen p
0.58
0.43
0.41
Observations
7694
7694
7694
Relative supply (long-term listings / 100 dwellings)
Own STR β
1.297∗∗∗
1.257∗∗
0.580
( 0.485)
( 0.501)
( 0.381)
Neighbors’ STR θ
1.220∗∗
1.287∗∗
2.234∗∗∗
( 0.552)
( 0.570)
( 0.476)
KP first-stage F
3.7
2.2
3.7
Hansen p
0.04
0.02
0.01
Observations
127083
127083
127083
Notes. Each cell is a 2SLS estimate of the own-block STR effect (β)
and the neighbors’ STR spillover (θ) from an SLX / spatial shift-share
specification with barrio and year fixed effects. Neighbors are all blocks
within the stated radius (row-normalized weights). Own and neigh-
bors’ STR are instrumented with the land-use-mix shift-share and the
Plaza Botero over-identifying instrument and their spatial lags. Con-
ley (spatial-HAC) standard errors, fixed 1 km cutoff, in parentheses;
where the spatial estimator did not converge, cluster-robust (barrio)
SEs are reported. ∗, ∗∗, ∗∗∗: significant at 10, 5, 1 pct.
30

---

## Página 33

Table 23: Spatial spillovers: weak-IV-robust (Anderson–Rubin) confidence sets
Neighbor bandwidth
250 m
500 m
1 km
Panel A. BAE4-6 (strata 4–6)
Rent per m2
Own STR β
[−1.00, 0.10]
[−0.60, −0.00]
[−0.50, −0.00]
Neighbors’ STR θ
(−∞, 0.55]
[−0.20, 0.25]
[−0.10, 0.20]
Relative supply
Own STR β
[−1.70, 0.10]
(−∞, 0.20]
[−2.35, 0.20]
Neighbors’ STR θ
[−0.25, 1.70]
[−0.35, 1.85]
[−0.45, 2.30]
Panel B. BPPI (all strata)
Rent per m2
Own STR β
[−0.25, 0.20]
[−0.20, 0.25]
[−0.10, 0.20]
Neighbors’ STR θ
[−0.15, 0.40]
[−0.15, 0.20]
[−0.25, 0.20]
Relative supply
Own STR β
[0.25, ∞)
[1.45, ∞)
∅
Neighbors’ STR θ
[−0.05, 3.05]
(−∞, 0.70]
∅
Notes. 95% weak-instrument-robust Anderson–Rubin projection confidence sets,
robust to weak identification of the other coefficient (subset-AR: the reported set
collects the coefficient values not rejected by the cluster-robust over-identification
test with that value imposed). Grid searched on [-4, 4] in steps of .05; ∅denotes
an empty set (all values rejected, mirroring a rejected Hansen test); ∞denotes a
set censored at the grid boundary. Neighbors’ STR bandwidth in columns.
Table 24: Rent/m2 — progressive IV (BAE4-6)
IV base
+Year
+Neighborhood
+Controls
Over-id
ln(1+Airbnb per 100 dwellings)
0.581∗∗∗
-0.055
-0.034
-0.077∗
-0.065∗
(0.085)
(0.088)
(0.057)
(0.042)
(0.034)
Obs.
5019
5019
5001
3940
3940
KP F
37.477
5.831
8.116
11.866
5.612
Hansen p
0.344
Standard errors in parentheses. Additional instrument in the Over-id column: distance to Plaza Botero × arrivals.
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 25: Rent/m2 — progressive IV (BPPI database)
IV base
+Year
+Neighborhood
+Controls
Over-id
ln(1+Airbnb per 100 dwellings)
0.249∗∗∗
0.147∗∗∗
0.005
0.006
0.002
(0.035)
(0.028)
(0.071)
(0.043)
(0.040)
Obs.
14572
14572
14557
7492
7492
KP F
27.518
24.273
10.659
13.052
7.133
Hansen p
0.790
Standard errors in parentheses. Additional instrument in the Over-id column: distance to Plaza Botero × arrivals.
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
31

---

## Página 34

Table 26: Rent/m2 — three shifters, just-identified (BAE4-6 database)
mixxArr
mixxGT
mixxTRM
ln(1+Airbnb per 100 dwellings)
-0.077∗
-0.070∗
-0.064
(0.042)
(0.041)
(0.055)
Obs.
3940
3940
3940
KP F
11.866
11.864
9.825
Standard errors in parentheses. Each column uses a single instrument, so the model
is just-identified and admits no Hansen test; the over-identified versions are reported
in Table 28.
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 27: Rent/m2 — three shifters, just-identified (BPPI database)
mixxArr
mixxGT
mixxTRM
ln(1+Airbnb per 100 dwellings)
0.006
0.008
0.013
(0.043)
(0.043)
(0.045)
Obs.
7492
7492
7492
KP F
13.052
12.880
12.455
Standard errors in parentheses. Each column uses a single instrument, so the model
is just-identified and admits no Hansen test; the over-identified versions are reported
in Table 28.
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
32

---

## Página 35

Table 28: Over-identification summary: each shift-share paired with Plaza Botero
Rent/m2
Total rent
Rel. supply
Abs. supply
Panel A. BAE4-6 (strata 4–6, 2015–2025)
mix× arr + Botero
-0.065∗
-0.061∗
-0.168∗∗∗
-0.197∗∗∗
(0.034)
(0.034)
(0.050)
(0.050)
KP F
5.6
5.6
20.2
21.1
Hansen p
0.344
0.284
0.233
0.763
mix× Trends + Botero
-0.061∗
-0.057∗
-0.161∗∗∗
-0.190∗∗∗
(0.033)
(0.033)
(0.050)
(0.051)
KP F
5.8
5.8
19.5
20.4
Hansen p
0.395
0.333
0.228
0.844
mix× TRM + Botero
-0.052
-0.046
-0.205∗∗
-0.267∗∗∗
(0.039)
(0.038)
(0.086)
(0.084)
KP F
5.2
5.2
9.2
10.2
Hansen p
0.530
0.497
0.360
0.284
Panel B. BPPI (strata 1–6, 2021–2025)
mix× arr + Botero
0.002
-0.007
2.228∗∗∗
1.318∗∗∗
(0.040)
(0.041)
(0.276)
(0.195)
KP F
7.1
7.1
20.2
21.1
Hansen p
0.790
0.684
0.008
0.024
mix× Trends + Botero
0.004
-0.004
1.932∗∗∗
1.111∗∗∗
(0.040)
(0.042)
(0.244)
(0.173)
KP F
7.0
7.0
19.5
20.4
Hansen p
0.779
0.670
0.000
0.003
mix× TRM + Botero
0.009
0.001
2.145∗∗∗
1.027∗∗∗
(0.043)
(0.045)
(0.377)
(0.250)
KP F
6.8
6.8
9.2
10.2
Hansen p
0.746
0.638
0.003
0.000
Each row is a separate over-identified 2SLS estimation with two instruments: the
indicated shift-share (land-use mix × shifter) and distance to Plaza Botero ×
international arrivals. Having two instruments for one endogenous regressor is what
makes the Hansen test available. All columns include year and neighborhood fixed
effects and the full set of hedonic controls (plus a dwellings control in the absolute-
supply column). Standard errors clustered by neighborhood in parentheses. KP F
= Kleibergen–Paap first-stage F; Hansen p = over-identification test p-value (H0:
valid instruments).
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 29: Rent (level) controlling for size (BAE4-6) — progressive OLS
OLS
+Year
+Neighborhood
+Controls
ln(1+Airbnb per 100 dwellings)
0.178∗∗∗
0.082∗∗∗
-0.002
0.003
(0.026)
(0.023)
(0.009)
(0.005)
Obs.
5019
5019
5001
3940
R²
0.107
0.345
0.601
0.882
Standard errors in parentheses
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
33

---

## Página 36

Table 30: Rent (level) controlling for size (BPPI) — progressive OLS
OLS
+Year
+Neighborhood
+Controls
ln(1+Airbnb per 100 dwellings)
0.259∗∗∗
0.257∗∗∗
0.024∗∗∗
0.009∗∗
(0.014)
(0.015)
(0.006)
(0.004)
Obs.
14572
14572
14557
7492
R²
0.198
0.203
0.531
0.819
Standard errors in parentheses
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 31: Rent (level) controlling for size (BAE4-6) — progressive IV
IV base
+Year
+Neighborhood
+Controls
Over-id
ln(1+Airbnb per 100 dwellings)
0.570∗∗∗
-0.200
-0.109
-0.073∗
-0.061∗
(0.071)
(0.232)
(0.091)
(0.041)
(0.034)
Obs.
5019
5019
5001
3940
3940
KP F
37.477
5.831
8.116
11.866
5.612
Hansen p
0.284
Standard errors in parentheses. Additional instrument: distance to Plaza Botero × arrivals.
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 32: Rent (level) controlling for size (BPPI) — progressive IV
IV base
+Year
+Neighborhood
+Controls
Over-id
ln(1+Airbnb per 100 dwellings)
0.368∗∗∗
0.329∗∗∗
-0.089
-0.001
-0.007
(0.051)
(0.049)
(0.123)
(0.044)
(0.041)
Obs.
14572
14572
14557
7492
7492
KP F
27.518
24.273
10.659
13.052
7.133
Hansen p
0.684
Standard errors in parentheses. Additional instrument: distance to Plaza Botero × arrivals.
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 33: Rent (level) controlling for size (BAE4-6) — three shifters
mixxArr
mixxGT
mixxTRM
ln(1+Airbnb per 100 dwellings)
-0.073∗
-0.066∗
-0.057
(0.041)
(0.040)
(0.052)
Obs.
3940
3940
3940
KP F
11.866
11.864
9.825
Standard errors in parentheses. Just-identified models.
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
34

---

## Página 37

Table 34: Rent (level) controlling for size (BPPI) — three shifters
mixxArr
mixxGT
mixxTRM
ln(1+Airbnb per 100 dwellings)
-0.001
0.002
0.008
(0.044)
(0.045)
(0.047)
Obs.
7492
7492
7492
KP F
13.052
12.880
12.455
Standard errors in parentheses. Just-identified models.
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 35: Rentals per 100 dwellings (BAE4-6) — progressive IV
IV base
+Year
+Neighborhood
+Controls
Over-id
ln(1+Airbnb per 100 dwellings)
0.042∗∗∗
0.130∗∗∗
-0.155∗∗∗
-0.149∗∗∗
-0.168∗∗∗
(0.016)
(0.029)
(0.051)
(0.051)
(0.050)
Obs.
127083
127083
127083
127083
127083
KP F
53.688
34.349
32.347
31.028
20.191
Hansen p
0.233
Cluster standard errors in parentheses. Additional instrument: distance to Plaza Botero × arrivals.
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 36: Rentals per 100 dwellings (BPPI) — progressive IV
IV base
+Year
+Neighborhood
+Controls
Over-id
ln(1+Airbnb per 100 dwellings)
1.858∗∗∗
1.003∗∗∗
2.070∗∗∗
2.061∗∗∗
2.228∗∗∗
(0.178)
(0.110)
(0.276)
(0.280)
(0.276)
Obs.
127083
127083
127083
127083
127083
KP F
53.688
34.349
32.347
31.028
20.191
Hansen p
0.008
Cluster standard errors in parentheses. Additional instrument: distance to Plaza Botero × arrivals.
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 37: Rentals (absolute) controlling for dwellings (BAE4-6) — progressive IV
IV base
+Year
+Neighborhood
+Controls
Over-id
ln(1+Airbnb per 100 dwellings)
0.027∗
0.099∗∗∗
-0.170∗∗∗
-0.200∗∗∗
-0.197∗∗∗
(0.015)
(0.028)
(0.052)
(0.054)
(0.050)
Obs.
127083
127083
127083
127083
127083
KP F
53.688
34.349
32.347
33.513
21.118
Hansen p
0.763
Cluster standard errors in parentheses. Additional instrument: distance to Plaza Botero × arrivals.
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
35

---

## Página 38

Table 38: Rentals (absolute) controlling for dwellings (BPPI) — progressive IV
IV base
+Year
+Neighborhood
+Controls
Over-id
ln(1+Airbnb per 100 dwellings)
1.428∗∗∗
0.706∗∗∗
1.420∗∗∗
1.215∗∗∗
1.318∗∗∗
(0.160)
(0.103)
(0.229)
(0.188)
(0.195)
Obs.
127083
127083
127083
127083
127083
KP F
53.688
34.349
32.347
33.513
21.118
Hansen p
0.024
Cluster standard errors in parentheses. Additional instrument: distance to Plaza Botero × arrivals.
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 39: Rentals (absolute) controlling for dwellings (BAE4-6) — three shifters
mixxArr
mixxGT
mixxTRM
ln(1+Airbnb per 100 dwellings)
-0.200∗∗∗
-0.192∗∗∗
-0.328∗∗
(0.054)
(0.055)
(0.131)
Obs.
127083
127083
127083
KP F
33.513
31.937
13.095
Standard errors in parentheses. Just-identified models.
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
Table 40: Rentals (absolute) controlling for dwellings (BPPI) — three shifters
mixxArr
mixxGT
mixxTRM
ln(1+Airbnb per 100 dwellings)
1.215∗∗∗
0.980∗∗∗
0.331∗∗
(0.188)
(0.159)
(0.138)
Obs.
127083
127083
127083
KP F
33.513
31.937
13.095
Standard errors in parentheses. Just-identified models.
∗p < 0.10, ∗∗p < 0.05, ∗∗∗p < 0.01
36

---
