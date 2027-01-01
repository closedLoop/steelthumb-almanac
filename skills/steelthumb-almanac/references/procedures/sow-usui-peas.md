---
type: Procedure
title: Sow and thin Usui peas
description: Supplier-scoped ground establishment from prepared bed to thinned seedlings.
status: draft
sources:
- id: nichinou-usui
  title: Nihon Nousan Shubyou (Nichinou) — うすいえんどうの育て方（一例）
  resource: https://nichinou.co.jp/saibai/20760
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: prepare
    kind: recommendation
    statement: Do not soak seed; moisten the bed the day before sowing and mark stations 30–40 cm apart.
    applicability:
      conditions: Nichinou Usui supplier example; direct sowing in prepared ground at a locally suitable
        season, not a nursery-pot or controlled-system protocol.
    evidence:
    - source_id: nichinou-usui
      relation: supports
      locator: 栽培の要点 and タネまき
  - id: sow
    kind: recommendation
    statement: Place 3–4 seeds evenly at each station, 2–3 cm deep; cover and press lightly.
    applicability:
      conditions: Nichinou Usui supplier example; direct sowing in prepared ground at a locally suitable
        season, not a nursery-pot or controlled-system protocol.
    evidence:
    - source_id: nichinou-usui
      relation: supports
      locator: タネまき, seed placement through covering
  - id: moisture
    kind: recommendation
    statement: If soil is already moist, omit watering immediately after sowing.
    applicability:
      conditions: Nichinou Usui supplier example; direct sowing in prepared ground at a locally suitable
        season, not a nursery-pot or controlled-system protocol.
    evidence:
    - source_id: nichinou-usui
      relation: supports
      locator: タネまき, watering condition
  - id: thin
    kind: recommendation
    statement: At about two true leaves, thin to two well-growing plants per station.
    applicability:
      conditions: Nichinou Usui supplier example; direct sowing in prepared ground at a locally suitable
        season, not a nursery-pot or controlled-system protocol.
    evidence:
    - source_id: nichinou-usui
      relation: supports
      locator: 間引き・植え付け
  relations:
  - predicate: applies_to
    target: /crops/shelling-pea.md
---

# Sow and thin Usui peas

## Purpose and prerequisites

Establish labeled Usui seed in a prepared ground row, ending with thinned seedlings. Obtain seed, a locally suitable sowing window, prepared soil with fertility already resolved, water, a ruler and markers. Bed preparation, row-to-row layout, support engineering and winter protection are prerequisites outside this task; this is not a complete Osaka production plan. Choose them using local advice and the actual seed lot. A station is one sowing position, not one final plant.

## Steps

<a id="prepare"></a>
Do not soak seed; moisten the bed the day before sowing and mark stations 30–40 cm apart.[^nichinou-usui]

<a id="sow"></a>
Place 3–4 seeds evenly at each station, 2–3 cm deep; cover and press lightly.[^nichinou-usui]

<a id="moisture"></a>
If soil is already moist, omit watering immediately after sowing.[^nichinou-usui]

<a id="thin"></a>
At about two true leaves, thin to two well-growing plants per station.[^nichinou-usui]

## Follow-up and investigation

Record seed lot, sowing date, actual station spacing, emergence and thinning date. After the initial watering decision, assess soil moisture rather than treating it as a permanent instruction to withhold water. For poor emergence, inspect failed stations for missing versus decayed seed and record moisture conditions; this proposed diagnostic observation does not identify a pathogen. Resolve repeated loss with local advice before resowing.

The task ends after thinning. Continue with [shelling-pea care](care-for-shelling-peas.md), checking its regional applicability before transfer. Do not import Utah planting distances into this station layout or treat this as a container population. The [winter/support reference](../guides/usui-pea-winter-support.md) adds supplier evidence; local protection setup and performance remain unresolved for this lot.

[Usui selection](../cultivars/pea-usui.md) · [Source scope](../sources/usui-pea-research.md) · [Crop hub](../crops/shelling-pea.md).

[^nichinou-usui]: [Nihon Nousan Shubyou (Nichinou) — うすいえんどうの育て方（一例）](https://nichinou.co.jp/saibai/20760).
