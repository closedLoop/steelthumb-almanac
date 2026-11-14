---
type: Procedure
title: Plant and care for rooted chive clumps
description: Ground and container setup with separate moisture and nutrient decisions.
status: draft
sources:
- id: umn-chives
  title: Jill MacKenzie and Shirley Mah Kooyman — Growing chives in home gardens, UMN, reviewed 2026
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-chives
- id: rhs-chives
  title: RHS Advice Team — How to Grow Chives
  resource: https://www.rhs.org.uk/herbs/chives/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: In Minnesota, plant rooted clumps in spring after frost danger has passed.
    applicability:
      conditions: Regional transplant route; not a worldwide frost-hardiness threshold.
    evidence:
    - source_id: umn-chives
      relation: supports
      locator: Growing outdoors
  - id: site
    kind: recommendation
    statement: Choose sun or partial shade with fertile, moisture-retentive soil that does not waterlog.
    applicability:
      conditions: RHS ground branch.
    evidence:
    - source_id: rhs-chives
      relation: supports
      locator: Planting
  - id: pot
    kind: recommendation
    statement: Use peat-free soil-based compost in a container at least 20 cm wide and deep.
    applicability:
      conditions: RHS container branch; not a fixed litre volume.
    evidence:
    - source_id: rhs-chives
      relation: supports
      locator: Planting
    quantity:
      property: minimum_container_dimension
      unit: cm
      value: 20
      basis: Minimum width and depth.
  - id: plant
    kind: recommendation
    statement: Space clumps at least 15 cm apart, replant at their previous level, firm and water well.
    applicability:
      conditions: RHS rooted-clump route.
    evidence:
    - source_id: rhs-chives
      relation: supports
      locator: Planting, final paragraph
    quantity:
      property: minimum_clump_spacing
      unit: cm
      value: 15
      basis: Between rooted clumps, not individual shoots or seeds.
  - id: water
    kind: recommendation
    statement: Water new ground plants in dry spells and established ones in exceptional prolonged drought;
      keep pot compost evenly moist during growth.
    applicability:
      conditions: RHS UK moisture guidance; adapt observation to actual rainfall and root-zone condition.
    evidence:
    - source_id: rhs-chives
      relation: supports
      locator: Watering
  - id: feed
    kind: recommendation
    statement: UMN advises liquid fertilizer at half the label strength every four to six weeks for container
      chives.
    applicability:
      conditions: Outdoor containers or sunny indoor window; actual product and base label rate required.
    evidence:
    - source_id: umn-chives
      relation: supports
      locator: Soil pH and fertility, final bullet
    quantity:
      property: feeding_interval
      unit: week
      min: 4
      max: 6
      basis: Half label strength; winter exclusion retained separately.
  - id: winter
    kind: descriptive
    statement: Indoor chives may grow little or die back in poor winter light; UMN advises no winter fertilizer.
    applicability:
      conditions: Sunny-window route in the Minnesota guidance; no guaranteed year-round harvest.
    evidence:
    - source_id: umn-chives
      relation: supports
      locator: Growing indoors
  - id: ground-nutrients
    kind: recommendation
    statement: UMN recommends soil testing and notes that organic-matter-rich soil should supply adequate
      nutrients.
    applicability:
      conditions: Ground branch; not proof that depleted potting medium needs no feeding.
    evidence:
    - source_id: umn-chives
      relation: supports
      locator: Soil pH and fertility
  relations:
  - predicate: applies_to
    target: /crops/chives.md
---

# Plant and care for rooted chive clumps

Gather labeled rooted [common chives](../crops/chives.md), water and a planting tool. For pots, use a drained container and the stated compost. For ground, resolve soil-test recommendations; for containers, choose a suitable liquid product and retain its label. The route combines RHS planting and moisture instructions with UMN nutrient guidance as an editorial synthesis.

<a id="season"></a>
In Minnesota, plant rooted clumps in spring after frost danger has passed.[^umn-chives]

<a id="site"></a>
Choose sun or partial shade with fertile, moisture-retentive soil that does not waterlog.[^rhs-chives]

<a id="pot"></a>
Use peat-free soil-based compost in a container at least 20 cm wide and deep.[^rhs-chives]

<a id="plant"></a>
Space clumps at least 15 cm apart, replant at their previous level, firm and water well.[^rhs-chives]

<a id="water"></a>
Water new ground plants in dry spells and established ones in exceptional prolonged drought; keep pot compost evenly moist during growth.[^rhs-chives]

<a id="feed"></a>
UMN advises liquid fertilizer at half the label strength every four to six weeks for container chives.[^umn-chives]

<a id="winter"></a>
Indoor chives may grow little or die back in poor winter light; UMN advises no winter fertilizer.[^umn-chives]

<a id="ground-nutrients"></a>
UMN recommends soil testing and notes that organic-matter-rich soil should supply adequate nutrients.[^umn-chives]

Editorial sequence: inspect the rootball's former soil line, mark clump positions, set at that level, backfill, firm and water. A single clump centered in the minimum pot is a conservative editorial layout, not a tested optimal count. Label stock and date. Check moisture and growth before each watering or feeding decision; do not treat poor winter light as a reason to increase fertilizer.

## Investigate weak growth

Distinguish a crowded established clump from a recently planted one, dry root-zone conditions from persistent wetness, and seasonal indoor slowdown from decline during favorable growth conditions. Record each observation. Use [division](harvest-renew-chives.md#divide) for overcrowding; adjust water to the supported branch, and seek diagnosis for unexplained discoloration or lesions rather than assuming every weak plant needs feeding. These are editorial checks, not a complete disease differential.

Follow [leaf harvest and renewal](harvest-renew-chives.md). Seed-starting conditions, intensive commercial cutting, fabric-pot winter exposure and hydroponic nutrient targets remain unresolved. [Evidence](../sources/chives-research.md).


[^umn-chives]: [Jill MacKenzie and Shirley Mah Kooyman — Growing chives in home gardens, UMN, reviewed 2026](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-chives).
[^rhs-chives]: [RHS Advice Team — How to Grow Chives](https://www.rhs.org.uk/herbs/chives/grow-your-own).
