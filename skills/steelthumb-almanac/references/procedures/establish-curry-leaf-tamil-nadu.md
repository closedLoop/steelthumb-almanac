---
type: Procedure
title: Establish curry leaf in the Tamil Nadu field route
description: Planting layout, establishment water and branching with explicit nutrient-plan gaps.
status: draft
sources:
- id: tnau-curry2016
  title: Tamil Nadu Agricultural University — Curry leaf, English; updated January 2016
  resource: https://agritech.tnau.ac.in/horticulture/horti_vegetables_curry%20leaf.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: recommendation
    statement: TNAU specifies one-year-old curry-leaf seedlings, with one seedling centred in each planting
      pit.
    applicability:
      conditions: TNAU January 2016 English field guide, Tamil Nadu curry leaf; not container settings.
    evidence:
    - source_id: tnau-curry2016
      relation: supports
      locator: Season of sowing and planting
    quantity:
      property: seedling_age_at_field_planting
      unit: year
      value: 1
      basis: Nursery age; not time after field establishment.
  - id: layout
    kind: recommendation
    statement: Use 30 × 30 × 30 cm planting pits at 1.2–1.5 m spacing in the TNAU field route.
    applicability:
      conditions: TNAU January 2016 English field guide, Tamil Nadu curry leaf; not container settings.
    evidence:
    - source_id: tnau-curry2016
      relation: supports
      locator: Preparation of field
    quantity:
      property: field_plant_spacing
      unit: m
      min: 1.2
      max: 1.5
      basis: Source states spacing without distinct row and in-row values; pit dimensions retained in
        statement.
  - id: water
    kind: recommendation
    statement: TNAU irrigates immediately after planting, again on the third day and then weekly.
    applicability:
      conditions: TNAU January 2016 English field guide, Tamil Nadu curry leaf; not container settings.
    evidence:
    - source_id: tnau-curry2016
      relation: supports
      locator: Irrigation
    quantity:
      property: subsequent_irrigation_interval
      unit: week
      value: 1
      basis: After planting and third-day irrigations; no volume or weather adjustment specified.
  - id: train
    kind: recommendation
    statement: At 1 m plant height, remove the terminal bud to encourage basal branching and maintain
      five or six branches per bush.
    applicability:
      conditions: TNAU January 2016 English field guide, Tamil Nadu curry leaf; not container settings.
    evidence:
    - source_id: tnau-curry2016
      relation: supports
      locator: Inter cultivation
    quantity:
      property: plant_height_before_terminal_bud_removal
      unit: m
      value: 1
      basis: Standing plant height; not a length to cut off.
  relations:
  - predicate: applies_to
    target: /crops/curry-leaf.md
---

# Establish curry leaf in the Tamil Nadu field route

Start with labeled [curry-leaf tree](../crops/curry-leaf.md) stock and a locally suitable drained field site. Before using this partial establishment route, arrange a soil-based nutrient plan and an irrigation volume appropriate to the soil and weather. The historical source schedule alone does not provide those inputs.

<a id="stock"></a>
TNAU specifies one-year-old curry-leaf seedlings, with one seedling centred in each planting pit.[^tnau-curry2016]

<a id="layout"></a>
Use 30 × 30 × 30 cm planting pits at 1.2–1.5 m spacing in the TNAU field route.[^tnau-curry2016]

<a id="water"></a>
TNAU irrigates immediately after planting, again on the third day and then weekly.[^tnau-curry2016]

<a id="train"></a>
At 1 m plant height, remove the terminal bud to encourage basal branching and maintain five or six branches per bush.[^tnau-curry2016]

Editorial planting implementation: preserve the root plug, position it at its existing soil level, backfill and settle without leaving the root zone flooded. Inspect soil moisture and rainfall before following the calendar schedule; record actual irrigation and plant response. Transplant depth, soil-level handling and weather adjustment are disclosed implementation choices, not measured TNAU settings.

For terminal-bud removal, use a clean pinch or cut at the shoot tip; do not remove a metre of stem. Record lateral growth before further shaping. Exact branch-selection timing and repeat pruning need additional guidance.

If a plant wilts, distinguish dry soil from continuing wilt in wet ground and inspect drainage/root condition before adding water. Seek local diagnosis for persistent decline, spots or visible pests. The old source's pesticide directions have not been assessed against current labels and are not adopted. Check subsequent growth after any care change.

TNAU language versions differ on pit-preparation lead time and temperature, retained in [source notes](../sources/curry-leaf-research.md); no disputed value is used here. Seed starting and a complete ongoing fertilizer programme remain separate unfinished tasks. [Harvest context](harvest-curry-leaf.md).


[^tnau-curry2016]: [Tamil Nadu Agricultural University — Curry leaf, English; updated January 2016](https://agritech.tnau.ac.in/horticulture/horti_vegetables_curry%20leaf.html).
