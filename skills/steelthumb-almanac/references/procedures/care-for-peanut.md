---
type: Procedure
title: Care for peanut and investigate poor pod filling
description: Peg access, root-zone conditions and cultivar-specific empty-pod checks.
status: draft
sources:
- id: nc-peanut
  title: NC State Extension Plant Toolbox — Arachis hypogaea, undated
  resource: https://plants.ces.ncsu.edu/plants/arachis-hypogaea/
- id: ja-peanut
  title: JA Aichi-Bitou — ラッカセイ (Peanut), undated
  resource: https://kateisaien-jaab.jp/cultivation/peanut/
- id: chiba-neo
  title: 青柳伸之介, Chiba agricultural research centre — おおまさりネオ features and cultivation; January
    2024 update
  resource: https://www.pref.chiba.lg.jp/ninaite/network/field-r3/hata-2021-2.html
- id: usu-peanut
  title: Taun Beddes and Dan Drost — Peanuts in the Garden, USU Extension, May 2020
  resource: https://extension.usu.edu/yardandgarden/research/peanuts-in-the-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Grow peanut in full sun and light, well-drained soil.
    applicability:
      conditions: Soil-grown peanut; no pot size established.
    evidence:
    - source_id: nc-peanut
      relation: supports
      locator: Description, cultivation paragraph
  - id: plastic
    kind: recommendation
    statement: JA Aichi-Bitou removes plastic mulch when flowering begins.
    applicability:
      conditions: Japanese mulched-bed route; not loose organic mulch.
    evidence:
    - source_id: ja-peanut
      relation: supports
      locator: 定植, point beneath illustration
  - id: neo-moisture
    kind: recommendation
    statement: Chiba links dry soil with empty pods in Oomasari Neo and calls for moisture attention from
      20 days after flowering.
    applicability:
      conditions: Chiba Neo boiled-peanut production; source irrigation amount not transferred globally.
    evidence:
    - source_id: chiba-neo
      relation: supports
      locator: Section 2(4), irrigation
    quantity:
      property: irrigation_attention_start
      unit: day
      value: 20
      basis: After flowering period, not after sowing.
  - id: utah-moisture
    kind: recommendation
    statement: USU recommends keeping soil moisture uniform.
    applicability:
      conditions: Utah soil-grown route; no universal volume adopted.
    evidence:
    - source_id: usu-peanut
      relation: supports
      locator: Irrigation
  relations:
  - predicate: applies_to
    target: /crops/peanut.md
---

# Care for peanut and investigate poor pod filling

<a id="site"></a>
Grow peanut in full sun and light, well-drained soil.[^nc-peanut]

<a id="plastic"></a>
JA Aichi-Bitou removes plastic mulch when flowering begins.[^ja-peanut]

<a id="neo-moisture"></a>
Chiba links dry soil with empty pods in Oomasari Neo and calls for moisture attention from 20 days after flowering.[^chiba-neo]

<a id="utah-moisture"></a>
USU recommends keeping soil moisture uniform.[^usu-peanut]

Editorial routine: record flowering date, rainfall, watering and soil moisture; check whether pegs can enter the bed and whether plastic still obstructs the surface. The supported mulch-removal action applies at the stated stage. Do not disturb already embedded pegs while investigating the surface.

For poor production, distinguish pegs that never reached soil from formed pods that contain little or no kernel. For Neo, compare the latter with the recorded moisture history in the named post-flowering period. Dryness is one candidate, not a diagnosis proving all empty pods share one cause. Review soil analysis and local cultivar advice before changing nutrient inputs.

Inspect damaged foliage, stems and pods separately; record visible feeding, discoloration and affected patches. Seek local identification for unexplained damage rather than prescribing a pesticide from appearance. Following a care change, record subsequent pod filling at the planned sample harvest; do not claim existing empty pods will recover.

Fertility amounts, inoculant compatibility, measured irrigation and a complete disease differential need local evidence. Hokkaido's additional [earthing-up guidance](../guides/peanut-hokkaido.md) belongs to its regional branch. [Harvest](harvest-peanut.md) · [Crop](../crops/peanut.md).


[^nc-peanut]: [NC State Extension Plant Toolbox — Arachis hypogaea, undated](https://plants.ces.ncsu.edu/plants/arachis-hypogaea/).
[^ja-peanut]: [JA Aichi-Bitou — ラッカセイ (Peanut), undated](https://kateisaien-jaab.jp/cultivation/peanut/).
[^chiba-neo]: [青柳伸之介, Chiba agricultural research centre — おおまさりネオ features and cultivation; January 2024 update](https://www.pref.chiba.lg.jp/ninaite/network/field-r3/hata-2021-2.html).
[^usu-peanut]: [Taun Beddes and Dan Drost — Peanuts in the Garden, USU Extension, May 2020](https://extension.usu.edu/yardandgarden/research/peanuts-in-the-garden).
