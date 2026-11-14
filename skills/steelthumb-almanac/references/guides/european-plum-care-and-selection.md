---
type: Guide
title: European plum selection and care decisions
description: Distinguish cultivar compatibility, regional site advice and fruit loss.
status: draft
sources:
- id: rhs-plum
  title: RHS Advice Team — How to grow plums
  resource: https://www.rhs.org.uk/fruit/plums/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose a sunny, sheltered site without waterlogging.
    applicability:
      conditions: UK European-plum guidance; local frost exposure still matters.
    evidence:
    - source_id: rhs-plum
      relation: supports
      locator: Getting Started; Planting
  - id: container
    kind: recommendation
    statement: For a compact plum on suitable dwarfing stock, use a container at least 50 cm wide and
      deep with loam-based compost.
    applicability:
      conditions: RHS UK container branch; cultivar/rootstock selection required.
    evidence:
    - source_id: rhs-plum
      relation: supports
      locator: Planting in a container
    quantity:
      property: minimum_container_width
      unit: cm
      value: 50
      basis: Source minimum width and depth are both 50 cm; width is principal quantity.
  - id: moisture
    kind: recommendation
    statement: Keep container medium evenly moist and do not leave the pot standing in water.
    applicability:
      conditions: UK container-grown plum, including winter drainage.
    evidence:
    - source_id: rhs-plum
      relation: supports
      locator: Watering
  - id: drop
    kind: descriptive
    statement: Insufficient water can cause young plums to drop.
    applicability:
      conditions: Possible cause in UK guidance, not diagnosis of every fruit loss.
    evidence:
    - source_id: rhs-plum
      relation: supports
      locator: Problem Solving
---

# European plum selection and care decisions

Begin with [crop identity and partner selection](../crops/european-plum.md#pollination). Retain the nursery's actual cultivar and rootstock rather than buying by fruit colour alone.

<a id="site"></a>
Choose a sunny, sheltered site without waterlogging.[^rhs-plum]

<a id="container"></a>
For a compact plum on suitable dwarfing stock, use a container at least 50 cm wide and deep with loam-based compost.[^rhs-plum]

<a id="moisture"></a>
Keep container medium evenly moist and do not leave the pot standing in water.[^rhs-plum]

<a id="drop"></a>
Insufficient water can cause young plums to drop.[^rhs-plum]

## Investigate the event that actually occurred

Editorial observation: separate no flowers, flowers without set, and fruit that set then dropped. For no set, review cultivar compatibility, bloom overlap, frost and pollinator access. For later drop, compare root moisture and recent rain/irrigation with visible fruit damage; do not assume every loss needs more water. Recheck remaining fruit after correcting an identified moisture problem. Unexplained damage or canopy decline needs local diagnosis.

## Regional choices remain explicit

The [Minnesota planting branch](../procedures/plant-bare-root-european-plum-minnesota.md) is one establishment route. The [source comparison](../sources/european-plum-research.md) retains contrasting wall-site and pruning advice. Do not merge northern cold-climate and UK calendars into one cutting schedule.

Container geometry alone does not complete potting. Obtain rootstock-specific placement/support and a labeled nutrient program before planting; winter roots and repotting also need evidence. Ground feeding requires local soil/tree assessment. Follow [harvest cues](../procedures/harvest-european-plums.md) while retaining cultivar purpose; drying and preservation are separate tasks.


[^rhs-plum]: [RHS Advice Team — How to grow plums](https://www.rhs.org.uk/fruit/plums/grow-your-own).
