---
type: Procedure
title: Sow and maintain grain amaranth
description: Peruvian cultivar, Kenyan experimental and Ontario field branches with separate gaps.
status: draft
sources:
- id: inia-430
  title: Kiwicha INIA 430–IMPERIAL, Plegable 8 — INIA EEA Andenes–Cusco, November 2012
  resource: https://repositorio.inia.gob.pe/server/api/core/bitstreams/a0bed8d3-122c-4734-a405-e589ec0605e5/content
- id: inia-kiwicha2022
  title: Manual de manejo agronómico de kiwicha — Escalante Ortiz, Eugenio Leiva, Santa Cruz Padilla and
    Vásquez Orrillo, INIA, November 2022
  resource: https://repositorio.inia.gob.pe/server/api/core/bitstreams/3b953ff3-46cb-45b5-b3f9-f054ae28232b/content
- id: kenya-amaranth2015
  title: Targeting Appropriate Grain Amaranth Production Technologies…Semi-Arid Eastern Kenya — E. N.
    Njiru, F. O. Ghelle and D. L. Mutisya, 2015 proceedings of Chuka conference, 2014
  resource: https://repository.chuka.ac.ke/server/api/core/bitstreams/8beedc43-3597-44a3-a817-a6a09956fe8b/content
- id: ontario-amaranth
  title: 'Specialty Cropportunities: Grain Amaranth — Ontario Ministry of Agriculture, Food and Rural
    Affairs, modified 17 October 2012'
  resource: https://www.omafra.gov.on.ca/CropOp/en/field_grain/spec_grains/gama.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: For irrigable Valle Sagrado fields, the cultivar sheet gives November through the first
      half of January for sowing.
    applicability:
      conditions: INIA 430–IMPERIAL kiwicha, 2012 Cusco/Apurímac cultivar sheet; local planting material
        and conditions require confirmation.
    evidence:
    - source_id: inia-430
      relation: supports
      locator: PDF p. 2, Época de siembra
  - id: rate
    kind: recommendation
    statement: The sheet specifies 8–10 kg/ha of disinfected planting seed.
    applicability:
      conditions: INIA 430–IMPERIAL kiwicha, 2012 Cusco/Apurímac cultivar sheet; local planting material
        and conditions require confirmation.
    evidence:
    - source_id: inia-430
      relation: supports
      locator: PDF p. 2, Siembra
    quantity:
      property: seed_rate
      unit: kg/ha
      min: 8
      max: 10
      basis: INIA 430 field sowing; seed-health treatment not specified.
  - id: rows
    kind: recommendation
    statement: Sow continuously midway up the furrow side, with furrows 0.80 m apart.
    applicability:
      conditions: INIA 430–IMPERIAL kiwicha, 2012 Cusco/Apurímac cultivar sheet; local planting material
        and conditions require confirmation.
    evidence:
    - source_id: inia-430
      relation: supports
      locator: PDF p. 2, Siembra
    quantity:
      property: row_spacing
      unit: m
      value: 0.8
      basis: INIA 430 furrow spacing; continuous seed placement at medio lomo, not the furrow bottom.
  - id: depth
    kind: recommendation
    statement: Cover seed 1–2 cm deep.
    applicability:
      conditions: INIA 430–IMPERIAL kiwicha, 2012 Cusco/Apurímac cultivar sheet; local planting material
        and conditions require confirmation.
    evidence:
    - source_id: inia-430
      relation: supports
      locator: PDF p. 2, Siembra
    quantity:
      property: sowing_depth
      unit: cm
      min: 1
      max: 2
      basis: INIA 430 cultivar sheet.
  - id: thin
    kind: recommendation
    statement: Thin to 15–20 plants per linear metre.
    applicability:
      conditions: INIA 430–IMPERIAL kiwicha, 2012 Cusco/Apurímac cultivar sheet; local planting material
        and conditions require confirmation.
    evidence:
    - source_id: inia-430
      relation: supports
      locator: PDF p. 2, Control de malezas y raleo, continuation
    quantity:
      property: linear_plant_density
      unit: plant/m
      min: 15
      max: 20
      basis: INIA 430 final row stand; not plants per square metre.
  - id: weeds
    kind: recommendation
    statement: Keep the early crop weed-free through at least 45–50 days.
    applicability:
      conditions: INIA 430–IMPERIAL kiwicha, 2012 Cusco/Apurímac cultivar sheet; local planting material
        and conditions require confirmation.
    evidence:
    - source_id: inia-430
      relation: supports
      locator: PDF p. 2, Control de malezas y raleo, continuation
    quantity:
      property: early_weed_control_period
      unit: day
      min: 45
      max: 50
      basis: Cultivar sheet early crop period; starting event not explicitly defined. Do not delay earlier
        weed removal.
  - id: wilt
    kind: descriptive
    statement: The manual associates root and stem-base necrosis with fungal damping-off and generalized
      wilting.
    applicability:
      conditions: INIA 2022 Peruvian kiwicha manual; general guidance, not an INIA 430-specific trial.
    evidence:
    - source_id: inia-kiwicha2022
      relation: supports
      locator: Printed p. 69, 12.2 Enfermedades
  - id: kenya-rows
    kind: descriptive
    statement: The Kenyan trial compared 75 cm and 90 cm row spacings.
    applicability:
      conditions: KALRO-Katumani authors’ 2013 trials at Kiboko and Kitui ATC; descriptive methods/results,
        cultivar identity insufficiently documented.
    evidence:
    - source_id: kenya-amaranth2015
      relation: supports
      locator: Printed p. 16, Treatments
    quantity:
      property: tested_row_spacing
      unit: cm
      value: 75
      basis: One of two experimental alternatives; the other was 90 cm. Not a continuous range or optimum.
  - id: kenya-thin
    kind: descriptive
    statement: Plants were thinned to 30 cm within rows two weeks after emergence.
    applicability:
      conditions: KALRO-Katumani authors’ 2013 trials at Kiboko and Kitui ATC; descriptive methods/results,
        cultivar identity insufficiently documented.
    evidence:
    - source_id: kenya-amaranth2015
      relation: supports
      locator: Printed p. 17, Trial management and data collection
    quantity:
      property: plant_spacing
      unit: cm
      value: 30
      basis: Both row-spacing treatments; thinning two weeks after emergence.
  - id: kenya-weeds
    kind: descriptive
    statement: Trial plots were kept weed-free by hand weeding.
    applicability:
      conditions: KALRO-Katumani authors’ 2013 trials at Kiboko and Kitui ATC; descriptive methods/results,
        cultivar identity insufficiently documented.
    evidence:
    - source_id: kenya-amaranth2015
      relation: supports
      locator: Printed p. 17, Trial management and data collection
  - id: kenya-spacing-result
    kind: descriptive
    statement: The authors report no significant grain-yield difference between the row spacings at either
      site.
    applicability:
      conditions: KALRO-Katumani authors’ 2013 trials at Kiboko and Kitui ATC; descriptive methods/results,
        cultivar identity insufficiently documented.
    evidence:
    - source_id: kenya-amaranth2015
      relation: supports
      locator: Printed pp. 18–19, Grain yield results; p. 21, Discussion
  - id: ontario-season
    kind: recommendation
    statement: Ontario’s profile gives mid-May to mid-June for direct field sowing.
    applicability:
      conditions: Ontario government field profile, last modified 2012; limited local experience, cultivar
        and local conditions require confirmation.
    evidence:
    - source_id: ontario-amaranth
      relation: supports
      locator: Field Seeding Date
  - id: ontario-spacing
    kind: recommendation
    statement: It lists 55 cm between rows and 10 cm within rows.
    applicability:
      conditions: Ontario government field profile, last modified 2012; limited local experience, cultivar
        and local conditions require confirmation.
    evidence:
    - source_id: ontario-amaranth
      relation: supports
      locator: In-row spacing; Between row spacing
    quantity:
      property: row_spacing
      unit: cm
      value: 55
      basis: Ontario profile; within-row spacing separately 10 cm.
  - id: ontario-soil
    kind: recommendation
    statement: Choose loose, well-drained soil rich in organic matter; avoid heavy clay.
    applicability:
      conditions: Ontario government field profile, last modified 2012; limited local experience, cultivar
        and local conditions require confirmation.
    evidence:
    - source_id: ontario-amaranth
      relation: supports
      locator: Soil type
  - id: ontario-weeds
    kind: recommendation
    statement: Use frequent cultivation, hand-hoeing or suitable mulches, especially during establishment.
    applicability:
      conditions: Ontario government field profile, last modified 2012; limited local experience, cultivar
        and local conditions require confirmation.
    evidence:
    - source_id: ontario-amaranth
      relation: supports
      locator: Comments, weed-pressure paragraph
  relations:
  - predicate: applies_to
    target: /crops/grain-amaranth.md
