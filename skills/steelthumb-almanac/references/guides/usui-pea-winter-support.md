---
type: Guide
title: Usui pea winter and support decisions
description: Supplier evidence for seasonal choice, winter stage and support, with local protection limits.
status: draft
sources:
- id: nichinou-usui
  title: Nihon Nousan Shubyou (Nichinou) — うすいえんどうの育て方（一例）
  resource: https://nichinou.co.jp/saibai/20760
- id: tsurushin-usui
  title: Tsurushin — ウスイ実取りえんどう, product 557
  resource: https://www.tane.jp/products/detail/557?category_id=4
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: descriptive
    statement: Nichinou favors spring sowing where winters are severe.
    applicability:
      conditions: Nichinou Usui cultivation example; local winter severity, seed-lot equivalence and protection
        performance unquantified.
    evidence:
    - source_id: nichinou-usui
      relation: supports
      locator: タネまき, cold-region qualification
  - id: winter-stage
    kind: descriptive
    statement: Its overwintering target is 3–5 true leaves and 5–10 cm plant height.
    applicability:
      conditions: Nichinou Usui cultivation example; local winter severity, seed-lot equivalence and protection
        performance unquantified.
    evidence:
    - source_id: nichinou-usui
      relation: supports
      locator: 冬越し, first paragraph
  - id: protection
    kind: descriptive
    statement: For frost protection, it suggests nonwoven cover or straw/rice-husk mulch around plant
      bases.
    applicability:
      conditions: Nichinou Usui cultivation example; local winter severity, seed-lot equivalence and protection
        performance unquantified.
    evidence:
    - source_id: nichinou-usui
      relation: supports
      locator: 冬越し, second paragraph
  - id: support
    kind: descriptive
    statement: At about 20 cm plant height, it specifies 1.8–2 m supports with netting.
    applicability:
      conditions: Nichinou Usui cultivation example; local winter severity, seed-lot equivalence and protection
        performance unquantified.
    evidence:
    - source_id: nichinou-usui
      relation: supports
      locator: 支柱立て, first paragraph
  - id: other-height
    kind: descriptive
    statement: Tsurushin lists approximately 2.5 m plant height for its Usui material.
    applicability:
      conditions: Tsurushin product 557; plant height is not support height or proof of equivalence to
        Nichinou stock.
    evidence:
    - source_id: tsurushin-usui
      relation: supports
      locator: 特長, plant-height sentence
---

# Usui pea winter and support decisions

Use this reference before choosing a sowing season for [Usui peas](../cultivars/pea-usui.md). It extends the [sowing/thinning task](../procedures/sow-usui-peas.md), but does not establish a universal autumn calendar or winter-survival threshold.

<a id="season"></a>
Nichinou favors spring sowing where winters are severe.[^nichinou-usui]

<a id="winter-stage"></a>
Its overwintering target is 3–5 true leaves and 5–10 cm plant height.[^nichinou-usui]

<a id="protection"></a>
For frost protection, it suggests nonwoven cover or straw/rice-husk mulch around plant bases.[^nichinou-usui]

<a id="support"></a>
At about 20 cm plant height, it specifies 1.8–2 m supports with netting.[^nichinou-usui]

<a id="other-height"></a>
Tsurushin lists approximately 2.5 m plant height for its Usui material.[^tsurushin-usui]

## Apply the evidence to a local plan

Obtain local sowing advice for the actual seed lot and intended outdoor or protected site. A developmental target cannot supply a sowing date without local growth and weather information. Record sowing date, true leaves and plant height before winter; do not treat later trimming as a way to recreate the target seedling stage.

Cover material grade, anchoring, ventilation/removal conditions and mulch thickness are unresolved. Select those with local guidance before relying on a protection method. This reference supplies neither a minimum tolerated temperature nor a claim that protection guarantees survival.

Plant height and support height describe different measurements. Keep supplier options separate; the taller plant listing does not invalidate the other supplier's support instruction. Obtain a stable support design suited to the bed and exposure, with actual installed height and anchoring specified. Neither source establishes structural strength for a particular wind or snow load.

If foliage declines after cold weather, document weather, exposure, cover condition, soil moisture and visible damage before attributing the loss to frost alone. Record later new growth and survival separately from the proposed explanation. For broken or leaning plants, inspect stems and support stability rather than diagnosing nutrient deficiency from leaning alone. These are proposed observation steps, not field outcomes.

Continue to [general shelling-pea care](../procedures/care-for-shelling-peas.md) with its original regional scope. Complete local winter protection, seed-lot identity, fertility, irrigation and protected-system performance still require evidence. [Source review](../sources/usui-pea-research.md).

[^nichinou-usui]: [Nihon Nousan Shubyou (Nichinou) — うすいえんどうの育て方（一例）](https://nichinou.co.jp/saibai/20760).

[^tsurushin-usui]: [Tsurushin — ウスイ実取りえんどう, product 557](https://www.tane.jp/products/detail/557?category_id=4).
