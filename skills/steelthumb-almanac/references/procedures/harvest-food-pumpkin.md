---
type: Procedure
title: Harvest food pumpkins
description: Mature-fruit checks and a pumpkin-specific stem cut.
status: draft
sources:
- id: umd-winter-squash
  title: University of Maryland Extension — Growing Winter Squash in a Home Garden, updated April 5, 2023
  resource: https://extension.umd.edu/resource/growing-winter-squash-home-garden
- id: johnnys-new-england-pie
  title: Johnny’s Selected Seeds — New England Pie, product 592G.11
  resource: https://www.johnnyseeds.com/vegetables/pumpkins/pie-pumpkins/new-england-pie-organic-pumpkin-seed-592G.11.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cut
    kind: recommendation
    statement: Cut pumpkins with a sharp knife or shears, retaining 3–4 inches of stem and avoiding bruises
      or rind cuts.
    applicability:
      conditions: Mature pumpkin harvest; differs from generic squash stem settings.
    evidence:
    - source_id: umd-winter-squash
      relation: supports
      locator: Harvesting winter squash — pumpkin-specific instruction
    quantity:
      property: retained_stem_length
      unit: in
      min: 3
      max: 4
      basis: Stem remaining on harvested pumpkin.
  - id: carry
    kind: recommendation
    statement: Do not lift harvested pumpkins by their stems.
    applicability:
      conditions: Carry fruit without loading the stem attachment.
    evidence:
    - source_id: johnnys-new-england-pie
      relation: supports
      locator: Growing Information — Harvest
  relations:
  - predicate: applies_to
    target: /crops/pumpkin.md
---

# Harvest food pumpkins

Use labeled [food pumpkins](../crops/pumpkin.md), a sharp cutting tool and a collection surface. Apply the shared [maturity and first-frost checks](harvest-winter-squash.md#maturity). This route adopts Oregon’s before-first-frost boundary; it does not use the supplier’s light-frost tolerance as a reason to delay collection.

<a id="cut"></a>
Cut pumpkins with a sharp knife or shears, retaining 3–4 inches of stem and avoiding bruises or rind cuts.[^umd-winter-squash]

<a id="carry"></a>
Do not lift harvested pumpkins by their stems.[^johnnys-new-england-pie]

Support each fruit while cutting and moving it. Keep labels with harvested lots. Editorial sorting: record maturity, injury and any frost exposure; separate questionable fruit for assessment rather than declaring it fit for storage. Fruit picked to escape frost may not have reached eating maturity.

Choose the [type-dependent postharvest route](cure-store-winter-squash.md), retaining its unfamiliar-type limits. This task supplies no decay salvage method or preservation recipe. Failed fruit development leads back to [care](care-for-winter-squash.md#investigate). [Sources and retained differences](../sources/pumpkin-research.md).


[^umd-winter-squash]: [University of Maryland Extension — Growing Winter Squash in a Home Garden, updated April 5, 2023](https://extension.umd.edu/resource/growing-winter-squash-home-garden).
[^johnnys-new-england-pie]: [Johnny’s Selected Seeds — New England Pie, product 592G.11](https://www.johnnyseeds.com/vegetables/pumpkins/pie-pumpkins/new-england-pie-organic-pumpkin-seed-592G.11.html).