---

# Sow and maintain grain amaranth

## Before sowing

Obtain identified [grain amaranth](../crops/grain-amaranth.md) of the named cultivar and a local seed-health plan. The source's “disinfected” seed requirement lacks an executable treatment here; resolve it with the seed producer, without inventing a pesticide dose. Arrange a prepared seedbed, row-marking equipment and a soil-test-based nutrient/water plan. Site light and soil requirements must be checked against local cultivar advice.

<a id="season"></a>
For irrigable Valle Sagrado fields, the cultivar sheet gives November through the first half of January for sowing.[^inia-430]

## Establish the named cultivar

<a id="rate"></a>
The sheet specifies 8–10 kg/ha of disinfected planting seed.[^inia-430]

<a id="rows"></a>
Sow continuously midway up the furrow side, with furrows 0.80 m apart.[^inia-430]

<a id="depth"></a>
Cover seed 1–2 cm deep.[^inia-430]

<a id="thin"></a>
Thin to 15–20 plants per linear metre.[^inia-430]

<a id="weeds"></a>
Keep the early crop weed-free through at least 45–50 days.[^inia-430]

Record seed lot, date, actual geometry and emergence. The hand implementation of a field method is an adaptation; confirm seed placement with a local grower. Inspect moisture and stand as plants establish and avoid waiting through damaging weed competition. The sheet does not define the thinning date or a universal water volume; obtain those local decisions rather than borrowing them silently from another cultivar.

