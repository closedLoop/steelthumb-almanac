---
type: Procedure
title: Transplant finger millet using the TNAU field method
description: A Tamil Nadu irrigated-field transplanting task, with nursery and water-management prerequisites.
status: draft
sources:
- id: tnau-finger
  title: TNAU Agritech — Crop Production, Ragi; publication date unspecified
  resource: https://agritech.tnau.ac.in/agriculture/millets_ragi.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: bed
    kind: recommendation
    statement: Admit water to the prepared bed and level it before transplanting.
    applicability:
      conditions: TNAU Tamil Nadu irrigated transplanted ragi; seedling age starts at sowing. Not a direct-sowing
        or container method.
    evidence:
    - source_id: tnau-finger
      relation: supports
      locator: III. Management of main field, 1. Transplanting the seedlings
  - id: seedlings
    kind: recommendation
    statement: Use seedlings 18–20 days old, placing two at each planting position.
    applicability:
      conditions: TNAU Tamil Nadu irrigated transplanted ragi; seedling age starts at sowing. Not a direct-sowing
        or container method.
    evidence:
    - source_id: tnau-finger
      relation: supports
      locator: III. Management of main field, 1. Transplanting the seedlings
  - id: layout
    kind: recommendation
    statement: Space planting positions 30 cm between rows and 10 cm within rows, planting seedlings 3
      cm deep.
    applicability:
      conditions: TNAU Tamil Nadu irrigated transplanted ragi; seedling age starts at sowing. Not a direct-sowing
        or container method.
    evidence:
    - source_id: tnau-finger
      relation: supports
      locator: III. Management of main field, 1. Transplanting the seedlings
  relations:
  - predicate: applies_to
    target: /crops/finger-millet.md
---

# Transplant finger millet using the TNAU field method

Use this task for an irrigated soil bed and locally suitable finger-millet stock. The task starts with ready seedlings and a prepared main field; it ends with an inspected, labeled transplanted stand. Use the separate [nursery sowing task](sow-finger-millet-tnau-nursery.md) once its preparation prerequisites are met. Neither task supplies a complete irrigation program.

## Before starting

Confirm the cultivar, local planting season and seedling sowing date. Have the main-field soil preparation and locally appropriate fertility completed, with working irrigation and drainage. Resolve the initial watering and subsequent irrigation plan before lifting seedlings. The source's undated chemical and microbial treatments are not reproduced as current product instructions here; seek applicable local guidance if those treatments are needed.

## Plant

<a id="bed"></a>

1. Admit water to the prepared bed and level it before transplanting.[^tnau-finger]

<a id="seedlings"></a>

2. Use seedlings 18–20 days old, placing two at each planting position.[^tnau-finger]

<a id="layout"></a>

3. Space planting positions 30 cm between rows and 10 cm within rows, planting seedlings 3 cm deep.[^tnau-finger]

The 3 cm value is transplant placement, not a seed-sowing depth. Use a marked spacing guide and depth reference; keep the two seedlings at each position distinct from the single-plant thinning targets in the [direct-sown care branches](care-for-finger-millet.md). Do not substitute this method for their spacing or timing.

## Check the completed task

Editorial implementation: inspect the bed for uneven placement, missed positions and seedlings left exposed or buried beyond the intended depth. Correct placement while transplanting, record the date and cultivar, and check establishment again under the agreed irrigation plan. If seedlings fail to establish, compare affected and unaffected positions, root placement and water distribution before assigning a pest or nutrient cause. Seek local diagnosis for unexplained losses; no rescue dose or transplant-survival rate is established here.

Record nursery age separately from days after transplanting. Do not apply a sowing-based weeding schedule automatically to this stand. Compare the [transplanted-crop weed-control branches](care-for-finger-millet.md#transplant-hand) before choosing local aftercare. Nursery fertility and treatment selection, transplant aftercare, local irrigation delivery and cultivar-specific harvest timing remain research gaps. The [crop hub](../crops/finger-millet.md) links the separate harvest evidence and describes its limits.

[^tnau-finger]: [TNAU Agritech — Crop Production, Ragi](https://agritech.tnau.ac.in/agriculture/millets_ragi.html), III. Management of main field, 1. Transplanting the seedlings; publication date unspecified.
