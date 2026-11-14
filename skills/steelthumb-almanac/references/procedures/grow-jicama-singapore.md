---
type: Procedure
title: Establish and care for jicama in Singapore
description: A soil-grown tropical route with explicit seed-depth, feeding and container-layout inputs.
status: draft
sources:
- id: nparks-grow
  title: NParks — Bang Kwang (2023)
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/bang-kwang/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: light
    kind: recommendation
    statement: Choose full sun with at least 6 hours of direct sunlight daily.
    applicability:
      conditions: NParks Singapore home-garden guidance, seed-grown Pachyrhizus erosus in soil.
    evidence:
    - source_id: nparks-grow
      relation: supports
      locator: Sun and soil needs
    quantity:
      property: minimum_direct_sun
      unit: hour/day
      value: 6
      basis: Singapore full-sun branch; indirect-light alternative not combined.
  - id: soil
    kind: recommendation
    statement: Use loamy soil in the ground, or a pot with at least 30 cm soil depth.
    applicability:
      conditions: NParks Singapore home-garden guidance, seed-grown Pachyrhizus erosus in soil.
    evidence:
    - source_id: nparks-grow
      relation: supports
      locator: Sun and soil needs
    quantity:
      property: minimum_pot_soil_depth
      unit: cm
      value: 30
      basis: Rooting-medium depth, not seed burial depth or container diameter.
  - id: spacing
    kind: recommendation
    statement: Direct-sow seeds 15–30 cm apart.
    applicability:
      conditions: NParks Singapore home-garden guidance, seed-grown Pachyrhizus erosus in soil.
    evidence:
    - source_id: nparks-grow
      relation: supports
      locator: Sowing Seeds
    quantity:
      property: seed_spacing
      unit: cm
      min: 15
      max: 30
      basis: Singapore soil/pot sowing guidance; row spacing and pot count unspecified.
  - id: water
    kind: recommendation
    statement: Keep the seedbed damp; water regularly during growth and mulch the base to limit drying.
    applicability:
      conditions: NParks Singapore home-garden guidance, seed-grown Pachyrhizus erosus in soil.
    evidence:
    - source_id: nparks-grow
      relation: supports
      locator: Sowing Seeds; Sun and soil needs
  - id: support
    kind: recommendation
    statement: Train the vine onto a light trellis and remove dead leaves and vines to improve light and
      ventilation.
    applicability:
      conditions: NParks Singapore home-garden guidance, seed-grown Pachyrhizus erosus in soil.
    evidence:
    - source_id: nparks-grow
      relation: supports
      locator: Growing
  - id: seedling-protection
    kind: recommendation
    statement: Protect young plants from snails and birds with cloches or netting.
    applicability:
      conditions: NParks Singapore home-garden guidance, seed-grown Pachyrhizus erosus in soil.
    evidence:
    - source_id: nparks-grow
      relation: supports
      locator: Sowing Seeds
  - id: timing
    kind: recommendation
    statement: NParks gives approximately five months after sowing as a harvest point.
    applicability:
      conditions: NParks Singapore home-garden guidance, seed-grown Pachyrhizus erosus in soil.
    evidence:
    - source_id: nparks-grow
      relation: supports
      locator: Harvesting
    quantity:
      property: approximate_harvest_age
      unit: month
      value: 5
      basis: From sowing, Singapore narrative; harvest-cycle table gives five to six months.
  relations:
  - predicate: applies_to
    target: /crops/jicama.md
---

# Establish and care for jicama in Singapore

## Scope and prerequisites

Use identified [jicama](../crops/jicama.md) seed, a trellis, water access and a suitable bed or container. Before sowing, obtain the seed supplier's depth instructions and a soil/medium-based fertilizer plan with a product rate. Pot width, drainage arrangement, medium formulation and plants per pot remain inputs; the supported depth alone is not a complete container design. This route does not borrow northern indoor-start timing.

<a id="light"></a>
Choose full sun with at least 6 hours of direct sunlight daily.[^nparks-grow]

<a id="soil"></a>
Use loamy soil in the ground, or a pot with at least 30 cm soil depth.[^nparks-grow]

<a id="spacing"></a>
Direct-sow seeds 15–30 cm apart.[^nparks-grow]

<a id="water"></a>
Keep the seedbed damp; water regularly during growth and mulch the base to limit drying.[^nparks-grow]

<a id="support"></a>
Train the vine onto a light trellis and remove dead leaves and vines to improve light and ventilation.[^nparks-grow]

<a id="seedling-protection"></a>
Protect young plants from snails and birds with cloches or netting.[^nparks-grow]

<a id="timing"></a>
NParks gives approximately five months after sowing as a harvest point.[^nparks-grow]

## Check problems and continue

Editorial inspection workflow: if seedlings disappear or show missing tissue, inspect for snails and bird access before selecting the protective cover above. Record fresh damage and revisit protected plants; do not call all missing seedlings pest damage without checking germination and moisture. For wilt, record heat, soil moisture and drainage before changing irrigation; unexplained persistent wilt needs local diagnosis. The source's broad heat-stress explanation does not rule out other causes.

Use observations to choose water quantity; “damp” is not a fixed daily dose regardless of rain. Fertilizer composition and dose remain local inputs rather than an inferred zero-nitrogen prescription. Record sowing date and stock identity, then use the [lifting guide](lift-jicama.md). The calendar estimate is not proof of root size or quality.

The ground route is partial until seed depth and fertility inputs are resolved. Container guidance is partial until layout, drainage and medium are specified. NParks' same-page table gives a wider harvest interval than its narrative; retain that uncertainty instead of a deadline.


[^nparks-grow]: [NParks — Bang Kwang (2023)](https://gardeningsg.nparks.gov.sg/gardening-resource-library/bang-kwang/).
