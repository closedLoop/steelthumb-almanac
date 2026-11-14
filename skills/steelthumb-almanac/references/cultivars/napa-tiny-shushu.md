---
type: Cultivar
title: Tiny Shushu napa cabbage
description: Named mini napa with system-specific transplant stages and field layout.
status: draft
sources:
- id: sakata-tiny
  title: Sakata — タイニーシュシュ (Tiny Shushu), product 922624
  resource: https://www.sakataseed.co.jp/product/item/?code=922624
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Sakata identifies タイニーシュシュ (Tiny Shushu) as a very early hakusai cultivar.
    applicability:
      conditions: Sakata Tiny Shushu Japanese cultivar guidance; local season and nursery system must
        be identified. No container or soilless transfer.
    evidence:
    - source_id: sakata-tiny
      relation: supports
      locator: Product heading; 特長
  - id: cell
    kind: recommendation
    statement: Transplant cell-tray Tiny Shushu plants at 3–4 true leaves.
    applicability:
      conditions: Sakata Tiny Shushu Japanese cultivar guidance; local season and nursery system must
        be identified. No container or soilless transfer.
    evidence:
    - source_id: sakata-tiny
      relation: supports
      locator: タネまき～植えつけ
    quantity:
      property: cell_transplant_true_leaves
      unit: leaf
      min: 3
      max: 4
      basis: Cell-tray branch only.
  - id: pot
    kind: recommendation
    statement: Transplant pot-raised Tiny Shushu plants at 5–6 true leaves.
    applicability:
      conditions: Sakata Tiny Shushu Japanese cultivar guidance; local season and nursery system must
        be identified. No container or soilless transfer.
    evidence:
    - source_id: sakata-tiny
      relation: supports
      locator: タネまき～植えつけ
    quantity:
      property: pot_transplant_true_leaves
      unit: leaf
      min: 5
      max: 6
      basis: Nursery pots, not container finishing.
  - id: layout
    kind: recommendation
    statement: Use 60 cm between ridges and 25 cm between plants.
    applicability:
      conditions: Sakata Tiny Shushu Japanese cultivar guidance; local season and nursery system must
        be identified. No container or soilless transfer.
    evidence:
    - source_id: sakata-tiny
      relation: supports
      locator: タネまき～植えつけ
    quantity:
      property: plant_spacing
      unit: cm
      value: 25
      basis: Field plant interval; ridge interval separately 60 cm.
  - id: cold
    kind: descriptive
    statement: Prolonged cold exposure of small spring seedlings risks bolting.
    applicability:
      conditions: Sakata Tiny Shushu Japanese cultivar guidance; local season and nursery system must
        be identified. No container or soilless transfer.
    evidence:
    - source_id: sakata-tiny
      relation: supports
      locator: タネまき～植えつけ
  - id: ready
    kind: descriptive
    statement: A firm head under hand pressure indicates harvest readiness.
    applicability:
      conditions: Sakata Tiny Shushu Japanese cultivar guidance; local season and nursery system must
        be identified. No container or soilless transfer.
    evidence:
    - source_id: sakata-tiny
      relation: supports
      locator: 収穫
  relations:
  - predicate: cultivar_of
    target: /crops/napa-cabbage.md
---

# Tiny Shushu napa cabbage

<a id="identity"></a>
Sakata identifies タイニーシュシュ (Tiny Shushu) as a very early hakusai cultivar.[^sakata-tiny]

<a id="cell"></a>
Transplant cell-tray Tiny Shushu plants at 3–4 true leaves.[^sakata-tiny]

<a id="pot"></a>
Transplant pot-raised Tiny Shushu plants at 5–6 true leaves.[^sakata-tiny]

<a id="layout"></a>
Use 60 cm between ridges and 25 cm between plants.[^sakata-tiny]

<a id="cold"></a>
Prolonged cold exposure of small spring seedlings risks bolting.[^sakata-tiny]

<a id="ready"></a>
A firm head under hand pressure indicates harvest readiness.[^sakata-tiny]

A selection within [napa cabbage](../crops/napa-cabbage.md). Tiny Shushu is an English transliteration here; retain the Japanese name, supplier and lot. Mini size alone does not establish pot volume or hydroponic spacing.

Choose one nursery branch above. These named-stock stages do not automatically inherit the generic [Japanese establishment guide](../guides/napa-japanese-establishment.md) or its fertility totals. Exact local season, nursery depth/medium, hardening, transplant depth and nutrient plan remain required inputs.

For physical cutting use the separately sourced [napa harvest action](../procedures/harvest-napa-cabbage.md#cut). This combines Sakata readiness with the existing Minnesota cutting method explicitly; it is not a complete single-source growing trial. The [bolting investigation](../procedures/sow-napa-cabbage-uk.md#investigate) helps distinguish stalk development from slow heading. Record cold history, nursery system and subsequent head growth; unexplained lesions or collapse need local diagnosis.

The cultivar page supplies feeding timing without a dose. Do not substitute generic fertilizer handfuls or whole-crop nutrient totals for a product/soil plan. No guaranteed maturity date, comparative resistance, head weight, container count or food-safety claim adopted. [Source review](../sources/napa-research.md#tiny-shushu).


[^sakata-tiny]: [Sakata — タイニーシュシュ (Tiny Shushu), product 922624](https://www.sakataseed.co.jp/product/item/?code=922624).
