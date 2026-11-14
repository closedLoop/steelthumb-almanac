---
type: Procedure
title: 'Plant and care for mashua: INIA Andean route'
description: Regional physical establishment and earthing operations with local nutrient inputs required.
status: draft
sources:
- id: inia-mashua2023
  title: Delia Yepez-Ccama and Luis A. Tumpay-Sucno — Guía de manejo agronómico de mashua para conservación
    ex situ, INIA, March 2023
  resource: https://repositorio.inia.gob.pe/server/api/core/bitstreams/09437a44-e9a6-4f8e-a3e8-f431d0035033/content
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: recommendation
    statement: Exclude dehydrated, very small, pest-damaged or visibly diseased planting tubers.
    applicability:
      conditions: INIA 2023 Peruvian ex situ conservation-field guidance; local stock and soil context,
        not universal cultivar suitability.
    evidence:
    - source_id: inia-mashua2023
      relation: supports
      locator: Printed p. 21, §4.2.1
  - id: spacing
    kind: recommendation
    statement: Place planting tubers 30 cm apart.
    applicability:
      conditions: INIA 2023 Peruvian ex situ conservation-field guidance; local stock and soil context,
        not universal cultivar suitability.
    evidence:
    - source_id: inia-mashua2023
      relation: supports
      locator: Printed p. 21, §4.2.4
    quantity:
      property: in_row_spacing
      unit: cm
      value: 30
      basis: Along furrow, regional conservation layout.
  - id: rows
    kind: recommendation
    statement: Space furrows 90 cm apart.
    applicability:
      conditions: INIA 2023 Peruvian ex situ conservation-field guidance; local stock and soil context,
        not universal cultivar suitability.
    evidence:
    - source_id: inia-mashua2023
      relation: supports
      locator: Printed p. 21, §4.2.4
    quantity:
      property: furrow_spacing
      unit: cm
      value: 90
      basis: Regional conservation layout.
  - id: orientation
    kind: recommendation
    statement: Set tubers at the furrow bottom with sprouts upward.
    applicability:
      conditions: INIA 2023 Peruvian ex situ conservation-field guidance; local stock and soil context,
        not universal cultivar suitability.
    evidence:
    - source_id: inia-mashua2023
      relation: supports
      locator: Printed p. 21, §4.2.5
  - id: cover
    kind: recommendation
    statement: The guide specifies a soil layer up to 20 cm over planting tubers.
    applicability:
      conditions: INIA 2023 Peruvian ex situ conservation-field guidance; local stock and soil context,
        not universal cultivar suitability.
    evidence:
    - source_id: inia-mashua2023
      relation: supports
      locator: Printed p. 21, §4.2.6
    quantity:
      property: maximum_soil_cover
      unit: cm
      value: 20
      basis: Source upper limit, not a defined minimum or furrow depth.
  - id: weed
    kind: recommendation
    statement: Keep weeds controlled through at least the first earthing-up.
    applicability:
      conditions: INIA 2023 Peruvian ex situ conservation-field guidance; local stock and soil context,
        not universal cultivar suitability.
    evidence:
    - source_id: inia-mashua2023
      relation: supports
      locator: Printed p. 23, §5.1
  - id: earth
    kind: recommendation
    statement: Earth up when plants are 20–25 cm tall.
    applicability:
      conditions: INIA 2023 Peruvian ex situ conservation-field guidance; local stock and soil context,
        not universal cultivar suitability.
    evidence:
    - source_id: inia-mashua2023
      relation: supports
      locator: Printed p. 24, §5.2
    quantity:
      property: plant_height_at_first_earthing
      unit: cm
      min: 20
      max: 25
      basis: Height trigger, not days after planting.
  - id: second
    kind: recommendation
    statement: Earth up again 30–45 days after the first operation.
    applicability:
      conditions: INIA 2023 Peruvian ex situ conservation-field guidance; local stock and soil context,
        not universal cultivar suitability.
    evidence:
    - source_id: inia-mashua2023
      relation: supports
      locator: Printed p. 24, §5.3
    quantity:
      property: second_earthing_interval
      unit: day
      min: 30
      max: 45
      basis: Elapsed from first earthing; tuberization phase.
  relations:
  - predicate: applies_to
    target: /crops/mashua.md
---

# Plant and care for mashua: INIA Andean route

Use identified [mashua](../crops/mashua.md), prepared soil, a water supply, labels and hand tools. Resolve local season and nutrition with the stock supplier or regional adviser before planting. This field method is separate from the [maritime layout](plant-care-mashua-maritime.md).

<a id="stock"></a>
Exclude dehydrated, very small, pest-damaged or visibly diseased planting tubers.[^inia-mashua2023]

<a id="spacing"></a>
Place planting tubers 30 cm apart.[^inia-mashua2023]

<a id="rows"></a>
Space furrows 90 cm apart.[^inia-mashua2023]

<a id="orientation"></a>
Set tubers at the furrow bottom with sprouts upward.[^inia-mashua2023]

<a id="cover"></a>
The guide specifies a soil layer up to 20 cm over planting tubers.[^inia-mashua2023]

<a id="weed"></a>
Keep weeds controlled through at least the first earthing-up.[^inia-mashua2023]

<a id="earth"></a>
Earth up when plants are 20–25 cm tall.[^inia-mashua2023]

<a id="second"></a>
Earth up again 30–45 days after the first operation.[^inia-mashua2023]

## Resolve season and inputs

The manual links planting to local rain availability. Confirm the actual season and irrigation need for the site; do not export its calendar to another hemisphere. The stated cover is an upper limit: obtain a locally appropriate cover within that limit rather than inventing a minimum. Retain the chosen measurement in the planting record.

Nutrient amounts are not adopted. The manual’s compost amount per plant does not reconcile with its hectare total at the stated layout. Obtain a soil-based program and clarification before scaling any rate. Its fixed irrigation intervals are not a substitute for rain and soil-moisture assessment.

## Monitor and finish

Editorial routine: inspect emergence, root-zone moisture and weed competition; record plant height and each earthing date. Mound soil around bases without deliberately cutting into the developing tuber zone. If emergence fails, distinguish missing shoots from shoots that emerged then declined; check stock and moisture before adding fertilizer. Persistent decline needs regional diagnosis and subsequent observation.

Continue to [regional harvest](harvest-mashua-andes.md). Yield, chemical pest control, disease-free certification and transfer to containers or soilless systems are not established. [Source notes](../sources/mashua-research.md).


[^inia-mashua2023]: [Delia Yepez-Ccama and Luis A. Tumpay-Sucno — Guía de manejo agronómico de mashua para conservación ex situ, INIA, March 2023](https://repositorio.inia.gob.pe/server/api/core/bitstreams/09437a44-e9a6-4f8e-a3e8-f431d0035033/content).
