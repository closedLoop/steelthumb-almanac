---
type: Cultivar
title: Hattori shiro-uri
description: Tsukawaki regional selection with a reported local sowing and shipping
  calendar.
status: draft
sources:
- id: osaka-shiro-uri
  title: Osaka Prefecture — なにわの伝統野菜 (2026-06-26)
  resource: https://www.pref.osaka.lg.jp/o120090/nosei/naniwanonousanbutu/dentou.html
- id: yamamoto-hattori
  title: Yoko Yamamoto — 服部越瓜 (2019 republication of January 2018 article)
  resource: https://www.jeinou.com/technology/2019/05/23/091000.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: appearance
    kind: descriptive
    statement: Osaka Prefecture describes Hattori fruit as pale green-white with faint
      white stripes and around 30 cm long.
    applicability:
      conditions: Regional descriptor; not a harvest instruction.
    evidence:
    - source_id: osaka-shiro-uri
      relation: supports
      locator: 服部越瓜 description
  - id: calendar
    kind: descriptive
    statement: Yamamoto reports sowing around April 20 and shipping from early July
      through late August in Tsukawaki, Takatsuki.
    applicability:
      conditions: Reported local production calendar, not days to maturity or a global
        sowing schedule.
    evidence:
    - source_id: yamamoto-hattori
      relation: supports
      locator: 特徴と由来, opening paragraph
  relations:
  - predicate: cultivar_of
    target: /crops/shiro-uri.md
---

# Hattori shiro-uri

**服部越瓜** is the Hattori selection in the [shiro-uri hub](../crops/shiro-uri.md). Preserve seed-lot and maintainer identity separately from Tamatsukuri Kuromon.

<a id="appearance"></a>
Osaka Prefecture describes pale green-white fruit with faint white stripes, around **30 cm long**.[^osaka-shiro-uri] Length alone is not a picking cue.

<a id="calendar"></a>
Yamamoto reports **sowing around April 20** and **shipping early July through late August** in Tsukawaki, Takatsuki.[^yamamoto-hattori] Shipping dates are not days to maturity, nor a sowing window for other climates.

Before sowing, obtain maintained seed and current depth, spacing, emergence, soil, feeding and support instructions. Use the [planning guide](../guides/hattori-shiro-uri-planning.md) to discuss wet-weather losses and harvest quality with the grower. Harvest readiness and picking action remain unresolved; neither the calendar nor the descriptor supplies them. A [published planter attempt](../guides/hattori-shiro-uri-container-evidence.md) provides limited feasibility evidence but lacks a complete container recipe. Bags, greenhouse and water-based systems remain unassessed. [Source scope](../sources/shiro-uri-research.md).

[^osaka-shiro-uri]: [Osaka Prefecture — なにわの伝統野菜 (2026-06-26)](https://www.pref.osaka.lg.jp/o120090/nosei/naniwanonousanbutu/dentou.html).

[^yamamoto-hattori]: [Yoko Yamamoto — 服部越瓜 (2019 republication of January 2018 article)](https://www.jeinou.com/technology/2019/05/23/091000.html).
