---
type: Crop
title: Macadamia
description: 'Subtropical evergreen Proteaceae nut tree (Macadamia integrifolia and M. tetraphylla) with P-scavenging cluster roots sensitive to excess phosphorus fertilizers, requiring smooth-shell rootstock compatibility, frequent ground-drop pickup, <=24-hour dehusking, step-down drying to ~1.5% kernel moisture, and strict dog-exclusion safeguards.'
status: draft
sources:
- id: grin-integrifolia
  title: 'USDA ARS GRIN-Global: Macadamia integrifolia Maiden & Betche'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=23036
- id: grin-tetraphylla
  title: 'USDA ARS GRIN-Global: Macadamia tetraphylla L. A. S. Johnson'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=105388
- id: ctahr-c1-485
  title: 'Macadamia: Hawaii''s Dessert Nut (Hamilton, Ito & Chia, UH CTAHR Circular 485)'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/C1-485.pdf
- id: ctahr-res-112
  title: 'Common Problems of Macadamia Nut in Hawaii (Bittenbender & Hirae, UH CTAHR Research Extension Series 112)'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/RES-112.pdf
- id: hue-2009
  title: 'Iron and phosphorus fertilizations and the development of proteoid roots in macadamia (Hue, Plant Soil 318:93-100, 2009)'
  resource: https://www3.ctahr.hawaii.edu/huen/Page1%20from%20Hue-proteoid%20roots-2009.pdf
- id: zhao-2021
  title: 'Leaf Phosphorus Concentration Regulates the Development of Cluster Roots and Exudation of Carboxylates in Macadamia integrifolia (Zhao et al., Frontiers in Plant Science, 2021)'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2020.610591/pdf
- id: ams-grow
  title: 'Australian Macadamia Society: Growing & Processing Macadamias'
  resource: https://australianmacadamias.org/industry/about-growers/growing-processing-macadamias
