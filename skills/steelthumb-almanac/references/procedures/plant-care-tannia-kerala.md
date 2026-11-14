---
type: Procedure
title: Plant and care for tannia in Kerala conditions
description: Cormel planting in moist, drained tropical soil; local stock and nutrient inputs required.
status: draft
sources:
- id: kau-seedspacing
  title: 'Kerala Agricultural University — Xanthosoma: Seed rate and spacing'
  resource: https://celkau.in/crops/tuber/xanthosoma/seedspacing.php
- id: kau-climate
  title: 'Kerala Agricultural University — Xanthosoma: Climate and soil'
  resource: https://celkau.in/crops/tuber/xanthosoma/climate.php
- id: jackson
  title: 'G. V. H. Jackson — Regeneration guidelines: major aroids (2008)'
  resource: https://genebanks.cgiar.org/resources/publications/major-aroids-eng/
- id: kau-landplant
  title: 'Kerala Agricultural University — Xanthosoma: Land preparation and planting'
  resource: https://celkau.in/crops/tuber/xanthosoma/landplant.php
- id: kau-aftercultivation
  title: 'Kerala Agricultural University — Xanthosoma: After cultivation'
  resource: https://celkau.in/crops/tuber/xanthosoma/aftercultivation.php
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: recommendation
    statement: KAU lists cormels weighing 50–100 g as planting material.
    applicability:
      conditions: Kerala route; acquire healthy prepared food-crop stock, not an unidentified market tuber.
    evidence:
    - source_id: kau-seedspacing
      relation: supports
      locator: Seed rate
    quantity:
      property: planting_cormel_mass
      unit: g
      min: 50
      max: 100
      basis: Each planting cormel; not harvest size.
  - id: soil
    kind: recommendation
    statement: Use deep, fertile, well-drained loam.
    applicability:
      conditions: KAU tannia route.
    evidence:
    - source_id: kau-climate
      relation: supports
      locator: Soil
  - id: season
    kind: recommendation
    statement: Where rainfall is seasonal, plant Xanthosoma when rains become reliable.
    applicability:
      conditions: Tropical context; sufficient growing warmth and water still required.
    evidence:
    - source_id: jackson
      relation: supports
      locator: Page 2, Planting season — Xanthosoma
  - id: spacing
    kind: recommendation
    statement: KAU uses 90 cm between plants and between rows.
    applicability:
      conditions: Ground cultivation; not a pot size.
    evidence:
    - source_id: kau-landplant
      relation: supports
      locator: Planting
    quantity:
      property: plant_spacing
      unit: cm
      value: 90
      basis: Plant and row spacing in KAU route.
  - id: depth
    kind: recommendation
    statement: KAU gives a tuber planting depth of 6–7 cm.
    applicability:
      conditions: The measurement reference point is unstated; confirm placement for supplied cormels.
    evidence:
    - source_id: kau-landplant
      relation: supports
      locator: Planting
    quantity:
      property: planting_depth
      unit: cm
      min: 6
      max: 7
      basis: KAU tuber depth, reference point not specified.
  - id: water
    kind: recommendation
    statement: Maintain adequate soil moisture and light shade, avoiding drought and waterlogging.
    applicability:
      conditions: Tropical soil cultivation; no reservoir or flood-depth prescription.
    evidence:
    - source_id: kau-climate
      relation: supports
      locator: Climate; Soil
    - source_id: kau-aftercultivation
      relation: supports
      locator: Irrigation, final paragraph
  - id: weed
    kind: recommendation
    statement: Remove weeds early and remove lower leaves and petioles as they dry.
    applicability:
      conditions: KAU kitchen-garden care.
    evidence:
    - source_id: kau-aftercultivation
      relation: supports
      locator: Weeding
  - id: nutrition
    kind: recommendation
    statement: Use soil analysis and local crop practice to determine fertilizer needs.
    applicability:
      conditions: Site-specific recommendation, not a universal fertilizer dose.
    evidence:
    - source_id: jackson
      relation: supports
      locator: Page 7, Fertilization opening paragraph
  relations:
  - predicate: applies_to
    target: /crops/cocoyam.md
---

# Plant and care for tannia in Kerala conditions

Use labeled culinary [tannia](../crops/cocoyam.md) cormels, a planting tool, measuring line and a dependable water supply. Confirm cultivar suitability, healthy stock, bud orientation and how the supplier measures planting depth. Obtain a local soil-based nutrient recommendation before adding fertilizer. This route excludes cut mother-corm preparation and tissue culture.

<a id="stock"></a>
KAU lists cormels weighing 50–100 g as planting material.[^kau-seedspacing]

<a id="soil"></a>
Use deep, fertile, well-drained loam.[^kau-climate]

<a id="season"></a>
Where rainfall is seasonal, plant Xanthosoma when rains become reliable.[^jackson]

<a id="spacing"></a>
KAU uses 90 cm between plants and between rows.[^kau-landplant]

<a id="depth"></a>
KAU gives a tuber planting depth of 6–7 cm.[^kau-landplant]

<a id="water"></a>
Maintain adequate soil moisture and light shade, avoiding drought and waterlogging.[^kau-climate][^kau-aftercultivation]

<a id="weed"></a>
Remove weeds early and remove lower leaves and petioles as they dry.[^kau-aftercultivation]

<a id="nutrition"></a>
Use soil analysis and local crop practice to determine fertilizer needs.[^jackson]

Editorial sequence: prepare the stated soil, mark the layout, plant each supplied cormel using the confirmed orientation/depth reference and record the date. Check establishment and root-zone moisture, irrigate when rainfall does not sustain it, and manage early competition. This is a synthesis of KAU cultivation with Jackson's seasonal and soil-assessment guidance, not a tested combined protocol.

## Investigate decline

Distinguish late-cycle older-leaf decline from early collapse, leaf lesions or soft underground tissue. Check drainage, recent dry periods and planting-material history before attributing yellowing to maturity. Document suspected disease and seek local plant-health diagnosis before selecting controls; KAU's inspected plant-protection page supplied no diagnostic content. Record subsequent growth after any justified change. [Harvest](harvest-tannia-cormels.md) supplies maturity context, not a disease test.

KAU's nutrient recipe integrates several inputs; this page does not substitute a guessed mineral fertilizer for that package. Container geometry, protected-season length and soilless nutrition remain open. [Source differences](../sources/cocoyam-research.md) include an alternative planting depth and light regime.


[^kau-seedspacing]: [Kerala Agricultural University — Xanthosoma: Seed rate and spacing](https://celkau.in/crops/tuber/xanthosoma/seedspacing.php).
[^kau-climate]: [Kerala Agricultural University — Xanthosoma: Climate and soil](https://celkau.in/crops/tuber/xanthosoma/climate.php).
[^jackson]: [G. V. H. Jackson — Regeneration guidelines: major aroids (2008)](https://genebanks.cgiar.org/resources/publications/major-aroids-eng/).
[^kau-landplant]: [Kerala Agricultural University — Xanthosoma: Land preparation and planting](https://celkau.in/crops/tuber/xanthosoma/landplant.php).
[^kau-aftercultivation]: [Kerala Agricultural University — Xanthosoma: After cultivation](https://celkau.in/crops/tuber/xanthosoma/aftercultivation.php).
