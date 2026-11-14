---
type: Procedure
title: Care for tomatillos and investigate empty husks
description: Support, moisture, pollinator access and observation-led fruit-set checks.
status: draft
sources:
- id: umn-tomatillo
  title: University of Minnesota Extension — Growing tomatillos and ground cherries in home gardens
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-tomatillos-and-ground-cherries
- id: usu-tomatillo
  title: Kristiane Pedersen and Dan Drost — How to Grow Tomatillos in Your Garden, USU
  resource: https://extension.usu.edu/yardandgarden/research/tomatillos-in-the-garden
- id: usask-tomatillo
  title: University of Saskatchewan Gardening — Tomatillos
  resource: https://gardening.usask.ca/gardening-advice/gardenline-nested-pages/food-plant-pages/vegetables/tomatillos.php
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Maintain even soil moisture and avoid wetting the foliage during irrigation.
    applicability:
      conditions: Minnesota bed guidance; adjust application to soil/weather rather than copying a fixed
        pot volume.
    evidence:
    - source_id: umn-tomatillo
      relation: supports
      locator: Watering
  - id: support
    kind: recommendation
    statement: Use stakes or cages to support the sprawling plants.
    applicability:
      conditions: Garden tomatillos; adjust ties as plants grow.
    evidence:
    - source_id: usu-tomatillo
      relation: supports
      locator: Trellis; Maintenance
  - id: access
    kind: recommendation
    statement: Open or remove crop covers during flowering so pollinating insects can reach flowers.
    applicability:
      conditions: Prairie covered beds; not a complete enclosed-greenhouse pollination protocol.
    evidence:
    - source_id: usask-tomatillo
      relation: supports
      locator: Growing outdoors — Planting instructions, crop covers
  - id: feed
    kind: recommendation
    statement: For containers in soilless potting mix, USask specifies regular 20-20-20 soluble fertilizer
      according to label directions.
    applicability:
      conditions: Container medium, not a recirculating nutrient solution or universal bed feed.
    evidence:
    - source_id: usask-tomatillo
      relation: supports
      locator: Growing outdoors — fertilizer paragraph
  - id: poor-set
    kind: descriptive
    statement: Empty husks can accompany inadequate pollination, temperature extremes or dry conditions.
    applicability:
      conditions: Candidate causes; not a diagnosis from husk appearance.
    evidence:
    - source_id: usu-tomatillo
      relation: supports
      locator: Frequently Asked Questions — empty husks
  relations:
  - predicate: applies_to
    target: /crops/tomatillo.md
---

# Care for tomatillos and investigate empty husks

Begin with [planted tomatillos](plant-tomatillo.md) and the [crop’s pollination plan](../crops/tomatillo.md#partners). Record variety, plant count, flowering dates, recent weather and fertilizer already applied.

<a id="water"></a>
Maintain even soil moisture and avoid wetting the foliage during irrigation.[^umn-tomatillo]

<a id="support"></a>
Use stakes or cages to support the sprawling plants.[^usu-tomatillo]

<a id="access"></a>
Open or remove crop covers during flowering so pollinating insects can reach flowers.[^usask-tomatillo]

<a id="feed"></a>
For containers in soilless potting mix, USask specifies regular 20-20-20 soluble fertilizer according to label directions.[^usask-tomatillo]

<a id="poor-set"></a>
Empty husks can accompany inadequate pollination, temperature extremes or dry conditions.[^usu-tomatillo]

Account for fertilizer already in the potting medium and use the product’s dilution and schedule. Field feeding remains soil-specific. Check pots frequently as weather warms, inspect drainage and adjust water to actual medium moisture. Keep support secure as plants expand.

## Investigate

Separate lack of flowers from flowers producing empty husks. Confirm multiple flowering plants and observe insect access before assuming nutrient deficiency. Check closed covers, moisture history and unusual temperatures independently. If foliage grows vigorously without fruit, review fertilizer use before adding more. Correct an observed constraint and compare later flowers and developing fruit; old empty husks do not prove that the correction failed.

Inspect leaves and roots if growth declines; persistent lesions or wet-soil wilt need local diagnosis. No pesticide treatment is inferred from these symptoms. Continue to [harvest](harvest-tomatillo.md). [Source limits](../sources/tomatillo-research.md).


[^umn-tomatillo]: [University of Minnesota Extension — Growing tomatillos and ground cherries in home gardens](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-tomatillos-and-ground-cherries).
[^usu-tomatillo]: [Kristiane Pedersen and Dan Drost — How to Grow Tomatillos in Your Garden, USU](https://extension.usu.edu/yardandgarden/research/tomatillos-in-the-garden).
[^usask-tomatillo]: [University of Saskatchewan Gardening — Tomatillos](https://gardening.usask.ca/gardening-advice/gardenline-nested-pages/food-plant-pages/vegetables/tomatillos.php).
