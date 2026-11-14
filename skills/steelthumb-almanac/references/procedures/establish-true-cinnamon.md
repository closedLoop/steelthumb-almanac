---
type: Procedure
title: Establish and monitor true cinnamon
description: Sri Lankan flat-land vegetative-stock branch for repeated stem harvest.
status: draft
sources:
- id: nparks-cinnamon
  title: NParks — Cinnamomum verum
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2807
- id: sl-grow
  title: Sri Lanka Department of Cinnamon Development — Cinnamon Cultivation
  resource: https://cinnamon.gov.lk/about-cinnamon/cinnamon-cultivation/
- id: sl-disease
  title: Sri Lanka Department of Cinnamon Development — Disease and Pest Management
  resource: https://cinnamon.gov.lk/about-cinnamon/disease-and-pest-management/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Cinnamon prefers full sun and moist, well-drained soil.
    applicability:
      conditions: Tropical tree reference, not a cold-hardiness guarantee.
    evidence:
    - source_id: nparks-cinnamon
      relation: supports
      locator: Plant Care and Propagation
  - id: layout
    kind: recommendation
    statement: On flat land, use 120 cm between rows and 90 cm between planting stations.
    applicability:
      conditions: Selected Sri Lankan flat-land branch; not steep-slope layout.
    evidence:
    - source_id: sl-grow
      relation: supports
      locator: Recommended Spacing and Planting, first bullet
    quantity:
      property: row_spacing
      unit: cm
      value: 120
      basis: Rows 120 cm apart; stations 90 cm apart within rows.
  - id: stock-count
    kind: recommendation
    statement: Use three vegetatively propagated plants per station.
    applicability:
      conditions: Vegetative branch, not seedling pot count.
    evidence:
    - source_id: sl-grow
      relation: supports
      locator: Recommended Spacing and Planting; Thinning Out
    quantity:
      property: plants_per_station
      unit: count
      value: 3
      basis: Vegetatively propagated plants in selected flat-land layout.
  - id: pit
    kind: recommendation
    statement: Prepare planting pits 30 cm on each side.
    applicability:
      conditions: Excavation size, not stem-burial depth.
    evidence:
    - source_id: sl-grow
      relation: supports
      locator: Recommended Spacing and Planting, pit dimensions
    quantity:
      property: pit_side
      unit: cm
      value: 30
      basis: Length, width and depth of the prepared pit.
  - id: ties
    kind: recommendation
    statement: Keep stems straight using loose cloth ties that do not constrict bark.
    applicability:
      conditions: Support growing stems without bark injury.
    evidence:
    - source_id: sl-grow
      relation: supports
      locator: Training the Plants
  - id: weeds
    kind: recommendation
    statement: Hand-remove weeds beside young plants and cut interspace weeds above ground.
    applicability:
      conditions: Preserve soil cover while reducing crop competition.
    evidence:
    - source_id: sl-grow
      relation: supports
      locator: Weed Management
  - id: rough-bark
    kind: descriptive
    statement: Rough bark and difficult peeling can reflect disease or delayed harvest.
    applicability:
      conditions: Differential cue, not diagnosis from texture alone.
    evidence:
    - source_id: sl-disease
      relation: supports
      locator: Rough Bark Disease, opening paragraphs
  relations:
  - predicate: applies_to
    target: /crops/cinnamon.md
---

# Establish and monitor true cinnamon

Start with authenticated healthy rooted plants, a drained site, water access, a local soil-based nutrient plan and tools for careful planting and stem support. This task begins with nursery plants; it does not provide a rooting or seed-germination protocol.

<a id="site"></a>
Cinnamon prefers full sun and moist, well-drained soil.[^nparks-cinnamon]

<a id="layout"></a>
On flat land, use 120 cm between rows and 90 cm between planting stations.[^sl-grow]

<a id="stock-count"></a>
Use three vegetatively propagated plants per station.[^sl-grow]

<a id="pit"></a>
Prepare planting pits 30 cm on each side.[^sl-grow]

<a id="ties"></a>
Keep stems straight using loose cloth ties that do not constrict bark.[^sl-grow]

<a id="weeds"></a>
Hand-remove weeds beside young plants and cut interspace weeds above ground.[^sl-grow]

Editorial planting sequence: mark rows and stations, prepare pits, remove nursery containers without breaking the roots, and backfill with stems at their established medium level. Water to settle and label stock identity and date. The selected pit size is not a requirement to bury the root collar at the bottom. Plant when rainfall and soil moisture permit establishment; local seasonal advice takes precedence over transferred calendar months.

Check moisture through establishment and dry spells, while preserving drainage after heavy rain. Obtain appropriate amendment and fertilizer amounts from local soil assessment rather than combining regional programs. Inspect ties as stems expand and remove them before they rub or restrict bark. These checks implement the source arrangement, not a new yield trial.

## Investigate bark problems

<a id="rough-bark"></a>
Rough bark and difficult peeling can reflect disease or delayed harvest.[^sl-disease]

Record stem age, leaf development, harvest history and whether roughness is localized or widespread. Compare the [harvest-stage cues](harvest-and-peel-true-cinnamon.md#readiness) before attributing poor peeling to a pathogen. Refer suspected diseased stems for local diagnosis; separate affected material from the clean processing batch. Review pruning, nutrition and timing with that diagnosis rather than applying a treatment from texture alone.

Observe regrowth after cutting and retain healthy well-positioned shoots for future production. Exact shoot-thinning and nutrition schedules require a local plan. Containers and protected conditions are not derived from these field dimensions. [Crop](../crops/cinnamon.md).


[^nparks-cinnamon]: [NParks — Cinnamomum verum](https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2807).
[^sl-grow]: [Sri Lanka Department of Cinnamon Development — Cinnamon Cultivation](https://cinnamon.gov.lk/about-cinnamon/cinnamon-cultivation/).
[^sl-disease]: [Sri Lanka Department of Cinnamon Development — Disease and Pest Management](https://cinnamon.gov.lk/about-cinnamon/disease-and-pest-management/).
