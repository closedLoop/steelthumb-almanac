---
type: Guide
title: 'Japanese plum pollination: Japanese source context'
description: Directed donor matches and handling prerequisites from a regional advisory.
status: draft
sources:
- id: yamanashi-pollen
  title: Yamanashi Fruit Tree Experiment Station — 人工受粉（スモモ・モモ・オウトウ）
  resource: https://www.pref.yamanashi.jp/documents/37076/h230331jinkoujuhun.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: oishi-soldam
    kind: descriptive
    statement: Yamanashi marks Soldam pollen as compatible with Oishi Wase flowers, and separately marks
      the reverse combination compatible.
    applicability:
      conditions: Regional advisory table, visually inspected; cultivar labels preserved, not a bloom-overlap
        trial.
    evidence:
    - source_id: yamanashi-pollen
      relation: supports
      locator: Page 1, section 5 matrix; rows 大石早生 and ソルダム, columns ソルダム and 大石早生
  - id: kiyo
    kind: descriptive
    statement: Yamanashi marks Hollywood (ハリウッド) pollen as compatible with Kiyo (貴陽) flowers.
    applicability:
      conditions: One affirmative directed table cell; no reverse relation or exclusion of unlisted donors
        inferred.
    evidence:
    - source_id: yamanashi-pollen
      relation: supports
      locator: Page 1, section 5; 貴陽 flower row × ハリウッド pollen column
  - id: weather
    kind: recommendation
    statement: Yamanashi advises artificial pollination on calm days at air temperatures of at least 15°C.
    applicability:
      conditions: Regional plum/peach/cherry guidance; not a universal pollen-germination threshold.
    evidence:
    - source_id: yamanashi-pollen
      relation: supports
      locator: Page 1, section 2 — pollination weather
    quantity:
      property: minimum_air_temperature
      unit: degC
      value: 15
      basis: Advisory weather condition for pollination work, not root-zone temperature.
  - id: shade
    kind: recommendation
    statement: Keep working pollen out of direct sunlight, using shade such as a cardboard box.
    applicability:
      conditions: Yamanashi artificial-pollination handling guidance; no storage lifetime established.
    evidence:
    - source_id: yamanashi-pollen
      relation: supports
      locator: Page 1, section 4 — pollen during pollination work
---

# Japanese plum pollination: Japanese source context

<a id="oishi-soldam"></a>
Yamanashi marks Soldam pollen as compatible with Oishi Wase flowers, and separately marks the reverse combination compatible.[^yamanashi-pollen]

<a id="kiyo"></a>
Yamanashi marks Hollywood (ハリウッド) pollen as compatible with Kiyo (貴陽) flowers.[^yamanashi-pollen]

<a id="weather"></a>
Yamanashi advises artificial pollination on calm days at air temperatures of at least 15°C.[^yamanashi-pollen]

<a id="shade"></a>
Keep working pollen out of direct sunlight, using shade such as a cardboard box.[^yamanashi-pollen]

## Choose material before scheduling work

Start with the [crop identity](../crops/japanese-plum.md). In the cited matrix, rows name the flower recipient and columns the pollen donor. A marked match is not proof that two trees flower together at your site. Blank cells remain unspecified here; they do not become incompatibility claims. The two-way Oishi Wase/Soldam statement above uses two separately marked cells.

Editorial prerequisites: verify both nursery labels, local bloom overlap, pollen viability and the intended pollen-transfer method. Record source and collection/handling history for supplied pollen. The [Honey Beat account](../cultivars/honey-beat-japanese-plum.md) is separate breeder evidence and is absent from this older matrix.

## Observe set without promising it

Record flower stage, weather, donor and treatment; observe initial set and later retention separately. If flowers fail to set, review frost exposure, identity, timing and pollen condition before concluding incompatibility. Consult the local fruit advisor for unexplained failures.

For overlapping donor bloom, use the [direct alternating-flower task](../procedures/hand-pollinate-japanese-plum-alternating-flowers.md), an explicit adaptation of Gunma practice. A separate [room-temperature anther-opening task](../procedures/open-japanese-plum-anthers-room-temperature.md) begins with separated anthers. Complete hand extraction, viability testing and stored-pollen application remain unresolved. Machine settings and pollen extenders in the source are not converted into a home-garden dose. It supplies no nursery spacing, donor-tree ratio or greenhouse pollination guarantee. [Source inspection](../sources/japanese-plum-japan-research.md).


[^yamanashi-pollen]: [Yamanashi Fruit Tree Experiment Station — 人工受粉（スモモ・モモ・オウトウ）](https://www.pref.yamanashi.jp/documents/37076/h230331jinkoujuhun.pdf).