- id: aspca-macadamia
  title: 'ASPCA Animal Poison Control Alert: Macadamia Nuts Are Toxic to Dogs'
  resource: https://www.aspca.org/news/animal-poison-control-alert-macadamia-nuts-are-toxic-dogs
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: macadamia-species-split
    kind: descriptive
    statement: 'Edible cultivated macadamia comprises smooth-shell Macadamia integrifolia (whorls of 3 leaves, cream flowers, up to ~80% kernel oil / ~4% dry sugar, standard for roasting) and rough-shell Macadamia tetraphylla (whorls of 4 spiny leaves, pink flowers, 67-75% oil / 6-8% dry sugar, less uniform after roasting); grafting smooth-shell scions onto rough-shell rootstocks can cause scion overgrowth and union breakage.'
    applicability:
      conditions: 'Global cultivar and rootstock classification in Proteaceae orchards'
    evidence:
    - source_id: grin-integrifolia
      relation: supports
      locator: 'Accepted taxon Macadamia integrifolia Maiden & Betche (Proteaceae)'
    - source_id: grin-tetraphylla
      relation: supports
      locator: 'Accepted taxon Macadamia tetraphylla L. A. S. Johnson (Proteaceae)'
    - source_id: ctahr-c1-485
      relation: supports
      locator: 'pp. 1-4, botanical leaf-whorl/flower/composition contrast and rough-shell scion overgrowth risk'
    - source_id: ctahr-res-112
      relation: supports
      locator: 'Graft incompatibility ("inverted bottleneck") on rough-shell rootstocks'
  - id: macadamia-climate-soils
    kind: descriptive
    statement: 'Macadamia grows best in frost-free mild subtropical climates (20-25 C optimal in Australian production; mean highs above 90 F reduce Hawaiian yields) with >=60 inches/year rainfall or supplemental irrigation, deep well-drained soil limed above pH 5.5, and dedicated windbreaks.'
    applicability:
      conditions: 'Subtropical frost-free commercial and home-orchard sites (Hawaii and eastern Australia baselines)'
    quantity:
      property: optimum growing temperature range
      min: 20
      max: 25
      unit: '°C'
      basis: 'Australian Macadamia Society optimal growing temperature window'
    evidence:
    - source_id: ams-grow
      relation: supports
      locator: 'Optimal subtropical 20-25 C temperature and wind-protected deep-soil site profile'
    - source_id: ctahr-c1-485
      relation: supports
      locator: 'pp. 5-11, >=60 in rain/irrigation, >90 F heat stress, windbreak need, and liming below pH 5.5'
    - source_id: ctahr-res-112
      relation: supports
      locator: 'p. 12, strong acid-soil aluminum toxicity (>200 ppm Al below pH 5) and windthrow susceptibility'
  - id: macadamia-phosphorus-sensitivity
    kind: recommendation
    statement: 'Avoid applying high-phosphorus fertilizers (such as nursery 10-30-10) on low P-fixing or alkaline/neutral macadamia soils because Proteaceae cluster (proteoid) roots suppress growth and immobilize iron under excess phosphorus, causing new-flush iron chlorosis at leaf P >=0.12% (and suppressing cluster roots and shoot biomass above 0.5-0.8 mg P/g DW in solution culture); conversely, strongly weathered P-fixing acid volcanic soils can still suffer true P lockup requiring tissue-guided calibration.'
    applicability:
      conditions: 'Nursery containers, non-P-fixing soils, and neutral-to-high-pH soils (>6.5) vs P-fixing acid volcanic soils'
    quantity:
      property: field foliar phosphorus excess threshold inducing iron chlorosis
      value: 0.12
      unit: '% dry leaf weight'
      basis: 'CTAHR leaf-tissue threshold where excess P induces iron chlorosis (Fe:P <600 ppm/%)'
    evidence:
    - source_id: ctahr-c1-485
      relation: supports
      locator: 'p. 11, avoid high-P nursery 10-30-10 and excess P fertilizer triggering Fe chlorosis'
    - source_id: ctahr-res-112
      relation: supports
      locator: 'pp. 12, 18, 20, >=0.12% leaf P excess and Fe:P <600 vs weathered acid-soil P deficiency'
    - source_id: hue-2009
      relation: supports
      locator: 'p. 1, P-Fe interactions and ephemeral proteoid root physiology in Macadamia integrifolia'
    - source_id: zhao-2021
      relation: supports
      locator: 'pp. 1-4, cluster roots eliminated >10 uM P; critical leaf P 0.5-0.8 mg P/g DW above which biomass falls'
  - id: macadamia-harvest-drying
    kind: recommendation
    statement: 'Harvest mature macadamia nuts off clear ground every 2-4 weeks (more often during rain), dehusk within 24 hours without storing wet unhusked nuts in sacks or bins, and step-dry nuts from ~30% harvest moisture down to ~1.5% kernel moisture (e.g., 3 days forced air at 100 F or 2 weeks shaded wire trays followed by 125 F finishing).'
    applicability:
      conditions: 'Natural ground-drop harvest, small-farm or commercial processing, and storage stability'
    quantity:
      property: target finished kernel moisture content after step-down drying
      value: 1.5
      unit: '%'
      basis: 'shelf-stable moisture level where kernels shrink cleanly inside shell'
    evidence:
    - source_id: ctahr-c1-485
      relation: supports
      locator: 'pp. 12-13, ground pickup intervals, <=24-hr dehusking, and two-stage 100 F -> 125 F drying to 1.5%'
    - source_id: ctahr-res-112
      relation: supports
      locator: 'pp. 44-45, mold, sprouting, and fermented off-flavor loss from delayed dehusking or wet ground contact'
    - source_id: ams-grow
      relation: supports
      locator: '24-hour dehusking window and gentle drying down to ~1.5% moisture over up to 3 weeks'
  - id: macadamia-dog-toxicity
    kind: recommendation
    statement: 'Exclude dogs from dropped nuts, husking areas, and nut storage because ASPCA Animal Poison Control confirms macadamia nuts are toxic to dogs even in small amounts, causing hind-leg weakness, vomiting, tremors, hyperthermia, and potential pancreatitis for up to 3 days.'
    applicability:
      conditions: 'Home orchards, mixed farms, and processing households with companion dogs'
    evidence:
    - source_id: aspca-macadamia
      relation: supports
      locator: 'ASPCA APCC clinical alert on acute canine hind-limb weakness, tremors, hyperthermia, and pancreatitis'
---

Macadamia (*Macadamia integrifolia* and *M. tetraphylla*) is a long-lived subtropical evergreen tree nut in the family Proteaceae whose high-oil kernels develop inside an extremely hard shell encased in a green fibrous husk.

## Species Split and Graft Compatibility

