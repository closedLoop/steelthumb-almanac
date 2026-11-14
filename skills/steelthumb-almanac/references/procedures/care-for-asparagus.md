---
type: Procedure
title: Care for an asparagus bed
description: Maintain crowns and ferns and investigate bent spears without assuming a single cause.
status: draft
sources:
- id: umn-asparagus-home2026
  title: Tong, Schuh, MacKenzie and Klodd — Growing asparagus in home gardens, UMN (reviewed 2026)
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-asparagus
- id: umn-asparagus-harvest2023
  title: Klodd, Fritz, Tong and Hoidal — Harvesting asparagus, UMN (reviewed 2023)
  resource: https://extension.umn.edu/agriculture/specialty-crops/vegetable-farming/harvesting-asparagus
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: UMN home guidance calls for at least one inch of water weekly, accounting for rain and
      soil texture; ferns may not visibly wilt when moisture-stressed.
    applicability:
      conditions: UMN Minnesota home-garden asparagus maintenance, with commercial fern-removal guidance
        explicitly identified.
    evidence:
    - source_id: umn-asparagus-home2026
      relation: supports
      locator: Watering
    quantity:
      property: weekly_water
      unit: in
      value: 1
      basis: Minimum weekly rain plus irrigation in the cited home-garden guidance; adjust frequency to
        soil.
  - id: nutrients
    kind: recommendation
    statement: Base nutrient additions on soil tests; established beds should be retested every three
      years.
    applicability:
      conditions: UMN Minnesota home-garden asparagus maintenance, with commercial fern-removal guidance
        explicitly identified.
    evidence:
    - source_id: umn-asparagus-home2026
      relation: supports
      locator: Soil pH and fertility for asparagus
    quantity:
      property: soil_test_interval
      unit: year
      value: 3
      basis: Established beds in UMN home guidance.
  - id: weed
    kind: recommendation
    statement: Hand-remove weeds in small beds, particularly while spears are emerging for harvest.
    applicability:
      conditions: UMN Minnesota home-garden asparagus maintenance, with commercial fern-removal guidance
        explicitly identified.
    evidence:
    - source_id: umn-asparagus-home2026
      relation: supports
      locator: Controlling weeds; Hand removal
  - id: fern-removal
    kind: recommendation
    statement: Retain green ferns; once completely yellow or brown, remove them in late fall or early
      spring.
    applicability:
      conditions: UMN Minnesota home-garden asparagus maintenance, with commercial fern-removal guidance
        explicitly identified.
    evidence:
    - source_id: umn-asparagus-harvest2023
      relation: supports
      locator: Removing asparagus ferns
  - id: bent-spears
    kind: descriptive
    statement: Bent spears may reflect beetle feeding, herbicide drift or freezing; beetle injury can
      include browning and scarring.
    applicability:
      conditions: UMN Minnesota home-garden asparagus maintenance, with commercial fern-removal guidance
        explicitly identified.
    evidence:
    - source_id: umn-asparagus-home2026
      relation: supports
      locator: Managing pests, diseases, and disorders
  relations:
  - predicate: applies_to
    target: /crops/asparagus.md
---

# Care for an asparagus bed

## Purpose and inputs

Care for [asparagus](../crops/asparagus.md) after [planting](plant-asparagus-crowns.md) and after each [harvest season](harvest-asparagus.md). Keep planting-age records, a rain/irrigation record and the soil-test plan. This procedure combines two Minnesota publications; it is not an irrigation recipe for a container or recirculating system.

## Maintenance

<a id="water"></a>
UMN home guidance calls for at least one inch of water weekly, accounting for rain and soil texture; ferns may not visibly wilt when moisture-stressed.[^umn-asparagus-home2026]

<a id="nutrients"></a>
Base nutrient additions on soil tests; established beds should be retested every three years.[^umn-asparagus-home2026]

<a id="weed"></a>
Hand-remove weeds in small beds, particularly while spears are emerging for harvest.[^umn-asparagus-home2026]

<a id="fern-removal"></a>
Retain green ferns; once completely yellow or brown, remove them in late fall or early spring.[^umn-asparagus-harvest2023]

<a id="bent-spears"></a>
Bent spears may reflect beetle feeding, herbicide drift or freezing; beetle injury can include browning and scarring.[^umn-asparagus-home2026]

## Investigation and follow-up

Editorial diagnostic sequence: distinguish isolated bent spears from widespread fern decline. Look for insects and feeding marks, check recent freezing weather, and review possible nearby spray exposure. A bend alone does not establish the cause. Photograph affected and unaffected growth and obtain local diagnostic help if evidence does not distinguish the possibilities. Do not assign pesticide treatment from the shape alone.

Record subsequent spear condition and fern growth after addressing an identified moisture or weed problem. Continue observation after picking stops; the [harvest task](harvest-asparagus.md#stop) defines when to leave new shoots. The source's mowing/burning options are not adopted as home-garden requirements. Support design, cultivar-specific winter response and a full crown-disease differential remain follow-up research.


[^umn-asparagus-home2026]: [Tong, Schuh, MacKenzie and Klodd — Growing asparagus in home gardens, UMN (reviewed 2026)](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-asparagus).
[^umn-asparagus-harvest2023]: [Klodd, Fritz, Tong and Hoidal — Harvesting asparagus, UMN (reviewed 2023)](https://extension.umn.edu/agriculture/specialty-crops/vegetable-farming/harvesting-asparagus).
