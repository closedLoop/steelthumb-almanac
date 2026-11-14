---
type: Procedure
title: 'Plant short snow peas: UK ground route'
description: Direct sowing of short flat-podded varieties with regional temperature and layout scope.
status: draft
sources:
- id: rhs-peas
  title: Royal Horticultural Society — How to grow peas, undated
  resource: https://www.rhs.org.uk/vegetables/peas/grow-your-own
- id: umd-peas
  title: University of Maryland Extension — Growing Green Peas in a Home Garden, updated 9 January 2024
  resource: https://www.extension.umd.edu/resource/growing-green-peas-home-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: For UK outdoor sowing, RHS advises soil around 10°C and avoiding very wet ground.
    applicability:
      conditions: UK guidance; soil temperature, not a universal germination threshold.
    evidence:
    - source_id: rhs-peas
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: soil_temperature
      unit: degC
      value: 10
      basis: Approximate UK outdoor sowing condition.
  - id: layout
    kind: recommendation
    statement: For short varieties, sow three staggered rows in a 15 cm-wide, 5 cm-deep trench, seeds
      about 7.5 cm apart.
    applicability:
      conditions: UK short-variety branch.
    evidence:
    - source_id: rhs-peas
      relation: supports
      locator: Sowing outdoors, shorter varieties
    quantity:
      property: sowing_trench_depth
      unit: cm
      value: 5
      basis: Flat-bottomed sowing trench; other layout settings retained in statement.
  - id: light
    kind: recommendation
    statement: Choose full sun with at least six hours of direct light daily.
    applicability:
      conditions: Maryland pea guidance used as a site-selection input.
    evidence:
    - source_id: umd-peas
      relation: supports
      locator: Planting green pea facts, Planting
    quantity:
      property: minimum_direct_light
      unit: h/day
      value: 6
      basis: Direct sunlight duration; not grow-light photoperiod.
  relations:
  - predicate: applies_to
    target: /crops/snow-pea.md
---

# Plant short snow peas: UK ground route

Select a short snow-pea variety and obtain its expected mature height. Have seed, a prepared draining bed, water, a thermometer and twiggy supports. Nutrient amendments require the site's soil test and local advice; see the [fertility disagreement](../sources/snow-pea-research.md).

<a id="season"></a>
For UK outdoor sowing, RHS advises soil around 10°C and avoiding very wet ground.[^rhs-peas]

<a id="layout"></a>
For short varieties, sow three staggered rows in a 15 cm-wide, 5 cm-deep trench, seeds about 7.5 cm apart.[^rhs-peas]

<a id="light"></a>
Choose full sun with at least six hours of direct light daily.[^umd-peas]

Use the source's outdoor setup rather than copying a seedling-pot or shoot-production density. Mark the trench and stagger seed positions before covering, firming gently and watering. Install supports. RHS separates repeated row groups by the variety's expected height; obtain that input from the packet before laying out multiple groups.[^rhs-peas]

Record sowing and emergence. Where establishment fails, inspect the seed zone and seed condition before repeating the same sowing. Escalate unexplained decay or recurring losses to local plant-health advice; no fungicide or inoculant prescription is established here. Continue [care](care-for-snow-pea.md) and [harvest](harvest-snow-peas.md). [Crop](../crops/snow-pea.md).


[^rhs-peas]: [Royal Horticultural Society — How to grow peas, undated](https://www.rhs.org.uk/vegetables/peas/grow-your-own).
[^umd-peas]: [University of Maryland Extension — Growing Green Peas in a Home Garden, updated 9 January 2024](https://www.extension.umd.edu/resource/growing-green-peas-home-garden).
