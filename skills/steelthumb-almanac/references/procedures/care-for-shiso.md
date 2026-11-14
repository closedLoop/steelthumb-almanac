---
type: Procedure
title: Care for shiso and investigate tough leaves
description: Container watering, summer light, branching and a label-dependent feed plan.
status: draft
sources:
- id: sakata-shiso
  title: Sakata 園芸通信 — 青シソ（大葉）・赤シソの育て方, updated 2026-07-09; supervised by 福島剛
  resource: https://sakata-tsushin.com/lesson-vegetable/detail_192/
- id: zennoh-shiso
  title: ZEN-NOH Apron — シソ, February 2026; supervised by 山崎弘一郎
  resource: https://apron-web.jp/garden/saien/25027/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Water pots when the surface dries, applying enough for drainage from the bottom.
    applicability:
      conditions: Japanese home-garden leaf shiso guidance; selected stock, local season and product instructions
        required.
    evidence:
    - source_id: sakata-shiso
      relation: supports
      locator: 水やり — 鉢植え
  - id: shade
    kind: recommendation
    statement: Move planters into partial shade in summer to avoid tough leaves under strong sun.
    applicability:
      conditions: Japanese home-garden leaf shiso guidance; selected stock, local season and product instructions
        required.
    evidence:
    - source_id: zennoh-shiso
      relation: supports
      locator: Opening paragraphs
  - id: feed
    kind: recommendation
    statement: After thinning, ZEN-NOH advises diluted liquid fertilizer about once every two weeks.
    applicability:
      conditions: Japanese home-garden leaf shiso guidance; selected stock, local season and product instructions
        required.
    evidence:
    - source_id: zennoh-shiso
      relation: supports
      locator: 追肥・水やり
    quantity:
      property: feeding_interval
      unit: day
      value: 14
      basis: Approximate interval; concentration and product analysis are not supplied.
  - id: pinch
    kind: recommendation
    statement: Sakata pinches the stem tip at about 20 cm height to encourage side shoots.
    applicability:
      conditions: Japanese home-garden leaf shiso guidance; selected stock, local season and product instructions
        required.
    evidence:
    - source_id: sakata-shiso
      relation: supports
      locator: 追肥・土寄せなどの栽培管理 — この作業のポイント
    quantity:
      property: pinching_height
      unit: cm
      value: 20
      basis: One source-specific branching cue, not a universal optimum.
  - id: flower
    kind: recommendation
    statement: For continued leaf picking, Sakata removes developing flower buds early.
    applicability:
      conditions: Japanese home-garden leaf shiso guidance; selected stock, local season and product instructions
        required.
    evidence:
    - source_id: sakata-shiso
      relation: supports
      locator: 追肥・土寄せなどの栽培管理, flower-bud paragraph
  relations:
  - predicate: applies_to
    target: /crops/shiso.md
---

# Care for shiso and investigate tough leaves

Use the [establishment route](establish-shiso.md). Retain the medium and fertilizer labels. This active leaf-harvest procedure combines Sakata's container care with ZEN-NOH's liquid-feed interval; that combination is an editorial adaptation.

<a id="water"></a>
Water pots when the surface dries, applying enough for drainage from the bottom.[^sakata-shiso]

<a id="shade"></a>
Move planters into partial shade in summer to avoid tough leaves under strong sun.[^zennoh-shiso]

<a id="feed"></a>
After thinning, ZEN-NOH advises diluted liquid fertilizer about once every two weeks.[^zennoh-shiso]

<a id="pinch"></a>
Sakata pinches the stem tip at about 20 cm height to encourage side shoots.[^sakata-shiso]

<a id="flower"></a>
For continued leaf picking, Sakata removes developing flower buds early.[^sakata-shiso]

## Inputs and follow-up

Select a fertilizer labeled for the actual vegetable-container use, following its dilution and application directions while accounting for nutrients already in the medium. The source interval is not a concentration; without product information the nutrient plan is incomplete. Do not adopt a gram dose from another source whose fertilizer grade is unspecified.

ZEN-NOH pinches later than Sakata; this task explicitly uses Sakata's cue rather than averaging the sources. Record pinching date and subsequent branching. Removing flower buds does not demonstrate indefinite leaf production or provide a commercial photoperiod recipe.

Suggested diagnosis: distinguish older/tough leaves from newer leaves, then inspect recent strong sun, dry medium and visible flower development. Adjust the observed light/moisture problem and compare new leaves at subsequent [harvest](harvest-shiso.md). Inspect chewing damage or discolored leaves for pests before assigning a cause; persistent distortion or decline requires local diagnosis. No virus prevention or pesticide claim is inferred from general moisture advice.

[Crop hub](../crops/shiso.md) · [Evidence scope](../sources/shiso-research.md).


[^sakata-shiso]: [Sakata 園芸通信 — 青シソ（大葉）・赤シソの育て方, updated 2026-07-09; supervised by 福島剛](https://sakata-tsushin.com/lesson-vegetable/detail_192/).
[^zennoh-shiso]: [ZEN-NOH Apron — シソ, February 2026; supervised by 山崎弘一郎](https://apron-web.jp/garden/saien/25027/).
