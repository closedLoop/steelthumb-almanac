---
type: Cultivar
title: Ishikawa Wase taro
description: Osaka regional name with separately scoped JA Shimizu stock and establishment evidence.
status: draft
sources:
- id: osaka-ishikawa
  title: Osaka Museum — 泉州さといも
  resource: https://www.osaka-museum.com/spot/search/?act=detail&id=957
- id: shimizu-taro
  title: JA Shimizu — サトイモ, home-garden guidance
  resource: https://www.jashimizu.or.jp/kitchen-garden/vegetable/taro/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: regional-name
    kind: descriptive
    statement: Osaka Museum identifies Ishikawa Wase as a taro variety originating in Ishikawa village,
      now Kanan town.
    applicability:
      conditions: Regional name context; actual retail clone and stock health unverified.
    evidence:
    - source_id: osaka-ishikawa
      relation: supports
      locator: Description, second paragraph
  - id: stock
    kind: descriptive
    statement: JA Shimizu’s Ishikawa Wase example selects plump seed corms with undamaged buds.
    applicability:
      conditions: JA Shimizu home-garden example; visual selection does not certify freedom from disease.
    evidence:
    - source_id: shimizu-taro
      relation: supports
      locator: 1. 種イモの準備
  - id: sprout-stage
    kind: descriptive
    statement: Its presprouting illustration shows a 5–6 cm shoot with leaves not yet open at transplanting.
    applicability:
      conditions: Japanese home-garden presprouting example; shoot length, not planting depth or days
        to readiness.
    evidence:
    - source_id: shimizu-taro
      relation: supports
      locator: 2. 芽出し, lower illustration (taro-flow03.jpg)
  - id: furrows
    kind: descriptive
    statement: Its planting diagram labels 90–100 cm between furrows.
    applicability:
      conditions: Japanese home-garden ground layout; not within-row plant spacing or container width.
    evidence:
    - source_id: shimizu-taro
      relation: supports
      locator: 3. 植えつけ, upper dimension (taro-flow04.jpg)
  relations:
  - predicate: cultivar_of
    target: /crops/taro.md
---

# Ishikawa Wase taro

This entry covers material labeled 石川早生. Confirm the actual food-crop stock and local advice before planting. The Osaka identity account and Shimizu growing example do not establish that every retail clone, improved selection or similarly named stock is interchangeable.

<a id="regional-name"></a>
Osaka Museum identifies Ishikawa Wase as a taro variety originating in Ishikawa village, now Kanan town.[^osaka-ishikawa]

<a id="stock"></a>
JA Shimizu’s Ishikawa Wase example selects plump seed corms with undamaged buds.[^shimizu-taro]

<a id="sprout-stage"></a>
Its presprouting illustration shows a 5–6 cm shoot with leaves not yet open at transplanting.[^shimizu-taro]

<a id="furrows"></a>
Its planting diagram labels 90–100 cm between furrows.[^shimizu-taro]

A [separate Takii ground-planting option](../procedures/plant-taro-takii.md) supplies a different source-owned layout. It does not resolve the Shimizu diagram or prove clone-specific performance.

## Use the establishment evidence

The illustrations supply reference points, not a complete planting task. Obtain local timing, a full presprouting setup, temperature/moisture management, within-row spacing and an explicit soil-cover datum. Do not use shoot length as burial depth or furrow interval as plant spacing. The inspected planting diagram does not resolve the depth datum clearly enough for adoption here.

Record lot, corm condition, sprout stage, actual layout and emergence. If plants fail to emerge, inspect failed positions for missing versus decayed stock and document moisture and planting conditions before changing the next attempt. A plump corm is not proof of pathogen-free material; seek local diagnosis for repeated losses.

[Taro care and harvest navigation](../crops/taro.md) retains separate Hawaiʻi and Cyprus evidence. Combining those routes with this Japanese material is an untested transfer. [Tondabayashi ebiimo](../guides/ebiimo-tondabayashi.md) has a distinct regional stock and shaping context; these settings do not reproduce that product.

No cultivar-specific planting-depth recommendation, maturity duration, yield, complete storage or container/controlled-system route is established. [Cook culinary taro before eating](../crops/taro.md#cook); the [existing boiling task](../procedures/boil-taro-corm-pieces.md) does not validate leaf preparation for this selection. [Source inspection and unresolved diagrams](../sources/ishikawa-wase-research.md).

[^osaka-ishikawa]: [Osaka Museum — 泉州さといも](https://www.osaka-museum.com/spot/search/?act=detail&id=957).

[^shimizu-taro]: [JA Shimizu — サトイモ, home-garden guidance](https://www.jashimizu.or.jp/kitchen-garden/vegetable/taro/).
