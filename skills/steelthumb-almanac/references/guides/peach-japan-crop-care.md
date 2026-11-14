---
type: Guide
title: Japanese peach pollination, bagging and harvest decisions
description: Regional crop-care guidance with cultivar requirements and explicit source conflicts.
status: draft
sources:
- id: okayama-peach
  title: Okayama Prefecture — おかやまのくだもの, 2023-08-21
  resource: https://www.pref.okayama.jp/page/detail-16015.html
- id: nagano-harvest
  title: JA Green Nagano — 川中島白桃, 9 収穫
  resource: https://www.ja-grn.iijan.or.jp/hubfs/栽培マニュアル・剪定/川中島白桃版_収穫(link).pdf
- id: owari-peach
  title: 須崎静夫 — モモ・ネクタリンの栽培, JA Owari Chuo, 2023-08-01
  resource: https://ja-owari-chuoh.or.jp/saibai/モモ・ネクタリンの栽培/
- id: naro-peach
  title: NARO BRAIN — モモの収穫適期を音響振動装置で予測, 2026-08-18
  resource: https://www.naro.go.jp/laboratory/brain/contents/fukyu/episode/episode_list/177087.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: white
    kind: descriptive
    statement: Okayama describes individually bagging white peaches and excluding direct sunlight until
      harvest.
    applicability:
      conditions: Okayama white-peach production description; not all Japanese peach cultivars.
    evidence:
    - source_id: okayama-peach
      relation: supports
      locator: 岡山の桃
  - id: harvest
    kind: recommendation
    statement: For Kawanakajima Hakuto, assess greenish-white ground colour near the stalk together with
      ripeness and flesh firmness.
    applicability:
      conditions: JA Green Nagano guidance for Kawanakajima Hakuto peach; regional advisory instructions,
        not global cultivar performance.
    evidence:
    - source_id: nagano-harvest
      relation: supports
      locator: PDF page 1, (3) 適期収穫
  - id: handling
    kind: recommendation
    statement: Harvest in the cool early morning; avoid overfilled baskets and keep containers clean and
      their foam liners dry.
    applicability:
      conditions: JA Green Nagano guidance for Kawanakajima Hakuto peach; regional advisory instructions,
        not global cultivar performance.
    evidence:
    - source_id: nagano-harvest
      relation: supports
      locator: PDF page 1, (4) 収穫の仕方
  - id: select-fruit
    kind: recommendation
    statement: JA Owari Chuo advises removing small unfertilized, deformed and pest- or disease-damaged
      fruit during preliminary thinning.
    applicability:
      conditions: Owari Chuo regional peach/nectarine advisory; no numeric crop load adopted.
    evidence:
    - source_id: owari-peach
      relation: supports
      locator: 摘果・袋掛け
  - id: sensor
    kind: descriptive
    statement: The Okayama harvest-prediction system needs cultivar-specific modelling and regional validation
      before use elsewhere.
    applicability:
      conditions: NARO BRAIN August 2026 account of the Okayama white-peach system; not a validated home-device
        recipe.
    evidence:
    - source_id: naro-peach
      relation: supports
      locator: スマート栽培管理支援システムを市販化
---

# Japanese peach pollination, bagging and harvest decisions

Use this guide with the [peach hub](../crops/peach.md). The [Kawanakajima Hakuto profile](../cultivars/kawanakajima-hakuto-peach.md) records a pollen-source requirement that broad self-fertility advice must not erase. Nagano, Owari Chuo and Okayama material is kept separate; this is not a complete Japan-wide calendar.

## Fruit selection and bag purpose

<a id="select-fruit"></a>
JA Owari Chuo advises removing small unfertilized, deformed and pest- or disease-damaged fruit during preliminary thinning.[^owari-peach]

<a id="white"></a>
Okayama describes individually bagging white peaches and excluding direct sunlight until harvest.[^okayama-peach]

The [Nagano fitting procedure](../procedures/bag-kawanakajima-hakuto-peaches.md) supplies a physical bagging action. It does not establish the same final colour goal as the Okayama description.

**Unresolved thinning count:** Owari Chuo's prose says two fruits on a medium-length fruiting shoot, while the Figure 2 caption says one. Its actual image could not be inspected here. No numeric count from that disputed branch class is prescribed; obtain a corrected local recommendation before final thinning. Keep preliminary fruit-quality selection separate from the unresolved final load.

## Harvest assessment and handling

<a id="harvest"></a>
For Kawanakajima Hakuto, assess greenish-white ground colour near the stalk together with ripeness and flesh firmness.[^nagano-harvest]

<a id="handling"></a>
Harvest in the cool early morning; avoid overfilled baskets and keep containers clean and their foam liners dry.[^nagano-harvest]

These are Nagano commercial-stage cues, not identical to the [UK tree-ripe picking task](../procedures/harvest-peaches.md). The Japanese sheet does not explain a hand-detachment technique; transferring the UK action would be an adaptation requiring local confirmation. For a home tree, settle intended ripeness and cultivar texture before using a commercial shipping-stage cue.

Editorial investigation: record position, colour, firmness and harvest date. Separate failure to set from later fruit loss, and pre-bag injury from damage discovered after enclosure. Inspect actual fruit rather than assuming bagging proves health. Refer unexplained rot or poor set for local diagnosis.

## Measurement boundary

<a id="sensor"></a>
The Okayama harvest-prediction system needs cultivar-specific modelling and regional validation before use elsewhere.[^naro-peach]

No universal resonance cutoff or portable firmness number is supplied. Bagged fruit needs a method appropriate to its cultivar and production purpose. [Source record and next evidence](../sources/peach-japan-research.md) lists the manuals and uninspected leads. The [Nagano bag-removal task](../procedures/unbag-kawanakajima-hakuto-peaches.md) now supplies staged removal and leaf-cover decisions. Regional establishment, nutrient/water plans, stored-pollen preparation and protected-system control remain unfinished. A [fresh-donor hand-pollination task](../procedures/hand-pollinate-peaches-japan.md) is now available.


[^okayama-peach]: [Okayama Prefecture — おかやまのくだもの, 2023-08-21](https://www.pref.okayama.jp/page/detail-16015.html).
[^nagano-harvest]: [JA Green Nagano — 川中島白桃, 9 収穫](https://www.ja-grn.iijan.or.jp/hubfs/栽培マニュアル・剪定/川中島白桃版_収穫(link).pdf).
[^owari-peach]: [須崎静夫 — モモ・ネクタリンの栽培, JA Owari Chuo, 2023-08-01](https://ja-owari-chuoh.or.jp/saibai/モモ・ネクタリンの栽培/).
[^naro-peach]: [NARO BRAIN — モモの収穫適期を音響振動装置で予測, 2026-08-18](https://www.naro.go.jp/laboratory/brain/contents/fukyu/episode/episode_list/177087.html).
