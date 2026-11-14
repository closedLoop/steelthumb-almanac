---
type: Procedure
title: Sow and care for salsify in UK ground or containers
description: A coherent RHS sowing layout with differentiated moisture care.
status: draft
sources:
- id: rhs-salsify
  title: RHS Advice Team — How to Grow Salsify
  resource: https://www.rhs.org.uk/vegetables/salsify/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seed
    kind: recommendation
    statement: Direct-sow fresh seed in its final site as UK spring soil warms; avoid transplanting.
    applicability:
      conditions: RHS UK route; transplanting can fork roots.
    evidence:
    - source_id: rhs-salsify
      relation: supports
      locator: Sowing
  - id: site
    kind: recommendation
    statement: Choose sunny, loose, drained ground; remove stones and avoid recently manured soil.
    applicability:
      conditions: Prepared ground branch; container compost specified separately.
    evidence:
    - source_id: rhs-salsify
      relation: supports
      locator: Preparing The Ground; Problem Solving
  - id: depth
    kind: recommendation
    statement: Sow thinly about 1 cm deep in watered drills, with rows 30 cm apart.
    applicability:
      conditions: RHS continuous-drill branch; metric values retained without exact imperial conversion.
    evidence:
    - source_id: rhs-salsify
      relation: supports
      locator: Sowing
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: Approximate; rows 30 cm apart.
  - id: thin
    kind: recommendation
    statement: After emergence, thin gradually to 10 cm between plants.
    applicability:
      conditions: Remove weaker seedlings; continuous-drill branch.
    evidence:
    - source_id: rhs-salsify
      relation: supports
      locator: Sowing
    quantity:
      property: retained_spacing
      unit: cm
      value: 10
      basis: Within-row spacing after thinning.
  - id: container
    kind: recommendation
    statement: Use containers at least 30 cm wide and deep, filled with moist peat-free multipurpose compost.
    applicability:
      conditions: RHS container route; no litre volume or fixed plant count inferred.
    evidence:
    - source_id: rhs-salsify
      relation: supports
      locator: Sowing
    quantity:
      property: container_dimension
      unit: cm
      value: 30
      basis: Minimum width and depth.
  - id: water
    kind: recommendation
    statement: Water dry seedlings, established ground crops in prolonged dry spells, and containers regularly
      through growth.
    applicability:
      conditions: UK route; inspect moisture rather than apply a universal volume.
    evidence:
    - source_id: rhs-salsify
      relation: supports
      locator: Watering
  - id: feed
    kind: recommendation
    statement: RHS does not require additional feeding in its salsify route.
    applicability:
      conditions: Prepared ground or specified potting compost; not nutrient-free media or hydroponics.
    evidence:
    - source_id: rhs-salsify
      relation: supports
      locator: Plant Care
  - id: weeds
    kind: recommendation
    statement: Hoe between rows and hand-weed near plants to avoid damaging root tops.
    applicability:
      conditions: Slow-growing salsify in the RHS route.
    evidence:
    - source_id: rhs-salsify
      relation: supports
      locator: Weeding
  relations:
  - predicate: applies_to
    target: /crops/salsify.md
---

# Sow and care for salsify in UK ground or containers

Gather fresh labeled [salsify](../crops/salsify.md) seed, measuring tools, water and either prepared ground or drained containers and the specified compost. Match the UK seasonal guidance to the actual site; it is not a calendar for every climate.

<a id="seed"></a>
Direct-sow fresh seed in its final site as UK spring soil warms; avoid transplanting.[^rhs-salsify]

<a id="site"></a>
Choose sunny, loose, drained ground; remove stones and avoid recently manured soil.[^rhs-salsify]

<a id="depth"></a>
Sow thinly about 1 cm deep in watered drills, with rows 30 cm apart.[^rhs-salsify]

<a id="thin"></a>
After emergence, thin gradually to 10 cm between plants.[^rhs-salsify]

<a id="container"></a>
Use containers at least 30 cm wide and deep, filled with moist peat-free multipurpose compost.[^rhs-salsify]

<a id="water"></a>
Water dry seedlings, established ground crops in prolonged dry spells, and containers regularly through growth.[^rhs-salsify]

<a id="feed"></a>
RHS does not require additional feeding in its salsify route.[^rhs-salsify]

<a id="weeds"></a>
Hoe between rows and hand-weed near plants to avoid damaging root tops.[^rhs-salsify]

Editorial sequence: prepare and label the area, mark drills, water their bases, distribute seed thinly, cover and monitor emergence. Apply the retained spacing as seedlings establish. In a pot, use a measured layout that fits the container while respecting the retained spacing; any chosen plant count is a layout adaptation, not a tested RHS count. Inspect moisture through the growing season and keep competing weeds small. Fabric bags may need different moisture management; their equivalence is not established.

<a id="investigate"></a>
## Investigate forked or disappointing roots

For forked roots, review transplant history, stones and recent manure against the preparation instructions. Inspect a sample and record whether damage is branching or breakage from lifting. Correct the identified preparation issue for the next sowing; an already forked root is not promised to straighten. For uneven emergence, check seed-lot age and seedbed moisture before reseeding. These are editorial investigations grounded in the source's sowing and preparation warnings, not a full pest or disease diagnosis.

Follow [root harvest](harvest-salsify-roots.md). Named-stock germination conditions and broader climate routes remain open. [Source scope](../sources/salsify-research.md).


[^rhs-salsify]: [RHS Advice Team — How to Grow Salsify](https://www.rhs.org.uk/vegetables/salsify/grow-your-own).
