---
type: Procedure
title: Establishing a Pistachio Orchard
description: 'Step-by-step establishment procedure for pistachio (Pistacia vera): pre-plant Verticillium and drainage screening, rootstock trade-offs, male-female chill pairing and spacing, and early orchard training.'
status: draft
sources:
- id: uc-cultivars
  title: 'Pistachio Cultivars (UC ANR / UCCE)'
  resource: https://ucanr.edu/sites/default/files/2011-02/73687.pdf
- id: ucce-chill-2021
  title: 'Winter Chilling of Pistachio: Consequences of Low Chill and Implementation of Online Chill Calculators (UCCE Tulare/Kings, Nov 2021)'
  resource: https://www.ccfruitandnuts.ucanr.edu/sites/default/files/2021-11/Dispatches_from_the_Orchard91473.pdf
- id: uc-rootstocks
  title: 'Pistachio Rootstocks (Ferguson et al., UC ANR)'
  resource: https://ucanr.edu/sites/default/files/2011-02/73688.pdf
- id: uc-orchard-design
  title: 'Design of Efficient Pistachio Orchards (Kallsen & Fanucchi, UCCE)'
  resource: https://ucanr.edu/sites/default/files/2017-11/274436.pdf
- id: uc-soilborne
  title: 'Soilborne Diseases of Pistachio (Trouillas et al., UC ANR 2023)'
  resource: https://ucanr.edu/sites/default/files/2023-02/380867.pdf
- id: uc-crop-profile
  title: Crop Profile for Pistachios in California (UC Davis / USDA Pest Management Center)
  resource: https://fruitsandnuts.ucdavis.edu/sites/g/files/dgvnsk12441/files/391-498.pdf
- id: ucipm-verticillium
  title: 'UC IPM Pest Management Guidelines: Verticillium Wilt on Pistachio'
  resource: https://ipm.ucanr.edu/agriculture/pistachio/verticillium-wilt/
- id: ucipm-phytophthora
  title: 'UC IPM Pest Management Guidelines: Phytophthora Root and Crown Rot on Pistachio'
  resource: https://ipm.ucanr.edu/agriculture/pistachio/phytophthora-root-and-crown-rot/
