---
type: Procedure
title: Dig and handle long-form nagaimo at harvest
description: JA Saitama Chuo long-form nagaimo harvest guidance in Japanese garden soil; not all yam shape
  groups or climates.
status: draft
sources:
- id: ja-saitama-yam
  title: JA Saitama Chuo / Toshitaka Itagi — ナガイモの上手な掘り方、蓄え方
  resource: https://www.ja-sc.or.jp/consult/nagaimo-howto/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: recommendation
    statement: Harvest when leaves have yellowed fully and the whole plant is beginning to die back.
    applicability:
      conditions: JA Saitama Chuo long-form nagaimo harvest guidance in Japanese garden soil; not all
        yam shape groups or climates.
    evidence:
    - source_id: ja-saitama-yam
      relation: supports
      locator: (1) 掘り取り適期
  - id: weather
    kind: recommendation
    statement: Choose a run of fine weather rather than digging excessively wet soil after rain.
    applicability:
      conditions: JA Saitama Chuo long-form nagaimo harvest guidance in Japanese garden soil; not all
        yam shape groups or climates.
    evidence:
    - source_id: ja-saitama-yam
      relation: supports
      locator: (2) 掘り取る日
  - id: cut
    kind: recommendation
    statement: Cut vines 5–6 cm above the tuber neck and clear the foliage.
    applicability:
      conditions: JA Saitama Chuo long-form nagaimo harvest guidance in Japanese garden soil; not all
        yam shape groups or climates.
    evidence:
    - source_id: ja-saitama-yam
      relation: supports
      locator: (3) 掘り取り作業の手順
    quantity:
      property: vine_cut_height
      unit: cm
      min: 5
      max: 6
      basis: Above tuber neck before excavation; not planting depth.
  - id: dig
    kind: recommendation
    statement: Start about 30 cm from the plant with an upright spade; excavate gradually below the tuber
      tip before lifting carefully.
    applicability:
      conditions: JA Saitama Chuo long-form nagaimo harvest guidance in Japanese garden soil; not all
        yam shape groups or climates.
    evidence:
    - source_id: ja-saitama-yam
      relation: supports
      locator: (3) 掘り取り作業の手順
    quantity:
      property: initial_excavation_offset
      unit: cm
      value: 30
      basis: Approximate distance from plant, not trench depth.
  - id: cover
    kind: recommendation
    statement: Keep lifted tubers covered against direct sun and strong wind while removing them from
      the field.
    applicability:
      conditions: JA Saitama Chuo long-form nagaimo harvest guidance in Japanese garden soil; not all
        yam shape groups or climates.
    evidence:
    - source_id: ja-saitama-yam
      relation: supports
      locator: (4) 掘り取り後の扱い方
  relations:
  - predicate: applies_to
    target: /crops/chinese-yam.md
---

# Dig and handle long-form nagaimo at harvest


## Purpose and preparation

For identified, permitted long-form nagaimo grown under the [planting route](plant-care-nagaimo-japan.md). Have a spade, cutting tool, collection surface and cover. Identify the planting position and allow working room. This is a physical lifting task, not a storage or food-safety protocol.

<a id="ready"></a>
Harvest when leaves have yellowed fully and the whole plant is beginning to die back.[^ja-saitama-yam]

<a id="weather"></a>
Choose a run of fine weather rather than digging excessively wet soil after rain.[^ja-saitama-yam]

<a id="cut"></a>
Cut vines 5–6 cm above the tuber neck and clear the foliage.[^ja-saitama-yam]

<a id="dig"></a>
Start about 30 cm from the plant with an upright spade; excavate gradually below the tuber tip before lifting carefully.[^ja-saitama-yam]

<a id="cover"></a>
Keep lifted tubers covered against direct sun and strong wind while removing them from the field.[^ja-saitama-yam]

## Check and follow up

Editorial record: note foliage stage, soil condition, cultivar, digging damage and whether the tuber tip was exposed before lifting. If repeated breakage occurs, review excavation access and technique before digging the next plant. Separate damaged material for assessment; these instructions do not establish a safe storage duration or make rotten tubers edible.

The source's readiness cue differs from Takii's later fully dried stem sequence. Follow this named route without treating both cues as identical or assigning one global maturity date. Ground overwintering needs local evidence; no frost-survival assurance is transferred here. Retain loose bulbils and tuber pieces and consult locally applicable disposal guidance, as described by the [crop's spread warning](../crops/chinese-yam.md#spread).

[Inspected sources](../sources/chinese-yam-research.md).


[^ja-saitama-yam]: [JA Saitama Chuo / Toshitaka Itagi — ナガイモの上手な掘り方、蓄え方](https://www.ja-sc.or.jp/consult/nagaimo-howto/).