The 2022 general manual offers different density alternatives, retained in [source notes](../sources/grain-amaranth-research.md). Use this named branch as its own set of settings; its furrow-side placement is not the general manual's furrow-bottom placement.

## Eastern Kenya: experimental comparison

<a id="kenya-rows"></a>
The Kenyan trial compared 75 cm and 90 cm row spacings.[^kenya-amaranth2015]

<a id="kenya-thin"></a>
Plants were thinned to 30 cm within rows two weeks after emergence.[^kenya-amaranth2015]

<a id="kenya-weeds"></a>
Trial plots were kept weed-free by hand weeding.[^kenya-amaranth2015]

<a id="kenya-spacing-result"></a>
The authors report no significant grain-yield difference between the row spacings at either site.[^kenya-amaranth2015]

This is a research method, not a validated complete household protocol. The paper includes multiple fertility treatments and pesticide use; do not interpret hand weeding as the trial's only crop protection. A non-significant difference does not establish equivalence or a universally optimal spacing. Identified seed, numerical covering depth, seed rate, local nutrient/water decisions and a complete harvest route remain missing here. Do not substitute Peruvian cultivar settings to fill these gaps.

## Ontario: separate field option

<a id="ontario-season"></a>
Ontario’s profile gives mid-May to mid-June for direct field sowing.[^ontario-amaranth]

<a id="ontario-spacing"></a>
It lists 55 cm between rows and 10 cm within rows.[^ontario-amaranth]

<a id="ontario-soil"></a>
Choose loose, well-drained soil rich in organic matter; avoid heavy clay.[^ontario-amaranth]

<a id="ontario-weeds"></a>
Use frequent cultivation, hand-hoeing or suitable mulches, especially during establishment.[^ontario-amaranth]

This profile does not supply sowing depth or a seed mass rate. Obtain these from the identified seed producer, together with a local fertility and water plan. Its sowing window is not a frost forecast. Do not import the INIA 430 covering depth or the Kenyan experimental geometry and call the resulting combination a tested Ontario route. See the [Ontario harvest context](harvest-grain-amaranth.md#ontario-frost-harvest); the existing Peruvian hand-harvest procedure remains separately scoped.

## Investigate wilting

<a id="wilt"></a>
The manual associates root and stem-base necrosis with fungal damping-off and generalized wilting.[^inia-kiwicha2022]

Editorial check: compare affected and unaffected patches, note soil wetness and inspect a representative affected root and stem base. Distinguish necrotic tissue from a wilted plant without visible basal injury; neither proves the organism. Preserve photographs and seed/irrigation history for local diagnosis before selecting treatment. Recheck marked patches for progression and surviving growth, recording any intervention separately. No pesticide or recovery guarantee is supplied.

Confirm readiness before [harvest](harvest-grain-amaranth.md). Other species/cultivars and controlled systems need separate complete protocols.


[^inia-430]: [Kiwicha INIA 430–IMPERIAL, Plegable 8 — INIA EEA Andenes–Cusco, November 2012](https://repositorio.inia.gob.pe/server/api/core/bitstreams/a0bed8d3-122c-4734-a405-e589ec0605e5/content).
[^inia-kiwicha2022]: [Manual de manejo agronómico de kiwicha — Escalante Ortiz, Eugenio Leiva, Santa Cruz Padilla and Vásquez Orrillo, INIA, November 2022](https://repositorio.inia.gob.pe/server/api/core/bitstreams/3b953ff3-46cb-45b5-b3f9-f054ae28232b/content).

[^kenya-amaranth2015]: [Targeting Appropriate Grain Amaranth Production Technologies…Semi-Arid Eastern Kenya — E. N. Njiru, F. O. Ghelle and D. L. Mutisya, 2015 proceedings of Chuka conference, 2014](https://repository.chuka.ac.ke/server/api/core/bitstreams/8beedc43-3597-44a3-a817-a6a09956fe8b/content).

[^ontario-amaranth]: [Specialty Cropportunities: Grain Amaranth — Ontario Ministry of Agriculture, Food and Rural Affairs, modified 17 October 2012](https://www.omafra.gov.on.ca/CropOp/en/field_grain/spec_grains/gama.html).