- id: ucipm-postharvest
  title: 'UC IPM Year-Round IPM Program: Pistachio Postharvest'
  resource: https://ipm.ucanr.edu/agriculture/pistachio/postharvest/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: est-pist-soil-test
    kind: recommendation
    statement: 'Sample orchard soil prior to planting and avoid or remediate blocks assaying >=3 microsclerotia/g soil of Verticillium dahliae as well as sites recently cropped to cotton, tomato, pepper, potato, or melon, while confirming deep drainage for sandy loam soils.'
    applicability:
      conditions: 'Pre-plant site assessment on irrigated agricultural parcels'
    quantity:
      property: pre-plant Verticillium dahliae high-risk inoculum density
      value: 3
      unit: microsclerotia/g soil
      basis: 'laboratory soil assay threshold marking high orchard wilt hazard'
    evidence:
    - source_id: uc-soilborne
      relation: supports
      locator: 'Soil testing thresholds and susceptible solanaceous/cotton/cucurbit rotation history'
    - source_id: ucipm-verticillium
      relation: supports
      locator: 'Pre-plant crop history check and microsclerotia soil testing guidance'
    - source_id: uc-crop-profile
      relation: supports
      locator: 'p. 1, well-drained deep light sandy loams with high lime content'
  - id: est-pist-rootstock-choice
    kind: recommendation
    statement: 'Select Verticillium-resistant UCB I rootstock over susceptible P. atlantica and P. terebinthus on commercial California ground, and prefer UCB I over pure P. integerrima (PG I) where young-tree freezing (4-12 F caused 41% PG I loss) or root-zone salinity (50% PG I growth loss at 8 dS/m) is a risk; check wet-soil blocks because Platinum tolerates Phytophthora better than susceptible UCB-1 while Platinum''s Verticillium tolerance remains unknown.'
    applicability:
      conditions: 'Rootstock selection balancing Verticillium, Phytophthora, salinity, and cold exposure'
    quantity:
      property: yield gain of UCB I over P. integerrima (PG I)
      value: 19.1
      unit: '%'
      basis: '13-year cumulative marketable dry inshell split nut yield across Fresno, Kern, and Madera trials'
    evidence:
    - source_id: uc-rootstocks
      relation: supports
      locator: 'pp. 1-7, Tables 5 and 7; UCB I yield, PG I freeze injury at 4-12 F, and salinity ranking'
    - source_id: ucipm-phytophthora
      relation: supports
      locator: 'Platinum ranks most Phytophthora-tolerant, UCB-1 susceptible, Platinum Verticillium unknown'
    - source_id: ucipm-verticillium
      relation: qualifies
      locator: 'Lists Platinum alongside UCB I and PG I despite uncharacterized Verticillium rating'
  - id: est-pist-pollinizer-layout
    kind: recommendation
    statement: 'Pair female cultivars with synchronous male pollinizers—''Kerman'' with ''Peters'' plus earlier-blooming ''Randy'' in low-chill warm-winter areas, or early-blooming ''Golden Hills''/''Lost Hills'' with ''Randy''—at 1 male per 8 to 24 females (commonly every 5th tree in every 5th row for 1:24), maintaining at least 12 ft minimum in-row spacing and standard 20x20 ft or 18x26.9 ft layouts for mechanical shaker clearance.'
    applicability:
      conditions: 'Wind-pollinated commercial orchards designed for mechanical trunk-shaker harvest'
    quantity:
      property: female-to-male pollinizer ratio
      min: 8
      max: 24
      unit: females per male tree
      basis: 'historical 1:8 standard to modern 1:24 SJV grid (every 5th tree in every 5th row)'
    evidence:
    - source_id: uc-orchard-design
      relation: supports
      locator: 'pp. 1-19, 12-ft minimum shaker distance, 20x20 / 18x26.9 ft spacing, 1:24 layout, and Randy+Peters'
    - source_id: uc-cultivars
      relation: supports
      locator: 'pp. 1-5, Kerman/Peters and Golden Hills/Lost Hills/Randy bloom synchrony'
    - source_id: ucce-chill-2021
      relation: supports
      locator: 'pp. 2-3, planting multiple male genotypes to bridge warm-winter low chill'
    - source_id: uc-crop-profile
      relation: supports
      locator: '1 male per 8 to 24 females general spacing standard'
  - id: est-pist-training-timeline
    kind: descriptive
    statement: 'Plant 15-month potted rootstocks in early spring, bud scions in midsummer, train nonbearing trees for 5 to 7 years toward a shaker-accessible canopy that yields first small crops in years 5 to 6, prune during November-March dormancy to renew fruiting wood, and consider late-October zinc sulfate sprays on 1- to 6-year-old trees for controlled defoliation and spring zinc nutrition.'
    applicability:
      conditions: 'Young-orchard establishment and dormant canopy management'
    quantity:
      property: nonbearing training period before harvest structure is established
      min: 5
      max: 7
      unit: years
      basis: 'nursery field planting through mature shaker-compatible tree structure'
    evidence:
    - source_id: uc-crop-profile
      relation: supports
      locator: 'p. 1, 15-month pots, spring planting, midsummer budding, 5-7 yr training, crops yr 5-6, Nov-Mar pruning'
    - source_id: ucipm-postharvest
      relation: supports
      locator: 'Late-October zinc sulfate defoliation/nutrition option on 1- to 6-year-old trees'
  relations:
  - predicate: applies_to
    target: /crops/pistachio.md
---

This establishment procedure covers pre-plant disease screening, rootstock trade-offs, pollinizer pairing, orchard layout, and early canopy training for [pistachio](../crops/pistachio.md).

## 1. Pre-Plant Soil, Drainage, and Inoculum Screening

<a id="est-pist-soil-test"></a>
1. Confirm deep, unimpeded drainage in sandy loam soils (calcareous, high-lime soils perform well), avoid low-lying clay lenses that pond irrigation water around crowns, and evaluate irrigation water salinity prior to layout[^uc-crop-profile][^uc-rootstocks].
2. Review multi-year cropping history and avoid un-remediated ground recently planted to cotton, tomato, pepper, potato, or melon, which elevate soilborne *Verticillium dahliae* inoculum[^uc-soilborne][^ucipm-verticillium].
3. Submit soil samples for *Verticillium dahliae* microsclerotia assay; fields testing at or above **3 microsclerotia/g soil** pose high risk even when partially tolerant rootstocks are chosen[^uc-soilborne][^ucipm-verticillium].

## 2. Rootstock Selection

<a id="est-pist-rootstock-choice"></a>
1. Use *Verticillium*-resistant hybrid `UCB I` (*P. atlantica* × *P. integerrima*) as the default commercial rootstock where *Verticillium* risk, salinity, and yield matter together: in 13-year UC multi-county trials, `'Kerman'` on `UCB I` outyielded `PG I` by **19.1%** and *P. atlantica* by **45.3%**[^uc-rootstocks].
2. Avoid planting susceptible *P. atlantica* or *P. terebinthus* on *Verticillium*-infested soils (*P. terebinthus* is reserved only for unusually cold sites down to ~15 °F or *Armillaria*-prone ground, while `UCB I` also survived frost far better than young `PG I`, which suffered 41% freeze mortality at 4–12 °F)[^uc-rootstocks].
3. Prefer `UCB I` over pure *P. integerrima* (`PG I`) on saline water or soils: `PG I` takes up sodium and chloride more readily and suffers ~50% growth reduction at 8 dS/m[^uc-rootstocks].
4. Where *Phytophthora* crown and root rot dominates (heavy soil or poorly drained margins), note that UC IPM reports `Platinum` tolerates *Phytophthora* much better than susceptible `UCB-1`, **with the caveat that `Platinum`'s *Verticillium* reaction has not been resolved** (and older UC rootstock reports also state `PG II` was discontinued for poor *Verticillium* tolerance despite older IPM table entries)[^uc-rootstocks][^ucipm-verticillium][^ucipm-phytophthora].

