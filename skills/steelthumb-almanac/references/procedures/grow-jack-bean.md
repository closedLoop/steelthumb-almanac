---
type: Procedure
title: Establish and observe jack bean through mature collection
description: 'Partial ground route: food-purpose planting layout, seasonal observations and mature collection.'
status: draft
sources:
- id: usda-jack
  title: C. M. Sheahan — Jack bean plant guide, USDA NRCS, published March 2013
  resource: https://plants.usda.gov/DocumentLibrary/plantguide/pdf/pg_caen4.pdf
- id: echo-jack
  title: ECHO — Canavalia ensiformis Plant Information Sheet
  resource: https://www.echocommunity.org/km/resources/4e11076f-7a5e-4ca6-a9be-7e1f3db0fd39.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Grow jack bean in sun or light shade; avoid excessively wet soil.
    applicability:
      conditions: General jack-bean advisory; not a measured irrigation schedule.
    evidence:
    - source_id: usda-jack
      relation: supports
      locator: PDF page 2, Adaptation and Establishment
  - id: sow
    kind: recommendation
    statement: ECHO’s food-crop layout uses 2–3 cm depth, plants 30–45 cm apart and rows 60–90 cm apart.
    applicability:
      conditions: Canavalia ensiformis food-purpose field layout, distinct from cover-crop broadcasting.
    evidence:
    - source_id: echo-jack
      relation: supports
      locator: PDF page 1, planting paragraph
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 3
      basis: Depth below soil surface; other layout dimensions retained in statement.
  - id: daylength
    kind: descriptive
    statement: ECHO describes bushier short-day growth, vining long-day growth and flowering as days shorten.
    applicability:
      conditions: General advisory without identified cultivar; confirm local seed response.
    evidence:
    - source_id: echo-jack
      relation: supports
      locator: PDF page 1, Day Length Sensitivity
  - id: problems
    kind: descriptive
    statement: ECHO lists root rot, stem borers and leaf-eating beetles as potential problems.
    applicability:
      conditions: Possible problems, not diagnosis of an observed plant.
    evidence:
    - source_id: echo-jack
      relation: supports
      locator: PDF page 1, pests and diseases paragraph
  - id: collect
    kind: recommendation
    statement: For mature seed collection, cut the plant when pods are brown and dry.
    applicability:
      conditions: Mature jack-bean collection only; not food clearance or a complete drying/storage method.
    evidence:
    - source_id: echo-jack
      relation: supports
      locator: PDF page 1, harvest and seed production paragraph
  relations:
  - predicate: applies_to
    target: /crops/jack-bean.md
---

# Establish and observe jack bean through mature collection

## Purpose and prerequisites

Retain authenticated jack-bean seed, intended purpose and supplier instructions. Have a measured bed, depth marker, labels, water access and cutting tools for eventual collection. Resolve season length, local watering and nutrition with applicable advice before treating this as a complete food-production plan. Read the [food boundary guide](../guides/canavalia-food-boundaries.md) before assuming the harvest will be edible.

## Establish and monitor

<a id="site"></a>
Grow jack bean in sun or light shade; avoid excessively wet soil.[^usda-jack]

<a id="sow"></a>
ECHO’s food-crop layout uses 2–3 cm depth, plants 30–45 cm apart and rows 60–90 cm apart.[^echo-jack]

<a id="daylength"></a>
ECHO describes bushier short-day growth, vining long-day growth and flowering as days shorten.[^echo-jack]

<a id="problems"></a>
ECHO lists root rot, stem borers and leaf-eating beetles as potential problems.[^echo-jack]

<a id="collect"></a>
For mature seed collection, cut the plant when pods are brown and dry.[^echo-jack]

Editorial execution: mark the chosen row and plant spacing, sow at the supported depth, cover and label the planting date. Record emergence and the actual stand rather than assuming every seed survives. Record growth habit and flowering dates with cultivar identity; if flowering is delayed, compare that record with day length and supplier expectations. The source’s seasonal pattern does not establish a day-neutral cultivar.

Editorial investigation: distinguish damaged leaves from stem injury or declining plants with affected roots. Photograph the affected organ and compare nearby healthy plants; inspect root-zone moisture and recent watering. Seek local diagnosis before assigning a pest or disease or selecting treatment. The sources do not provide a complete diagnostic key or pesticide route. Revisit after any identified cause is addressed and record new damage separately from old injury.

Keep collected pods labeled by planting lot and separate from material destined for food. Collection does not establish drying endpoints, storage life, toxin removal or germination quality. A young-pod route needs its own physical harvest and preparation evidence; do not wait for the mature cue when the intended product is immature pods. Containers and controlled environments require separate settings. [Crop hub](../crops/jack-bean.md) · [Source limitations](../sources/canavalia-research.md).


[^usda-jack]: [C. M. Sheahan — Jack bean plant guide, USDA NRCS, published March 2013](https://plants.usda.gov/DocumentLibrary/plantguide/pdf/pg_caen4.pdf).
[^echo-jack]: [ECHO — Canavalia ensiformis Plant Information Sheet](https://www.echocommunity.org/km/resources/4e11076f-7a5e-4ca6-a9be-7e1f3db0fd39.pdf).
