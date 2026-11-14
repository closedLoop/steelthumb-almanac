---
type: Procedure
title: Harvest yacon storage roots in the Peruvian field route
description: INIA field readiness and manual separation of edible roots from propagation crowns.
status: draft
sources:
- id: inia-yacon2019
  title: INIA — Manual de manejo agronómico del yacón (2019)
  resource: https://repositorio.inia.gob.pe/bitstreams/9cdf6af6-5958-4183-8dee-0296eebeec2f/download
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: recommendation
    statement: Use plant drying and cessation of flowering as harvest cues.
    applicability:
      conditions: INIA 2019 Peruvian field guidance, grounded in Cochamarca, Cajamarca; not a global calendar
        or frost-climate storage method.
    evidence:
    - source_id: inia-yacon2019
      relation: supports
      locator: Printed p.16, section 13
  - id: cut
    kind: recommendation
    statement: The day before harvest, cut foliage about 30 cm above the crown.
    applicability:
      conditions: INIA 2019 Peruvian field guidance, grounded in Cochamarca, Cajamarca; not a global calendar
        or frost-climate storage method.
    evidence:
    - source_id: inia-yacon2019
      relation: supports
      locator: Printed p.16, section 13, cutting paragraph
    quantity:
      property: remaining_stem_height
      unit: cm
      value: 30
      basis: Approximate height above plant neck; cutting one day before harvest.
  - id: dig
    kind: recommendation
    statement: Loosen moist soil 25–30 cm from the plant and separate storage roots from the crown.
    applicability:
      conditions: INIA 2019 Peruvian field guidance, grounded in Cochamarca, Cajamarca; not a global calendar
        or frost-climate storage method.
    evidence:
    - source_id: inia-yacon2019
      relation: supports
      locator: Printed pp.16–17, section 13 and Figures 9–10
    quantity:
      property: excavation_offset
      unit: cm
      min: 25
      max: 30
      basis: Distance from plant, not excavation depth.
  relations:
  - predicate: applies_to
    target: /crops/yacon.md
---

# Harvest yacon storage roots in the Peruvian field route


## Scope and prerequisites

For identified [yacon](../crops/yacon.md) in conditions comparable to the Peruvian source. Have a cutting tool, manual digging tool and separate places for edible-root and propagation material. Record cultivar/accession, planting date and seasonal development. Do not transfer this route's maturity cues into an abrupt frost-killed crop without regional advice.

<a id="ready"></a>
Use plant drying and cessation of flowering as harvest cues.[^inia-yacon2019]

<a id="cut"></a>
The day before harvest, cut foliage about 30 cm above the crown.[^inia-yacon2019]

<a id="dig"></a>
Loosen moist soil 25–30 cm from the plant and separate storage roots from the crown.[^inia-yacon2019]

## Inspect and follow up

Editorial handling: expose enough of the root cluster to distinguish fleshy storage roots from the bud-bearing crown before separation. Record cuts, breaks and decay separately from sound roots. This procedure does not diagnose rot from appearance, authorize eating damaged material, or establish a storage period. Keep any proposed propagation stock identified for a separately researched handling method.

The [maritime route](grow-yacon-maritime.md) uses a different seasonal context. Do not average their excavation settings or treat the Peruvian crop interval as a guarantee elsewhere. [Peruvian planting/care](plant-care-yacon-andes.md) now covers crown sizing and explicit layout; soil-cover depth, nutrient inputs and storage require further work; [source notes](../sources/yacon-research.md) retain the unresolved details.


[^inia-yacon2019]: [INIA — Manual de manejo agronómico del yacón (2019)](https://repositorio.inia.gob.pe/bitstreams/9cdf6af6-5958-4183-8dee-0296eebeec2f/download).
