---
type: Procedure
title: Harvest mâche leaves or whole rosettes
description: Distinct cutting methods and observable harvest stages.
status: draft
sources:
- id: johnny-vit
  title: Johnny’s Selected Seeds — Vit, 419.11
  resource: https://www.johnnyseeds.com/vegetables/greens/specialty-greens/vit-green-seed-419.11.html
- id: wcs-mache
  title: West Coast Seeds — How to Grow Corn Salad, 6 April 2021
  resource: https://www.westcoastseeds.com/blogs/wcs-academy/grow-corn-salad
- id: vital-mache
  title: Vital Seeds — How to Grow Corn Salad
  resource: https://vitalseeds.co.uk/growing-resources/growing-resources/how-to-grow-corn-salad/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: whole
    kind: recommendation
    statement: For Johnny’s whole-rosette harvest, cut at the root attachment when plants are 2–3 inches
      tall.
    applicability:
      conditions: Johnny’s mâche whole-rosette branch.
    evidence:
    - source_id: johnny-vit
      relation: supports
      locator: HARVEST
    quantity:
      property: rosette_harvest_height
      unit: in
      min: 2
      max: 3
      basis: Plant height at whole-rosette cutting.
  - id: repeat
    kind: recommendation
    statement: For repeat cutting, West Coast Seeds gathers small leaf groups and cuts 2–5 cm above the
      soil.
    applicability:
      conditions: WCS repeat-leaf branch; regrowth is intended, not a guaranteed number of cuts.
    evidence:
    - source_id: wcs-mache
      relation: supports
      locator: Harvest
    quantity:
      property: repeat_cut_height
      unit: cm
      min: 2
      max: 5
      basis: Above soil for leaf cutting; separate from whole-rosette harvest.
  - id: leaf-stage
    kind: recommendation
    statement: Vital Seeds cuts whole plants at the base after 6–8 leaves form, or picks a few outer leaves.
    applicability:
      conditions: UK supplier harvest alternative.
    evidence:
    - source_id: vital-mache
      relation: supports
      locator: Harvest
    quantity:
      property: whole_plant_leaf_count
      unit: leaf
      min: 6
      max: 8
      basis: Whole-plant readiness cue; outer-leaf picking is a separate option.
  relations:
  - predicate: applies_to
    target: /crops/mache.md
---

# Harvest mâche leaves or whole rosettes

Choose the intended product before cutting: a complete rosette or leaves from plants kept for further growth. Have a clean sharp cutting tool and retain the variety/sowing record. These source alternatives have different endpoints.

<a id="whole"></a>
For Johnny’s whole-rosette harvest, cut at the root attachment when plants are 2–3 inches tall.[^johnny-vit]

<a id="repeat"></a>
For repeat cutting, West Coast Seeds gathers small leaf groups and cuts 2–5 cm above the soil.[^wcs-mache]

<a id="leaf-stage"></a>
Vital Seeds cuts whole plants at the base after 6–8 leaves form, or picks a few outer leaves.[^vital-mache]

Editorial follow-up: record the chosen cut, stage and subsequent regrowth. Whole-rosette cutting at the root attachment is not the elevated repeat-cut method. Observe leaf condition and actual regrowth before planning another picking; no weekly yield or number of cuts is established. Fresh-leaf washing, chilling, storage duration and commercial handling need separate handling guidance before a market protocol is complete.

[Care](care-for-mache.md) · [Crop hub](../crops/mache.md) · [Sources](../sources/mache-research.md).


[^johnny-vit]: [Johnny’s Selected Seeds — Vit, 419.11](https://www.johnnyseeds.com/vegetables/greens/specialty-greens/vit-green-seed-419.11.html).
[^wcs-mache]: [West Coast Seeds — How to Grow Corn Salad, 6 April 2021](https://www.westcoastseeds.com/blogs/wcs-academy/grow-corn-salad).
[^vital-mache]: [Vital Seeds — How to Grow Corn Salad](https://vitalseeds.co.uk/growing-resources/growing-resources/how-to-grow-corn-salad/).
