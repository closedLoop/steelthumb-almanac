---
type: Procedure
title: Sow Tabasco pepper seed
description: Supplier sowing settings with a separately attributed RHS seedling handoff.
status: draft
sources:
- id: everwilde-tabasco
  title: Everwilde Farms — Tabasco Hot Pepper Seeds
  resource: https://www.everwilde.com/store/Tabasco-Hot-Pepper-Seeds.html
- id: rhs-chilli-growing
  title: RHS Advice Team — How to grow chilli peppers
  resource: https://www.rhs.org.uk/vegetables/chilli-pepper/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sowing
    kind: recommendation
    statement: Start in peat pots about eight weeks before the last expected spring
      frost; sow 1/4 inch deep at 80–85°F soil temperature until germination.
    applicability:
      conditions: Everwilde Tabasco, frost-based seasonal nursery.
    evidence:
    - source_id: everwilde-tabasco
      relation: supports
      locator: How to Grow — Sowing
  - id: light
    kind: recommendation
    statement: Provide sunlight or grow lighting for 12–16 hours daily.
    applicability:
      conditions: Everwilde Tabasco nursery; light intensity not specified.
    evidence:
    - source_id: everwilde-tabasco
      relation: supports
      locator: How to Grow — Sowing
  - id: seedlings
    kind: recommendation
    statement: After emergence, RHS advises bright light at 16–18°C with evenly moist
      compost; pot seedlings individually at 2–3 cm tall.
    applicability:
      conditions: RHS general chilli nursery guidance; separate from supplier germination
        conditions.
    evidence:
    - source_id: rhs-chilli-growing
      relation: supports
      locator: Sowing
  relations:
  - predicate: applies_to
    target: /crops/capsicum-frutescens-peppers.md
---

# Sow Tabasco pepper seed

Use [identified Tabasco seed](../cultivars/tabasco-everwilde.md), labeled pots, suitable seed-sowing medium, a soil thermometer and a warm, bright nursery. Obtain the medium's watering directions and provider's expected emergence range. Seed quantity per pot and thinning are not specified by the inspected supplier; agree those with the provider before sowing.

<a id="sowing"></a>
The supplier starts seed in peat pots about **eight weeks before the last expected spring frost**, **1/4 inch deep**, at **80–85°F soil temperature until germination**.[^everwilde-tabasco] A different pot material is an adaptation to confirm with the provider, not the quoted route.

<a id="light"></a>
Provide sunlight or grow lighting for **12–16 hours daily**.[^everwilde-tabasco] Duration is not a lamp intensity or distance specification. Log the actual sowing date, soil temperature and emergence.

## Post-emergence handoff

<a id="seedlings"></a>
RHS seedling care: bright light, **16–18°C**, evenly moist compost; pot individually at **2–3 cm**.[^rhs-chilli-growing] This is general chilli guidance linked from the RHS species page, not a tested combination with the supplier method. Do not keep treating the supplier's germination soil temperature as a post-emergence air setpoint.

Before [planting out](plant-frutescens-peppers.md), confirm rooted plant readiness and hardening requirements. If emergence is uneven, compare actual root-zone temperature and moisture among pots and inspect for visible damage. Refer unexplained failure and lot history to the provider; do not repeat treatments or declare seed dead from an invented deadline. Record counts at the agreed next observation.

[Crop hub](../crops/capsicum-frutescens-peppers.md) · [Source boundaries](../sources/frutescens-research.md).

[^everwilde-tabasco]: [Everwilde Farms — Tabasco Hot Pepper Seeds](https://www.everwilde.com/store/Tabasco-Hot-Pepper-Seeds.html).
[^rhs-chilli-growing]: [RHS Advice Team — How to grow chilli peppers](https://www.rhs.org.uk/vegetables/chilli-pepper/grow-your-own).
