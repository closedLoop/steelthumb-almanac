---
type: Procedure
title: Harvest shiso leaves for the intended use
description: Repeated green-leaf picking or a distinct red whole-plant harvest.
status: draft
sources:
- id: takii-green
  title: Takii — 青シソ, catalog 00000634/1000
  resource: https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000634/1000
- id: zennoh-shiso
  title: ZEN-NOH Apron — シソ, February 2026; supervised by 山崎弘一郎
  resource: https://apron-web.jp/garden/saien/25027/
- id: sakata-shiso
  title: Sakata 園芸通信 — 青シソ（大葉）・赤シソの育て方, updated 2026-07-09; supervised by 福島剛
  resource: https://sakata-tsushin.com/lesson-vegetable/detail_192/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: leaf-stage
    kind: recommendation
    statement: Takii begins green-shiso picking when the plant has at least ten leaves, taking lower leaves
      first.
    applicability:
      conditions: Takii green-shiso leaf route.
    evidence:
    - source_id: takii-green
      relation: supports
      locator: 栽培の要点, harvest bullet
    quantity:
      property: minimum_leaf_count_for_picking
      unit: leaf
      value: 10
      basis: Stage cue; not a number of leaves to remove.
  - id: cut
    kind: recommendation
    statement: Select tender lower leaves and cut them with scissors as needed.
    applicability:
      conditions: Japanese home-garden shiso leaf harvest.
    evidence:
    - source_id: zennoh-shiso
      relation: supports
      locator: 収穫
  - id: handle
    kind: recommendation
    statement: Hold the leaf stalk when picking and minimize handling of the blade.
    applicability:
      conditions: Japanese home-garden leaf shiso guidance; selected stock, local season and product instructions
        required.
    evidence:
    - source_id: sakata-shiso
      relation: supports
      locator: 収穫 — この作業のポイント
  - id: red
    kind: recommendation
    statement: For umeboshi coloring, Sakata harvests red shiso by pulling whole plants to match the plum-pickling
      season.
    applicability:
      conditions: Japanese red-shiso purpose; harvest action only, not a pickling recipe.
    evidence:
    - source_id: sakata-shiso
      relation: supports
      locator: 収穫, green/red purpose paragraph
  relations:
  - predicate: applies_to
    target: /crops/shiso.md
---

# Harvest shiso leaves for the intended use

Choose leaf picking or whole-plant red-shiso harvest before acting. Have clean scissors and a clean collection container, and retain the plant identity. The [care task](care-for-shiso.md) distinguishes leaf-quality decline from the chosen harvest stage.

<a id="leaf-stage"></a>
Takii begins green-shiso picking when the plant has at least ten leaves, taking lower leaves first.[^takii-green]

<a id="cut"></a>
Select tender lower leaves and cut them with scissors as needed.[^zennoh-shiso]

<a id="handle"></a>
Hold the leaf stalk when picking and minimize handling of the blade.[^sakata-shiso]

<a id="red"></a>
For umeboshi coloring, Sakata harvests red shiso by pulling whole plants to match the plum-pickling season.[^sakata-shiso]

For repeated picking, keep a record of leaves removed and later new growth; no validated maximum defoliation fraction, repeat interval or yield is supplied. Whole-plant harvest ends that plant's growing route. Culinary purpose does not establish a safe preserved-food recipe or storage lifetime.

Flower spikes, immature seed clusters, cotyledon/seedling garnishes and mature oilseed are separate harvest products. This leaf route does not supply their complete hygiene, density, processing or seed-saving methods. Obtain purpose-specific evidence before extending the instructions. [Crop hub](../crops/shiso.md) · [Source catalog](../sources/shiso-research.md).


[^takii-green]: [Takii — 青シソ, catalog 00000634/1000](https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000634/1000).
[^zennoh-shiso]: [ZEN-NOH Apron — シソ, February 2026; supervised by 山崎弘一郎](https://apron-web.jp/garden/saien/25027/).
[^sakata-shiso]: [Sakata 園芸通信 — 青シソ（大葉）・赤シソの育て方, updated 2026-07-09; supervised by 福島剛](https://sakata-tsushin.com/lesson-vegetable/detail_192/).
