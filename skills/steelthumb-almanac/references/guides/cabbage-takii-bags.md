---
type: Guide
title: Understanding Takii’s cabbage bag route
description: Named cabbage material and distinct reused-bag and prefilled-product contexts; setup gaps
  retained.
status: draft
sources:
- id: takii-cabbage-bag
  title: Takii Seed — cabbage in the bag-growing series, undated
  resource: https://www.takii.co.jp/tsk/fukuro/yasai/kyabetsu.html
- id: takii-bag-material
  title: Takii Seed — burlap and polyethylene bags, undated
  resource: https://www.takii.co.jp/tsk/fukuro/houhou/fukuro.html
- id: takii-bag-reuse
  title: Takii Seed — preparation for a second autumn crop, undated
  resource: https://www.takii.co.jp/tsk/fukuro/houhou/nisaku.html
- id: takii-prefilled-bag
  title: Takii Seed — Sonomanma Yasai Batake product and use, undated
  resource: https://www.takii.co.jp/tsk/fukuro/index.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: named-material
    kind: descriptive
    statement: Takii’s cabbage bag page names Ayakaze (彩風) and Chorus (コーラス).
    applicability:
      conditions: Undated Japanese supplier guidance; source descriptions, not a tested interchangeable
        cabbage-container protocol.
    evidence:
    - source_id: takii-cabbage-bag
      relation: supports
      locator: 推奨品種
  - id: bag-material
    kind: descriptive
    statement: Takii distinguishes breathable burlap and woven synthetic sacks from polyethylene bags,
      for which it calls for an aerated medium.
    applicability:
      conditions: Undated Japanese supplier guidance; source descriptions, not a tested interchangeable
        cabbage-container protocol.
    evidence:
    - source_id: takii-bag-material
      relation: supports
      locator: Opening material comparison
  - id: second-crop
    kind: descriptive
    statement: The cabbage instructions transplant into a solar-treated bag and link to a second-crop
      workflow reusing the previous bag and medium.
    applicability:
      conditions: Undated Japanese supplier guidance; source descriptions, not a tested interchangeable
        cabbage-container protocol.
    evidence:
    - source_id: takii-cabbage-bag
      relation: supports
      locator: 8月 link to 2作目の準備 and 9月 transplant paragraph
  - id: prefilled-product
    kind: descriptive
    statement: The current Sonomanma Yasai Batake page describes a self-standing prefilled bag with adjusted
      medium and coated fertilizer already added.
    applicability:
      conditions: Undated Japanese supplier guidance; source descriptions, not a tested interchangeable
        cabbage-container protocol.
    evidence:
    - source_id: takii-prefilled-bag
      relation: supports
      locator: 「そのまんま野菜畑」とは
---

# Understanding Takii’s cabbage bag route

Use this comparison when deciding whether a Japanese bag-growing example matches your intended [heading cabbage](../crops/cabbage.md) container. It explains evidence boundaries; it is not a complete planting procedure.

<a id="named-material"></a>
Takii’s cabbage bag page names Ayakaze (彩風) and Chorus (コーラス).[^takii-cabbage-bag]

<a id="bag-material"></a>
Takii distinguishes breathable burlap and woven synthetic sacks from polyethylene bags, for which it calls for an aerated medium.[^takii-bag-material]

<a id="second-crop"></a>
The cabbage instructions transplant into a solar-treated bag and link to a second-crop workflow reusing the previous bag and medium.[^takii-cabbage-bag]

<a id="prefilled-product"></a>
The current Sonomanma Yasai Batake page describes a self-standing prefilled bag with adjusted medium and coated fertilizer already added.[^takii-prefilled-bag]

The named selections now have separate [Ayakaze](../cultivars/cabbage-ayakaze.md) and [Chorus](../cultivars/cabbage-chorus.md) profiles. Their supplier descriptions do not close the bag setup gaps.

## Decisions still needed

The reused-medium and precharged-product descriptions are distinct input conditions. Do not combine their fertilizer instructions without identifying the actual medium history and product analysis. The cabbage page’s organic compound fertilizer is unspecified, and its initial placement wording does not settle whether the quantity is total or per placement. No fertilizer dose is adopted here.[^takii-cabbage-bag]

The material page’s 20-litre-or-larger example concerns eggplant in an article it cites, not a cabbage capacity test. It cannot supply a cabbage bag volume. Breathability distinctions do not prove that every fabric container suits either named cabbage.[^takii-bag-material]

The reuse page describes wetting and closing the bag in midsummer sunlight and reports a maximum soil temperature around 60°C. It does not supply a validated holding time, measurement depth or pathogen-specific outcome. This guide does not treat that peak as proof of disinfection or prescribe reuse of diseased medium.[^takii-bag-reuse]

Resolve cabbage-specific filled volume/depth, bag material, drainage, medium composition and nutrient history, then cultivar-specific local season and care. The [existing RHS growing-bag limitation](../procedures/plant-cabbage.md#bag-limit) remains visible: these pages do not establish equivalence between its growing bags and Takii’s setups. The [pot/ground task](../procedures/plant-cabbage.md) remains the maintained planting alternative.

[Evidence review and next sources](../sources/cabbage-bag-research.md).

[^takii-cabbage-bag]: [Takii Seed — cabbage in the bag-growing series, undated](https://www.takii.co.jp/tsk/fukuro/yasai/kyabetsu.html).

[^takii-bag-material]: [Takii Seed — burlap and polyethylene bags, undated](https://www.takii.co.jp/tsk/fukuro/houhou/fukuro.html).

[^takii-bag-reuse]: [Takii Seed — preparation for a second autumn crop, undated](https://www.takii.co.jp/tsk/fukuro/houhou/nisaku.html).

[^takii-prefilled-bag]: [Takii Seed — Sonomanma Yasai Batake product and use, undated](https://www.takii.co.jp/tsk/fukuro/index.html).
