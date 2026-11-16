---
type: Procedure
title: 'Harvesting, Aflatoxin Control, and Root-Crown Diagnostics in Pistachio'
description: 'Preharvest early-split reduction, hull-slip harvest timing, 24-hour hulling and drying for aflatoxin prevention, postharvest mummy sanitation, and Verticillium vs Phytophthora field diagnostics for pistachio (Pistacia vera).'
status: draft
sources:
- id: uc-cultivars
  title: 'Pistachio Cultivars (UC ANR / UCCE)'
  resource: https://ucanr.edu/sites/default/files/2011-02/73687.pdf
- id: ucce-chill-2021
  title: 'Winter Chilling of Pistachio: Consequences of Low Chill and Implementation of Online Chill Calculators (UCCE Tulare/Kings, Nov 2021)'
  resource: https://www.ccfruitandnuts.ucanr.edu/sites/default/files/2021-11/Dispatches_from_the_Orchard91473.pdf
- id: uc-soilborne
  title: 'Soilborne Diseases of Pistachio (Trouillas et al., UC ANR 2023)'
  resource: https://ucanr.edu/sites/default/files/2023-02/380867.pdf
- id: uc-aflatoxin
  title: 'Aflatoxin and its Control in Pistachios (Michailides, UC Davis / KARE, Nov 2017)'
  resource: https://ucanr.edu/sites/default/files/2017-11/274461.pdf
- id: uc-crop-profile
  title: Crop Profile for Pistachios in California (UC Davis / USDA Pest Management Center)
  resource: https://fruitsandnuts.ucdavis.edu/sites/g/files/dgvnsk12441/files/391-498.pdf
- id: ucipm-fruit-dev
  title: 'UC IPM Year-Round IPM Program: Pistachio Fruit Development'
  resource: https://ipm.ucanr.edu/agriculture/pistachio/fruit-development/
- id: ucipm-harvest
  title: 'UC IPM Year-Round IPM Program: Pistachio Harvest'
  resource: https://ipm.ucanr.edu/agriculture/pistachio/harvest/
- id: ucipm-postharvest
  title: 'UC IPM Year-Round IPM Program: Pistachio Postharvest'
  resource: https://ipm.ucanr.edu/agriculture/pistachio/postharvest/
- id: ucipm-now
  title: 'UC IPM Pest Management Guidelines: Navel Orangeworm on Pistachio'
  resource: https://ipm.ucanr.edu/agriculture/pistachio/navel-orangeworm/
- id: ucipm-molds
  title: 'UC IPM Pest Management Guidelines: Fruit Molds on Pistachio'
  resource: https://ipm.ucanr.edu/agriculture/pistachio/fruit-molds/
- id: ucipm-verticillium
  title: 'UC IPM Pest Management Guidelines: Verticillium Wilt on Pistachio'
  resource: https://ipm.ucanr.edu/agriculture/pistachio/verticillium-wilt/
