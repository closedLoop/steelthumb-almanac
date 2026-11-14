---
type: Procedure
title: Grow radish microgreens indoors
description: One early true-leaf radish crop in a shallow substrate tray; not mature roots or sprouts.
status: draft
sources:
- id: isu-microgreens
  title: How to Grown Your Own Microgreens — Iowa State Extension
  resource: https://yardandgarden.extension.iastate.edu/how-to/how-grown-your-own-microgreens
- id: sdsu-microgreens
  title: Growing Microgreens at Home — SDSU Extension
  resource: https://extension.sdstate.edu/growing-microgreens-home
- id: umd-microgreens
  title: Growing Microgreens and Baby Greens Indoors — Maryland Extension
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: crop-choice
    kind: recommendation
    statement: Radish is among the vegetables used for microgreens.
    applicability:
      conditions: Indoor microgreen tray guidance; applied to radish as a listed crop.
    evidence:
    - source_id: isu-microgreens
      relation: supports
      locator: Plant Species for Microgreens
  - id: seed
    kind: recommendation
    statement: Select untreated seed for microgreen production.
    applicability:
      conditions: Indoor microgreen tray guidance; applied to radish as a listed crop.
    evidence:
    - source_id: sdsu-microgreens
      relation: supports
      locator: Seed Selection
  - id: hygiene
    kind: recommendation
    statement: Wash hands before sowing and harvest; use new or sanitized trays and clean cutting tools.
    applicability:
      conditions: Indoor microgreen tray guidance; applied to radish as a listed crop.
    evidence:
    - source_id: sdsu-microgreens
      relation: supports
      locator: Keeping it Safe
  - id: fill
    kind: recommendation
    statement: Fill with moist soilless medium 1–1½ inches deep.
    applicability:
      conditions: Indoor microgreen tray guidance; applied to radish as a listed crop.
    evidence:
    - source_id: umd-microgreens
      relation: supports
      locator: Sowing steps
    quantity:
      property: medium_depth
      unit: in
      min: 1
      max: 1.5
      basis: Filled substrate depth, not tray height.
  - id: spacing
    kind: recommendation
    statement: Distribute seeds about 3/16–¼ inch apart and press onto the surface.
    applicability:
      conditions: Indoor microgreen tray guidance; applied to radish as a listed crop.
    evidence:
    - source_id: umd-microgreens
      relation: supports
      locator: Sowing steps
    quantity:
      property: seed_spacing
      unit: in
      min: 0.1875
      max: 0.25
      basis: General microgreen spacing example, applied to radish; not a cultivar optimum.
  - id: temperature
    kind: recommendation
    statement: Maintain approximately 70–75°F for germination and growth.
    applicability:
      conditions: Indoor microgreen tray guidance; applied to radish as a listed crop.
    evidence:
    - source_id: umd-microgreens
      relation: supports
      locator: Temperature
    quantity:
      property: growing_temperature
      unit: degF
      min: 70
      max: 75
      basis: General microgreen growing conditions; source does not distinguish air from medium measurement.
  - id: cover-start
    kind: recommendation
    statement: Cover the newly sown tray to retain warmth and humidity during germination.
    applicability:
      conditions: Indoor microgreen substrate tray; remove cover at emergence as below.
    evidence:
    - source_id: umd-microgreens
      relation: supports
      locator: Temperature
  - id: cover
    kind: recommendation
    statement: As seedlings emerge, gradually open and remove the humidity cover over a couple of days.
    applicability:
      conditions: Indoor microgreen tray guidance; applied to radish as a listed crop.
    evidence:
    - source_id: sdsu-microgreens
      relation: supports
      locator: Planting Microgreens — Step 3
  - id: light
    kind: recommendation
    statement: Provide about 16 hours of light daily; fixture distance depends on intensity.
    applicability:
      conditions: Indoor microgreen tray guidance; applied to radish as a listed crop.
    evidence:
    - source_id: umd-microgreens
      relation: supports
      locator: Light
    quantity:
      property: daily_light_duration
      unit: h
      value: 16
      basis: Total daily exposure, not a measured light-intensity target.
  - id: water
    kind: recommendation
    statement: Initially mist the surface; then bottom-water as needed, keeping medium moist without saturation.
    applicability:
      conditions: Indoor microgreen tray guidance; applied to radish as a listed crop.
    evidence:
    - source_id: umd-microgreens
      relation: supports
      locator: Moisture
  - id: airflow
    kind: recommendation
    statement: Provide gentle air movement and vent covers to limit excess humidity.
    applicability:
      conditions: Indoor microgreen tray guidance; applied to radish as a listed crop.
    evidence:
    - source_id: umd-microgreens
      relation: supports
      locator: Airflow
  - id: feed-early-route
    kind: recommendation
    statement: Maryland’s early microgreen route requires no added fertilizer.
    applicability:
      conditions: Indoor microgreen tray guidance; applied to radish as a listed crop.
    evidence:
    - source_id: umd-microgreens
      relation: supports
      locator: Growing media
  - id: feed-other-route
    kind: recommendation
    statement: SDSU instead feeds emerged seedlings half-strength soluble fertilizer and harvests at three
      or four true leaves.
    applicability:
      conditions: Alternative later-leaf route; not the selected Maryland early harvest route.
    evidence:
    - source_id: sdsu-microgreens
      relation: supports
      locator: Care and Maintenance
    quantity:
      property: harvest_true_leaf_count
      unit: leaf
      min: 3
      max: 4
      basis: SDSU alternative route, not the selected early route.
  - id: failure
    kind: recommendation
    statement: Overwatering can cause root rot or damping off; keep seedlings moist without overwatering.
    applicability:
      conditions: Indoor microgreen tray guidance; applied to radish as a listed crop.
    evidence:
    - source_id: isu-microgreens
      relation: supports
      locator: Growing Microgreens
  - id: cut
    kind: recommendation
    statement: At expanded first true leaves, cut above the medium with clean, sharp scissors.
    applicability:
      conditions: Indoor microgreen tray guidance; applied to radish as a listed crop.
    evidence:
    - source_id: umd-microgreens
      relation: supports
      locator: Harvesting microgreens
  - id: food-part
    kind: recommendation
    statement: Microgreen harvest uses stems and leaves, not the roots included in sprouts.
    applicability:
      conditions: Indoor microgreen tray guidance; applied to radish as a listed crop.
    evidence:
    - source_id: isu-microgreens
      relation: supports
      locator: Microgreens vs Sprouts
  - id: finish
    kind: recommendation
    statement: Rinse harvested greens, dry gently and use promptly; wash trays before another sowing.
    applicability:
      conditions: Indoor microgreen tray guidance; applied to radish as a listed crop.
    evidence:
    - source_id: umd-microgreens
      relation: supports
      locator: Harvesting microgreens
  relations:
  - predicate: applies_to
    target: /crops/radish.md
  - predicate: applies_to
    target: /systems/indoor-microgreen-trays.md
