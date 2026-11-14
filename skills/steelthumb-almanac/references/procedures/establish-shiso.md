---
type: Procedure
title: Establish shiso in a pot or garden bed
description: Purchased seedling route plus seed handling with an unresolved temperature conflict.
status: draft
sources:
- id: sakata-shiso
  title: Sakata 園芸通信 — 青シソ（大葉）・赤シソの育て方, updated 2026-07-09; supervised by 福島剛
  resource: https://sakata-tsushin.com/lesson-vegetable/detail_192/
- id: sakata-faq
  title: Sakata FAQ 1167 — シソの発芽条件, 2022-01-20
  resource: https://faq.sakataseed.co.jp/faq/show/1167?site_domain=default
- id: zennoh-shiso
  title: ZEN-NOH Apron — シソ, February 2026; supervised by 山崎弘一郎
  resource: https://apron-web.jp/garden/saien/25027/
- id: takii-green
  title: Takii — 青シソ, catalog 00000634/1000
  resource: https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000634/1000
- id: takii-germ
  title: Takii Q&A — シソのタネをまきましたが、発芽が悪いです
  resource: https://shop.takii.co.jp/s/qa/detail/446
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: frost
    kind: recommendation
    statement: Sow after the risk of late frost has passed.
    applicability:
      conditions: Japanese home-garden leaf shiso guidance; selected stock, local season and product instructions
        required.
    evidence:
    - source_id: zennoh-shiso
      relation: supports
      locator: Opening paragraphs
  - id: pot
    kind: recommendation
    statement: For prolonged picking, Sakata specifies one plant in a pot at least 24 cm across and 20
      cm deep.
    applicability:
      conditions: Japanese home-garden leaf shiso guidance; selected stock, local season and product instructions
        required.
    evidence:
    - source_id: sakata-shiso
      relation: supports
      locator: 鉢サイズ・種類
    quantity:
      property: minimum_pot_diameter
      unit: cm
      value: 24
      basis: One plant; minimum vessel depth is separately 20 cm.
  - id: medium
    kind: recommendation
    statement: Use commercial vegetable potting medium.
    applicability:
      conditions: Japanese home-garden leaf shiso guidance; selected stock, local season and product instructions
        required.
    evidence:
    - source_id: sakata-shiso
      relation: supports
      locator: 鉢植え用土; 土づくりの準備 — 鉢植え
  - id: transplant
    kind: recommendation
    statement: Plant seedlings with 4–6 true leaves without breaking the root ball; water container plants
      until water drains out.
    applicability:
      conditions: Japanese home-garden leaf shiso guidance; selected stock, local season and product instructions
        required.
    evidence:
    - source_id: sakata-shiso
      relation: supports
      locator: 定植; 鉢植え
    quantity:
      property: transplant_true_leaf_count
      unit: leaf
      min: 4
      max: 6
      basis: True leaves, not cotyledons.
  - id: ground
    kind: recommendation
    statement: Takii’s green-shiso route transplants at 4–5 true leaves into 60 cm-wide beds, with 20
      cm between plants.
    applicability:
      conditions: Takii 青シソ outdoor route in Japan.
    evidence:
    - source_id: takii-green
      relation: supports
      locator: 栽培の要点
    quantity:
      property: plant_spacing
      unit: cm
      value: 20
      basis: 60 cm denotes bed width, not row spacing.
  - id: soak
    kind: recommendation
    statement: Soak shiso seed overnight, drain it, and sow with a shallow covering that permits light.
    applicability:
      conditions: Takii seed-starting advice; actual packet and lot condition remain inputs.
    evidence:
    - source_id: takii-germ
      relation: supports
      locator: Answer paragraphs 2–3
  - id: seed-moisture
    kind: recommendation
    statement: Keep the seedbed moist without waterlogging.
    applicability:
      conditions: Shiso germination, not mature-plant watering frequency.
    evidence:
    - source_id: takii-germ
      relation: supports
      locator: Answer final paragraph
  - id: takii-temperature
    kind: descriptive
    statement: Takii recommends approximately 20–23°C for germination and warns that temperatures above
      25°C reduce germination.
    applicability:
      conditions: Source-specific shiso seed guidance; disagreement unresolved, not a combined recommendation.
    evidence:
    - source_id: takii-germ
      relation: supports
      locator: Answer / 回答
    quantity:
      property: source_germination_temperature
      unit: degC
      min: 20
      max: 23
      basis: Source-specific range; not an established universal optimum.
  - id: sakata-temperature
    kind: descriptive
    statement: Sakata FAQ 1167 gives a germination range of 25–30°C.
    applicability:
      conditions: Source-specific shiso seed guidance; disagreement unresolved, not a combined recommendation.
    evidence:
    - source_id: sakata-faq
      relation: supports
      locator: Answer / 回答
    quantity:
      property: source_germination_temperature
      unit: degC
      min: 25
      max: 30
      basis: Source-specific range; not an established universal optimum.
  relations:
  - predicate: applies_to
    target: /crops/shiso.md
