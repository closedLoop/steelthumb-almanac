---
type: Procedure
title: Plant nagaimo above prepared pipe receivers
description: Place identified nagaimo planting stock in a mapped buried-pipe bed and arrange emergence
  support.
status: draft
sources:
- id: plusys-pipe
  title: Plus Y’s — Nagaimo and jinenjo Clever Pipe instructions
  resource: https://plusys.blog/cleverpipe.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: align
    kind: recommendation
    statement: Align each seed tuber’s growing point with the vertical marker over the receiver.
    applicability:
      conditions: Plus Y’s nagaimo-specific Clever Pipe branch, inspected 2026-09-28; locally permitted
        Japanese ground cultivation with matching equipment.
    evidence:
    - source_id: plusys-pipe
      relation: supports
      locator: 長芋の栽培方法, STEP2 step 1 and POINT
  - id: cover
    kind: recommendation
    statement: Cover the positioned seed tuber with 5 cm of soil.
    applicability:
      conditions: Plus Y’s nagaimo-specific Clever Pipe branch, inspected 2026-09-28; locally permitted
        Japanese ground cultivation with matching equipment.
    evidence:
    - source_id: plusys-pipe
      relation: supports
      locator: 長芋の栽培方法, STEP2 step 2 覆土
    quantity:
      property: soil_cover
      unit: cm
      value: 5
      basis: Soil cover over positioned planting material; distinct from pipe burial depth.
  - id: support
    kind: recommendation
    statement: Install supports and netting when shoots emerge above ground.
    applicability:
      conditions: Plus Y’s nagaimo-specific Clever Pipe branch, inspected 2026-09-28; locally permitted
        Japanese ground cultivation with matching equipment.
    evidence:
    - source_id: plusys-pipe
      relation: supports
      locator: 長芋の栽培方法, STEP4
  relations:
  - predicate: applies_to
    target: /crops/chinese-yam.md
---

# Plant nagaimo above prepared pipe receivers


## Prerequisites

Use the [prepared pipe bed](prepare-nagaimo-pipe-bed.md), its retained marker positions and matching stock/equipment instructions. Check the [crop identity and restrictions](../crops/chinese-yam.md). This task assumes planting material with an identifiable growing point; it does not establish a pre-sprouting method or transfer the ordinary-ground cut-piece recipe into pipe culture.

Before planting, confirm local seasonal suitability, seed-stock preparation, irrigation and a soil/product-specific fertility plan. These care inputs remain unresolved by the adopted route. Have planting tools, prepared stock, supports and netting available. A completed planting task is not a complete growing protocol.

## Placement and emergence

<a id="align"></a>
Align each seed tuber’s growing point with the vertical marker over the receiver.[^plusys-pipe]

<a id="cover"></a>
Cover the positioned seed tuber with 5 cm of soil.[^plusys-pipe]

<a id="support"></a>
Install supports and netting when shoots emerge above ground.[^plusys-pipe]

Editorial check: verify each marker against the receiver map before placing stock. If the map and marker disagree, uncover and relocate the receiver rather than guessing where its center lies. Record the growing-point alignment and cover before closing the planting position. Track emergence separately for each position; do not assume lack of visible growth proves rot or justify repeatedly digging up stock.

## Follow-up

Retain a dated record of planting and emergence. Obtain compatible local watering and feeding instructions before proceeding with the crop. A fertilizer analysis alone does not establish the dose for a particular product or soil, and the source's follow-up dose lacks an explicit application basis. No automatic conversion to grams per plant is made here.

The [pipe-method guide](../guides/nagaimo-pipe-decisions.md) retains fill differences and species boundaries. Follow the [pipe harvest task](harvest-nagaimo-pipes.md) for eventual equipment removal, rather than using the ordinary-ground excavation offset as a pipe-opening instruction.


[^plusys-pipe]: [Plus Y’s — Nagaimo and jinenjo Clever Pipe instructions](https://plusys.blog/cleverpipe.html).
