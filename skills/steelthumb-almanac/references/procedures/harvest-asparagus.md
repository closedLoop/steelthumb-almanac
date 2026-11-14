---
type: Procedure
title: Harvest asparagus and end the picking season
description: Age-gated spear harvest followed by fern recovery in a Minnesota outdoor planting.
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
  - id: first-harvest
    kind: recommendation
    statement: Under UMN home guidance, leave the first spring after crown planting unharvested; in the
      second spring, harvest only if prior growth was strong, limiting that first harvest to two weeks.
    applicability:
      conditions: Minnesota outdoor asparagus; home-garden first-harvest gate with explicitly identified
        commercial snapping and mature-stand stopping guidance.
    evidence:
    - source_id: umn-asparagus-home2026
      relation: supports
      locator: Harvest and storage — Harvest
    quantity:
      property: initial_harvest_duration
      unit: week
      value: 2
      basis: Second spring after crown planting, conditional on strong prior growth.
  - id: size
    kind: recommendation
    statement: For that home-garden harvest, pick spears when 6–8 inches long.
    applicability:
      conditions: Minnesota outdoor asparagus; home-garden first-harvest gate with explicitly identified
        commercial snapping and mature-stand stopping guidance.
    evidence:
    - source_id: umn-asparagus-home2026
      relation: supports
      locator: Harvest and storage — Harvest
    quantity:
      property: spear_length
      unit: in
      min: 6
      max: 8
      basis: UMN home-garden harvest cue.
  - id: snap
    kind: recommendation
    statement: Snap spears by hand near soil level.
    applicability:
      conditions: Minnesota outdoor asparagus; home-garden first-harvest gate with explicitly identified
        commercial snapping and mature-stand stopping guidance.
    evidence:
    - source_id: umn-asparagus-harvest2023
      relation: supports
      locator: Harvesting spears, no-tool branch
  - id: stop
    kind: recommendation
    statement: Stop harvesting when growth slows markedly, spears become thinner than a pencil, or heads
      expand on spears under 6 inches tall.
    applicability:
      conditions: Minnesota outdoor asparagus; home-garden first-harvest gate with explicitly identified
        commercial snapping and mature-stand stopping guidance.
    evidence:
    - source_id: umn-asparagus-harvest2023
      relation: supports
      locator: When to stop harvesting asparagus
    quantity:
      property: early_fern_height_threshold
      unit: in
      value: 6
      basis: 'Stop cue: heads expanding below this height; not minimum edible size.'
  - id: season
    kind: recommendation
    statement: Mature Minnesota stands older than three years generally have a 6–8 week harvest ending
      in late June or early July; weather and location change the season.
    applicability:
      conditions: Minnesota outdoor asparagus; home-garden first-harvest gate with explicitly identified
        commercial snapping and mature-stand stopping guidance.
    evidence:
    - source_id: umn-asparagus-harvest2023
      relation: supports
      locator: When to stop harvesting asparagus
    quantity:
      property: mature_harvest_window
      unit: week
      min: 6
      max: 8
      basis: Mature Minnesota stands over three years old; not a mandatory minimum duration.
  relations:
  - predicate: applies_to
    target: /crops/asparagus.md
---

# Harvest asparagus and end the picking season

## Purpose and prerequisites

Harvest fresh spears from [asparagus](../crops/asparagus.md) with a known planting date and prior growth record. Crown age when purchased is separate from years established in the bed. The first-harvest gate below uses UMN's home guidance, not the more permissive commercial young-stand branch recorded in the [source notes](../sources/asparagus-research.md#young-stands).

## Decide, pick and stop

<a id="first-harvest"></a>
Under UMN home guidance, leave the first spring after crown planting unharvested; in the second spring, harvest only if prior growth was strong, limiting that first harvest to two weeks.[^umn-asparagus-home2026]

<a id="size"></a>
For that home-garden harvest, pick spears when 6–8 inches long.[^umn-asparagus-home2026]

<a id="snap"></a>
Snap spears by hand near soil level.[^umn-asparagus-harvest2023]

<a id="stop"></a>
Stop harvesting when growth slows markedly, spears become thinner than a pencil, or heads expand on spears under 6 inches tall.[^umn-asparagus-harvest2023]

<a id="season"></a>
Mature Minnesota stands older than three years generally have a 6–8 week harvest ending in late June or early July; weather and location change the season.[^umn-asparagus-harvest2023]

Apply the shorter young-plant allowance first; a mature-stand season never overrides it. During a permitted season, inspect emerging spears and repeat the physical picking action only while the age and vigor gates allow it. Record the first and last picking dates and signs that prompted stopping.

## Follow-up

Allow subsequent shoots to grow and use [fern care](care-for-asparagus.md). Short or weakening growth is a reason to stop and investigate conditions, not a reason to extend harvest to meet a calendar quota. Localize harvest timing outside Minnesota before use. White-asparagus cutting, forcing, packing, preservation and food composition are not established by this procedure.


[^umn-asparagus-home2026]: [Tong, Schuh, MacKenzie and Klodd — Growing asparagus in home gardens, UMN (reviewed 2026)](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-asparagus).
[^umn-asparagus-harvest2023]: [Klodd, Fritz, Tong and Hoidal — Harvesting asparagus, UMN (reviewed 2023)](https://extension.umn.edu/agriculture/specialty-crops/vegetable-farming/harvesting-asparagus).
