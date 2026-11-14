---
type: Procedure
title: Care for arabica coffee under glass
description: A UK protected-container maintenance route for an established arabica plant.
status: draft
sources:
- id: rhs-coffee
  title: RHS — Coffea arabica
  resource: https://www.rhs.org.uk/plants/4159/coffea-arabica/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: medium
    kind: recommendation
    statement: Use peat-free loam-based potting compost with added organic matter.
    applicability:
      conditions: Coffea arabica under glass in UK conditions; purchased established plant.
    evidence:
    - source_id: rhs-coffee
      relation: supports
      locator: How to Grow — Cultivation
  - id: position
    kind: recommendation
    statement: Provide partial shade, moderate to high humidity and protection from draughts.
    applicability:
      conditions: Coffea arabica under glass in UK conditions; purchased established plant.
    evidence:
    - source_id: rhs-coffee
      relation: supports
      locator: Position; How to Grow — Cultivation
  - id: water
    kind: recommendation
    statement: Water freely during active growth and moderately in winter, maintaining drainage.
    applicability:
      conditions: Coffea arabica under glass in UK conditions; purchased established plant.
    evidence:
    - source_id: rhs-coffee
      relation: supports
      locator: Growing Conditions — Moisture; How to Grow — Cultivation
  - id: feed
    kind: recommendation
    statement: During growth, apply balanced liquid feed every two weeks.
    applicability:
      conditions: Coffea arabica under glass in UK conditions; purchased established plant.
    evidence:
    - source_id: rhs-coffee
      relation: supports
      locator: How to Grow — Cultivation
    quantity:
      property: feeding_interval
      unit: week
      value: 2
      basis: RHS protected arabica during growth; product concentration not supplied.
  - id: repot
    kind: recommendation
    statement: Repot in spring every 2–3 years.
    applicability:
      conditions: Coffea arabica under glass in UK conditions; purchased established plant.
    evidence:
    - source_id: rhs-coffee
      relation: supports
      locator: How to Grow — Cultivation
    quantity:
      property: repotting_interval
      unit: year
      min: 2
      max: 3
      basis: RHS protected arabica; inspect actual root and container condition.
  relations:
  - predicate: applies_to
    target: /crops/coffee.md
---

# Care for arabica coffee under glass

Use an identified established Coffea arabica, a container with drainage, suitable compost, water and a balanced liquid fertilizer labeled for the intended use. Record container dimensions and room conditions. The source does not specify a mature pot volume or medium proportions; obtain those inputs for the actual plant before initial potting or major repotting.

<a id="medium"></a>
Use peat-free loam-based potting compost with added organic matter.[^rhs-coffee]

<a id="position"></a>
Provide partial shade, moderate to high humidity and protection from draughts.[^rhs-coffee]

<a id="water"></a>
Water freely during active growth and moderately in winter, maintaining drainage.[^rhs-coffee]

<a id="feed"></a>
During growth, apply balanced liquid feed every two weeks.[^rhs-coffee]

<a id="repot"></a>
Repot in spring every 2–3 years.[^rhs-coffee]

Editorial operation: inspect the compost before each watering, ensure drainage outlets remain open and keep a record of irrigation and feed dilution. Follow the chosen product's concentration instructions; the source's interval alone is not a dose. Have the next suitable container and enough medium ready before removing a plant for repotting.

RHS assigns H1A, a UK protected-culture hardiness category. That classification does not establish an optimum productive temperature, light intensity or fruit yield. Humidity is qualitative here; no numerical humidity target or automated climate program has been established.

<a id="investigate"></a>
## Investigate decline

Editorial triage: distinguish persistently wet compost from a dry rootball, recent draught exposure and visible pests. Record watering, drainage, temperature and any visible insects or webbing. Restore the supported growing conditions where a mismatch is documented, and seek diagnosis if symptoms persist. Observe subsequent leaves and growth rather than treating damaged old leaves as an immediate recovery test. This is a check-and-referral route, not a validated pest treatment.

Productive pruning, flower induction and pollination under glass remain unresolved tasks. A healthy ornamental plant is not proof of a reliable bean crop. [Coffee](../crops/coffee.md) · [Cherry picking](pick-coffee-cherries.md) · [Sources](../sources/coffee-research.md).


[^rhs-coffee]: [RHS — Coffea arabica](https://www.rhs.org.uk/plants/4159/coffea-arabica/details).
