---
type: Cultivar
title: Mizuna Kyomizore (京みぞれ)
description: Named Japanese supplier selection with separate baby-leaf and larger-plant targets.
status: draft
sources:
- id: takii-kyomizore
  title: Takii — はじめてプランター菜園, ミズナ 京みぞれ (Beginner planter garden, Kyomizore mizuna)
  resource: https://shop.takii.co.jp/simages/shop/selection/planter1108_01.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selection
    kind: descriptive
    statement: Takii describes Kyomizore (京みぞれ) as an early mizuna selection suitable for salad use.
    applicability:
      conditions: Named Takii selection; descriptive supplier claim, not comparative trial evidence.
    evidence:
    - source_id: takii-kyomizore
      relation: supports
      locator: ミズナ 京みぞれ description
  - id: size
    kind: recommendation
    statement: Its planter guide harvests plants at 25–30 cm height, or at 10–12 cm for baby leaves.
    applicability:
      conditions: Takii Kyomizore planter guidance; distinct intended harvest stages.
    evidence:
    - source_id: takii-kyomizore
      relation: supports
      locator: 収穫 — prose below images
    quantity:
      property: standard_harvest_plant_height
      unit: cm
      min: 25
      max: 30
      basis: Baby-leaf alternative 10–12 cm; not microgreen timing.
  relations:
  - predicate: cultivar_of
    target: /crops/mizuna.md
---

# Mizuna Kyomizore (京みぞれ)

<a id="selection"></a>
Takii describes Kyomizore (京みぞれ) as an early mizuna selection suitable for salad use.[^takii-kyomizore]

<a id="size"></a>
Its planter guide harvests plants at 25–30 cm height, or at 10–12 cm for baby leaves.[^takii-kyomizore]

See the [mizuna hub](../crops/mizuna.md). The supplier's planter route has different sowing/thinning settings from the maintained UK route; they are not interchangeable by assumption. Exact planter dimensions, medium preparation and fertilizer formulation require further inspection before that route is complete. No hybrid status, measured yield, disease resistance, universal maturity interval or optimum pot count is asserted.

[Harvest methods](../procedures/harvest-mizuna.md) remain RHS methods if adopted here; they were not demonstrated by this supplier's stage description. [Sources](../sources/mizuna-research.md).


[^takii-kyomizore]: [Takii — はじめてプランター菜園, ミズナ 京みぞれ (Beginner planter garden, Kyomizore mizuna)](https://shop.takii.co.jp/simages/shop/selection/planter1108_01.html).
