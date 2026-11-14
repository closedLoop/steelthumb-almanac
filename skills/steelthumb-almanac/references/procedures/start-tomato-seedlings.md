---
type: Procedure
title: Start tomato seedlings
description: Indoor sowing, nursery spacing and gradual outdoor acclimation.
status: draft
sources:
- id: umn-tomato
  title: Growing tomatoes in home gardens — Minnesota Extension
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-tomatoes
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Sow one-quarter inch deep in sterile soilless germination mix.
    applicability:
      conditions: Minnesota Extension home-garden seedling method; own-root seedlings for later outdoor
        transplanting.
    evidence:
    - source_id: umn-tomato
      relation: supports
      locator: Starting seeds, step 1
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: Seed depth in germination mix.
  - id: germinate
    kind: recommendation
    statement: Keep the seed flat at 75–85°F until emergence and monitor moisture closely when using bottom
      heat.
    applicability:
      conditions: Minnesota Extension home-garden seedling method; own-root seedlings for later outdoor
        transplanting.
    evidence:
    - source_id: umn-tomato
      relation: supports
      locator: Starting seeds, step 2
    quantity:
      property: germination_flat_temperature
      unit: degF
      min: 75
      max: 85
      basis: Heated flat/root-zone setting before emergence; not outdoor air.
  - id: after
    kind: recommendation
    statement: After emergence, use a soil temperature around 70°F and bright overhead light.
    applicability:
      conditions: Minnesota Extension home-garden seedling method; own-root seedlings for later outdoor
        transplanting.
    evidence:
    - source_id: umn-tomato
      relation: supports
      locator: Starting seeds, steps 3–4
    quantity:
      property: post_emergence_soil_temperature
      unit: degF
      value: 70
      basis: Soil after emergence, not germination temperature.
  - id: space
    kind: recommendation
    statement: After true leaves appear, thin or transplant seedlings to two inches apart.
    applicability:
      conditions: Minnesota Extension home-garden seedling method; own-root seedlings for later outdoor
        transplanting.
    evidence:
    - source_id: umn-tomato
      relation: supports
      locator: Starting seeds, step 5
    quantity:
      property: seedling_spacing
      unit: in
      value: 2
      basis: Nursery seedlings; not final field spacing.
  - id: harden
    kind: recommendation
    statement: Begin outdoor acclimation with wind protection and brief sun exposure, increasing exposure
      over one to two weeks; bring plants in near freezing.
    applicability:
      conditions: Minnesota Extension home-garden seedling method; own-root seedlings for later outdoor
        transplanting.
    evidence:
    - source_id: umn-tomato
      relation: supports
      locator: Starting seeds, steps 7–8
  relations:
  - predicate: applies_to
    target: /crops/tomato.md
---

# Start tomato seedlings

## Prerequisites

Use labeled [tomato](../crops/tomato.md) seed, a draining seed flat, germination medium, water, overhead light and a temperature-controlled mat if needed. Choose a transplant date from local frost and soil conditions before scheduling sowing. Minnesota's prose gives inconsistent start-to-plant age windows, so this task does not promise a single nursery duration.

<a id="sow"></a>
Sow one-quarter inch deep in sterile soilless germination mix.[^umn-tomato]

<a id="germinate"></a>
Keep the seed flat at 75–85°F until emergence and monitor moisture closely when using bottom heat.[^umn-tomato]

<a id="after"></a>
After emergence, use a soil temperature around 70°F and bright overhead light.[^umn-tomato]

<a id="space"></a>
After true leaves appear, thin or transplant seedlings to two inches apart.[^umn-tomato]

<a id="harden"></a>
Begin outdoor acclimation with wind protection and brief sun exposure, increasing exposure over one to two weeks; bring plants in near freezing.[^umn-tomato]

Moisten the mix evenly and label the sowing. Keep checking moisture as the mat operates. Support roots when moving seedlings; preserve the cultivar label. Follow the growing medium's seedling-feeding instructions if its nutrient charge is exhausted; no fertilizer concentration has been established here.

Editorial troubleshooting: elongated leaning stems call for checking light placement and crowding. Missing emergence calls for checking actual mix temperature and moisture, not just room temperature. Collapsed or rotting stems need sanitation review and local diagnosis rather than more heat or water by default. Keep healthy seedlings separate while investigating.

Harden well-rooted growing plants gradually, without using wilting as the goal. Do not transplant outdoors until frost risk passes and the soil is warm. The [cherry transplant task](plant-cherry-tomato.md) is available for that fruit group; other cultivars require their own final spacing and support decisions. Grafting is outside this seedling task. [Source scope](../sources/tomato-research.md).


[^umn-tomato]: [Growing tomatoes in home gardens — Minnesota Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-tomatoes).