---

# Grow radish microgreens indoors

Grow one indoor radish microgreen crop in substrate, then harvest it. This is an editorial application of general extension guidance to a crop explicitly listed by the sources. It is not a cultivar trial or a raw-sprout protocol.

## Before starting

Confirm the seed label identifies radish and permits the intended untreated microgreen use. Have the [tray arrangement](../systems/indoor-microgreen-trays.md), fresh soilless medium, clean water, a cover, suitable light, a room thermometer, and clean scissors. Choose this early true-leaf route before considering the later, fertilized alternative below.

## Quick reference

| Decision | Owning instruction |
| --- | --- |
| Crop / material | [Radish](#crop-choice), [untreated seed](#seed) |
| Medium / sowing | [1–1½-inch substrate](#fill); [3/16–¼-inch spacing, surface pressed](#spacing) |
| Conditions | [70–75°F, measurement type unspecified](#temperature); [about 16 hours light](#light) |
| Maintenance | [Moist, not saturated](#water); [air movement](#airflow); [early route without added fertilizer](#feed-early-route) |
| Harvest | [First true leaves, cut above medium](#cut); [stems/leaves only](#food-part) |
| Calendar | Observe development; no radish-cultivar emergence or harvest-day guarantee established. |

## Supported steps

<a id="crop-choice"></a>
Radish is among the vegetables used for microgreens.[^isu-microgreens]

<a id="seed"></a>
Select untreated seed for microgreen production.[^sdsu-microgreens]

<a id="hygiene"></a>
Wash hands before sowing and harvest; use new or sanitized trays and clean cutting tools.[^sdsu-microgreens]

<a id="fill"></a>
Fill with moist soilless medium 1–1½ inches deep.[^umd-microgreens]

<a id="spacing"></a>
Distribute seeds about 3/16–¼ inch apart and press onto the surface.[^umd-microgreens]

<a id="temperature"></a>
Maintain approximately 70–75°F for germination and growth.[^umd-microgreens]

<a id="cover-start"></a>
Cover the newly sown tray to retain warmth and humidity during germination.[^umd-microgreens]

<a id="cover"></a>
As seedlings emerge, gradually open and remove the humidity cover over a couple of days.[^sdsu-microgreens]

<a id="light"></a>
Provide about 16 hours of light daily; fixture distance depends on intensity.[^umd-microgreens]

<a id="water"></a>
Initially mist the surface; then bottom-water as needed, keeping medium moist without saturation.[^umd-microgreens]

<a id="airflow"></a>
Provide gentle air movement and vent covers to limit excess humidity.[^umd-microgreens]

<a id="feed-early-route"></a>
Maryland’s early microgreen route requires no added fertilizer.[^umd-microgreens]

<a id="feed-other-route"></a>
SDSU instead feeds emerged seedlings half-strength soluble fertilizer and harvests at three or four true leaves.[^sdsu-microgreens]

<a id="failure"></a>
Overwatering can cause root rot or damping off; keep seedlings moist without overwatering.[^isu-microgreens]

<a id="cut"></a>
At expanded first true leaves, cut above the medium with clean, sharp scissors.[^umd-microgreens]

<a id="food-part"></a>
Microgreen harvest uses stems and leaves, not the roots included in sprouts.[^isu-microgreens]

<a id="finish"></a>
Rinse harvested greens, dry gently and use promptly; wash trays before another sowing.[^umd-microgreens]

## Investigate poor establishment

Suggested observation sequence: record whether seeds failed to emerge or seedlings emerged then collapsed. For collapse, check retained water in the catch tray, saturated medium and cover ventilation before assigning a cause. Follow the moisture and airflow steps; compare the condition of remaining seedlings and the next sowing. Persistent collapse needs plant-health diagnosis; the symptom alone does not establish a pathogen. This is a proposed check, not a report that correcting water cured disease.

## Limits and next decisions

The sources do not establish this cultivar’s optimal density, light intensity or exact harvest interval. Record the seed lot and observe crowding rather than replacing the supported spacing with an unverified grams-per-tray number. Source temperature wording does not identify a measurement location, so log both room and medium if comparing attempts. Room heating/cooling and local water quality require their own evidence before this becomes a location-specific global route.

The two feeding statements describe different source instructions and harvest stages. This procedure selects Maryland’s early harvest; it does not average feed concentrations or claim that the difference has been experimentally explained. Exact fixture distance requires the fixture specification. Detailed pathogen identification, food-safety validation, commercial sale and recirculating-water sanitation are not established by this home route. No nutrient, yield or disease-free guarantee is made.

[Radish crop hub](../crops/radish.md) · [Source context and conflicts](../sources/indoor-microgreens-research.md).


[^isu-microgreens]: [How to Grown Your Own Microgreens — Iowa State Extension](https://yardandgarden.extension.iastate.edu/how-to/how-grown-your-own-microgreens).
[^sdsu-microgreens]: [Growing Microgreens at Home — SDSU Extension](https://extension.sdstate.edu/growing-microgreens-home).
[^umd-microgreens]: [Growing Microgreens and Baby Greens Indoors — Maryland Extension](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors).
