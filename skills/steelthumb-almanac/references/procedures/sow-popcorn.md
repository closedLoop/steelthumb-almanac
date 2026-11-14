---
type: Procedure
title: Sow popcorn outdoors
description: Select a local-season cultivar and pollen context, then direct sow a block.
status: draft
sources:
- id: isu-popcorn
  title: Mark Widrlechner, Aaron Steil and Cynthia Haynes, Iowa State University — Growing and Harvesting
    Popcorn in the Home Garden (reviewed July 2024)
  resource: https://yardandgarden.extension.iastate.edu/how-to/growing-and-harvesting-popcorn-home-garden
- id: umn-popcorn
  title: University of Minnesota Extension — Growing popcorn in home gardens (date not established in
    this inspection)
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-popcorn
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Choose a popcorn cultivar that reaches maturity before the local first frost.
    applicability:
      conditions: US Upper Midwest outdoor popcorn for mature kernels; not fresh sweet corn, shoots or
        a container recipe.
    evidence:
    - source_id: isu-popcorn
      relation: supports
      locator: Growing, Planting
  - id: temperature
    kind: recommendation
    statement: Minnesota waits for soil to reach 60°F when sowing untreated popcorn seed.
    applicability:
      conditions: US Upper Midwest outdoor popcorn for mature kernels; not fresh sweet corn, shoots or
        a container recipe.
    evidence:
    - source_id: umn-popcorn
      relation: supports
      locator: Planting, Direct seeding
    quantity:
      property: minimum_soil_temperature
      unit: degF
      value: 60
      basis: Untreated seed in Minnesota guidance.
  - id: layout
    kind: recommendation
    statement: Minnesota plants 1 inch deep in heavier soil, up to 2 inches in sand, with seeds about
      8 inches apart and rows 18–24 inches apart in a block of at least four rows.
    applicability:
      conditions: US Upper Midwest outdoor popcorn for mature kernels; not fresh sweet corn, shoots or
        a container recipe.
    evidence:
    - source_id: umn-popcorn
      relation: supports
      locator: Planting, Direct seeding
    quantity:
      property: sowing_depth_heavier_soil
      unit: in
      value: 1
      basis: Heavier-soil branch; sandy depth is a maximum of 2 inches.
  - id: isolation
    kind: recommendation
    statement: Keep popcorn separate from sweet and field corn because cross-pollination can impair popping
      or sweet-corn eating quality.
    applicability:
      conditions: US Upper Midwest outdoor popcorn for mature kernels; not fresh sweet corn, shoots or
        a container recipe.
    evidence:
    - source_id: umn-popcorn
      relation: supports
      locator: Planting, Isolate popcorn to prevent cross-pollination
  relations:
  - predicate: applies_to
    target: /crops/popcorn.md
---

# Sow popcorn outdoors

Have labeled seed, a soil thermometer, measuring tape, prepared soil and irrigation access. Obtain the seed packet's season and site requirements before planting. This route uses Minnesota sowing settings; the Iowa source supplies the season-selection principle.

<a id="season"></a>
Choose a popcorn cultivar that reaches maturity before the local first frost.[^isu-popcorn]

<a id="temperature"></a>
Minnesota waits for soil to reach 60°F when sowing untreated popcorn seed.[^umn-popcorn]

<a id="layout"></a>
Minnesota plants 1 inch deep in heavier soil, up to 2 inches in sand, with seeds about 8 inches apart and rows 18–24 inches apart in a block of at least four rows.[^umn-popcorn]

<a id="isolation"></a>
Keep popcorn separate from sweet and field corn because cross-pollination can impair popping or sweet-corn eating quality.[^umn-popcorn]

Resolve neighboring maize and actual flowering overlap with local extension or the supplier. Do not assume that growing only popcorn in your own garden eliminates pollen from outside it. The inspected sources offer distance/time approaches, but this procedure does not promise isolation from a universal calendar offset.

Mark the block, sow using the soil-texture branch, and record seed lot, soil temperature, depth and layout. Observe emergence and surviving stand; obtain packet-specific emergence expectations before deciding on re-sowing. Cold/wet soil, planting depth and visible seed condition are observations for diagnosis, not proof of a single cause. Continue with [care](care-for-popcorn.md). Indoor transplanting, bags and soilless establishment remain unresearched. [Crop hub](../crops/popcorn.md).


[^isu-popcorn]: [Mark Widrlechner, Aaron Steil and Cynthia Haynes, Iowa State University — Growing and Harvesting Popcorn in the Home Garden (reviewed July 2024)](https://yardandgarden.extension.iastate.edu/how-to/growing-and-harvesting-popcorn-home-garden).
[^umn-popcorn]: [University of Minnesota Extension — Growing popcorn in home gardens (date not established in this inspection)](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-popcorn).
