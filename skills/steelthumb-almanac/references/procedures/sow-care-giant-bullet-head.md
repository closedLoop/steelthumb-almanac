---
type: Procedure
title: Sow and care for Giant Bullet Head wax melon
description: Warm-soil sowing, moisture and support for a named culinary selection.
status: draft
sources:
- id: baker-wax
  title: Baker Creek — Giant Bullet Head Wax Melon, WX111
  resource: https://www.rareseeds.com/wax-melon-giant-bullet-head
- id: nparks-winter-melon
  title: NParks GardeningSG — Winter Melon, August 18, 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/winter-melon/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: depth
    kind: recommendation
    statement: Sow Giant Bullet Head seed 1 inch deep in fertile, well-drained soil.
    applicability:
      conditions: Baker Creek WX111 supplier instructions.
    evidence:
    - source_id: baker-wax
      relation: supports
      locator: How to Sow and Plant
    quantity:
      property: sowing_depth
      unit: in
      value: 1
      basis: Seed burial depth.
  - id: warm
    kind: recommendation
    statement: For direct sowing, wait until soil reaches at least 70 °F.
    applicability:
      conditions: Baker Creek Giant Bullet Head; also avoid frost.
    evidence:
    - source_id: baker-wax
      relation: supports
      locator: When to Grow
    quantity:
      property: minimum_soil_temperature
      unit: degF
      value: 70
      basis: Direct-sowing soil threshold, not air temperature.
  - id: spacing
    kind: recommendation
    statement: The supplier lists 3 feet between plants.
    applicability:
      conditions: Giant Bullet Head; row width and final vine footprint unspecified.
    evidence:
    - source_id: baker-wax
      relation: supports
      locator: Plant Spacing; How to Sow and Plant
    quantity:
      property: plant_spacing
      unit: ft
      value: 3
      basis: Between plants, not a complete row geometry.
  - id: water
    kind: recommendation
    statement: Keep soil consistently moist during fruit development without waterlogging it.
    applicability:
      conditions: Supplier ground-growing route; amount depends on soil and weather.
    evidence:
    - source_id: baker-wax
      relation: supports
      locator: How to Grow
  - id: support
    kind: recommendation
    statement: Support heavy hanging winter-melon fruit with a cradle on a sturdy trellis.
    applicability:
      conditions: Singapore trellis guidance adapted to this named route; not an engineered load rating.
    evidence:
    - source_id: nparks-winter-melon
      relation: supports
      locator: Growing
  - id: shade
    kind: recommendation
    statement: Protect fruit from direct sun with foliage or a cloth cover.
    applicability:
      conditions: Winter-melon fruit protection; preserve suitable growing light for the vine.
    evidence:
    - source_id: nparks-winter-melon
      relation: supports
      locator: Growing
  relations:
  - predicate: applies_to
    target: /crops/wax-gourd.md
  - predicate: applies_to
    target: /cultivars/giant-bullet-head-wax-melon.md
---

# Sow and care for Giant Bullet Head wax melon

Start with labeled [Giant Bullet Head](../cultivars/giant-bullet-head-wax-melon.md) seed and a [wax-gourd](../crops/wax-gourd.md) site with a sufficiently long frost-free season. Prepare rich, drained ground, water access and space for vigorous vines. Confirm local nutrient needs and a layout before sowing.

<a id="depth"></a>
Sow Giant Bullet Head seed 1 inch deep in fertile, well-drained soil.[^baker-wax]

<a id="warm"></a>
For direct sowing, wait until soil reaches at least 70 °F.[^baker-wax]

<a id="spacing"></a>
The supplier lists 3 feet between plants.[^baker-wax]

<a id="water"></a>
Keep soil consistently moist during fruit development without waterlogging it.[^baker-wax]

<a id="support"></a>
Support heavy hanging winter-melon fruit with a cradle on a sturdy trellis.[^nparks-winter-melon]

<a id="shade"></a>
Protect fruit from direct sun with foliage or a cloth cover.[^nparks-winter-melon]

Editorial sequence: check soil temperature and frost outlook, mark positions, sow and cover seed, label the planting and inspect moisture and emergence. The supplier allows vines to sprawl or climb.[^baker-wax] Its plant spacing does not establish row width, seed count, thinning rules or trellis engineering; obtain those details for the actual layout before scaling.

Mulch and monitor drainage. Use soil-test and product instructions for feeding rather than converting regional hectare rates to a pot dose. Check hanging-fruit supports as fruit grows; the NParks care additions are a disclosed cross-source adaptation, not a trial of this cultivar.

<a id="investigate"></a>
## Investigate poor fruiting

Editorial check: distinguish no flowers from flowers without enlarging fruit. Record flower types, flowering overlap and pollinator access, together with water and temperature conditions. These observations guide further diagnosis; they do not justify automatic fertilizer addition. A complete hand-pollination procedure remains unresearched.

[Harvest](harvest-wax-gourd.md) according to the intended stage. Full nursery, container and controlled-system routes remain open. [Sources and limitations](../sources/wax-gourd-research.md).


[^baker-wax]: [Baker Creek — Giant Bullet Head Wax Melon, WX111](https://www.rareseeds.com/wax-melon-giant-bullet-head).
[^nparks-winter-melon]: [NParks GardeningSG — Winter Melon, August 18, 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/winter-melon/).
