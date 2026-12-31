---
type: Guide
title: Jute-mallow food-use boundaries by growth stage
description: Distinguish established leaf harvest from seedlings, seeds and pods using Japanese public
  guidance.
status: draft
sources:
- id: maff-moroheiya-safety
  title: Japan MAFF — モロヘイヤの種には毒があると聞いたが、本当ですか。; updated 2024
  resource: https://www.maff.go.jp/j/heya/sodan/2004/01.html
- id: tokyo-moroheiya-safety
  title: Tokyo Islands Public Health Center, Hachijo — winter newsletter January–March 2022, home-grown
    moroheiya poisoning
  resource: https://www.hokeniryo.metro.tokyo.lg.jp/shisetsu/jigyosyo/hokenjyo/tousyo/hachijou/katsudou/dayori_04_fuyu
- id: fsc-moroheiya-safety
  title: Food Safety Commission of Japan — モロヘイヤについて; published 2007-10-26, comment identified as July
    2004
  resource: https://www.fsc.go.jp/fsciis/questionAndAnswer/show/mob07012000006
- id: okuma-jute-2001
  title: 大熊和行, 小川正彦, 阪本晶子, 志村恭子, 中山治 — Contents of Strophanthidin and Digitoxigenin Glycosides in a Growing
    Stage of Corchorus olitorius; 2001, 8(2):128–131
  resource: https://doi.org/10.18891/jjfcs.8.2_128
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seedling-seed-hazard
    kind: descriptive
    statement: MAFF reports cardiac glycosides in developing and mature seeds, mature-seed pods and young
      leaves shortly after germination.
    applicability:
      conditions: Japanese public guidance for cultivated Corchorus olitorius; not a wild-identification
        key or validation of every cultivar and preparation.
    evidence:
    - source_id: maff-moroheiya-safety
      relation: supports
      locator: 回答, second paragraph
  - id: harvest-stage
    kind: descriptive
    statement: MAFF reports no detection in harvest-stage leaves and stems; this is stage-specific evidence.
    applicability:
      conditions: Japanese public guidance for cultivated Corchorus olitorius; not a wild-identification
        key or validation of every cultivar and preparation.
    evidence:
    - source_id: maff-moroheiya-safety
      relation: supports
      locator: 回答, second paragraph
  - id: flowering-stop
    kind: recommendation
    statement: Tokyo’s household guidance advises stopping harvest when flowers appear.
    applicability:
      conditions: Japanese public guidance for cultivated Corchorus olitorius; not a wild-identification
        key or validation of every cultivar and preparation.
    evidence:
    - source_id: tokyo-moroheiya-safety
      relation: supports
      locator: 家庭菜園のモロヘイヤによる食中毒にご注意！— 収獲時の注意点
  - id: pod-check
    kind: descriptive
    statement: Young pods can resemble the leaves and stems in color, making contamination difficult to
      spot.
    applicability:
      conditions: Japanese public guidance for cultivated Corchorus olitorius; not a wild-identification
        key or validation of every cultivar and preparation.
    evidence:
    - source_id: tokyo-moroheiya-safety
      relation: supports
      locator: 収獲時の注意点 — 種や莢が混じらないように注意しましょう
  - id: study-seed
    kind: descriptive
    statement: The 2001 study used commercially obtained seed of Egyptian origin.
    applicability:
      conditions: The inspected 2001 study only; not a cultivar-wide safety assessment or a home harvest-age
        threshold.
    evidence:
    - source_id: okuma-jute-2001
      relation: supports
      locator: Printed page 128, II.1 試料
  - id: study-setting
    kind: descriptive
    statement: Later potted plants were greenhouse-grown at the Mie research center’s agricultural research
      site.
    applicability:
      conditions: The inspected 2001 study only; not a cultivar-wide safety assessment or a home harvest-age
        threshold.
    evidence:
    - source_id: okuma-jute-2001
      relation: supports
      locator: Printed page 128, II.1 試料
  - id: study-pod-appearance
    kind: descriptive
    statement: The authors caution that visual appearance cannot reliably distinguish fruit safety during
      development.
    applicability:
      conditions: The inspected 2001 study only; not a cultivar-wide safety assessment or a home harvest-age
        threshold.
    evidence:
    - source_id: okuma-jute-2001
      relation: supports
      locator: Publisher abstract, final paragraph