---

# Establish shiso in a pot or garden bed

Choose identified green or red culinary shiso stock and local growing season. Have a draining pot, vegetable potting medium, water and the actual supplier directions. Purchased healthy seedlings provide the clearest route here because the inspected germination temperatures conflict.

## Seedling route

<a id="frost"></a>
Sow after the risk of late frost has passed.[^zennoh-shiso]

<a id="pot"></a>
For prolonged picking, Sakata specifies one plant in a pot at least 24 cm across and 20 cm deep.[^sakata-shiso]

<a id="medium"></a>
Use commercial vegetable potting medium.[^sakata-shiso]

<a id="transplant"></a>
Plant seedlings with 4–6 true leaves without breaking the root ball; water container plants until water drains out.[^sakata-shiso]

<a id="ground"></a>
Takii’s green-shiso route transplants at 4–5 true leaves into 60 cm-wide beds, with 20 cm between plants.[^takii-green]

The pot's stated depth is vessel depth, not an instruction to bury the seedling that far. Keep the root-ball surface at the existing growing level as an editorial transplanting choice; record deviations. Takii's field geometry is a separate green-shiso route, not a spacing conversion from pot diameter. Begin [care](care-for-shiso.md) and observe establishment before picking.

## If starting from seed

<a id="soak"></a>
Soak shiso seed overnight, drain it, and sow with a shallow covering that permits light.[^takii-germ]

<a id="seed-moisture"></a>
Keep the seedbed moist without waterlogging.[^takii-germ]

<a id="takii-temperature"></a>
Takii recommends approximately 20–23°C for germination and warns that temperatures above 25°C reduce germination.[^takii-germ]

<a id="sakata-temperature"></a>
Sakata FAQ 1167 gives a germination range of 25–30°C.[^sakata-faq]

 Do not combine these as one validated range. Use current lot-specific instructions and record seedbed temperature, seed age, sowing cover and emergence before changing conditions. The [source catalog](../sources/shiso-research.md) preserves the conflicting passages. An exact universal emergence day or numeric cover depth is not supplied here.

For failed emergence, distinguish dried or saturated medium, deep cover and old or newly collected seed before blaming temperature alone. Obtain supplier advice for the actual lot; soaking does not guarantee germination. Fabric bags and soilless nursery systems remain unassessed.

[Crop hub](../crops/shiso.md).


[^sakata-shiso]: [Sakata 園芸通信 — 青シソ（大葉）・赤シソの育て方, updated 2026-07-09; supervised by 福島剛](https://sakata-tsushin.com/lesson-vegetable/detail_192/).
[^sakata-faq]: [Sakata FAQ 1167 — シソの発芽条件, 2022-01-20](https://faq.sakataseed.co.jp/faq/show/1167?site_domain=default).
[^zennoh-shiso]: [ZEN-NOH Apron — シソ, February 2026; supervised by 山崎弘一郎](https://apron-web.jp/garden/saien/25027/).
[^takii-green]: [Takii — 青シソ, catalog 00000634/1000](https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000634/1000).
[^takii-germ]: [Takii Q&A — シソのタネをまきましたが、発芽が悪いです](https://shop.takii.co.jp/s/qa/detail/446).
