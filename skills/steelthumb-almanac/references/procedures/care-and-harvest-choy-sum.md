---
type: Procedure
title: Care for and harvest choy sum
description: Water-stress checks and separate leaf versus flowering-stem harvest branches.
status: draft
sources:
- id: sg-brassicas
  title: Teo Xin Ni, NParks — Tips On Growing Barssica Edibles, 19 November 2024
  resource: https://www.nparks.gov.sg/publications-resources/articles/tips-on-growing-barssica-edibles
- id: sg-wilting
  title: GardeningSG NParks — Wilting, 21 September 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/wilting/
- id: sg-caixin
  title: GardeningSG NParks — Cai Xin, 18 July 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/cai-xin/
- id: uf-choy-sum
  title: Yanlin Wang and Guodong Liu — Production Guide for Choy Sum, UF/IFAS HS1380
  resource: https://ask.ifas.ufl.edu/publication/HS1380
- id: afcd-choy-sum
  title: Hong Kong AFCD Crop Development Division — 黃葉白菜、四九菜心及有稜絲瓜栽培, undated slides
  resource: https://www.afcd.gov.hk/tc_chi/agriculture/agr_useful/agr_useful_spe/files/common/white_cabbage_chinese_cabbage_silky_gourd_illustrations.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water-feed
    kind: recommendation
    statement: Singapore brassica guidance calls for moderate daily watering and fertilizer according
      to manufacturer instructions.
    applicability:
      conditions: Singapore mixed-brassica home-garden guidance including cai xin; no volume or nutrient
        dose established.
    evidence:
    - source_id: sg-brassicas
      relation: supports
      locator: Common growth requirements; Tips, item 5
  - id: wilt
    kind: recommendation
    statement: For persistent wilting despite watering, inspect roots and drainage; heat-related wilting
      instead warrants moisture and shade adjustments.
    applicability:
      conditions: Singapore garden symptom guidance including cai xin; not a diagnosis from wilting alone.
    evidence:
    - source_id: sg-wilting
      relation: supports
      locator: 'Treatment: heat stress; root rot'
  - id: leaf-cut
    kind: recommendation
    statement: Cut the whole head at its base, or pick older leaves for repeated leaf harvest.
    applicability:
      conditions: Singapore GardeningSG cai xin home-garden guidance; no named cultivar or indoor lighting
        specification.
    evidence:
    - source_id: sg-caixin
      relation: supports
      locator: Harvesting
  - id: shoot-cue
    kind: recommendation
    statement: For flowering-stem harvest, UF uses fully developed buds before opening.
    applicability:
      conditions: UF/IFAS choy sum field guidance; sandy-soil spacing, not a pot or hydroponic layout.
    evidence:
    - source_id: uf-choy-sum
      relation: supports
      locator: Cultivation, harvest paragraph
  - id: whole-pull
    kind: recommendation
    statement: NParks also describes uprooting the whole plant around 20 cm tall or at the desired size.
    applicability:
      conditions: Mixed-brassica Singapore guidance; the separate 10 cm exception is for Nai Bai, not
        cai xin.
    evidence:
    - source_id: sg-brassicas
      relation: supports
      locator: Paragraph after Kailan; whole-plant harvest
    quantity:
      property: whole_plant_harvest_height
      unit: cm
      value: 20
      basis: Approximate plant height in mixed-brassica guidance; desired-size alternative retained.
  - id: hk-side-shoots
    kind: recommendation
    statement: After the main stalk harvest, AFCD describes one or two further side-stalk harvests.
    applicability:
      conditions: Hong Kong AFCD 四九菜心 branch; slides name 45天油青菜心. Current seed equivalence unconfirmed;
        not all choy sum.
    evidence:
    - source_id: afcd-choy-sum
      relation: supports
      locator: PDF page 9, 基本栽種資料 (四九菜心); selection named on page 7
    quantity:
      property: additional_side_stalk_harvests
      unit: harvest
      min: 1
      max: 2
      basis: After main stalk in named AFCD branch; not a guaranteed yield.
  relations:
  - predicate: applies_to
    target: /crops/choy-sum.md
