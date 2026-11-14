---
type: Procedure
title: Sow sweet corn outdoors
description: Choose material and pollen context before establishing a soil-grown block.
status: draft
sources:
- id: umd-sweet-corn
  title: University of Maryland Extension — Growing Sweet Corn in a Home Garden (updated 20 January 2026)
  resource: https://www.extension.umd.edu/resource/growing-sweet-corn-home-garden
- id: umn-sweet-corn
  title: Jill MacKenzie, University of Minnesota Extension — Growing sweet corn in home gardens (reviewed
    2026)
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-sweet-corn
- id: rhs-sweet-corn
  title: RHS Advice Team — How to grow Sweetcorn (undated)
  resource: https://www.rhs.org.uk/vegetables/sweetcorn/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site-season
    kind: recommendation
    statement: Use full sun and sow after frost danger has passed.
    applicability:
      conditions: Outdoor US home-garden sweet corn for fresh ears; named regional source applies, not
        a global calendar or container protocol.
    evidence:
    - source_id: umd-sweet-corn
      relation: supports
      locator: Planting corn facts, Planting
  - id: untreated-temperature
    kind: recommendation
    statement: For untreated seed, Minnesota recommends soil at least 65°F before sowing.
    applicability:
      conditions: Outdoor US home-garden sweet corn for fresh ears; named regional source applies, not
        a global calendar or container protocol.
    evidence:
    - source_id: umn-sweet-corn
      relation: supports
      locator: Planting, Direct seeding
    quantity:
      property: minimum_soil_temperature
      unit: degF
      value: 65
      basis: Untreated seed; measured soil temperature, not air.
  - id: layout
    kind: recommendation
    statement: Minnesota gives 1-inch depth, 8–12 inches between seeds and 30–36 inches between rows.
    applicability:
      conditions: Outdoor US home-garden sweet corn for fresh ears; named regional source applies, not
        a global calendar or container protocol.
    evidence:
    - source_id: umn-sweet-corn
      relation: supports
      locator: Planting, Direct seeding
    quantity:
      property: sowing_depth
      unit: in
      value: 1
      basis: General direct-seeding depth; retain the separate shrunken-seed caveat.
  - id: shrunken-depth
    kind: recommendation
    statement: For shrunken seed, Minnesota limits depth to ¾–1 inch and keeps the seedbed moist until
      emergence.
    applicability:
      conditions: Outdoor US home-garden sweet corn for fresh ears; named regional source applies, not
        a global calendar or container protocol.
    evidence:
    - source_id: umn-sweet-corn
      relation: supports
      locator: Planting, Direct seeding
    quantity:
      property: sowing_depth
      unit: in
      min: 0.75
      max: 1
      basis: Small lightweight shrunken seed.
  - id: block
    kind: recommendation
    statement: Arrange corn in a block of at least four rows for wind pollination.
    applicability:
      conditions: Outdoor US home-garden sweet corn for fresh ears; named regional source applies, not
        a global calendar or container protocol.
    evidence:
    - source_id: umn-sweet-corn
      relation: supports
      locator: Planting, Isolate corn to prevent cross-pollination
    quantity:
      property: minimum_block_rows
      unit: row
      value: 4
      basis: Short rows grouped in a block, not one long row.
  - id: rhs-indoor-sowing
    kind: recommendation
    statement: RHS sows seeds singly, 2.5 cm deep, in deep pots or modules of peat-free seed compost in
      mid- to late spring.
    applicability:
      conditions: RHS UK home-garden sweetcorn guidance; fresh-ear purpose, not baby corn or a cultivar-specific
        container trial.
    evidence:
    - source_id: rhs-sweet-corn
      relation: supports
      locator: Sowing, Sowing indoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 2.5
      basis: Indoor nursery route, not container final planting depth.
  - id: rhs-plant-out
    kind: recommendation
    statement: Harden plants off before planting outside after frost risk has passed, at 8–15 cm tall
      in the RHS route.
    applicability:
      conditions: RHS UK home-garden sweetcorn guidance; fresh-ear purpose, not baby corn or a cultivar-specific
        container trial.
    evidence:
    - source_id: rhs-sweet-corn
      relation: supports
      locator: Planting, first paragraph
    quantity:
      property: transplant_height
      unit: cm
      min: 8
      max: 15
      basis: UK outdoor planting stage after acclimatization and frost gate.
  relations:
  - predicate: applies_to
    target: /crops/sweet-corn.md
