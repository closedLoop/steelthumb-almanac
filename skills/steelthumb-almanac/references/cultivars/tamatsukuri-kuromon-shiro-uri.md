---
type: Cultivar
title: Tamatsukuri Kuromon shiro-uri
description: Named Osaka selection with source-specific appearance and revival context.
status: draft
sources:
- id: osaka-shiro-uri
  title: Osaka Prefecture — なにわの伝統野菜 (2026-06-26)
  resource: https://www.pref.osaka.lg.jp/o120090/nosei/naniwanonousanbutu/dentou.html
- id: tamatsukuri-shrine
  title: Tamatsukuri Inari Shrine — 玉造黒門越（白）瓜
  resource: https://www.inari.or.jp/kuromon
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: appearance
    kind: descriptive
    statement: Osaka Prefecture describes dark-green cylindrical fruit about 30 cm
      long and 10 cm thick, with eight to nine clear white longitudinal stripes.
    applicability:
      conditions: Descriptive dimensions, not an exact harvest threshold.
    evidence:
    - source_id: osaka-shiro-uri
      relation: supports
      locator: 玉造黒門越瓜 description
  - id: revival
    kind: descriptive
    statement: Tamatsukuri Inari Shrine reports the crop returned to Tamatsukuri in
      2002.
    applicability:
      conditions: Shrine historical account; not authentication of a present seed
        lot.
    evidence:
    - source_id: tamatsukuri-shrine
      relation: supports
      locator: History, paragraph beginning 長い年月
  relations:
  - predicate: cultivar_of
    target: /crops/shiro-uri.md
---

# Tamatsukuri Kuromon shiro-uri

This named selection belongs to the [shiro-uri research hub](../crops/shiro-uri.md). Retain **玉造黒門越瓜** on seed records; do not substitute Hattori stock.

<a id="appearance"></a>
Osaka Prefecture describes dark-green cylindrical fruit approximately **30 cm long, 10 cm thick**, with **eight to nine clear white longitudinal stripes**.[^osaka-shiro-uri] These are descriptive dimensions, not a tested picking threshold.

<a id="revival"></a>
The shrine reports its return to Tamatsukuri in **2002**.[^tamatsukuri-shrine] This historical account does not authenticate a currently offered seed lot. Ask the maintainer for lot provenance, intended food purpose and current cultivation directions.

Sowing depth, spacing, temperature, container size, watering, feeding, pruning and harvest action remain unresolved. Obtain those inputs before planting; the [Hattori planning guide](../guides/hattori-shiro-uri-planning.md) is not evidence for this selection. Compare unexpected fruit appearance with the lot label and maintainer's description before saving seed; appearance alone cannot certify identity. Record the maintainer's answer and any unresolved mismatch. For already harvested whole fruit, use the [quality-selection and refrigerated-holding task](../procedures/hold-tamatsukuri-shiro-uri.md). [Evidence scope](../sources/shiro-uri-research.md).

[^osaka-shiro-uri]: [Osaka Prefecture — なにわの伝統野菜 (2026-06-26)](https://www.pref.osaka.lg.jp/o120090/nosei/naniwanonousanbutu/dentou.html).

[^tamatsukuri-shrine]: [Tamatsukuri Inari Shrine — 玉造黒門越（白）瓜](https://www.inari.or.jp/kuromon).
