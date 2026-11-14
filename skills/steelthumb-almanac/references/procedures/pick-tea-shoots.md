---
type: Procedure
title: Pick young tea shoots
description: Selective tip picking while preserving supporting foliage; processing follows separately.
status: draft
sources:
- id: rhs-tea
  title: RHS — Grow your own tea
  resource: https://www.rhs.org.uk/plants/articles/misc/grow-your-own-tea
- id: hawaii-tea
  title: Zee, Sato, Keith, Follett and Hamasaki — Small-scale Tea Growing and Processing in Hawaii, NPH-9,
    September 2003
  resource: https://www.ctahr.hawaii.edu/oc/freepubs/pdf/NPH-9.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pick
    kind: recommendation
    statement: Pluck two young leaves and the terminal bud from fresh tea growth.
    applicability:
      conditions: UK home green-tea picking example.
    evidence:
    - source_id: rhs-tea
      relation: supports
      locator: How to make your own green tea, first bullet
    quantity:
      property: leaves_per_picked_tip
      unit: leaf
      value: 2
      basis: Two young leaves plus terminal bud; a chosen product standard.
  - id: young-limit
    kind: recommendation
    statement: RHS advises no more than one harvest in the first year of growth.
    applicability:
      conditions: UK young-plant limit; not proof every first-year plant is ready.
    evidence:
    - source_id: rhs-tea
      relation: supports
      locator: How to make your own green tea, first bullet
    quantity:
      property: first_year_maximum_harvests
      unit: harvest
      value: 1
      basis: Upper limit in RHS example, not a mandatory harvest.
  - id: retain
    kind: recommendation
    statement: Retain one or two sets of new leaves and nodes below the harvested tip to support later
      flushes.
    applicability:
      conditions: Hawai‘i small-scale production guidance, September 2003; regional context.
    evidence:
    - source_id: hawaii-tea
      relation: supports
      locator: PDF pp. 7 and 10 — Production pruning
    quantity:
      property: retained_new_leaf_node_sets
      unit: set
      min: 1
      max: 2
      basis: Hawai‘i production-pruning context; source also gives a Taiwan example.
  relations:
  - predicate: applies_to
    target: /crops/tea.md
---

# Pick young tea shoots

Use identified, established tea plants with known treatment history, clean collection vessels and an arranged processing method. Verify that new growth is vigorous enough to harvest. Starting a plant from seed or a cutting is not the same event as planting a developed nursery shrub; do not merge their age clocks.

<a id="pick"></a>
Pluck two young leaves and the terminal bud from fresh tea growth.[^rhs-tea]

<a id="young-limit"></a>
RHS advises no more than one harvest in the first year of growth.[^rhs-tea]

<a id="retain"></a>
Retain one or two sets of new leaves and nodes below the harvested tip to support later flushes.[^hawaii-tea]

Editorial sequence: inspect the flush, identify the tender tip and supporting leaves below it, and pinch off the selected tip without stripping the branch. Keep damaged or pest-affected material apart. Retain cultivar, harvest date and leaf-stage information with the batch, then move it promptly to the chosen processing task. Inspect later flushes and reduce removal when recovery is weak.

The Hawai‘i publication also describes a Taiwan production example with a longer shoot and retained leaves. It is evidence for preserving supporting growth, not an instruction to take the entire flush at the same size everywhere. Repeated plucking needs a locally appropriate bush-training schedule.

This procedure ends at freshly picked shoots. Green, oolong and black processing involve different operations; leaf harvesting alone does not make a finished stable tea. The inspected home steaming/oven and Hawai‘i microwave descriptions require separate method and endpoint review before being offered as complete processing procedures. No storage life, oxidation percentage, caffeine level or health effect is assigned here. [Hawai‘i care](establish-tea-hawaii.md) · [UK care](care-for-tea-uk.md) · [Tea](../crops/tea.md) · [Sources](../sources/tea-research.md).


[^rhs-tea]: [RHS — Grow your own tea](https://www.rhs.org.uk/plants/articles/misc/grow-your-own-tea).
[^hawaii-tea]: [Zee, Sato, Keith, Follett and Hamasaki — Small-scale Tea Growing and Processing in Hawaii, NPH-9, September 2003](https://www.ctahr.hawaii.edu/oc/freepubs/pdf/NPH-9.pdf).
