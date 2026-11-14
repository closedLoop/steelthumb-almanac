---
type: Procedure
title: Establish garlic chives from seed
description: Green Road nursery and field-clump route with stage-aware planting.
status: draft
sources:
- id: sakata-green-road
  title: Sakata — 大葉にら グリーンロード (Green Road), item 923889
  resource: https://www.sakataseed.co.jp/product/item/?code=923889
- id: ja-saga-nira
  title: JA Saga — ニラ, home-garden growing guide
  resource: https://jasaga.or.jp/kateisaien/yasai/nira
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Sow Green Road in nursery furrows about 1 cm deep and 10–15 cm apart, covering and lightly
      firming the soil.
    applicability:
      conditions: Sakata Green Road garlic chives in Japanese soil production; actual seed packet and
        local season required.
    evidence:
    - source_id: sakata-green-road
      relation: supports
      locator: タネまき
    quantity:
      property: nursery_sowing_depth
      unit: cm
      value: 1
      basis: Approximate furrow depth; nursery rows are not final field rows.
  - id: thin
    kind: recommendation
    statement: At 1–2 true leaves, thin seedlings to 1–2 cm apart.
    applicability:
      conditions: Sakata Green Road garlic chives in Japanese soil production; actual seed packet and
        local season required.
    evidence:
    - source_id: sakata-green-road
      relation: supports
      locator: タネまき
    quantity:
      property: nursery_plant_spacing
      unit: cm
      min: 1
      max: 2
      basis: Nursery stage only.
  - id: stage
    kind: recommendation
    statement: Sakata raises seedlings for 80–90 days, targeting about 25 cm height and 4–5 leaves.
    applicability:
      conditions: Sakata Green Road garlic chives in Japanese soil production; actual seed packet and
        local season required.
    evidence:
    - source_id: sakata-green-road
      relation: supports
      locator: タネまき
    quantity:
      property: nursery_duration
      unit: day
      min: 80
      max: 90
      basis: Source expectation; retain size and leaf stage.
  - id: layout
    kind: recommendation
    statement: Transplant about five seedlings per clump, 25 cm between clumps and 50 cm between rows,
      avoiding deep planting.
    applicability:
      conditions: Sakata Green Road garlic chives in Japanese soil production; actual seed packet and
        local season required.
    evidence:
    - source_id: sakata-green-road
      relation: supports
      locator: 栽培管理
    quantity:
      property: clump_spacing
      unit: cm
      value: 25
      basis: About five seedlings per clump; row spacing is separate.
  - id: water-in
    kind: recommendation
    statement: JA Saga plants at bed-surface level, firms gently and waters thoroughly.
    applicability:
      conditions: Japanese home-garden nira (Allium tuberosum); not a universal cultivar or climate prescription.
    evidence:
    - source_id: ja-saga-nira
      relation: supports
      locator: 植え付け
  relations:
  - predicate: applies_to
    target: /crops/garlic-chives.md
---

# Establish garlic chives from seed

Use labeled Green Road seed, a prepared nursery bed, water and a field site with a locally chosen nutrient plan. Determine sowing dates from the actual packet and local conditions; calendar graphics were not used to invent a universal date. Record nursery sowing and field transplanting separately.

<a id="sow"></a>
Sow Green Road in nursery furrows about 1 cm deep and 10–15 cm apart, covering and lightly firming the soil.[^sakata-green-road]

<a id="thin"></a>
At 1–2 true leaves, thin seedlings to 1–2 cm apart.[^sakata-green-road]

<a id="stage"></a>
Sakata raises seedlings for 80–90 days, targeting about 25 cm height and 4–5 leaves.[^sakata-green-road]

<a id="layout"></a>
Transplant about five seedlings per clump, 25 cm between clumps and 50 cm between rows, avoiding deep planting.[^sakata-green-road]

<a id="water-in"></a>
JA Saga plants at bed-surface level, firms gently and waters thoroughly.[^ja-saga-nira]

The JA Saga water-in action is a disclosed editorial addition to Sakata's named layout; JA Saga's own seedling counts and geometry differ. Do not combine those layouts. Keep nursery moisture under observation and follow the seed supplier's temperature instructions: no germination-temperature optimum or watering volume was established in the inspected Green Road directions.

After transplanting, begin [care](care-for-garlic-chives.md) and build the clump before [harvest](harvest-garlic-chives.md). A mature existing division and a new seedling are not the same production stage. Pots and bags require numeric vessel dimensions, a clump layout, medium and feeding evidence; final field spacing alone does not supply those inputs.

[Crop hub](../crops/garlic-chives.md) · [Green Road](../cultivars/garlic-chives-green-road.md).


[^sakata-green-road]: [Sakata — 大葉にら グリーンロード (Green Road), item 923889](https://www.sakataseed.co.jp/product/item/?code=923889).
[^ja-saga-nira]: [JA Saga — ニラ, home-garden growing guide](https://jasaga.or.jp/kateisaien/yasai/nira).
