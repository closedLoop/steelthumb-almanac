---
type: Procedure
title: Plant and care for container rakkyo in Japan
description: Takii planting geometry with explicitly incomplete fertilizer specification.
status: draft
sources:
- id: kochi-rakkyo
  title: Kochi Agricultural Network — 家庭菜園（ラッキョウ）, 2012-11-01
  resource: https://www.nogyo.tosa.pref.kochi.lg.jp/info/dtl.php?ID=577
- id: takii-rakkyo
  title: Takii — ラッキョウ特集, Satoshi Fujita
  resource: https://shop.takii.co.jp/selection/rakkyou1308.html
- id: mynavi-rakkyo
  title: Mynavi Agriculture — Rakkyo cultivation, farmer Rio Samejima, 2024-08-10
  resource: https://agri.mynavi.jp/2024_08_10_275032/
- id: zennoh-rakkyo
  title: ZEN-NOH Apron — ラッキョウ, August 2023, supervised by Koichiro Yamazaki
  resource: https://apron-web.jp/garden/saien/13021/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: recommendation
    statement: Select firm planting bulbs and avoid soft bulbs that may carry pests or disease.
    applicability:
      conditions: Kochi stock-quality guidance; appearance alone does not certify freedom from pests.
    evidence:
    - source_id: kochi-rakkyo
      relation: supports
      locator: 作り方のポイント; 植え付け item 3
  - id: pot
    kind: recommendation
    statement: Takii uses a standard planter about 20 × 65 × 20 cm holding roughly 15 L of potting medium.
    applicability:
      conditions: Supplier example; not a calculated rectangular volume or minimum for every cultivar.
    evidence:
    - source_id: takii-rakkyo
      relation: supports
      locator: POINT1 コンテナなどの準備
    quantity:
      property: potting_medium_volume
      unit: L
      value: 15
      basis: Approximate medium capacity in the stated 20 × 65 × 20 cm planter.
  - id: season
    kind: recommendation
    statement: Takii plants bulbs from mid-August to mid-September in its Japanese container route.
    applicability:
      conditions: Regional seasonal guidance, not transferable by month worldwide.
    evidence:
    - source_id: takii-rakkyo
      relation: supports
      locator: POINT2 球根の植え付け
  - id: plant
    kind: recommendation
    statement: Make five planting positions 10 cm apart; place two separated bulbs upright at each, with
      tips slightly visible, then water thoroughly.
    applicability:
      conditions: Takii paired-bulb planter example; not the deeper field method.
    evidence:
    - source_id: takii-rakkyo
      relation: supports
      locator: POINT2 steps 2–3
    quantity:
      property: planting_station_spacing
      unit: cm
      value: 10
      basis: Five positions, two bulbs per position in the stated planter.
  - id: water
    kind: recommendation
    statement: For planters, water when the medium surface dries, until water emerges from the bottom.
    applicability:
      conditions: Farmer-authored container guidance, editorially combined with Takii layout; drainage
        required.
    evidence:
    - source_id: mynavi-rakkyo
      relation: supports
      locator: 栽培管理 — 水やり
  - id: earth
    kind: recommendation
    statement: Mound soil around the base to keep bulb shoulders from becoming exposed.
    applicability:
      conditions: Qualitative covering operation; not adoption of the article’s field fertilizer rate.
    evidence:
    - source_id: zennoh-rakkyo
      relation: supports
      locator: 土寄せ
  relations:
  - predicate: applies_to
    target: /crops/rakkyo.md
---

# Plant and care for container rakkyo in Japan

Gather labeled [rakkyo](../crops/rakkyo.md) planting bulbs, a drained planter, suitable vegetable potting medium, water and measuring tools. Confirm local planting season, light exposure and a compatible nutrient product with the planting-stock supplier. The inspected Takii prose specifies potting medium but not its formulation or initial nutrient charge.

<a id="stock"></a>
Select firm planting bulbs and avoid soft bulbs that may carry pests or disease.[^kochi-rakkyo]

<a id="pot"></a>
Takii uses a standard planter about 20 × 65 × 20 cm holding roughly 15 L of potting medium.[^takii-rakkyo]

<a id="season"></a>
Takii plants bulbs from mid-August to mid-September in its Japanese container route.[^takii-rakkyo]

<a id="plant"></a>
Make five planting positions 10 cm apart; place two separated bulbs upright at each, with tips slightly visible, then water thoroughly.[^takii-rakkyo]

<a id="water"></a>
For planters, water when the medium surface dries, until water emerges from the bottom.[^mynavi-rakkyo]

<a id="earth"></a>
Mound soil around the base to keep bulb shoulders from becoming exposed.[^zennoh-rakkyo]

Editorial sequence: fill the planter while retaining room for later earthing, mark positions, plant and label the stock/date, then inspect establishment and moisture. Monitor exposed shoulders as the clumps develop and cover them using the source instruction. This cross-source care route is an editorial synthesis, not a tested combined treatment.

## Nutrient gap and failure checks

Takii's fertilizer mass is not adopted because the product analysis is unspecified; do not substitute an arbitrary fertilizer gram-for-gram. Resolve product, concentration and seasonal schedule before relying on this as a complete feeding program. Field rates from Kochi or ZEN-NOH are not pot doses.

Distinguish exposed green shoulders from soft or collapsing bulbs. For exposure, review earthing; for decline, inspect stock condition and drainage and seek local diagnosis rather than assuming a nutrient shortage. Kochi's pest warning does not let symptoms alone identify a mite infestation. Record the observation and any changed care separately.

Follow [harvest](harvest-rakkyo.md). Ground-production depths, long-term retained crops, light requirements quantified for local placement and severe-winter pot handling remain open. [Evidence limits](../sources/rakkyo-research.md).


[^kochi-rakkyo]: [Kochi Agricultural Network — 家庭菜園（ラッキョウ）, 2012-11-01](https://www.nogyo.tosa.pref.kochi.lg.jp/info/dtl.php?ID=577).
[^takii-rakkyo]: [Takii — ラッキョウ特集, Satoshi Fujita](https://shop.takii.co.jp/selection/rakkyou1308.html).
[^mynavi-rakkyo]: [Mynavi Agriculture — Rakkyo cultivation, farmer Rio Samejima, 2024-08-10](https://agri.mynavi.jp/2024_08_10_275032/).
[^zennoh-rakkyo]: [ZEN-NOH Apron — ラッキョウ, August 2023, supervised by Koichiro Yamazaki](https://apron-web.jp/garden/saien/13021/).
