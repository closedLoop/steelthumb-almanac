---
type: Procedure
title: Plant and care for nagaimo in Japanese garden soil
description: Takii Japanese long-form nagaimo ground route; locally permitted cultivation, not jinenjo
  or all yam species.
status: draft
sources:
- id: takii-yam-qa
  title: Takii — ナガイモやツクネイモの植え付け方を教えてください。
  resource: https://shop.takii.co.jp/qa/detail/885
- id: takii-yam-guide
  title: Takii / Shigetoshi Takahashi — 山芋（ヤマイモ）の栽培方法・育て方を解説！
  resource: https://shop.takii.co.jp/simages/shop/selection/yamaimo1312.html
- id: ja-kahoku-yam
  title: JA Ishikawa Kahoku — ナガイモ
  resource: https://www.is-ja.jp/kahoku/saien/nagaimo.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pieces
    kind: recommendation
    statement: 'Crosscut nagaimo seed tubers: neck pieces 50–60 g; thick-body pieces 80–100 g.'
    applicability:
      conditions: Takii Japanese long-form nagaimo ground route; locally permitted cultivation, not jinenjo
        or all yam species.
    evidence:
    - source_id: takii-yam-qa
      relation: supports
      locator: First answer paragraph, nagaimo branch
    quantity:
      property: neck_seed_piece_mass
      unit: g
      min: 50
      max: 60
      basis: Per neck piece; thick-body 80–100 g retained in statement.
  - id: dry
    kind: recommendation
    statement: Air-dry cut surfaces for 2–3 days.
    applicability:
      conditions: Takii Japanese long-form nagaimo ground route; locally permitted cultivation, not jinenjo
        or all yam species.
    evidence:
    - source_id: takii-yam-qa
      relation: supports
      locator: First answer paragraph, final sentence
    quantity:
      property: cut_surface_drying_duration
      unit: day
      min: 2
      max: 3
      basis: Ventilated place after cutting.
  - id: soil
    kind: recommendation
    statement: For long-form nagaimo, Takii describes 50–100 cm soil preparation, reduced by raised-ridge
      height.
    applicability:
      conditions: Takii Japanese long-form nagaimo ground route; locally permitted cultivation, not jinenjo
        or all yam species.
    evidence:
    - source_id: takii-yam-guide
      relation: supports
      locator: 'Soil preparation table: 深さ ナガイモ群'
    quantity:
      property: soil_preparation_depth
      unit: cm
      min: 50
      max: 100
      basis: Soil working depth, reduced by ridge height; NOT seed-piece planting depth.
  - id: layout
    kind: recommendation
    statement: Use 80–100 cm beds and 30 cm plant spacing.
    applicability:
      conditions: Takii Japanese long-form nagaimo ground route; locally permitted cultivation, not jinenjo
        or all yam species.
    evidence:
    - source_id: takii-yam-qa
      relation: supports
      locator: 'Second answer paragraph: 畝幅 and 株間'
    quantity:
      property: bed_width
      unit: cm
      min: 80
      max: 100
      basis: Bed/ridge width; 30 cm plant spacing retained in statement.
  - id: plant
    kind: recommendation
    statement: Plant 5–6 cm deep, with cut surface upward or angled.
    applicability:
      conditions: Takii Japanese long-form nagaimo ground route; locally permitted cultivation, not jinenjo
        or all yam species.
    evidence:
    - source_id: takii-yam-qa
      relation: supports
      locator: 'Second answer paragraph: 切り口 and 深さ'
    quantity:
      property: planting_depth
      unit: cm
      min: 5
      max: 6
      basis: Source does not specify top, center or base datum; confirm with planting-stock supplier.
  - id: support
    kind: recommendation
    statement: Provide 1–2 m supports for twining vines.
    applicability:
      conditions: Takii Japanese long-form nagaimo ground route; locally permitted cultivation, not jinenjo
        or all yam species.
    evidence:
    - source_id: takii-yam-qa
      relation: supports
      locator: 'Second answer paragraph: 支柱'
    quantity:
      property: support_height
      unit: m
      min: 1
      max: 2
      basis: Support height, not soil depth or spacing between supports.
  - id: moisture
    kind: recommendation
    statement: Protect shallow roots with straw; water during persistent dry conditions.
    applicability:
      conditions: Takii Japanese long-form nagaimo ground route; locally permitted cultivation, not jinenjo
        or all yam species.
    evidence:
    - source_id: takii-yam-guide
      relation: supports
      locator: Watering paragraph beginning 梅雨明け後
  - id: bulbils
    kind: recommendation
    statement: Remove bulbils early for the underground-tuber crop.
    applicability:
      conditions: Takii Japanese long-form nagaimo ground route; locally permitted cultivation, not jinenjo
        or all yam species.
    evidence:
    - source_id: takii-yam-qa
      relation: supports
      locator: 'Final answer paragraph: ムカゴ'
  - id: compaction
    kind: descriptive
    statement: JA Kahoku associates a compacted layer with stopped elongation and malformed tubers.
    applicability:
      conditions: Japanese long-form nagaimo; one possible explanation, not a diagnosis from shape alone.
    evidence:
    - source_id: ja-kahoku-yam
      relation: supports
      locator: 栽培管理 ④イモの肥大促進
  relations:
  - predicate: applies_to
    target: /crops/chinese-yam.md