- id: ucipm-phytophthora
  title: 'UC IPM Pest Management Guidelines: Phytophthora Root and Crown Rot on Pistachio'
  resource: https://ipm.ucanr.edu/agriculture/pistachio/phytophthora-root-and-crown-rot/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: harv-pist-early-split
    kind: recommendation
    statement: 'Avoid severe water stress in mid-May during Stage I kernel development (bloom through shell expansion) to limit early hull and shell splitting (early splits), and scout late July onward with navel orangeworm traps and early-split egg inspections because early splits damaged by insects drive Aspergillus flavus and A. parasiticus aflatoxin risk.'
    applicability:
      conditions: 'Spring-through-late-summer irrigated bearing orchards'
    evidence:
    - source_id: ucipm-fruit-dev
      relation: supports
      locator: 'Avoid severe mid-May water stress during Stage I shell expansion; monitor NOW late July'
    - source_id: uc-aflatoxin
      relation: supports
      locator: 'pp. 15-37, early splits + NOW infestation link to aflatoxin; normal intact hulls uncontaminated'
    - source_id: ucipm-now
      relation: supports
      locator: 'Early-split monitoring and navel orangeworm management guidelines'
  - id: harv-pist-timing
    kind: recommendation
    statement: 'Shake and catch pistachios directly into catch-frame equipment once mature hulls slip easily when pinched and nuts detach readily (early to mid-September for ''Kerman''; 2 to 4 weeks earlier for ''Golden Hills'' and ''Lost Hills''), never drying harvested nuts on the orchard soil surface and expediting infested blocks before delayed harvests or rain escalate aflatoxin.'
    applicability:
      conditions: 'Commercial mechanical harvest and late-season mold/insect avoidance'
    evidence:
    - source_id: uc-crop-profile
      relation: supports
      locator: 'pp. 2-3, hull-slip harvest cue, early-to-mid-September Kerman window, and ban on soil-surface drying'
    - source_id: uc-cultivars
      relation: supports
      locator: 'pp. 1-4, Golden Hills and Lost Hills mature 2-4 weeks ahead of Kerman'
    - source_id: ucipm-harvest
      relation: supports
      locator: 'Expedite Alternaria/NOW-infested blocks; protect second shakes if delayed'
    - source_id: uc-aflatoxin
      relation: supports
      locator: 'pp. 21-42, delayed harvests and reshakes elevate aflatoxin frequency'
  - id: harv-pist-24h-dry
    kind: recommendation
    statement: 'Hull and mechanically dry harvested pistachios within 24 hours of harvest and sort out early splits, stained hulls, and insect-damaged nuts to keep aflatoxins below US (10 ppb B1 / 15 ppb total) and EU (8 ppb B1 / 10 ppb total) regulatory ceilings.'
    applicability:
      conditions: 'Postharvest hulling, dehydration, and sorting for food safety'
    quantity:
      property: maximum harvest-to-hulling-and-drying interval
      value: 24
      unit: hours
      basis: 'maximum time after shaking before hulls stain shells and molds proliferate'
    evidence:
    - source_id: ucipm-harvest
      relation: supports
      locator: 'Hull and dry nuts within 24 hours of harvest to prevent postharvest disease'
    - source_id: uc-aflatoxin
      relation: supports
      locator: 'pp. 6, 39-44, US (10/15 ppb) and EU (8/10 ppb) limits, culling defected nuts, and atoxigenic biocontrol'
    - source_id: ucipm-molds
      relation: supports
      locator: 'Aspergillus fruit mold contamination linked to hull splits and slow handling'
  - id: harv-pist-sanitation
    kind: recommendation
    statement: 'Remove or disc under unharvested mummy nuts from trees and orchard floors postharvest before winter rain, prune and destroy blighted dead clusters and shoots, and pressure-wash or clean harvesting machinery before moving between blocks to avoid spreading Gill''s mealybug.'
    applicability:
      conditions: 'Autumn-winter orchard sanitation between crop cycles'
    evidence:
    - source_id: ucipm-postharvest
      relation: supports
      locator: 'Mummy removal/discing before rain for NOW and Botryosphaeria pruning sanitation'
    - source_id: ucipm-harvest
      relation: supports
      locator: 'Clean and wash harvest equipment between blocks to stop mealybug spread'
    - source_id: ucce-chill-2021
      relation: supports
      locator: 'p. 6, harvest machinery sanitation against flightless Gill''s mealybug'
  - id: harv-pist-diagnostics
    kind: descriptive
    statement: 'Distinguish Verticillium wilt from Phytophthora root and crown rot before replacing declining trees: Verticillium causes rapid spring/early-summer shoot wilt or chronic thin-leaf decline with a dark brown-black vascular ring or streaking inside cut scaffold xylem, whereas Phytophthora causes dark water-soaked necrosis of the basal bark and cambium near or below the soil line with cream-to-black trunk gumming and wet root rot.'
    applicability:
      conditions: 'Field necropsy of declining or flagging orchard trees'
    evidence:
    - source_id: ucipm-verticillium
      relation: supports
      locator: 'Spring/early-summer wilt and xylem ring discoloration diagnostics'
    - source_id: ucipm-phytophthora
      relation: supports
      locator: 'Basal bark/cambium dark necrosis below soil line and trunk gumming'
    - source_id: uc-soilborne
      relation: supports
      locator: 'Comparative xylem streaking vs basal crown lesion diagnostic symptoms'
  relations:
  - predicate: applies_to
    target: /crops/pistachio.md