## 3. Cultivar Pairing, Pollinizer Ratio, and Spacing

<a id="est-pist-pollinizer-layout"></a>
1. Match female and male bloom windows to local winter chilling:
   - Standard **700–900+ chill-hour (<45 °F)** sites: pair `'Kerman'` (700 h) with `'Peters'` (900 h), or interplant `'Randy'` alongside `'Peters'` in warm-winter / low-chill locations so early female flowers receive viable pollen[^ucce-chill-2021][^uc-cultivars][^uc-orchard-design].
   - Early-harvest blocks: pair earlier-blooming `'Golden Hills'` or `'Lost Hills'` (2–4 weeks earlier harvest than `'Kerman'`) with `'Randy'` (blooms 1–3 weeks before `'Peters'`, 75% pollen viability)[^uc-cultivars].
2. Lay out rows for mechanical catch-frame shakers: maintain an absolute minimum **12 ft** between trees for 22-ft mechanical shakers, using standard **20×20 ft** (109 trees/ac) or rectangular **18×26.9 ft** / **17×20 ft** configurations[^uc-orchard-design].
3. Distribute non-bearing male trees systematically through windward and interior positions at **1 male per 8 to 24 females** (common modern San Joaquin Valley design: every 5th tree in every 5th row = 1:24)[^uc-crop-profile][^uc-orchard-design].

## 4. Planting, Budding, and Early Training

<a id="est-pist-training-timeline"></a>
1. Plant ~15-month potted rootstock liners in early spring, keeping the bud union well above soil grade and wetted soil away from the crown, and bud desired scion cultivars in midsummer[^uc-crop-profile][^ucipm-phytophthora].
2. Stake and train nonbearing trees over **5 to 7 years** toward a high-headed open-vase scaffold structure tall enough to clear harvester catch frames; expect initial light crops around **years 5 to 6**[^uc-crop-profile].
3. Perform structural and maintenance pruning during **November through March** dormancy to encourage replacement 1-year fruiting wood while keeping interior limbs accessible[^uc-crop-profile].
4. For 1- to 6-year-old trees in autumn (**fourth week of October**), consider zinc sulfate spray to trigger timely defoliation (reducing early-winter freeze injury) and boost spring zinc status[^ucipm-postharvest].

[^uc-cultivars]: [Pistachio Cultivars (UC ANR / UCCE)](https://ucanr.edu/sites/default/files/2011-02/73687.pdf)
[^ucce-chill-2021]: [Winter Chilling of Pistachio: Consequences of Low Chill and Implementation of Online Chill Calculators (UCCE Tulare/Kings, Nov 2021)](https://www.ccfruitandnuts.ucanr.edu/sites/default/files/2021-11/Dispatches_from_the_Orchard91473.pdf)
[^uc-rootstocks]: [Pistachio Rootstocks (Ferguson et al., UC ANR)](https://ucanr.edu/sites/default/files/2011-02/73688.pdf)
[^uc-orchard-design]: [Design of Efficient Pistachio Orchards (Kallsen & Fanucchi, UCCE)](https://ucanr.edu/sites/default/files/2017-11/274436.pdf)
[^uc-soilborne]: [Soilborne Diseases of Pistachio (Trouillas et al., UC ANR 2023)](https://ucanr.edu/sites/default/files/2023-02/380867.pdf)
[^uc-crop-profile]: [Crop Profile for Pistachios in California (UC Davis / USDA Pest Management Center)](https://fruitsandnuts.ucdavis.edu/sites/g/files/dgvnsk12441/files/391-498.pdf)
[^ucipm-verticillium]: [UC IPM Pest Management Guidelines: Verticillium Wilt on Pistachio](https://ipm.ucanr.edu/agriculture/pistachio/verticillium-wilt/)
[^ucipm-phytophthora]: [UC IPM Pest Management Guidelines: Phytophthora Root and Crown Rot on Pistachio](https://ipm.ucanr.edu/agriculture/pistachio/phytophthora-root-and-crown-rot/)
[^ucipm-postharvest]: [UC IPM Year-Round IPM Program: Pistachio Postharvest](https://ipm.ucanr.edu/agriculture/pistachio/postharvest/)
