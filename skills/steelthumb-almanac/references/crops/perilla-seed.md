---
type: Crop
title: Perilla for culinary seed and oil
description: Seed-purpose perilla with Korean guidance and separate Japanese regional evidence.
status: draft
sources:
- id: fao-perilla
  title: FAO — Minor oil crops, Perilla monograph
  resource: https://www.fao.org/4/x5043e/x5043e0a.htm
- id: rda-perilla-seed
  title: RDA / National Institute of Crop Science, Lee Myeong-hui — 우리 고유의 기름작물 들깨 재배기술
  resource: https://www.rda.go.kr/middlePopOpenPopNongsaroDBView.do?no=1402
- id: gifu-egoma
  title: Gifu mountainous agriculture research institute, Nakatsugawa — 東濃地域で栽培されているエゴマ品種系統の特性と最適な作期
  resource: https://www.k-agri.rd.pref.gifu.lg.jp/hukyu/29_hukyu/H29card1.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: FAO identifies oilseed perilla as Perilla frutescens.
    applicability:
      conditions: Broad botanical identity; not a cultivar or variety assignment.
    evidence:
    - source_id: fao-perilla
      relation: supports
      locator: Perilla — Botanical name; Main uses
  - id: purpose
    kind: descriptive
    statement: RDA distinguishes seed/oil selections from leaf selections; roasted ground seed is used
      as seasoning.
    applicability:
      conditions: Korean RDA seed-purpose 들깨 route; local selection, season and lot required. Not leaf
        shiso or every perilla type.
    evidence:
    - source_id: rda-perilla-seed
      relation: supports
      locator: 종실용과 잎들깨용으로 품종을 달리 선택해야
  - id: japanese-lines
    kind: descriptive
    statement: Gifu evaluated distinct 白川栽培種 and 中野方栽培種 egoma lines with different maturity seasons.
    applicability:
      conditions: Tōnō regional research; not an Osaka calendar or a universal cultivar comparison.
    evidence:
    - source_id: gifu-egoma
      relation: supports
      locator: PDF page 1, 成果の内容・特徴 points 1–2
---

# Perilla for culinary seed and oil

<a id="identity"></a>
FAO identifies oilseed perilla as Perilla frutescens.[^fao-perilla]

<a id="purpose"></a>
RDA distinguishes seed/oil selections from leaf selections; roasted ground seed is used as seasoning.[^rda-perilla-seed]

<a id="japanese-lines"></a>
Gifu evaluated distinct 白川栽培種 and 中野方栽培種 egoma lines with different maturity seasons.[^gifu-egoma]

This profile complements [leaf shiso](shiso.md). Confirm the seed lot's intended purpose and local selection rather than assuming leaf colour identifies an oilseed cultivar. The first production route follows Korean 들깨 guidance. Japanese egoma evidence is kept separate; no new botanical variety name is inferred for an unspecified lot.

## Quick reference

| Decision | Owner |
| --- | --- |
| Material | Seed/oil-purpose selection with label and provenance |
| Starting options | [Korean direct sowing or transplant route](../procedures/establish-seed-perilla.md) |
| Layout | [60 cm rows](../procedures/establish-seed-perilla.md#rows), [25 cm stations](../procedures/establish-seed-perilla.md#stations) |
| Direct sowing | [5–6 seeds per hole](../procedures/establish-seed-perilla.md#count); shallow covered placement; branch-specific thinning retained |
| Transplants | [20–30-day nursery stage](../procedures/establish-seed-perilla.md#transplants), one per station in RDA's branch |
| Flowering failure | [Check purpose and nighttime lighting](../procedures/care-for-seed-perilla.md#night-light) |
| Seed harvest | [Yellowing and initial seed release](../procedures/harvest-perilla-seed.md#ready), followed by collection and threshing |
| Food endpoint | Storage moisture, roasting parameters, milling and food-oil processing remain separate inputs |

[Care and investigation](../procedures/care-for-seed-perilla.md) · [Source distinctions](../sources/perilla-seed-research.md).

Ontario's existing profile is mainly a leaf/top-harvest reference and does not complete an Ontario oilseed route. Broader regional production, containers and greenhouse/soilless seed harvest remain incomplete or unassessed. No health, yield or food-oil shelf-life claim is made.


[^fao-perilla]: [FAO — Minor oil crops, Perilla monograph](https://www.fao.org/4/x5043e/x5043e0a.htm).
[^rda-perilla-seed]: [RDA / National Institute of Crop Science, Lee Myeong-hui — 우리 고유의 기름작물 들깨 재배기술](https://www.rda.go.kr/middlePopOpenPopNongsaroDBView.do?no=1402).
[^gifu-egoma]: [Gifu mountainous agriculture research institute, Nakatsugawa — 東濃地域で栽培されているエゴマ品種系統の特性と最適な作期](https://www.k-agri.rd.pref.gifu.lg.jp/hukyu/29_hukyu/H29card1.pdf).