---

This procedure guides preharvest early-split suppression, harvest timing, 24-hour postharvest aflatoxin control, sanitation, and vascular vs crown disease diagnostics for [pistachio](../crops/pistachio.md).

## 1. Preharvest Early-Split Suppression and Late-Summer Scouting

<a id="harv-pist-early-split"></a>
1. Maintain steady spring soil moisture during **mid-May Stage I shell expansion** (bloom through final shell size) to minimize premature hull-and-shell splitting ("early splits")[^ucipm-fruit-dev].
2. Deploy navel orangeworm (*Amyelois transitella*, NOW) pheromone/egg traps from May onward and intensify scouting from **late July** using degree-days, moth trap flights, and direct visual inspection for eggs laid on early-split nuts[^ucipm-fruit-dev][^ucipm-now].
3. Where early splits appear with rough, shriveled hulls or insect entry holes, treat timely against third-generation NOW or apply registered atoxigenic *Aspergillus flavus* biocontrol per local labels, since NOW-damaged early splits account for nearly all aflatoxin-positive lots while normal intact hulls remain nearly contamination-free[^uc-aflatoxin][^ucipm-molds].

## 2. Harvest Timing and Catch-Frame Handling

<a id="harv-pist-timing"></a>
1. Test maturity across representative clusters: nuts are ready when the shell has naturally split inside the intact outer hull, the mature hull **slips easily when pinched between fingers**, and nuts detach readily when the cluster is shaken[^uc-crop-profile].
2. Begin harvest promptly—typically **early to mid-September** for `'Kerman'` and **2 to 4 weeks earlier** for `'Golden Hills'` and `'Lost Hills'`, prioritizing blocks infested with *Alternaria* late blight or high NOW pressure[^uc-cultivars][^uc-crop-profile][^ucipm-harvest].
3. Catch nuts directly on mechanical catch-frames and trailers; **never shake pistachios onto bare soil or leave harvested nuts to dry on the orchard floor**, and avoid delaying first harvests or relying on unguarded reshakes into autumn rain when aflatoxin incidence spikes[^uc-crop-profile][^uc-aflatoxin].

## 3. Twenty-Four-Hour Hulling, Drying, and Defect Sorting

<a id="harv-pist-24h-dry"></a>
1. Transport freshly shaken pistachios immediately and complete **hulling and mechanical drying within 24 hours of harvest** to prevent shell staining and rapid *Aspergillus flavus* / *A. parasiticus* growth in moist hulls[^ucipm-harvest][^ucipm-molds].
2. Mechanically and visually sort out stained, early-split, mummy, and NOW-damaged kernels so finished lots comply with strict aflatoxin limits (**10 ppb B1 / 15 ppb total** in the USA; **8 ppb B1 / 10 ppb total** in the EU for direct-consumption pistachios)[^uc-aflatoxin].

## 4. Postharvest Mummy Sanitation and Equipment Hygiene

<a id="harv-pist-sanitation"></a>
1. Pressure-wash and clean catch-frames, shakers, and trailers between orchards—and harvest infested blocks last—because flightless female Gill's mealybugs spread primarily on contaminated harvest equipment[^ucipm-harvest][^ucce-chill-2021].
2. Immediately postharvest (before autumn/winter rains), remove, shred, or disc under unharvested mummy nuts on trees and orchard floors to eliminate overwintering sites for navel orangeworm and spore inoculum for *Botryosphaeria dothidea*[^ucipm-postharvest].
3. Prune out and destroy dead, blighted shoots and panicles during dormant cleanup to suppress *Botrytis* and *Botryosphaeria* carryover[^ucipm-postharvest].

## 5. Diagnostics: Verticillium Wilt vs Phytophthora Crown Rot