---

# Sow sweet corn outdoors

## Before sowing

Have labeled seed, a soil thermometer, measuring tape, prepared soil and irrigation access. Record cultivar/genetic type, treatment status and local growing-season fit. This route combines explicitly identified US extension instructions; it is not a trial of the combined package.

Resolve nearby maize and incompatible sweet-corn pollen before planting. Ask the seed supplier or local extension service for the exact cultivar's isolation requirements, including flowering overlap with neighboring plantings. The [source catalog](../sources/sweet-corn-research.md#isolation-and-depth) records materially different published distances; no single distance or sowing-date interval is selected here. If isolation cannot be established, kernel-quality expectations remain unresolved. A block improves pollen distribution but does not itself exclude outside pollen.

<a id="site-season"></a>
Use full sun and sow after frost danger has passed.[^umd-sweet-corn]

<a id="untreated-temperature"></a>
For untreated seed, Minnesota recommends soil at least 65°F before sowing.[^umn-sweet-corn]

<a id="layout"></a>
Minnesota gives 1-inch depth, 8–12 inches between seeds and 30–36 inches between rows.[^umn-sweet-corn]

<a id="shrunken-depth"></a>
For shrunken seed, Minnesota limits depth to ¾–1 inch and keeps the seedbed moist until emergence.[^umn-sweet-corn]

<a id="block"></a>
Arrange corn in a block of at least four rows for wind pollination.[^umn-sweet-corn]

Mark rows and sow using the selected depth and spacing. Record sowing date, soil temperature, seed lot and actual layout. Do not deepen small shrunken seed merely by borrowing another guide's sandy-soil setting. Recheck emergence and gaps before deciding on replacement sowing; obtain the packet's expected emergence interval and remaining-season advice rather than inventing one. For failures, record wetness, temperature, planting depth and visible seed condition, and seek local diagnosis if the cause remains uncertain.

Use [care guidance](care-for-sweet-corn.md) after emergence. Container volume, pot count, transplanting, greenhouse pollination and nutrient-solution settings remain unresearched. [Crop hub](../crops/sweet-corn.md).


[^umd-sweet-corn]: [University of Maryland Extension — Growing Sweet Corn in a Home Garden (updated 20 January 2026)](https://www.extension.umd.edu/resource/growing-sweet-corn-home-garden).
[^umn-sweet-corn]: [Jill MacKenzie, University of Minnesota Extension — Growing sweet corn in home gardens (reviewed 2026)](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-sweet-corn).

[Japanese bag-route evidence](../guides/sweet-corn-japan.md) records supported steps and unresolved setup, pollination and ear-management decisions.

## RHS indoor-start alternative

<a id="rhs-indoor-sowing"></a>
RHS sows seeds singly, 2.5 cm deep, in deep pots or modules of peat-free seed compost in mid- to late spring.[^rhs-sweet-corn]

<a id="rhs-plant-out"></a>
Harden plants off before planting outside after frost risk has passed, at 8–15 cm tall in the RHS route.[^rhs-sweet-corn]

This UK nursery route is separate from the Minnesota direct-sowing route above. Obtain the cultivar's germination and final spacing instructions; the initial nursery pot is not the final production container. Record seedling condition and acclimatization before transplanting. The size and frost gate are not an Osaka or tropical planting calendar. Continue with the [RHS care branch](care-for-sweet-corn.md#rhs-container-medium); inspect the current packet and local season before combining it with cultivar-specific container settings.

[^rhs-sweet-corn]: [RHS Advice Team — How to grow Sweetcorn (undated)](https://www.rhs.org.uk/vegetables/sweetcorn/grow-your-own).
