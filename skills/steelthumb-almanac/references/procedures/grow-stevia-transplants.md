---
type: Procedure
title: Grow stevia transplants for leaves
description: Annual ground route and a partial container branch from supplier guidance.
status: draft
sources:
- id: jss-stevia
  title: Johnny’s Selected Seeds — Stevia, product 2305
  resource: https://www.johnnyseeds.com/herbs/stevia/stevia-herb-seed-2305.html
- id: uky-stevia
  title: Cheryl Kaiser and Matt Ernst — Stevia, CCD-CP-55, August 2017, University of Kentucky
  resource: https://ccd.uky.edu/sites/default/files/2024-11/ccd-cp-055_stevia.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: timing
    kind: recommendation
    statement: Transplant outside after the last frost; this supplier route also calls for protection
      below 45°F.
    applicability:
      conditions: Johnny’s product 2305, unnamed open-pollinated Stevia rebaudiana; annual growing route.
    evidence:
    - source_id: jss-stevia
      relation: supports
      locator: Sowing
    quantity:
      property: supplier_cold_protection_threshold
      unit: degF
      value: 45
      basis: Supplier warning, not a proven lethal threshold for every genotype.
  - id: spacing
    kind: recommendation
    statement: Set field transplants 12 inches apart.
    applicability:
      conditions: Johnny’s product 2305, unnamed open-pollinated Stevia rebaudiana; annual growing route.
    evidence:
    - source_id: jss-stevia
      relation: supports
      locator: Sowing; Plant Spacing
    quantity:
      property: plant_spacing
      unit: in
      value: 12
      basis: Supplier annual route; row access must be planned separately.
  - id: pot
    kind: recommendation
    statement: Choose a container at least 14 inches across, with well-drained growing medium.
    applicability:
      conditions: Johnny’s product 2305, unnamed open-pollinated Stevia rebaudiana; annual growing route.
    evidence:
    - source_id: jss-stevia
      relation: supports
      locator: Sowing
    quantity:
      property: minimum_container_width
      unit: in
      value: 14
      basis: Minimum width only; depth, volume and mature plant count not specified.
  - id: light
    kind: recommendation
    statement: Provide sun or partial shade; container plants or plants in very hot southern locations
      may need afternoon shade.
    applicability:
      conditions: Johnny’s product 2305, unnamed open-pollinated Stevia rebaudiana; annual growing route.
    evidence:
    - source_id: jss-stevia
      relation: supports
      locator: Light Preference
  - id: water
    kind: recommendation
    statement: Keep the growing medium evenly moist and avoid nitrogen-rich fertilizers.
    applicability:
      conditions: Johnny’s product 2305, unnamed open-pollinated Stevia rebaudiana; annual growing route.
    evidence:
    - source_id: jss-stevia
      relation: supports
      locator: Sowing; Soil Requirements
  relations:
  - predicate: applies_to
    target: /crops/stevia.md
---


# Grow stevia transplants for leaves

Begin with established, identified nursery plants and a frost-free planting window. Prepare a drained site and dependable water. Gradually acclimating nursery plants and setting them at their existing rootball level are editorial transplant implementation; exact hardening duration is not established here.

<a id="timing"></a>
Transplant outside after the last frost; this supplier route also calls for protection below 45°F.[^jss-stevia]

<a id="spacing"></a>
Set field transplants 12 inches apart.[^jss-stevia]

<a id="pot"></a>
Choose a container at least 14 inches across, with well-drained growing medium.[^jss-stevia]

<a id="light"></a>
Provide sun or partial shade; container plants or plants in very hot southern locations may need afternoon shade.[^jss-stevia]

<a id="water"></a>
Keep the growing medium evenly moist and avoid nitrogen-rich fertilizers.[^jss-stevia]

For ground planting, mark positions, remove nursery containers gently, plant and water to settle. Plan access between rows separately from within-row spacing. For containers, the width recommendation alone does not select a complete pot: obtain depth, plant count and a suitable potting-medium specification for the actual material. A one-plant pot is not asserted as a tested optimum.

Inspect moisture regularly and water according to actual drying and drainage. No measured irrigation volume or complete nutrient formula is supplied. Use local soil/medium information and the chosen product label to resolve feeding; do not treat “avoid nitrogen-rich fertilizer” as “never supply nutrients.”

## Investigate weak growth

Editorial check: inspect the root zone for persistent wetness or drying, review recent cold or heat exposure, and examine foliage for pests. Kentucky's profile reports greenhouse aphids, thrips and whiteflies; a species diagnosis still needs an actual inspection.[^uky-stevia] Correct a documented environmental mismatch and observe subsequent growth. Persistent decline, spots or suspected pests require local diagnosis before treatment.

No winter survival promise is made. [Harvest](harvest-stevia-leaves.md) · [Stevia](../crops/stevia.md) · [Sources](../sources/stevia-research.md).


[^jss-stevia]: [Johnny’s Selected Seeds — Stevia, product 2305](https://www.johnnyseeds.com/herbs/stevia/stevia-herb-seed-2305.html).
[^uky-stevia]: [Cheryl Kaiser and Matt Ernst — Stevia, CCD-CP-55, August 2017, University of Kentucky](https://ccd.uky.edu/sites/default/files/2024-11/ccd-cp-055_stevia.pdf).