---

# Plant and care for nagaimo in Japanese garden soil


## Scope and prerequisites

First read the [crop identity and regional restriction](../crops/chinese-yam.md). Use labeled long-form nagaimo planting stock, a knife and scale, ventilated drying space, prepared garden soil, supports, straw and irrigation access. Confirm locally permitted cultivation and a way to retain removed bulbils and tuber fragments before starting. This is a scoped draft: local season, amendment rates and the depth datum require supplier or regional advice. Do not substitute jinenjo, tsukuneimo or another yam for this stock.

## Establish and maintain

<a id="pieces"></a>
Crosscut nagaimo seed tubers: neck pieces 50–60 g; thick-body pieces 80–100 g.[^takii-yam-qa]

<a id="dry"></a>
Air-dry cut surfaces for 2–3 days.[^takii-yam-qa]

<a id="soil"></a>
For long-form nagaimo, Takii describes 50–100 cm soil preparation, reduced by raised-ridge height.[^takii-yam-guide]

<a id="layout"></a>
Use 80–100 cm beds and 30 cm plant spacing.[^takii-yam-qa]

<a id="plant"></a>
Plant 5–6 cm deep, with cut surface upward or angled.[^takii-yam-qa]

<a id="support"></a>
Provide 1–2 m supports for twining vines.[^takii-yam-qa]

<a id="moisture"></a>
Protect shallow roots with straw; water during persistent dry conditions.[^takii-yam-guide]

<a id="bulbils"></a>
Remove bulbils early for the underground-tuber crop.[^takii-yam-qa]

The deep-working measurement describes space prepared for tuber development; it is not permission to bury the seed piece that far down. The linked Q&A's depth lacks a precise measuring datum, so retain the supplier's clarification in the planting record. Do not derive container volume from these bed measurements.

Editorial care record: note rainfall, soil moisture, support condition, emergence and foliage changes. Obtain soil-test interpretation and a current fertilizer label before selecting quantities. Recheck vines and collect removed bulbils without scattering them; obtain locally applicable disposal advice. The source's early-removal advice does not prove eradication or complete containment.

## Investigate and follow up

<a id="compaction"></a>
JA Kahoku associates a compacted layer with stopped elongation and malformed tubers.[^ja-kahoku-yam]

Suggested investigation: distinguish a bent/branched tuber at an observed hard layer from holes, rough lesions or rotten tissue. Record soil structure and wetness alongside photographs of damage; shape alone cannot identify a pest or pathogen. For suspected compaction, obtain advice on a better-prepared permitted site before the next planting; refer lesions or feeding damage for local diagnosis. Do not infer a need for pesticide or soil fumigation from the source's generalized treatment language.

[Harvest task](harvest-nagaimo-japan.md) · [Source differences and remaining inputs](../sources/chinese-yam-research.md). Record actual results separately from this proposed procedure.


[^takii-yam-qa]: [Takii — ナガイモやツクネイモの植え付け方を教えてください。](https://shop.takii.co.jp/qa/detail/885).
[^takii-yam-guide]: [Takii / Shigetoshi Takahashi — 山芋（ヤマイモ）の栽培方法・育て方を解説！](https://shop.takii.co.jp/simages/shop/selection/yamaimo1312.html).
[^ja-kahoku-yam]: [JA Ishikawa Kahoku — ナガイモ](https://www.is-ja.jp/kahoku/saien/nagaimo.html).
