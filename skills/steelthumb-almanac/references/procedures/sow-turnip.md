---
type: Procedure
title: Sow turnips for roots
description: A UK direct-sown ground route with harvest-purpose spacing.
status: draft
sources:
- id: rhs-turnip
  title: RHS Advice Team — How to Grow Turnips (undated)
  resource: https://www.rhs.org.uk/vegetables/turnips/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: RHS sows early turnips March–June and maincrops July–mid-August.
    applicability:
      conditions: RHS UK outdoor turnips for roots; calendar is regional, not global.
    evidence:
    - source_id: rhs-turnip
      relation: supports
      locator: Choosing What To Grow
  - id: site
    kind: recommendation
    statement: Choose sunny, well-drained ground improved with compost.
    applicability:
      conditions: RHS UK outdoor turnips for roots; calendar is regional, not global.
    evidence:
    - source_id: rhs-turnip
      relation: supports
      locator: Preparing The Ground
  - id: sow
    kind: recommendation
    statement: RHS sows 1 cm deep in rows 23–30 cm apart.
    applicability:
      conditions: RHS UK outdoor turnips for roots; calendar is regional, not global.
    evidence:
    - source_id: rhs-turnip
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: Outdoor drill depth; row spacing retained in statement.
  - id: thin
    kind: recommendation
    statement: For larger roots, RHS thins early varieties to 15 cm and maincrops to 23 cm.
    applicability:
      conditions: RHS UK outdoor turnips for roots; calendar is regional, not global.
    evidence:
    - source_id: rhs-turnip
      relation: supports
      locator: Sowing outdoors, thinning
    quantity:
      property: early_root_plant_spacing
      unit: cm
      value: 15
      basis: Early varieties; maincrop spacing separately retained in statement.
  relations:
  - predicate: applies_to
    target: /crops/turnip.md
---

# Sow turnips for roots

Choose labeled early or maincrop seed for this UK branch. Outside that climate, establish the local cool-season window before using its calendar. Have prepared ground, seed, a ruler and gentle watering equipment. Complete the [fertility decision](care-for-turnip.md#feed) before sowing; it is a U.S. guidance transfer.

<a id="season"></a>
RHS sows early turnips March–June and maincrops July–mid-August.[^rhs-turnip]

<a id="site"></a>
Choose sunny, well-drained ground improved with compost.[^rhs-turnip]

<a id="sow"></a>
RHS sows 1 cm deep in rows 23–30 cm apart.[^rhs-turnip]

<a id="thin"></a>
For larger roots, RHS thins early varieties to 15 cm and maincrops to 23 cm.[^rhs-turnip]

Use the source-owned settings in sequence: choose season and site, prepare the shallow rows, sow thinly, cover and gently water. Thin for the chosen root purpose and retain a record of actual stand spacing. The source's module/container branches use different depths; they are not silently substituted here.

After emergence, move to [care](care-for-turnip.md). Record sowing date, cultivar, emergence and gaps before changing the next sowing. If emergence is poor, inspect the seedbed's moisture and the actual seed depth; this is a troubleshooting observation plan, not a proven diagnosis. Packet-specific germination limits remain a required input when using controlled propagation.

[Crop hub](../crops/turnip.md) · [Source review](../sources/turnip-research.md).


[^rhs-turnip]: [RHS Advice Team — How to Grow Turnips (undated)](https://www.rhs.org.uk/vegetables/turnips/grow-your-own).


[Japanese small-turnip field and container branches](../guides/turnip-japan.md).
