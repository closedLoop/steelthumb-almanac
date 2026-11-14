---
type: Procedure
title: Grow small mizuna plants in Japanese planters
description: An explicitly combined Japanese container route with source-specific layout and unresolved
  feeding inputs.
status: draft
sources:
- id: takii-autumn-planters
  title: Takako Fukamachi / Takii — Autumn vegetables in planters
  resource: https://shop.takii.co.jp/selection/planter1409.html
- id: ja-munakata-mizuna
  title: JA Munakata — ミズナ（プランター栽培）
  resource: https://www.ja-munakata.or.jp/dt_garden011.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: planter
    kind: recommendation
    statement: Takii recommends a broad, oblong planter 20–25 cm deep, holding about 10 L of soil, for
      its leafy-vegetable route.
    applicability:
      conditions: Takii autumn planter guidance for densely grown leafy vegetables, including mizuna;
        not a universal minimum or named cultivar trial.
    evidence:
    - source_id: takii-autumn-planters
      relation: supports
      locator: 深町流プランター栽培のコツ — 葉菜類
    quantity:
      property: container_depth
      unit: cm
      min: 20
      max: 25
      basis: Recommended planter depth; approximately 10 L soil capacity, not measured root depth.
  - id: medium
    kind: recommendation
    statement: Use vegetable potting mix containing base fertilizer in Takii’s autumn planter route.
    applicability:
      conditions: Takii autumn planter guidance for densely grown leafy vegetables, including mizuna;
        not a universal minimum or named cultivar trial.
    evidence:
    - source_id: takii-autumn-planters
      relation: supports
      locator: プランターのタネまきは今が適期
  - id: sow
    kind: recommendation
    statement: JA Munakata sows 5–6 seeds at stations 8 cm apart in two grooves about 1 cm deep; cover,
      press lightly and water gently.
    applicability:
      conditions: JA Munakata Japanese mizuna planter guidance; small plants harvested as a whole crop.
    evidence:
    - source_id: ja-munakata-mizuna
      relation: supports
      locator: 育て方 — 種まき（は種）
    quantity:
      property: station_spacing
      unit: cm
      value: 8
      basis: Within two rows; row separation unspecified. Five to six seeds per station, not per planter.
  - id: density
    kind: recommendation
    statement: For planter production, JA Munakata allows seedlings to remain crowded rather than requiring
      thinning to one plant per station.
    applicability:
      conditions: JA Munakata Japanese mizuna planter guidance; small plants harvested as a whole crop.
    evidence:
    - source_id: ja-munakata-mizuna
      relation: supports
      locator: 育て方 — 発芽（間引き）
  - id: moisture
    kind: recommendation
    statement: For small mizuna plants, Takii advises avoiding both dry soil and excessive wetness.
    applicability:
      conditions: Takii autumn planter guidance for densely grown leafy vegetables, including mizuna;
        not a universal minimum or named cultivar trial.
    evidence:
    - source_id: takii-autumn-planters
      relation: supports
      locator: ミズナ — ②栽培管理
  - id: cut
    kind: recommendation
    statement: JA Munakata cuts plants at the base with scissors once plant height reaches at least 20
      cm.
    applicability:
      conditions: JA Munakata Japanese mizuna planter guidance; small plants harvested as a whole crop.
    evidence:
    - source_id: ja-munakata-mizuna
      relation: supports
      locator: 育て方 — 収穫
    quantity:
      property: minimum_harvest_plant_height
      unit: cm
      value: 20
      basis: Plant height; basal whole-plant cut, with no repeat-harvest promise.
  relations:
  - predicate: applies_to
    target: /crops/mizuna.md
---

# Grow small mizuna plants in Japanese planters

Choose labeled mizuna seed for small-plant harvest, a draining planter, vegetable potting mix, water and scissors. This draft combines Takii’s autumn container setup with JA Munakata’s sowing and harvest method. The combination is editorial; neither source tested this exact combined route. Select a locally suitable sowing window from the seed supplier before starting.

## Prepare and sow

<a id="planter"></a>
Takii recommends a broad, oblong planter 20–25 cm deep, holding about 10 L of soil, for its leafy-vegetable route.[^takii-autumn-planters]

<a id="medium"></a>
Use vegetable potting mix containing base fertilizer in Takii’s autumn planter route.[^takii-autumn-planters]

<a id="sow"></a>
JA Munakata sows 5–6 seeds at stations 8 cm apart in two grooves about 1 cm deep; cover, press lightly and water gently.[^ja-munakata-mizuna]

<a id="density"></a>
For planter production, JA Munakata allows seedlings to remain crowded rather than requiring thinning to one plant per station.[^ja-munakata-mizuna]

The sources do not establish row separation or a final plant count for the selected planter. Lay out two rows within its usable surface; record that arrangement as an adaptation. Do not equate crowded sowing with a proven optimum density. Inspect the mix label for existing nutrients and a compatible feeding schedule before sowing. The JA fertilizer recipe names products but does not supply enough formulation/container context to transfer its dose here; adding it on top of pre-fertilized mix is not an adopted instruction.

## Maintain and harvest

<a id="moisture"></a>
For small mizuna plants, Takii advises avoiding both dry soil and excessive wetness.[^takii-autumn-planters]

<a id="cut"></a>
JA Munakata cuts plants at the base with scissors once plant height reaches at least 20 cm.[^ja-munakata-mizuna]

Check the medium and actual plant response rather than watering on an invented fixed interval. Use the linked [pest exclusion and decline checks](care-for-mizuna.md#net); distinguish flowering from soft basal collapse before choosing a response. Record emergence, crowding, moisture and harvest height. This basal cut differs from the [RHS elevated cut for resprouting](harvest-mizuna.md#cut); repeated harvest is not promised here.

## Boundaries

Numeric row separation, exact feeding and local timing remain inputs. This route improves container selection but remains a partial draft until those decisions are supplied. It does not validate fabric bags, controlled-environment settings, large rosettes, microgreens or the named Kyomizore setup.

[Crop hub](../crops/mizuna.md) · [Source review](../sources/mizuna-research.md).


[^takii-autumn-planters]: [Takako Fukamachi / Takii — Autumn vegetables in planters](https://shop.takii.co.jp/selection/planter1409.html).
[^ja-munakata-mizuna]: [JA Munakata — ミズナ（プランター栽培）](https://www.ja-munakata.or.jp/dt_garden011.html).