<a id="harv-pist-diagnostics"></a>
When trees flag, defoliate, or decline unevenly across a block, perform a destructive vascular vs basal-bark check before assuming a single cause:

| Check | Verticillium Wilt (*Verticillium dahliae*) | Phytophthora Root and Crown Rot (*Phytophthora* spp.) |
| --- | --- | --- |
| Timing & canopy sign | Sudden scaffold wilt in **spring or early summer**, or chronic thin-leaf decline with scorched/necrotic leaves lingering on limbs[^ucipm-verticillium][^uc-soilborne]. | Poor spring flush, stunted chlorotic foliage, and progressive thinning often clustered in low, poorly drained spots[^ucipm-phytophthora][^uc-soilborne]. |
| Tissue cut test | Cut into symptomatic 1- to 3-year scaffold wood: distinct **dark brown-to-black ring or vascular streaking** in the xylem[^ucipm-verticillium][^uc-soilborne]. | Scrape outer bark at or below soil line: **dark brown water-soaked necrotic cambium**, cream-to-black trunk gumming, and soft decaying feeder roots[^ucipm-phytophthora][^uc-soilborne]. |
| Follow-up action | Mark affected trees for removal; do not replant Verticillium-susceptible rootstocks without pre-plant soil assay (<3 microsclerotia/g)[^ucipm-verticillium][^uc-soilborne]. | Pull emitters away from trunk, prevent crown ponding, and favor tolerant rootstocks (`Platinum` if Verticillium pressure is low)[^ucipm-phytophthora]. |

[^uc-cultivars]: [Pistachio Cultivars (UC ANR / UCCE)](https://ucanr.edu/sites/default/files/2011-02/73687.pdf)
[^ucce-chill-2021]: [Winter Chilling of Pistachio: Consequences of Low Chill and Implementation of Online Chill Calculators (UCCE Tulare/Kings, Nov 2021)](https://www.ccfruitandnuts.ucanr.edu/sites/default/files/2021-11/Dispatches_from_the_Orchard91473.pdf)
[^uc-soilborne]: [Soilborne Diseases of Pistachio (Trouillas et al., UC ANR 2023)](https://ucanr.edu/sites/default/files/2023-02/380867.pdf)
[^uc-aflatoxin]: [Aflatoxin and its Control in Pistachios (Michailides, UC Davis / KARE, Nov 2017)](https://ucanr.edu/sites/default/files/2017-11/274461.pdf)
[^uc-crop-profile]: [Crop Profile for Pistachios in California (UC Davis / USDA Pest Management Center)](https://fruitsandnuts.ucdavis.edu/sites/g/files/dgvnsk12441/files/391-498.pdf)
[^ucipm-fruit-dev]: [UC IPM Year-Round IPM Program: Pistachio Fruit Development](https://ipm.ucanr.edu/agriculture/pistachio/fruit-development/)
[^ucipm-harvest]: [UC IPM Year-Round IPM Program: Pistachio Harvest](https://ipm.ucanr.edu/agriculture/pistachio/harvest/)
[^ucipm-postharvest]: [UC IPM Year-Round IPM Program: Pistachio Postharvest](https://ipm.ucanr.edu/agriculture/pistachio/postharvest/)
[^ucipm-now]: [UC IPM Pest Management Guidelines: Navel Orangeworm on Pistachio](https://ipm.ucanr.edu/agriculture/pistachio/navel-orangeworm/)
[^ucipm-molds]: [UC IPM Pest Management Guidelines: Fruit Molds on Pistachio](https://ipm.ucanr.edu/agriculture/pistachio/fruit-molds/)
[^ucipm-verticillium]: [UC IPM Pest Management Guidelines: Verticillium Wilt on Pistachio](https://ipm.ucanr.edu/agriculture/pistachio/verticillium-wilt/)
[^ucipm-phytophthora]: [UC IPM Pest Management Guidelines: Phytophthora Root and Crown Rot on Pistachio](https://ipm.ucanr.edu/agriculture/pistachio/phytophthora-root-and-crown-rot/)
