---
type: Procedure
title: Sow pak choi for the intended harvest
description: Separate RHS baby/full-rosette establishment from the Joi Choi supplier route.
status: draft
sources:
- id: rhs-pak
  title: RHS Advice Team — How to grow pak choi
  resource: https://www.rhs.org.uk/vegetables/pak-choi/grow-your-own
- id: johnny-joi
  title: Johnny’s Selected Seeds — Joi Choi F1, product 507
  resource: https://www.johnnyseeds.com/vegetables/greens/pac-choi-bok-choy/joi-choi-f1-green-seed-507.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rhs-depth
    kind: recommendation
    statement: RHS sows 2 cm deep, with rows at least 30 cm apart.
    applicability:
      conditions: RHS UK home-garden pak choi; harvest stage and cultivar must be selected.
    evidence:
    - source_id: rhs-pak
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 2
      basis: RHS outdoor branch; minimum row separation retained in statement.
  - id: stage-spacing
    kind: recommendation
    statement: RHS thins to 8–10 cm for baby leaves, 20 cm for semi-mature plants, or 25–30 cm for mature
      rosettes.
    applicability:
      conditions: RHS UK home-garden pak choi; harvest stage and cultivar must be selected.
    evidence:
    - source_id: rhs-pak
      relation: supports
      locator: Thinning out seedlings
    quantity:
      property: baby_leaf_plant_spacing
      unit: cm
      min: 8
      max: 10
      basis: Select one harvest stage; other spacings remain scoped in statement.
  - id: pot
    kind: recommendation
    statement: For baby leaves, RHS specifies pots at least 30 cm wide with peat-free multipurpose compost.
    applicability:
      conditions: RHS UK home-garden pak choi; harvest stage and cultivar must be selected.
    evidence:
    - source_id: rhs-pak
      relation: supports
      locator: Sowing in containers
    quantity:
      property: minimum_container_width
      unit: cm
      value: 30
      basis: Width, not depth or volume.
  - id: joi-depth
    kind: recommendation
    statement: Johnny’s sows ¼ inch deep in rows 12–18 inches apart, then thins to the cultivar spacing.
    applicability:
      conditions: Johnny’s Joi Choi F1 supplier instructions; full rosettes, not a universal seed recipe.
    evidence:
    - source_id: johnny-joi
      relation: supports
      locator: Direct seeding
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: Supplier branch, not RHS depth.
  relations:
  - predicate: applies_to
    target: /crops/pak-choi.md
---

# Sow pak choi for the intended harvest

Select labeled seed, a harvest stage and one source route. Prepare weed-free fertile, moisture-retentive soil; the RHS route uses a sunny early/late-season position or light summer shade. Retain local sowing dates and packet instructions.[^rhs-pak]

## RHS direct-sown route

<a id="rhs-depth"></a>
RHS sows 2 cm deep, with rows at least 30 cm apart.[^rhs-pak]

<a id="stage-spacing"></a>
RHS thins to 8–10 cm for baby leaves, 20 cm for semi-mature plants, or 25–30 cm for mature rosettes.[^rhs-pak]

<a id="pot"></a>
For baby leaves, RHS specifies pots at least 30 cm wide with peat-free multipurpose compost.[^rhs-pak]

Water the seedbed as needed to maintain moisture and check emergence before thinning. Exact emergence timing is not a promised endpoint. For a container, the inspected source supplies no numeric depth or feeding schedule: obtain an appropriate container/medium specification before considering bag selection complete. Do not infer a pot plant count from diameter without documenting the layout.

## Joi Choi supplier route

<a id="joi-depth"></a>
Johnny’s sows ¼ inch deep in rows 12–18 inches apart, then thins to the cultivar spacing.[^johnny-joi]

Use [Joi Choi's final spacing](../cultivars/pak-choi-joi-choi.md#spacing). The two sowing depths differ materially; they are not unit conversions or endpoints of one recommended range. Keep the actual packet and chosen depth in the growing record. The [care task](care-for-pak-choi.md) supplies stage-aware bolting checks.

This procedure adopts direct seeding. Transplant cell size, nursery climate and transplant timing need a separate complete route before protected-crop scaling. Establish a soil-test or medium-label nutrient plan; no unsupported fertilizer dose is supplied.

[Crop hub](../crops/pak-choi.md) · [Evidence](../sources/pak-choi-research.md).


[^rhs-pak]: [RHS Advice Team — How to grow pak choi](https://www.rhs.org.uk/vegetables/pak-choi/grow-your-own).
[^johnny-joi]: [Johnny’s Selected Seeds — Joi Choi F1, product 507](https://www.johnnyseeds.com/vegetables/greens/pac-choi-bok-choy/joi-choi-f1-green-seed-507.html).
