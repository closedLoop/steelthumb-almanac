---
type: Cultivar
title: Salad Musume / Tegaru burdock
description: A named Japanese short-rooted selection with a separate loose-seed route.
status: draft
sources:
- id: takii-salad-musume
  title: Takii — サラダむすめ, cultivar てがる, crop catalog
  resource: https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000216
- id: takii-burdock-manual
  title: Takii — ゴボウ栽培マニュアル, burdock cultivation manual
  resource: https://www.takii.co.jp/tsk/manual/burdock.html
- id: takii-root-guide
  title: Takii — 人気の葉根菜の育て方 第2回, burdock section
  resource: https://shop.takii.co.jp/simages/shop/selection/konsai1607.html
- id: takii-salad-retail
  title: Takii retail — サラダむすめ（品種名：てがる）, AGB402
  resource: https://shop.takii.co.jp/products/detail/AGB402
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: name
    kind: descriptive
    statement: Takii markets Salad Musume (サラダむすめ) under the cultivar name Tegaru (てがる).
    applicability:
      conditions: Supplier naming; romanization is editorial.
    evidence:
    - source_id: takii-salad-musume
      relation: supports
      locator: Product heading and 品種名
  - id: length
    kind: recommendation
    statement: Takii describes this short-rooted burdock as about 35–45 cm long.
    applicability:
      conditions: Suitable cultivation conditions; not minimum pot depth.
    evidence:
    - source_id: takii-salad-musume
      relation: supports
      locator: 特長
    quantity:
      property: root_length
      unit: cm
      min: 35
      max: 45
      basis: Approximate supplier description.
  - id: timing
    kind: recommendation
    statement: Takii gives approximately 100 days after sowing to harvest.
    applicability:
      conditions: Cultivar estimate, dependent on suitable season and conditions.
    evidence:
    - source_id: takii-salad-musume
      relation: supports
      locator: 特長
    quantity:
      property: days_to_harvest
      unit: day
      value: 100
      basis: From sowing, approximate.
  relations:
  - predicate: cultivar_of
    target: /crops/burdock.md
---

# Salad Musume / Tegaru burdock

<a id="name"></a>
Takii markets Salad Musume (サラダむすめ) under the cultivar name Tegaru (てがる).[^takii-salad-musume]

<a id="length"></a>
Takii describes this short-rooted burdock as about 35–45 cm long.[^takii-salad-musume]

<a id="timing"></a>
Takii gives approximately 100 days after sowing to harvest.[^takii-salad-musume]

A culinary [burdock](../crops/burdock.md) selection. Use the exact supplier label, not the English phrase salad burdock alone. [Grow loose seed](../procedures/grow-salad-musume-burdock.md) with the documented regional guidance. Seed tape has a different station arrangement in the retailer's listing; retain its own directions rather than treating tape and loose seed as identical.[^takii-salad-retail]

The length estimate does not establish container dimensions. The product's culinary marketing is not a raw-food, preservation or nutrition protocol. [Research scope](../sources/burdock-research.md).


[^takii-salad-musume]: [Takii — サラダむすめ, cultivar てがる, crop catalog](https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000216).
[^takii-burdock-manual]: [Takii — ゴボウ栽培マニュアル, burdock cultivation manual](https://www.takii.co.jp/tsk/manual/burdock.html).
[^takii-root-guide]: [Takii — 人気の葉根菜の育て方 第2回, burdock section](https://shop.takii.co.jp/simages/shop/selection/konsai1607.html).
[^takii-salad-retail]: [Takii retail — サラダむすめ（品種名：てがる）, AGB402](https://shop.takii.co.jp/products/detail/AGB402).
