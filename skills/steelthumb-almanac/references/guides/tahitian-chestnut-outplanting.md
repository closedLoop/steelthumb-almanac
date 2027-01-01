---
type: Guide
title: 'Tahitian chestnut: plan the nursery-to-field transition'
description: Readiness, gradual light exposure and context-specific layout alternatives
  with physical planting gaps retained.
status: draft
sources:
- id: pauku-inocarpus2006
  title: Richard L. Pauku — Inocarpus fagifer (Tahitian chestnut), version 2.1, April
    2006; in C. R. Elevitch (ed.), Species Profiles for Pacific Island Agroforestry,
    Permanent Agriculture Resources
  resource: https://raskisimani.com/wp-content/uploads/2013/01/inocarpus-tahitian-chestnut.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: height
    kind: recommendation
    statement: Pauku gives an ideal outplanting height of 20–30 cm.
    applicability:
      conditions: Pauku 2006 Pacific agroforestry guidance; identified Inocarpus fagifer
        seedlings, not a tested route for every site.
    evidence:
    - source_id: pauku-inocarpus2006
      relation: supports
      locator: Printed p. 7, Approximate size
    quantity:
      property: seedling_height
      unit: cm
      min: 20
      max: 30
      basis: Ideal seedling size at outplanting, alongside leaf readiness.
  - id: leaves
    kind: recommendation
    statement: Seedlings should have more than five true leaves.
    applicability:
      conditions: Pauku 2006 Pacific agroforestry guidance; identified Inocarpus fagifer
        seedlings, not a tested route for every site.
    evidence:
    - source_id: pauku-inocarpus2006
      relation: supports
      locator: Printed p. 7, Approximate size
    quantity:
      property: minimum_true_leaf_count
      unit: leaf
      value: 6
      basis: 'Whole-leaf count: source says more than five; six is the derived integer
        minimum.'
  - id: harden
    kind: recommendation
    statement: Increase light gradually over a couple of weeks before transplanting.
    applicability:
      conditions: Pauku 2006 Pacific agroforestry guidance; identified Inocarpus fagifer
        seedlings, not a tested route for every site.
    evidence:
    - source_id: pauku-inocarpus2006
      relation: supports
      locator: Printed p. 7, Time to outplanting
  - id: wet
    kind: recommendation
    statement: Transplant during wet periods to reduce adverse field effects.
    applicability:
      conditions: Pauku 2006 Pacific agroforestry guidance; identified Inocarpus fagifer
        seedlings, not a tested route for every site.
    evidence:
    - source_id: pauku-inocarpus2006
      relation: supports
      locator: Printed p. 7, Time to outplanting
  - id: boundary
    kind: descriptive
    statement: A 10 × 10 m boundary layout was used in the Reef Islands, Solomon Islands.
    applicability:
      conditions: Pauku 2006 Pacific agroforestry guidance; identified Inocarpus fagifer
        seedlings, not a tested route for every site.
    evidence:
    - source_id: pauku-inocarpus2006
      relation: supports
      locator: Printed p. 8, Guidelines for outplanting
    quantity:
      property: square_layout_spacing
      unit: m
      value: 10
      basis: Both axes of the reported boundary layout; not an area value or general
        orchard recommendation.
  - id: orchard
    kind: recommendation
    statement: Pauku suggests a 5 × 5 m orchard layout.
    applicability:
      conditions: Pauku 2006 Pacific agroforestry guidance; identified Inocarpus fagifer
        seedlings, not a tested route for every site.
    evidence:
    - source_id: pauku-inocarpus2006
      relation: supports
      locator: Printed p. 8, Guidelines for outplanting
    quantity:
      property: square_layout_spacing
      unit: m
      value: 5
      basis: Both axes of the suggested orchard layout; not a measured optimum.
---

# Tahitian chestnut: plan the nursery-to-field transition

Use this guide after the [seed-sowing stage](../procedures/sow-tahitian-chestnut.md) for identified [Tahitian chestnut](../crops/tahitian-chestnut.md). It supports readiness and planning decisions, not the complete physical planting operation.

## Assess the seedling and schedule

<a id="height"></a>Pauku gives an ideal outplanting height of 20–30 cm.[^pauku-inocarpus2006]

<a id="leaves"></a>Seedlings should have more than five true leaves.[^pauku-inocarpus2006] The structured minimum of six is an explicit integer interpretation, not a different source threshold.

<a id="harden"></a>Increase light gradually over a couple of weeks before transplanting.[^pauku-inocarpus2006] Obtain a nursery-specific progression and assess the plant's response; the source does not give a daily schedule.

<a id="wet"></a>Transplant during wet periods to reduce adverse field effects.[^pauku-inocarpus2006] This seasonal cue does not specify a planting-day soil-moisture threshold or replace a local site assessment.

Do not use age alone as the transfer decision. Record height, true-leaf count, nursery light history and condition. If size and leaf readiness disagree, seek nursery guidance before proceeding. Persistent decline during hardening calls for assessment of actual light, moisture and root condition rather than an automatic transplant. These are editorial investigation checks, not a tested remediation protocol.

## Choose a layout for its stated context

<a id="boundary"></a>A 10 × 10 m boundary layout was used in the Reef Islands, Solomon Islands.[^pauku-inocarpus2006]

<a id="orchard"></a>Pauku suggests a 5 × 5 m orchard layout.[^pauku-inocarpus2006]

A reported boundary arrangement and a suggested orchard arrangement are different kinds of evidence. Do not average them or treat either as a universal space allowance. Resolve the actual planting purpose, neighbouring crops, mature space and access with local advice. Neither layout establishes feasibility in a small raised bed or in a greenhouse.

## Resolve before planting

Obtain a method matched to the nursery container and root ball: hole geometry, planting depth, handling, backfill and establishment care. The source's hole-diameter instruction does not identify the intended root-ball size, so it is not adopted as a universal planting rule. Its conditional leaf trimming also lacks a removal amount; no trimming recipe is supplied here.

Record the chosen layout and any deviations, then follow the separately resolved establishment plan. Check plant condition and new growth after transfer; readiness criteria alone are not a survival prediction. The [research record](../sources/tahitian-chestnut-research.md) preserves the outstanding field, harvest and culinary work.

[^pauku-inocarpus2006]: [Richard L. Pauku — Inocarpus fagifer (Tahitian chestnut), version 2.1, April 2006; in C. R. Elevitch (ed.), Species Profiles for Pacific Island Agroforestry, Permanent Agriculture Resources](https://raskisimani.com/wp-content/uploads/2013/01/inocarpus-tahitian-chestnut.pdf).