---

# Jute-mallow food-use boundaries by growth stage

Use this guide before turning harvested jute mallow into food. It concerns identified cultivated Corchorus olitorius and does not identify wild plants or provide a cooking method.

<a id="seedling-seed-hazard"></a>
MAFF reports cardiac glycosides in developing and mature seeds, mature-seed pods and young leaves shortly after germination.[^maff-moroheiya-safety]

<a id="harvest-stage"></a>
MAFF reports no detection in harvest-stage leaves and stems; this is stage-specific evidence.[^maff-moroheiya-safety]

<a id="flowering-stop"></a>
Tokyo’s household guidance advises stopping harvest when flowers appear.[^tokyo-moroheiya-safety]

<a id="pod-check"></a>
Young pods can resemble the leaves and stems in color, making contamination difficult to spot.[^tokyo-moroheiya-safety]

## Apply the stage boundary

Keep seed packets, saved seed, pods and discarded seedlings out of harvested food. The ordinary leaf-crop route does not authorize eating thinnings or producing jute-mallow sprouts/microgreens. No calendar age or true-leaf count marking a safe seedling-to-harvest transition is established here. When stage or identity is uncertain, do not use that material as food; obtain crop-specific advice before proceeding.

For the Tokyo household route, stop taking food harvests at flowering. Inspect the harvested material for pods and seeds before preparation. This is a precautionary operational boundary, not a claim that flowers cause a uniform chemical change in every leaf.

## Scope of the cited growth-stage study

<a id="study-seed"></a>
The 2001 study used commercially obtained seed of Egyptian origin.[^okuma-jute-2001]

<a id="study-setting"></a>
Later potted plants were greenhouse-grown at the Mie research center’s agricultural research site.[^okuma-jute-2001]

<a id="study-pod-appearance"></a>
The authors caution that visual appearance cannot reliably distinguish fruit safety during development.[^okuma-jute-2001]

The original methods and publisher abstract have now been inspected. Analytical tables, figures and detection-limit details remain unverified because subsequent PDF retrieval failed. Accordingly, no numerical harvest age, safe seedling stage, fruit-color rule or assay threshold is adopted here. The paper's sampling dates are observations in its experimental setting, not a universal harvest calendar. Its presence in the advisory bibliography does not make the advisory and paper independent replications.

## What the evidence does not settle

Sakata's broad stem warning and Nara's young-stem food description are retained in the [source review](../sources/jute-mallow-japan-research.md). MAFF's stage distinction helps interpret the difference but does not establish the reasons for either publisher's wording. Do not turn a reported nondetection into a universal zero-toxin claim; the advisory page does not supply the assay's detection limits or cultivar coverage.

These sources do not validate a boiling, soaking, drying or fermentation process that makes excluded parts edible. A planting or pruning instruction is not a recipe or a food-safety test. Regional leaf preparation, storage and analytical evidence remain research needs.

Return to [growing and harvesting](../procedures/grow-jute-mallow.md) or the [crop hub](../crops/jute-mallow.md).

[^maff-moroheiya-safety]: [Japan MAFF — モロヘイヤの種には毒があると聞いたが、本当ですか。; updated 2024](https://www.maff.go.jp/j/heya/sodan/2004/01.html).

[^tokyo-moroheiya-safety]: [Tokyo Islands Public Health Center, Hachijo — winter newsletter January–March 2022, home-grown moroheiya poisoning](https://www.hokeniryo.metro.tokyo.lg.jp/shisetsu/jigyosyo/hokenjyo/tousyo/hachijou/katsudou/dayori_04_fuyu).

[^okuma-jute-2001]: [大熊和行, 小川正彦, 阪本晶子, 志村恭子, 中山治 — Contents of Strophanthidin and Digitoxigenin Glycosides in a Growing Stage of Corchorus olitorius; 2001, 8(2):128–131](https://doi.org/10.18891/jjfcs.8.2_128); [publisher abstract](https://www.jstage.jst.go.jp/article/jjfcs/8/2/8_KJ00005714712/_article/-char/ja), [original PDF](https://www.jstage.jst.go.jp/article/jjfcs/8/2/8_KJ00005714712/_pdf/-char/ja).
