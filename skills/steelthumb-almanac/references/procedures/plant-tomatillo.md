---
type: Procedure
title: Plant tomatillo transplants
description: Separate bed layout and container options for hardened own-root plants.
status: draft
sources:
- id: usu-tomatillo
  title: Kristiane Pedersen and Dan Drost — How to Grow Tomatillos in Your Garden, USU
  resource: https://extension.usu.edu/yardandgarden/research/tomatillos-in-the-garden
- id: umn-tomatillo
  title: University of Minnesota Extension — Growing tomatillos and ground cherries in home gardens
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-tomatillos-and-ground-cherries
- id: usask-tomatillo
  title: University of Saskatchewan Gardening — Tomatillos
  resource: https://gardening.usask.ca/gardening-advice/gardenline-nested-pages/food-plant-pages/vegetables/tomatillos.php
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: bed
    kind: recommendation
    statement: USU spaces transplants 2 feet apart in rows 3 feet apart.
    applicability:
      conditions: Utah transplant bed route, not direct-seeded hills.
    evidence:
    - source_id: usu-tomatillo
      relation: supports
      locator: Planting and Spacing
    quantity:
      property: transplant_spacing
      unit: ft
      value: 2
      basis: Within row; rows 3 feet apart.
  - id: ready
    kind: recommendation
    statement: Minnesota places transplants outdoors after frost danger passes and soil warms.
    applicability:
      conditions: Hardened outdoor stock; not a numeric greenhouse setpoint.
    evidence:
    - source_id: umn-tomatillo
      relation: supports
      locator: Planting — Transplanting, step 8
  - id: pots
    kind: recommendation
    statement: 'Use one plant per draining container: at least 8 L for a small variety or 20 L for a regular
      variety.'
    applicability:
      conditions: Saskatchewan container guidance; multiple containers needed for multiple plants.
    evidence:
    - source_id: usask-tomatillo
      relation: supports
      locator: Growing in containers
    quantity:
      property: regular_variety_minimum_volume
      unit: L
      value: 20
      basis: One plant; small-variety alternative 8 L.
  - id: depth
    kind: recommendation
    statement: Cover the root plug and plant the stem to just below the lowest leaves.
    applicability:
      conditions: Own-root tomatillo transplants in warm soil; not a grafted-plant instruction.
    evidence:
    - source_id: usask-tomatillo
      relation: supports
      locator: Growing outdoors — Planting instructions
  relations:
  - predicate: applies_to
    target: /crops/tomatillo.md
---

# Plant tomatillo transplants

Start with labeled [tomatillo](../crops/tomatillo.md) plants, a full-sun site, water and cages or stakes. Plan multiple plants as described in the crop profile. Bed fertility requires a soil-based recommendation; containers need a draining potting medium and its fertilizer label. This task starts after nursery raising and hardening.

<a id="bed"></a>
USU spaces transplants 2 feet apart in rows 3 feet apart.[^usu-tomatillo]

<a id="ready"></a>
Minnesota places transplants outdoors after frost danger passes and soil warms.[^umn-tomatillo]

<a id="pots"></a>
Use one plant per draining container: at least 8 L for a small variety or 20 L for a regular variety.[^usask-tomatillo]

<a id="depth"></a>
Cover the root plug and plant the stem to just below the lowest leaves.[^usask-tomatillo]

The bed and pot branches come from different regional guides. Choose the appropriate branch, prepare space for the rootball and install support without damaging roots. Water after placing and settling the transplant. Containers require usable geometry and stable support as well as nominal capacity; confirm the labeled variety fits the selected small/regular branch. Fabric-bag performance was not studied by these sources.

Check root-zone moisture and new growth after planting. Persistent wilting in wet soil warrants drainage/root inspection rather than automatic extra watering. Follow [care](care-for-tomatillo.md) for pollinator access and nutrition. Nursery depth/temperature, full hardening and graft-specific planting remain separate research. [Evidence](../sources/tomatillo-research.md).


[^usu-tomatillo]: [Kristiane Pedersen and Dan Drost — How to Grow Tomatillos in Your Garden, USU](https://extension.usu.edu/yardandgarden/research/tomatillos-in-the-garden).
[^umn-tomatillo]: [University of Minnesota Extension — Growing tomatillos and ground cherries in home gardens](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-tomatillos-and-ground-cherries).
[^usask-tomatillo]: [University of Saskatchewan Gardening — Tomatillos](https://gardening.usask.ca/gardening-advice/gardenline-nested-pages/food-plant-pages/vegetables/tomatillos.php).
