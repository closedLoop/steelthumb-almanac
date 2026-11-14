---
type: Procedure
title: Care for pak choi and investigate flowering
description: Moisture, stage-specific bolting observations and early pest exclusion.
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
  - id: moisture
    kind: recommendation
    statement: Keep soil moist, with particular attention to young plants and faster-drying containers.
    applicability:
      conditions: RHS UK home-garden pak choi; harvest stage and cultivar must be selected.
    evidence:
    - source_id: rhs-pak
      relation: supports
      locator: Watering
  - id: bolting
    kind: descriptive
    statement: Both cold snaps and hot, dry conditions can trigger premature flowering.
    applicability:
      conditions: RHS UK home-garden pak choi; harvest stage and cultivar must be selected.
    evidence:
    - source_id: rhs-pak
      relation: supports
      locator: Sowing; Problem Solving
  - id: cold-stage
    kind: descriptive
    statement: Johnny’s warns that repeated nights below 50°F can induce seedling bolting; its warning
      is stage-specific.
    applicability:
      conditions: Johnny’s Joi Choi F1 supplier instructions; full rosettes, not a universal seed recipe.
    evidence:
    - source_id: johnny-joi
      relation: supports
      locator: Culture
    quantity:
      property: seedling_cold_warning
      unit: degF
      value: 50
      basis: Below threshold, especially multiple nights; not a universal frost threshold.
  - id: flower-response
    kind: recommendation
    statement: When flower stems develop, harvest promptly, including other plants from the same sowing.
    applicability:
      conditions: RHS UK home-garden pak choi; harvest stage and cultivar must be selected.
    evidence:
    - source_id: rhs-pak
      relation: supports
      locator: Flowering
  - id: cover
    kind: recommendation
    statement: Johnny’s recommends floating row cover from sowing to exclude flea beetles.
    applicability:
      conditions: Johnny’s Joi Choi F1 supplier instructions; full rosettes, not a universal seed recipe.
    evidence:
    - source_id: johnny-joi
      relation: supports
      locator: Insect pests
  relations:
  - predicate: applies_to
    target: /crops/pak-choi.md
---

# Care for pak choi and investigate flowering

Use the selected [sowing route](sow-pak-choi.md), with a local nutrient plan. Record seed/cultivar, emergence date, recent weather and moisture. Distinguish a flowering stalk from a vegetative rosette before deciding the crop has reached its intended endpoint.

<a id="moisture"></a>
Keep soil moist, with particular attention to young plants and faster-drying containers.[^rhs-pak]

<a id="bolting"></a>
Both cold snaps and hot, dry conditions can trigger premature flowering.[^rhs-pak]

<a id="cold-stage"></a>
Johnny’s warns that repeated nights below 50°F can induce seedling bolting; its warning is stage-specific.[^johnny-joi]

<a id="flower-response"></a>
When flower stems develop, harvest promptly, including other plants from the same sowing.[^rhs-pak]

<a id="cover"></a>
Johnny’s recommends floating row cover from sowing to exclude flea beetles.[^johnny-joi]

Suggested follow-up: compare onset of stalk elongation with recent cold exposure, heat, drying and cultivar/age. Harvest according to the [harvest task](harvest-pak-choi.md), then change the identified sowing-season or moisture problem in a new planting; removing the stalk is not a promise to restore a long leaf-harvest period. Record later results separately from the proposed explanation.

For holes, inspect actual insects and leaf undersides rather than assigning every hole to flea beetles. The cover recommendation is preventive, not proof that a damaged crop is pest-free. Severe decline, distorted roots or unexplained leaf lesions need a more complete local diagnostic assessment. Fertilizer needs cannot be diagnosed from yellow leaves alone.

Container feeding rate, calibrated irrigation volumes and region-specific pest management remain open. [Crop hub](../crops/pak-choi.md) · [Source review](../sources/pak-choi-research.md).


[^rhs-pak]: [RHS Advice Team — How to grow pak choi](https://www.rhs.org.uk/vegetables/pak-choi/grow-your-own).
[^johnny-joi]: [Johnny’s Selected Seeds — Joi Choi F1, product 507](https://www.johnnyseeds.com/vegetables/greens/pac-choi-bok-choy/joi-choi-f1-green-seed-507.html).
