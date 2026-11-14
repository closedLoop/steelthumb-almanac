---
type: Cultivar
title: Kawanakajima Hakuto peach
description: Japanese peach selection with a specific pollen-source requirement.
status: draft
sources:
- id: green-nagano
  title: JA Green Nagano — 川中島白桃
  resource: https://www.ja-grn.iijan.or.jp/smartagri/manual/川中島白桃-2022
- id: nagano-pollen
  title: JA Green Nagano — 川中島白桃, 4 開葯と人工受粉
  resource: https://www.ja-grn.iijan.or.jp/hubfs/202206改訂川中島白桃版_開葯と人工授粉.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: origin
    kind: descriptive
    statement: JA Green Nagano describes Kawanakajima Hakuto (川中島白桃) as originating in Kawanakajima, Nagano.
    applicability:
      conditions: JA Green Nagano guidance for Kawanakajima Hakuto peach; regional advisory instructions,
        not global cultivar performance.
    evidence:
    - source_id: green-nagano
      relation: supports
      locator: 特徴
  - id: pollen
    kind: descriptive
    statement: Kawanakajima Hakuto lacks pollen and needs a pollen-producing companion tree.
    applicability:
      conditions: JA Green Nagano guidance for Kawanakajima Hakuto peach; regional advisory instructions,
        not global cultivar performance.
    evidence:
    - source_id: green-nagano
      relation: supports
      locator: 特徴
  - id: hand
    kind: descriptive
    statement: The cultivar manual treats artificial pollination as essential because self-pollination
      gives very poor set.
    applicability:
      conditions: JA Green Nagano guidance for Kawanakajima Hakuto peach; regional advisory instructions,
        not global cultivar performance.
    evidence:
    - source_id: nagano-pollen
      relation: supports
      locator: PDF page 1, (3) 人工受粉
  relations:
  - predicate: cultivar_of
    target: /crops/peach.md
---

# Kawanakajima Hakuto peach

<a id="origin"></a>
JA Green Nagano describes Kawanakajima Hakuto (川中島白桃) as originating in Kawanakajima, Nagano.[^green-nagano]

<a id="pollen"></a>
Kawanakajima Hakuto lacks pollen and needs a pollen-producing companion tree.[^green-nagano]

<a id="hand"></a>
The cultivar manual treats artificial pollination as essential because self-pollination gives very poor set.[^nagano-pollen]

This is a named [peach](../crops/peach.md), not every fruit sold as white peach. Retain the Japanese nursery name and rootstock; 川中島白鳳 is a different label and must not be silently substituted.

| Decision | Guidance |
| --- | --- |
| Pollination | Resolve a suitable pollen source and local flowering overlap before purchase; [cultivar requirement](#pollen) |
| Bagging | [Nagano bag fitting](../procedures/bag-kawanakajima-hakuto-peaches.md) and [staged removal](../procedures/unbag-kawanakajima-hakuto-peaches.md) |
| Harvest | [Regional stage and handling guidance](../guides/peach-japan-crop-care.md#harvest) |
| Planting / chill / pruning | Local stock and full regional protocol still required; Georgia cuts are not automatically applicable |

The [fresh-donor hand-pollination task](../procedures/hand-pollinate-peaches-japan.md) now supplies a transfer route. Pollen-production equipment and storage conditions still require a separate complete protocol. A pollen-source tree and a transfer method are distinct decisions. Investigate failed set using donor identity, flower overlap and actual pollination records as well as frost observations; a brush alone does not remedy missing viable pollen. [Source inspection](../sources/peach-japan-research.md).


[^green-nagano]: [JA Green Nagano — 川中島白桃](https://www.ja-grn.iijan.or.jp/smartagri/manual/川中島白桃-2022).
[^nagano-pollen]: [JA Green Nagano — 川中島白桃, 4 開葯と人工受粉](https://www.ja-grn.iijan.or.jp/hubfs/202206改訂川中島白桃版_開葯と人工授粉.pdf).