<a id="macadamia-species-split"></a>
Cultivated macadamias come from two distinct Proteaceae species: smooth-shell ***Macadamia integrifolia*** (leaves predominantly in whorls of three with smooth or sparsely toothed mature margins, creamy-white flowers, up to ~80% kernel oil and ~4% dry sugar) and rough-shell ***Macadamia tetraphylla*** (leaves in whorls of four with prickly margins, pink flowers, 67–75% oil and 6–8% sugar)[^grin-integrifolia][^grin-tetraphylla][^ctahr-c1-485]. Smooth-shell *M. integrifolia* cultivars (such as `'Kau'`, `'Kakea'`, `'Keaau'`, `'Purvis'`, `'Mauka'`, `'Pahala'`, and `'Makai'`) roast evenly without dark caramelization streaks and dominate commercial production[^ctahr-c1-485]. Growers must verify compatible rootstocks because grafting smooth-shell scions onto rough-shell rootstocks frequently causes **scion overgrowth ("inverted bottleneck")** and structural union failure years after planting[^ctahr-c1-485][^ctahr-res-112].

## Climate, Wind, and Soil Constraints

<a id="macadamia-climate-soils"></a>
Macadamias perform best in mild, frost-free subtropics: Australian orchards target **20–25 °C** optimal temperatures, while Hawaii extension notes reduced yields where mean highs exceed **90 °F** and recommends matching elevation-adapted selections (`'Mauka'` for 1,800–2,000 ft uplands vs `'Makai'` at lower elevations)[^ams-grow][^ctahr-c1-485]. Trees demand **>=60 inches** of annual rain or supplemental irrigation, deep well-drained soil, and **windbreaks** because brittle limbs and heavy evergreen canopies suffer severe blowdown[^ctahr-c1-485][^ctahr-res-112]. Acid soils below **pH 5.5** should be limed to avoid toxic soluble aluminum (>200 ppm below pH 5)[^ctahr-c1-485][^ctahr-res-112].

## Proteaceae Cluster-Root Phosphorus Sensitivity

<a id="macadamia-phosphorus-sensitivity"></a>
Like other Proteaceae adapted to ancient P-depleted Australian soils, macadamia forms ephemeral bottle-brush **proteoid (cluster) roots** that exude citrate, malate, and acid phosphatases to mine scarce phosphorus[^hue-2009][^zhao-2021]. In controlled hydroponic studies, cluster-root production collapsed from 33 clusters/plant at 0 µM P to zero above 10 µM P, carboxylate release dropped above **0.5 mg P/g DW** leaf P, and shoot growth peaked at **0.7–0.8 mg P/g DW** (`0.5–0.8 mg/g` critical range) before declining at **50–100 µM P**[^zhao-2021]. In orchard and nursery practice, **avoid high-phosphorus fertilizers (such as 10-30-10)**: excess P on low P-fixing soils or soils above pH 6.5 pushes leaf P to **>=0.12%** (Fe:P ratio <600 ppm/%), suppresses root function, and locks up iron—producing stark yellow-to-white **iron chlorosis** on the youngest flushes while older leaves remain green[^ctahr-c1-485][^ctahr-res-112]. By contrast, strongly P-fixing acid volcanic soils in wet zones can genuinely tie up phosphorus and display top-down terminal dieback, so P additions should follow young-flush foliar testing rather than blanket high-P blends[^ctahr-c1-485][^ctahr-res-112].

## Ground Drop Harvest, 24-Hour Dehusking, and Step-Down Drying

<a id="macadamia-harvest-drying"></a>
Mature nuts drop naturally over several months (Hawaii peak Aug–Jan; Australia Mar–Sept). Keeping the orchard floor weed-free allows pickup every **2–3 weeks (no longer than 4 weeks) in rainy weather**—or up to monthly in dry periods—before nuts sprout, mold, or attract shothole borers and rodents[^ctahr-c1-485][^ctahr-res-112]. **Never store unhusked nuts in bags or boxes for more than one day**: green husks respire intensely, heat up, ferment, and ruin kernel flavor unless **dehusked within 24 hours**[^ctahr-c1-485][^ctahr-res-112][^ams-grow]. Nuts drop near ~30% moisture and require gentle **step-down drying** to **~1.5% kernel moisture**—via shaded wire trays (~2 weeks) or 3 days forced-air at **100 °F** followed by finishing at **125 °F**—so kernels shrink away cleanly from the shell without scorching oils[^ctahr-c1-485][^ams-grow].

## Canine Toxicity Caution

<a id="macadamia-dog-toxicity"></a>
ASPCA Animal Poison Control warns that **macadamia nuts are toxic to dogs** even in small quantities, causing acute hind-limb weakness, vomiting, depression, muscle tremors, hyperthermia, inability to walk, and occasional pancreatitis lasting up to 3 days[^aspca-macadamia]. Fence or exclude companion dogs from under bearing canopies and husking/drying floors, and treat suspected ingestion as a veterinary emergency[^aspca-macadamia].

