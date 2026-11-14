---
type: Procedure
title: Pre-root arracacha in a Brazilian nursery bed
description: Soil-nursery management and transplant selection from prepared offsets, with remaining setup
  inputs.
status: draft
sources:
- id: embrapa-arr2021
  title: 'Embrapa — Mandioquinha-salsa: sistema de produção (2021)'
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1132911/1/Sistema-de-Producao-1-12-jul-2021-internet.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: bed
    kind: recommendation
    statement: Use light soil in nursery beds about 10 cm high and 1 m wide; avoid sites previously used
      for other vegetables.
    applicability:
      conditions: Embrapa 2021 Brazilian soil-nursery pre-rooting route, using prepared crown offsets;
        not water pre-sprouting or a complete greenhouse root crop.
    evidence:
    - source_id: embrapa-arr2021
      relation: supports
      locator: Printed p.26, nursery bed paragraph
    quantity:
      property: nursery_bed_height
      unit: cm
      value: 10
      basis: Approximate bed height, not offset burial depth; width about 1 m.
  - id: spacing
    kind: recommendation
    statement: Space prepared offsets 5–10 cm apart in the nursery.
    applicability:
      conditions: Embrapa 2021 Brazilian soil-nursery pre-rooting route, using prepared crown offsets;
        not water pre-sprouting or a complete greenhouse root crop.
    evidence:
    - source_id: embrapa-arr2021
      relation: supports
      locator: Printed p.25, Pré-enraizamento de mudas
    quantity:
      property: nursery_spacing
      unit: cm
      min: 5
      max: 10
      basis: Distance between offsets in pre-rooting beds, not field spacing.
  - id: moisture
    kind: recommendation
    statement: Keep the surface moist until rooting begins; adjust irrigation to weather and control weeds.
    applicability:
      conditions: Embrapa 2021 Brazilian soil-nursery pre-rooting route, using prepared crown offsets;
        not water pre-sprouting or a complete greenhouse root crop.
    evidence:
    - source_id: embrapa-arr2021
      relation: supports
      locator: Printed p.26, irrigation paragraph
  - id: protection
    kind: recommendation
    statement: Use greenhouse or tunnel protection against severe cold; in hot, excessively rainy periods,
      use shade-screen cover with open sides.
    applicability:
      conditions: Embrapa 2021 Brazilian soil-nursery pre-rooting route, using prepared crown offsets;
        not water pre-sprouting or a complete greenhouse root crop.
    evidence:
    - source_id: embrapa-arr2021
      relation: supports
      locator: Printed p.27, opening paragraph
  - id: inspect
    kind: recommendation
    statement: Sample plants for numerous roots before deciding to transplant.
    applicability:
      conditions: Embrapa 2021 Brazilian soil-nursery pre-rooting route, using prepared crown offsets;
        not water pre-sprouting or a complete greenhouse root crop.
    evidence:
    - source_id: embrapa-arr2021
      relation: supports
      locator: Printed p.27, transplant paragraph
  - id: timing
    kind: recommendation
    statement: The guide gives transplant windows starting at 15–25 days in summer or 35–45 days in winter,
      subject to root inspection.
    applicability:
      conditions: Embrapa 2021 Brazilian soil-nursery pre-rooting route, using prepared crown offsets;
        not water pre-sprouting or a complete greenhouse root crop.
    evidence:
    - source_id: embrapa-arr2021
      relation: supports
      locator: Printed p.27, transplant paragraph
    quantity:
      property: summer_nursery_period
      unit: day
      min: 15
      max: 25
      basis: From nursery establishment; winter window 35–45 days separately stated, not harvest maturity.
  - id: lift
    kind: recommendation
    statement: Select healthy, vigorous plants without flowering stems and lift them with a heavy hoe
      for field transplanting.
    applicability:
      conditions: Embrapa 2021 Brazilian soil-nursery pre-rooting route, using prepared crown offsets;
        not water pre-sprouting or a complete greenhouse root crop.
    evidence:
    - source_id: embrapa-arr2021
      relation: supports
      locator: Printed p.27, selection and transplant paragraphs
  relations:
  - predicate: applies_to
    target: /crops/arracacha.md
---

# Pre-root arracacha in a Brazilian nursery bed


## Scope and starting inputs

For labeled [arracacha](../crops/arracacha.md) crown offsets already prepared by a competent supplier or a separately established stock-preparation method. Obtain offset preparation, sanitation, orientation and nursery insertion-depth instructions before planting. This procedure does not turn a harvested food root into planting stock or supply a complete mother-stock cutting protocol. It begins with prepared material and irrigation access.

## Establish and manage the nursery

<a id="bed"></a>
Use light soil in nursery beds about 10 cm high and 1 m wide; avoid sites previously used for other vegetables.[^embrapa-arr2021]

<a id="spacing"></a>
Space prepared offsets 5–10 cm apart in the nursery.[^embrapa-arr2021]

<a id="moisture"></a>
Keep the surface moist until rooting begins; adjust irrigation to weather and control weeds.[^embrapa-arr2021]

<a id="protection"></a>
Use greenhouse or tunnel protection against severe cold; in hot, excessively rainy periods, use shade-screen cover with open sides.[^embrapa-arr2021]

The bed dimensions describe nursery geometry, not container volume or production-bed depth. Choose a workable irrigation delivery setup and inspect actual moisture rather than translating the guidance into a universal watering volume. Nursery fertility remains a local soil/stock-management input.

## Inspect, select and transfer

<a id="inspect"></a>
Sample plants for numerous roots before deciding to transplant.[^embrapa-arr2021]

<a id="timing"></a>
The guide gives transplant windows starting at 15–25 days in summer or 35–45 days in winter, subject to root inspection.[^embrapa-arr2021]

<a id="lift"></a>
Select healthy, vigorous plants without flowering stems and lift them with a heavy hoe for field transplanting.[^embrapa-arr2021]

The original root-length wording is a minimum expressed as a range; this draft does not turn it into a single precise threshold. Obtain stock-specific interpretation if the sampled roots are marginal. The seasonal windows are checkpoints, not guaranteed readiness dates.

Move selected plants to the [field transplant and care procedure](transplant-care-arracacha-brazil.md), which owns collar placement and subsequent irrigation. Record nursery date, selected material, root development, rejected plants and transplant date. Keep rejected flowering or declining plants out of that selected batch; investigate unexplained losses with local diagnosis rather than attributing them to a pathogen from appearance alone.

## Evidence boundaries

This 2021 nursery branch differs from the older source's bed height and timing. Do not average the two versions. [Source comparison](../sources/arracacha-research.md#nursery-follow-up) records that difference. Shelter during propagation does not establish a full greenhouse food-production route. Nursery insertion depth and initial stock preparation remain unresolved inputs; where these cannot be obtained, use supplied pre-rooted plants and begin at field transplanting.


[^embrapa-arr2021]: [Embrapa — Mandioquinha-salsa: sistema de produção (2021)](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1132911/1/Sistema-de-Producao-1-12-jul-2021-internet.pdf).
