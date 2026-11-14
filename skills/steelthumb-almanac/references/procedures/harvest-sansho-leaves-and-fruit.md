---
type: Procedure
title: Harvest sansho leaves and fruit for distinct uses
description: Stage selection for kinome, green fruit and mature peel.
status: draft
sources:
- id: ja-sansho
  title: JA Group — Sansho (kinome)
  resource: https://life.ja-group.jp/food/shun/detail?id=66
- id: wakayama-sansho
  title: Wakayama Prefecture — Sansho
  resource: https://www.pref.wakayama.lg.jp/prefg/130100/shokuzai-kaisou/sannsyou.html
- id: nibn-culture
  title: NIBN Medicinal Plant Database — Sansho cultivation
  resource: https://mpdb.nibn.go.jp/mpdb-bin/view_cultivation_data.cgi?id=74&lang=ja
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: leaves
    kind: recommendation
    statement: Choose green, unblackened young shoots for kinome.
    applicability:
      conditions: Culinary young foliage from a confirmed plant.
    evidence:
    - source_id: ja-sansho
      relation: supports
      locator: サンショウ（木の芽）; 選び方
  - id: green
    kind: recommendation
    statement: Collect immature green fruit for the fresh sansho cooking endpoint.
    applicability:
      conditions: Do not merge this with mature peel harvest.
    evidence:
    - source_id: wakayama-sansho
      relation: supports
      locator: 特徴; 食べ方、用途
  - id: colored
    kind: recommendation
    statement: For dried-fruit production, the cultivation record harvests when fruit begins to color.
    applicability:
      conditions: Japanese dry-peel route; use development stage rather than exporting its calendar.
    evidence:
    - source_id: nibn-culture
      relation: supports
      locator: 収穫・調製
  - id: peel
    kind: recommendation
    statement: For the ground spice, use aromatic fruit peel and remove the bitter inner seeds.
    applicability:
      conditions: Peel spice, not grinding whole seed-bearing fruit indiscriminately.
    evidence:
    - source_id: ja-sansho
      relation: supports
      locator: サンショウ（木の芽） introductory text
  - id: leaf-storage
    kind: recommendation
    statement: Wrap kinome in damp kitchen paper, place in a storage bag and refrigerate.
    applicability:
      conditions: Short-term handling; the source gives no shelf-life duration.
    evidence:
    - source_id: ja-sansho
      relation: supports
      locator: サンショウ（木の芽）の保存方法
  relations:
  - predicate: applies_to
    target: /crops/sansho.md
---

# Harvest sansho leaves and fruit for distinct uses

Confirm culinary plant and scion identity and review treatment history. Use clean collection vessels and clean scissors; watch for thorns. Choose the product before harvesting so that immature fruit is not confused with material intended for dry peel.

<a id="leaves"></a>
Choose green, unblackened young shoots for kinome.[^ja-sansho]

<a id="green"></a>
Collect immature green fruit for the fresh sansho cooking endpoint.[^wakayama-sansho]

<a id="colored"></a>
For dried-fruit production, the cultivation record harvests when fruit begins to color.[^nibn-culture]

<a id="peel"></a>
For the ground spice, use aromatic fruit peel and remove the bitter inner seeds.[^ja-sansho]

Editorial small-batch handling: select sound growth, support the twig and clip young shoots or fruit clusters without tearing main branches. Pick modestly from vigorous plants and retain ample foliage; an evidence-based maximum harvest fraction is not yet established. Keep damaged and decayed material apart. Label each lot by tree, date and stage.

<a id="leaf-storage"></a>
Wrap kinome in damp kitchen paper, place in a storage bag and refrigerate.[^ja-sansho]

Clean foliage for the intended preparation and use a researched recipe for green fruit. The inspected sources describe tsukudani but do not provide a complete preservation recipe here. For peel, the cultivation page describes drying until fruits open and seeds separate, but does not establish measured final moisture or shelf life. Drying, sieving, packaging and storage need a complete food-processing procedure before declaring shelf stability.

Record fresh and finished dry quantities separately; no yield conversion is inferred. This collection does not provide medicinal dosing, seed-oil extraction or wild-plant identification. [Care](establish-and-care-for-sansho.md) · [Crop](../crops/sansho.md).


[^ja-sansho]: [JA Group — Sansho (kinome)](https://life.ja-group.jp/food/shun/detail?id=66).
[^wakayama-sansho]: [Wakayama Prefecture — Sansho](https://www.pref.wakayama.lg.jp/prefg/130100/shokuzai-kaisou/sannsyou.html).
[^nibn-culture]: [NIBN Medicinal Plant Database — Sansho cultivation](https://mpdb.nibn.go.jp/mpdb-bin/view_cultivation_data.cgi?id=74&lang=ja).