## Quick Reference

| Aspect | Specification / Key Action |
| --- | --- |
| Material | *Macadamia integrifolia* (smooth-shell; commercial standard, whorls of 3, cream flowers) vs *M. tetraphylla* (rough-shell; whorls of 4, pink flowers, sweeter/lower oil). Use compatible smooth-shell rootstocks to prevent scion overgrowth. |
| Site / Soil / pH | Frost-free subtropical (**20–25 °C** optimal; >=60 in/yr rain or irrigation); deep well-drained soil with **windbreaks**; lime when **pH <5.5** (acid soils <5.0 risk Al toxicity >200 ppm), avoid P-excess above pH 6.5. |
| Planting / Spacing | Grafted clonal cultivars (`'Kau'`, `'Kakea'`, `'Keaau'`, `'Purvis'`, `'Mauka'`, `'Pahala'`, `'Makai'`); **30–35×16–20 ft** or **34×34 ft** permanent (**>=25×25 ft** in wet zones for flower-blight airflow). First appreciable yield ~yr 7; full bearing **yr 10–12**. |
| Care / Fertilizing / Proteoid P | Feed N and K to foliage/crop load, **avoid high-P blends (e.g., 10-30-10)** on nurseries or low P-fixing/high-pH soils; hold P fertilizer immediately if **iron chlorosis** appears (leaf P >=0.12%). |
| Diagnostics / Investigate | **Youngest flush leaves yellow/white, older leaves green** = Fe chlorosis from excess P or pH >6.5; **older leaves interveinal yellowing (<0.065% Mg)** = Mg deficiency; **scion swelling overhanging rootstock** = rough-shell graft incompatibility; **dark wood/dead branch at crotch** = *Kretzschmaria* root/trunk rot. |
| Harvest & Postharvest | Clear orchard floor; gather dropped nuts every **2–3 wk in rain** (<=1 mo dry); **dehusk within 24 hours** (never hold in bags/bins); **step-down dry** (tray-air ~2 wk or **100 °F × 3 days**, then **125 °F**) down to **~1.5% kernel moisture**. |
| Safety / Canine Toxicity | **Toxic to dogs** (ASPCA APCC verified): small amounts cause hind-leg weakness, vomiting, tremors, hyperthermia, and pancreatitis. Exclude dogs from orchards and drying trays. |
| Sources / Gaps | Verified corpus relies on UH CTAHR Hawaiian bulletins, Australian Macadamia Society, ASPCA, GRIN, and Frontiers Proteaceae research; mainland California/Florida frost protection micro-schedules and automated cracking parameters are lighter. See [Macadamia Research Sources](../sources/macadamia-research.md). |

## Procedures

- [Establishing Macadamia Orchards with Proteaceae Low-Phosphorus Management](../procedures/establish-macadamia.md)
- [Ground-Drop Harvest, 24-Hour Dehusking, Step-Down Drying, and Nutrient Diagnostics in Macadamia](../procedures/harvest-macadamia.md)

[^grin-integrifolia]: [USDA ARS GRIN-Global: Macadamia integrifolia Maiden & Betche](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=23036)
[^grin-tetraphylla]: [USDA ARS GRIN-Global: Macadamia tetraphylla L. A. S. Johnson](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=105388)
[^ctahr-c1-485]: [Macadamia: Hawaii's Dessert Nut (Hamilton, Ito & Chia, UH CTAHR Circular 485)](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/C1-485.pdf)
[^ctahr-res-112]: [Common Problems of Macadamia Nut in Hawaii (Bittenbender & Hirae, UH CTAHR Research Extension Series 112)](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/RES-112.pdf)
[^hue-2009]: [Iron and phosphorus fertilizations and the development of proteoid roots in macadamia (Hue, Plant Soil 318:93-100, 2009)](https://www3.ctahr.hawaii.edu/huen/Page1%20from%20Hue-proteoid%20roots-2009.pdf)
[^zhao-2021]: [Leaf Phosphorus Concentration Regulates the Development of Cluster Roots and Exudation of Carboxylates in Macadamia integrifolia (Zhao et al., Frontiers in Plant Science, 2021)](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2020.610591/pdf)
[^ams-grow]: [Australian Macadamia Society: Growing & Processing Macadamias](https://australianmacadamias.org/industry/about-growers/growing-processing-macadamias)
[^aspca-macadamia]: [ASPCA Animal Poison Control Alert: Macadamia Nuts Are Toxic to Dogs](https://www.aspca.org/news/animal-poison-control-alert-macadamia-nuts-are-toxic-dogs)
