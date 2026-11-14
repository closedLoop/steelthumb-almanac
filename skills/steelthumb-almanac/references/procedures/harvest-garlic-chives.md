---
type: Procedure
title: Harvest garlic chives and allow recovery
description: Named Green Road cutting route with separate regional and supplier limits.
status: draft
sources:
- id: sakata-green-road
  title: Sakata — 大葉にら グリーンロード (Green Road), item 923889
  resource: https://www.sakataseed.co.jp/product/item/?code=923889
- id: ja-saga-nira
  title: JA Saga — ニラ, home-garden growing guide
  resource: https://jasaga.or.jp/kateisaien/yasai/nira
- id: takii-hirohaba
  title: Takii — 広巾にら, catalog 00000405
  resource: https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000405
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: start
    kind: recommendation
    statement: Begin Green Road harvest in the second year after sowing.
    applicability:
      conditions: Sakata Green Road garlic chives in Japanese soil production; actual seed packet and
        local season required.
    evidence:
    - source_id: sakata-green-road
      relation: supports
      locator: 収穫
    quantity:
      property: first_harvest_year
      unit: year
      value: 2
      basis: Calendar cultivation year after sowing; not exactly 24 months.
  - id: cut
    kind: recommendation
    statement: When Green Road leaves reach at least 20 cm, cut while leaving 2–3 cm at the base.
    applicability:
      conditions: Sakata Green Road garlic chives in Japanese soil production; actual seed packet and
        local season required.
    evidence:
    - source_id: sakata-green-road
      relation: supports
      locator: 収穫
    quantity:
      property: retained_harvest_stubble
      unit: cm
      min: 2
      max: 3
      basis: Leave this basal height; at least 20 cm is the separate readiness cue.
  - id: saga-cut
    kind: recommendation
    statement: JA Saga begins in the second year after planting and cuts at about 25 cm leaf height, leaving
      about 3 cm.
    applicability:
      conditions: JA Saga regional nira route; differs from named Green Road clock.
    evidence:
    - source_id: ja-saga-nira
      relation: supports
      locator: 収穫; 栽培のポイント
    quantity:
      property: harvest_leaf_height
      unit: cm
      value: 25
      basis: Approximate; retain basal height and establishment-year qualification.
  - id: limit
    kind: recommendation
    statement: Takii limits Hirohaba to five cuts per season and requires a recovery period.
    applicability:
      conditions: Takii 広巾にら only; not a Green Road guarantee.
    evidence:
    - source_id: takii-hirohaba
      relation: supports
      locator: 栽培の要点
    quantity:
      property: maximum_seasonal_cuts
      unit: cut/season
      value: 5
      basis: Supplier limit for its selection, not a species-wide quota.
  relations:
  - predicate: applies_to
    target: /crops/garlic-chives.md
---

# Harvest garlic chives and allow recovery

Have clean scissors and a clean harvest container. Check cultivar, establishment year, current leaf height and recent cutting history. A new clump is not ready merely because isolated leaves have reached harvest length.

## Green Road

<a id="start"></a>
Begin Green Road harvest in the second year after sowing.[^sakata-green-road]

<a id="cut"></a>
When Green Road leaves reach at least 20 cm, cut while leaving 2–3 cm at the base.[^sakata-green-road]

Cut the upper leaves at the stated height and leave the base for regrowth. Record date, condition and any harvested mass; inspect new growth before considering another cut. Exact repeat intervals and annual Green Road yield remain unestablished here.

## Other source routes

<a id="saga-cut"></a>
JA Saga begins in the second year after planting and cuts at about 25 cm leaf height, leaving about 3 cm.[^ja-saga-nira]

<a id="limit"></a>
Takii limits Hirohaba to five cuts per season and requires a recovery period.[^takii-hirohaba]

These settings are not merged into a single species-wide range. JA Saga's reported return of new leaves after cutting is not a guarantee of a harvest-ready crop on that date. ZEN-NOH describes a first-year maintenance cut; this is not treated as permission for repeated first-year food harvest under the selected Green Road route.

Follow [care](care-for-garlic-chives.md) during recovery. Flower-stem production, blanching, drying and fresh-storage lifetime need their own evidence. The initial procedure covers identified cultivated leaves and does not identify wild lookalikes.

[Crop hub](../crops/garlic-chives.md) · [Green Road](../cultivars/garlic-chives-green-road.md).


[^sakata-green-road]: [Sakata — 大葉にら グリーンロード (Green Road), item 923889](https://www.sakataseed.co.jp/product/item/?code=923889).
[^ja-saga-nira]: [JA Saga — ニラ, home-garden growing guide](https://jasaga.or.jp/kateisaien/yasai/nira).
[^takii-hirohaba]: [Takii — 広巾にら, catalog 00000405](https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000405).
