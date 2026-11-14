---
type: Procedure
title: Grow leaf amaranth for leaves
description: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
  not wild-plant identification. Leaf-purpose Amaranthus selection; species and mature size must be retained
  from the supplier label.
status: draft
sources:
- id: wrc-alv-2012
  title: Production Guidelines for African Leafy Vegetables — Jansen van Rensburg, van Averbeke, Beletse
    and Slabbert; WRC TT 536/12 (2012)
  resource: https://amanziforfood.co.za/wp-content/uploads/2017/08/PGALV.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use an unshaded nursery near water; the manual places this warm-season crop in South Africa’s
      October–February growing period.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Leaf-purpose Amaranthus selection; species and mature size must
        be retained from the supplier label.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed pp. 16–17, Sowing; Crop management
  - id: sow
    kind: recommendation
    statement: Sow seed 0.5–1 cm deep, cover lightly and water gently without washing it away.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Leaf-purpose Amaranthus selection; species and mature size must
        be retained from the supplier label.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 16, Sowing
    quantity:
      property: sowing_depth
      unit: cm
      min: 0.5
      max: 1
      basis: Depth of seed in nursery or direct-sown soil.
  - id: transplant-stage
    kind: recommendation
    statement: Transplant when seedlings have four true leaves and are around 15 cm tall.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Leaf-purpose Amaranthus selection; species and mature size must
        be retained from the supplier label.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 16, Transplanting
    quantity:
      property: transplant_true_leaf_count
      unit: leaf
      value: 4
      basis: True leaves on the seedling; source also gives approximately 15 cm height.
  - id: spacing
    kind: recommendation
    statement: Choose spacing for the selection’s mature size; the manual gives layouts from 20 × 20 cm
      to 50 × 50 cm.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Leaf-purpose Amaranthus selection; species and mature size must
        be retained from the supplier label.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 17, Crop management
    quantity:
      property: plant_and_row_spacing
      unit: cm
      min: 20
      max: 50
      basis: Range of square layouts, chosen by plant size; not tested pot density.
  - id: moisture
    kind: recommendation
    statement: 'Water regularly during leaf production: the manual associates drought with flowering and
      loss of continued leaf production.'
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Leaf-purpose Amaranthus selection; species and mature size must
        be retained from the supplier label.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 17, Water requirements
  - id: harvest
    kind: recommendation
    statement: Pick individual leaves and growing tips, or use the manual’s alternative of cutting the
      plant back.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Leaf-purpose Amaranthus selection; species and mature size must
        be retained from the supplier label.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 17, Harvest
  - id: seedling-health
    kind: recommendation
    statement: For seedling production, use clean seed, well-drained soil and good ventilation; the manual
      lists damping-off among possible seedling diseases.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Leaf-purpose Amaranthus selection; species and mature size must
        be retained from the supplier label.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 17, Pest and disease
  relations:
  - predicate: applies_to
    target: /crops/leaf-amaranth.md
---

# Grow leaf amaranth for leaves

Choose a named leaf-purpose selection and obtain its species and mature-size information before assigning spacing. Prepare a soil bed and have water, seed or seedlings, and a small tool for lifting seedlings. The source covers a crop group; it does not establish that every amaranth sold for grain or ornament has the same leaf-production route.

<a id="site"></a>
Use an unshaded nursery near water; the manual places this warm-season crop in South Africa’s October–February growing period.[^wrc-alv-2012]

<a id="sow"></a>
Sow seed 0.5–1 cm deep, cover lightly and water gently without washing it away.[^wrc-alv-2012]

<a id="transplant-stage"></a>
Transplant when seedlings have four true leaves and are around 15 cm tall.[^wrc-alv-2012]

<a id="spacing"></a>
Choose spacing for the selection’s mature size; the manual gives layouts from 20 × 20 cm to 50 × 50 cm.[^wrc-alv-2012]

<a id="moisture"></a>
Water regularly during leaf production: the manual associates drought with flowering and loss of continued leaf production.[^wrc-alv-2012]

<a id="harvest"></a>
Pick individual leaves and growing tips, or use the manual’s alternative of cutting the plant back.[^wrc-alv-2012]

<a id="seedling-health"></a>
For seedling production, use clean seed, well-drained soil and good ventilation; the manual lists damping-off among possible seedling diseases.[^wrc-alv-2012]

## Actions and follow-up

Use the [shared transplant steps](transplant-african-leafy-vegetables.md) at the stated stage. The sowing branch can be direct or in a nursery; select final spacing from the supplier’s mature-size guidance rather than inventing one optimum for the entire genus. Use individual leaf/tip picking as the harvest branch here once plants are growing well; a crop-specific cutback height is not established.

For poor leaf production, record whether a flower stalk is present and whether the soil has repeatedly dried; the source supports restoring regular water, not a promise to reverse flowering. Compare subsequent leaf growth or plan a new sowing. For seedling collapse, inspect the stem base, soil drainage and airflow; damping-off is a candidate, not a diagnosis from wilt alone. Improve those nursery conditions for replacement seedlings and seek local diagnosis if collapse persists.

## Inputs and unresolved routes

Before planting, resolve nutrient inputs through soil assessment and local vegetable fertilizer instructions; no universal fertilizer dose is established here. Daily liters per square metre from the historic source are not adopted as a climate-independent schedule. A cultivar-specific spacing choice remains a required input. Species-specific germination temperature, flowering response and harvest intervals need a named packet or trial. Grain harvest, microgreens, food preparation, container dimensions and protected/soilless routes are separate research tasks.

[Crop card](../crops/leaf-amaranth.md) · [Source scope and irrigation conflict](../sources/african-leafy-vegetables-research.md).

[^wrc-alv-2012]: [Production Guidelines for African Leafy Vegetables — Jansen van Rensburg, van Averbeke, Beletse and Slabbert; WRC TT 536/12 (2012)](https://amanziforfood.co.za/wp-content/uploads/2017/08/PGALV.pdf).