---

# Care for and harvest choy sum

Begin with an [established labeled planting](establish-choy-sum.md). Keep the packet, nutrient product and growing medium details. Use the fertilizer label for dilution, application amount and product precautions; this reference does not establish a dose by naming nitrogen.

<a id="water-feed"></a>
Singapore brassica guidance calls for moderate daily watering and fertilizer according to manufacturer instructions.[^sg-brassicas]

<a id="wilt"></a>
For persistent wilting despite watering, inspect roots and drainage; heat-related wilting instead warrants moisture and shade adjustments.[^sg-wilting]

<a id="leaf-cut"></a>
Cut the whole head at its base, or pick older leaves for repeated leaf harvest.[^sg-caixin]

<a id="shoot-cue"></a>
For flowering-stem harvest, UF uses fully developed buds before opening.[^uf-choy-sum]

<a id="whole-pull"></a>
NParks also describes uprooting the whole plant around 20 cm tall or at the desired size.[^sg-brassicas]

## Diagnose and follow up

Editorial check: for drooping plants, examine the medium below the surface and whether water can leave the bed or container. Compare dry-medium wilting during hot conditions with persistent wilting in wet medium; inspect roots when the latter persists. These observations guide the next check but do not identify a pathogen. Do not repeatedly increase irrigation merely because foliage droops. Seek a local plant-health diagnosis when roots are damaged or wilt remains unexplained. Record recovery and subsequent new growth after correcting an identified moisture or exposure problem.

For visible chewing damage, the [brassica caterpillar observation and exclusion guidance](care-and-harvest-gai-lan.md#caterpillars) applies to edible brassicas, not only gai lan. Identify the animal before intervention; old holes are not evidence that damage continues. Keep new-growth observations separate from interpretations.

## Choose a harvest endpoint

The Singapore leaf branch permits individual picking or a whole-head cut. Uprooting is a terminal whole-plant alternative. For the Florida flowering-shoot purpose, inspect buds rather than assuming a leaf crop's calendar establishes stem readiness. Cutting the chosen shoot with clean scissors is an editorial physical implementation; no retained-node count or guaranteed regrowth is established for that branch here.

Record whether the harvest removed the whole plant or left growth points. Continue moisture checks only for plants retained for another picking; observe actual regrowth. The records are suggested observations, not outcomes reported by this Almanac. No dense microgreen sanitation or seed-rate protocol, shelf-life promise or preservation method is supplied.

[Crop](../crops/choy-sum.md) · [Sources](../sources/choy-sum-research.md).


[^sg-brassicas]: [Teo Xin Ni, NParks — Tips On Growing Barssica Edibles, 19 November 2024](https://www.nparks.gov.sg/publications-resources/articles/tips-on-growing-barssica-edibles).
[^sg-wilting]: [GardeningSG NParks — Wilting, 21 September 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/wilting/).
[^sg-caixin]: [GardeningSG NParks — Cai Xin, 18 July 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/cai-xin/).
[^uf-choy-sum]: [Yanlin Wang and Guodong Liu — Production Guide for Choy Sum, UF/IFAS HS1380](https://ask.ifas.ufl.edu/publication/HS1380).

## Hong Kong side-shoot option

For the [named AFCD branch](establish-choy-sum.md#hk-season), repeat harvest differs from the terminal whole-plant route above. The slides do not establish an exact cut height or retained-node count. Resolve that physical cutting decision with the seed supplier or local crop guidance before claiming an executable repeat-harvest protocol. Record actual regrowth; no mass or success guarantee is supplied.

<a id="hk-side-shoots"></a>
After the main stalk harvest, AFCD describes one or two further side-stalk harvests.[^afcd-choy-sum]

[^afcd-choy-sum]: [Hong Kong AFCD Crop Development Division — 黃葉白菜、四九菜心及有稜絲瓜栽培, undated slides](https://www.afcd.gov.hk/tc_chi/agriculture/agr_useful/agr_useful_spe/files/common/white_cabbage_chinese_cabbage_silky_gourd_illustrations.pdf).
