---
type: Guide
title: 'Caraway: Finnish field establishment planning'
description: Trans Farm sowing context with explicit field-scale and seed-lot limits.
status: draft
sources:
- id: transfarm-sow
  title: Trans Farm Oy — Kuminan kylvö, cultivation guide; revision unspecified
  resource: https://www.transfarm.fi/kuminan-viljelyopas/kuminan-kylvo/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: timing
    kind: recommendation
    statement: Choose sowing timing according to soil moisture.
    applicability:
      conditions: Trans Farm Finnish commercial biennial caraway seed-production guidance; actual cultivar/lot
        and local field conditions still required. Not annual caraway or a universal home-garden recipe.
    evidence:
    - source_id: transfarm-sow
      relation: supports
      locator: Opening bullet list; Muokkaus
  - id: seedbed
    kind: recommendation
    statement: Prepare a shallow, level, fine seedbed.
    applicability:
      conditions: Trans Farm Finnish commercial biennial caraway seed-production guidance; actual cultivar/lot
        and local field conditions still required. Not annual caraway or a universal home-garden recipe.
    evidence:
    - source_id: transfarm-sow
      relation: supports
      locator: Opening list; Muokkaus; Kylvötekniikka
  - id: depth
    kind: recommendation
    statement: Sow at 1–2 cm depth.
    applicability:
      conditions: Trans Farm Finnish commercial biennial caraway seed-production guidance; actual cultivar/lot
        and local field conditions still required. Not annual caraway or a universal home-garden recipe.
    evidence:
    - source_id: transfarm-sow
      relation: supports
      locator: Kylvötekniikka
    quantity:
      property: sowing_depth
      min: 1
      max: 2
      unit: cm
      basis: Seed placement below soil surface; Finnish field route.
  - id: rows
    kind: recommendation
    statement: Use rows 12.5–25 cm apart.
    applicability:
      conditions: Trans Farm Finnish commercial biennial caraway seed-production guidance; actual cultivar/lot
        and local field conditions still required. Not annual caraway or a universal home-garden recipe.
    evidence:
    - source_id: transfarm-sow
      relation: supports
      locator: Kylvötekniikka
    quantity:
      property: row_spacing
      min: 12.5
      max: 25
      unit: cm
      basis: Between rows, not within-row plant spacing.
  - id: emergence
    kind: descriptive
    statement: The guide lists emergence 10–20 days after sowing.
    applicability:
      conditions: Trans Farm Finnish commercial biennial caraway seed-production guidance; actual cultivar/lot
        and local field conditions still required. Not annual caraway or a universal home-garden recipe.
    evidence:
    - source_id: transfarm-sow
      relation: supports
      locator: Opening list — taimettuminen
    quantity:
      property: emergence_after_sowing
      min: 10
      max: 20
      unit: day
      basis: Source expectation, not guaranteed emergence or a discard deadline.
---

# Plan Finnish field establishment for caraway

Use labeled biennial [caraway](../crops/caraway.md) planting seed and retain its cultivar, lot and germination information. This guide interprets a Finnish commercial field branch. It does not replace local soil, nutrient, water or weed-management planning, and it does not establish a complete home, container or controlled-system method.

## Sowing decisions

<a id="timing"></a>
Choose sowing timing according to soil moisture.[^transfarm-sow]

<a id="seedbed"></a>
Prepare a shallow, level, fine seedbed.[^transfarm-sow]

<a id="depth"></a>
Sow at 1–2 cm depth.[^transfarm-sow]

<a id="rows"></a>
Use rows 12.5–25 cm apart.[^transfarm-sow]

<a id="emergence"></a>
The guide lists emergence 10–20 days after sowing.[^transfarm-sow]

Depth, row spacing and emergence are different decisions. Neither a row interval nor the quoted emergence range supplies a final stand or a seed count per row. Obtain a lot-specific sowing rate, equipment calibration and intended number of cropping years before committing the planting plan. The source has several rate branches for different establishment approaches; none is silently treated as interchangeable or converted into a household density here.

Check actual placement and contact with moist soil after a trial pass of the chosen equipment. This is an editorial implementation check, not a new experiment or a guarantee that a commercial drill setting transfers to hand sowing. If seeds sit too deeply, correct placement before completing the bed. Do not compensate automatically by increasing seed rate.

For patchy emergence, compare affected areas with seed depth, surface crust, moisture and placement records. Examine the seed lot and any known soil-treatment history with appropriate local advice before assigning a cause. Avoid treating all late emergence as dead seed or adding nutrients simply because seedlings are absent. Record observations and any justified correction separately.

## Continue the correct lifecycle

Keep the existing [biennial lifecycle and crowding discussion](../procedures/care-and-harvest-caraway.md) beside the local plan. That earlier regional synthesis is not the care program used by Trans Farm. Resolve field-specific nutrition, establishment irrigation and weed competition with a matched regional guide before calling the route complete.

At seed maturity, use the [Finnish harvest interpretation](caraway-finnish-harvest-decisions.md) to distinguish cultivar shedding behavior and measurement decisions. The earlier [home sowing procedure](../procedures/sow-caraway.md) remains a separate supplier/extension synthesis; the Finnish dimensions are not substituted into it.

Unresolved: actual selection and lot, seed-rate branch, local care, original annual-selection/cold-response trials, home-scale drying/storage acceptance and pot/protected/soilless operation. [Source inspection](../sources/caraway-finnish-practice-research.md).


[^transfarm-sow]: [Trans Farm Oy — Kuminan kylvö, cultivation guide; revision unspecified](https://www.transfarm.fi/kuminan-viljelyopas/kuminan-kylvo/).
