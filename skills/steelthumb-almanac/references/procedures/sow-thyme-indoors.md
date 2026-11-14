---
type: Procedure
title: Start common thyme from seed indoors
description: UK seed-to-transplant route with stage-based potting and explicit regional limits.
status: draft
sources:
- id: rhs-thyme-grow
  title: RHS Advice Team — How to Grow Thyme; date unspecified
  resource: https://www.rhs.org.uk/herbs/thyme/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: In spring, scatter thyme seed thinly on moist peat-free seed compost in pots or modules,
      leaving it uncovered.
    applicability:
      conditions: RHS UK spring indoor sowing guidance for thyme, applied to labeled common thyme seed;
        not a named cultivar trial.
    evidence:
    - source_id: rhs-thyme-grow
      relation: supports
      locator: Sowing, second paragraph
  - id: temperature
    kind: recommendation
    statement: Keep the sowing bright at 15–20°C for germination.
    applicability:
      conditions: RHS UK spring indoor sowing guidance for thyme, applied to labeled common thyme seed;
        not a named cultivar trial.
    evidence:
    - source_id: rhs-thyme-grow
      relation: supports
      locator: Sowing, second paragraph
    quantity:
      property: germination_temperature
      unit: degC
      min: 15
      max: 20
      basis: RHS thyme sowing guidance, not a mature-plant climate setting.
  - id: water
    kind: recommendation
    statement: Water regularly without overwatering; thyme seedlings are susceptible to damping off.
    applicability:
      conditions: RHS UK spring indoor sowing guidance for thyme, applied to labeled common thyme seed;
        not a named cultivar trial.
    evidence:
    - source_id: rhs-thyme-grow
      relation: supports
      locator: Sowing, third paragraph
  - id: pot
    kind: recommendation
    statement: At several leaves, transfer each seedling to an individual pot about 7.5 cm in size, using
      peat-free soil-based compost such as John Innes No 2.
    applicability:
      conditions: RHS UK spring indoor sowing guidance for thyme, applied to labeled common thyme seed;
        not a named cultivar trial.
    evidence:
    - source_id: rhs-thyme-grow
      relation: supports
      locator: Sowing, third paragraph
    quantity:
      property: seedling_pot_size
      unit: cm
      value: 7.5
      basis: Approximate source pot size; axis unspecified, not a mature-container minimum.
  - id: outdoors
    kind: recommendation
    statement: Plant outdoors once seedlings are well rooted and growing strongly, after hardening them
      to outdoor conditions.
    applicability:
      conditions: RHS UK spring indoor sowing guidance for thyme, applied to labeled common thyme seed;
        not a named cultivar trial.
    evidence:
    - source_id: rhs-thyme-grow
      relation: supports
      locator: Sowing final sentence and Planting introduction
  relations:
  - predicate: applies_to
    target: /crops/thyme.md
---

# Start common thyme from seed indoors

Start with labeled [common thyme seed](../crops/thyme.md), draining pots or modules, seed compost, water and a bright growing position. Keep the seed lot and sowing date. This UK route is distinct from the [Swedish supplier plan](../guides/thyme-sweden.md); choose an applicable route before sowing.

## Sow and watch emergence

<a id="sow"></a>
In spring, scatter thyme seed thinly on moist peat-free seed compost in pots or modules, leaving it uncovered.[^rhs-thyme-grow]

<a id="temperature"></a>
Keep the sowing bright at 15–20°C for germination.[^rhs-thyme-grow]

<a id="water"></a>
Water regularly without overwatering; thyme seedlings are susceptible to damping off.[^rhs-thyme-grow]

Editorial inspection: observe moisture and emergence separately. If nothing emerges, check the seed lot, actual temperature and sowing setup before assuming disease. If seedlings collapse, record stem and medium condition and seek a local diagnosis rather than treating every loss as damping off. No chemical remedy is supplied here.

## Pot on and establish

<a id="pot"></a>
At several leaves, transfer each seedling to an individual pot about 7.5 cm in size, using peat-free soil-based compost such as John Innes No 2.[^rhs-thyme-grow]

<a id="outdoors"></a>
Plant outdoors once seedlings are well rooted and growing strongly, after hardening them to outdoor conditions.[^rhs-thyme-grow]

Editorial handling: prepare each receiving pot, lift the seedling with its roots supported, settle it into the medium and label it. Avoid treating pot size as a sowing depth. The source does not specify an exact seedling transfer depth or a timed hardening sequence; obtain those handling details from the seed supplier or local nursery when needed.

Continue with the [outdoor planting task](plant-thyme.md) and [ongoing care](tend-thyme.md). Germination is not harvest readiness. Record establishment and new growth before using the [sprig harvest task](harvest-thyme.md); no fixed first-harvest date or germination percentage is promised. Numeric nursery light intensity, fertilizer dose, seed density and automated irrigation remain unresolved. [Sources](../sources/thyme-research.md).


[^rhs-thyme-grow]: [RHS Advice Team — How to Grow Thyme; date unspecified](https://www.rhs.org.uk/herbs/thyme/grow-your-own).
