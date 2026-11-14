---
type: Procedure
title: Direct sow winter squash
description: Establish a labeled culinary winter-squash selection in a warm outdoor bed.
status: draft
sources:
- id: umd-winter-squash
  title: University of Maryland Extension — Growing Winter Squash in a Home Garden, updated April 5, 2023
  resource: https://extension.umd.edu/resource/growing-winter-squash-home-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Sow after frost danger passes and soil warms, in full sun.
    applicability:
      conditions: Maryland outdoor direct-seed route; no worldwide planting month.
    evidence:
    - source_id: umd-winter-squash
      relation: supports
      locator: Planting winter squash facts
  - id: sow
    kind: recommendation
    statement: Sow 2–3 seeds per position, four seed-thicknesses deep; cut excess seedlings, retaining
      the strongest.
    applicability:
      conditions: Direct sowing; depth is relative to seed thickness.
    evidence:
    - source_id: umd-winter-squash
      relation: supports
      locator: Planting winter squash facts — Planting
    quantity:
      property: sowing_depth_multiple
      unit: seed thickness
      value: 4
      basis: Seed-dependent depth, not inches.
  - id: spacing
    kind: recommendation
    statement: Space positions 3–4 feet apart, with rows 6–8 feet apart according to type.
    applicability:
      conditions: Outdoor ground layout; choose within ranges using the labeled type.
    evidence:
    - source_id: umd-winter-squash
      relation: supports
      locator: Planting winter squash facts — Spacing
    quantity:
      property: plant_spacing
      unit: ft
      min: 3
      max: 4
      basis: Within row; row spacing 6–8 ft.
  relations:
  - predicate: applies_to
    target: /crops/winter-squash.md
---

# Direct sow winter squash

Use [winter-squash](../crops/winter-squash.md) seed, a cultivar packet, prepared bed, water and labels. Confirm that the local season can accommodate the selected cultivar; a crop-wide maturity number is insufficient. Obtain soil-test and product guidance through [care](care-for-winter-squash.md#fertility) before amending.

<a id="season"></a>
Sow after frost danger passes and soil warms, in full sun.[^umd-winter-squash]

<a id="sow"></a>
Sow 2–3 seeds per position, four seed-thicknesses deep; cut excess seedlings, retaining the strongest.[^umd-winter-squash]

<a id="spacing"></a>
Space positions 3–4 feet apart, with rows 6–8 feet apart according to type.[^umd-winter-squash]

Mark positions, place and cover seed at the supported depth, and record sowing date and label. Check soil moisture and emergence; investigate dry seed zones, cold conditions or damaged seedlings before resowing. These observation steps are editorial workflow, not a measured irrigation schedule. Follow the thinning instruction after emergence, then maintain the survivors with the linked care task.

Numeric germination temperature, emergence interval and local succession dates require cultivar/regional evidence. Indoor propagation and final container design remain separate research tasks. [Sources](../sources/winter-squash-research.md).


[^umd-winter-squash]: [University of Maryland Extension — Growing Winter Squash in a Home Garden, updated April 5, 2023](https://extension.umd.edu/resource/growing-winter-squash-home-garden).
