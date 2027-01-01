---
type: Procedure
title: Raise heading cabbage seedlings using JA Kyoto guidance
description: Cell sowing and potting-on stages with locally specified nursery inputs.
status: draft
sources:
- id: ja-kyoto-cabbage-256
  title: JA Kyoto — 「キャベツ」の栽培について, July 2023, Vol. 256
  resource: https://jakyoto.com/garden/256-kyabetsu/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Fill a 128-cell tray evenly with moisture-adjusted nursery medium; sow one seed per hole
      about 5 mm deep, cover and water uniformly.
    applicability:
      conditions: JA Kyoto July 2023 heading-cabbage advice; use locally suitable cultivar, season and
        prepared growing inputs.
    evidence:
    - source_id: ja-kyoto-cabbage-256
      relation: supports
      locator: 1 育苗 — 播種
  - id: temperature
    kind: recommendation
    statement: Use 15–25°C for germination and 15–20°C for seedling growth.
    applicability:
      conditions: JA Kyoto July 2023 heading-cabbage advice; use locally suitable cultivar, season and
        prepared growing inputs.
    evidence:
    - source_id: ja-kyoto-cabbage-256
      relation: supports
      locator: 1 育苗 — 温度
  - id: water
    kind: recommendation
    statement: Water in the morning, adjusting the amount so the medium surface is dry by evening.
    applicability:
      conditions: JA Kyoto July 2023 heading-cabbage advice; use locally suitable cultivar, season and
        prepared growing inputs.
    evidence:
    - source_id: ja-kyoto-cabbage-256
      relation: supports
      locator: 1 育苗 — 水分管理
  - id: pot-on
    kind: recommendation
    statement: At two or three true leaves, move seedlings into pots 9 cm in diameter.
    applicability:
      conditions: JA Kyoto July 2023 heading-cabbage advice; use locally suitable cultivar, season and
        prepared growing inputs.
    evidence:
    - source_id: ja-kyoto-cabbage-256
      relation: supports
      locator: 1 育苗 — 鉢上げ
  relations:
  - predicate: applies_to
    target: /crops/cabbage.md
---

# Raise heading cabbage seedlings using JA Kyoto guidance

Raise seedlings for the [Kyoto transplant task](transplant-cabbage-kyoto.md). This is a regional, conditional nursery procedure.

## Before starting

Choose identified [heading cabbage](../crops/cabbage.md) seed suited to the intended local season. Have a 128-cell tray with supporting nursery box, suitable nursery medium, 9 cm pots, a depth marker, thermometer and watering equipment. Confirm the medium’s nutrient charge and seed-lot instructions; this source does not specify a complete medium/fertilizer program or calendar for a named cultivar.

## Sow and manage seedlings

<a id="sow"></a>
Fill a 128-cell tray evenly with moisture-adjusted nursery medium; sow one seed per hole about 5 mm deep, cover and water uniformly.[^ja-kyoto-cabbage-256]

<a id="temperature"></a>
Use 15–25°C for germination and 15–20°C for seedling growth.[^ja-kyoto-cabbage-256]

<a id="water"></a>
Water in the morning, adjusting the amount so the medium surface is dry by evening.[^ja-kyoto-cabbage-256]

<a id="pot-on"></a>
At two or three true leaves, move seedlings into pots 9 cm in diameter.[^ja-kyoto-cabbage-256]

## Follow-up and limits

Inspect emergence and retained seedlings before potting on; record lot, temperature, moisture and abnormal growth. The evening cue concerns the surface, not an instruction to dry the entire root zone. Adjust watering to the observed medium, rather than applying an invented daily volume.

Continue until the [true-leaf transplant stage](transplant-cabbage-kyoto.md#readiness). Resolve local hardening and seedling health before moving outdoors. Pot diameter is not specified pot depth or a final cabbage container. No fixed emergence interval or universal temperature guarantee is made. [Source and preparation-list discrepancy](../sources/cabbage-kyoto-research.md).

[^ja-kyoto-cabbage-256]: [JA Kyoto — 「キャベツ」の栽培について, July 2023, Vol. 256](https://jakyoto.com/garden/256-kyabetsu/).
