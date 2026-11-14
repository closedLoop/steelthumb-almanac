---
type: Crop
title: Sansho
description: Japanese pepper for young foliage, green fruit and mature fruit peel.
status: draft
sources:
- id: nibn-sansho
  title: NIBN Medicinal Plant Database — Sansho plant record
  resource: https://mpdb.nibn.go.jp/mpdb-bin/view_plant_data.cgi?id=34&lang=ja
- id: ja-sansho
  title: JA Group — Sansho (kinome)
  resource: https://life.ja-group.jp/food/shun/detail?id=66
- id: wakayama-sansho
  title: Wakayama Prefecture — Sansho
  resource: https://www.pref.wakayama.lg.jp/prefg/130100/shokuzai-kaisou/sannsyou.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Sansho is Zanthoxylum piperitum, a deciduous shrub in the Rutaceae family.
    applicability:
      conditions: Identified Japanese culinary sansho, not every Zanthoxylum or pepper-labeled ornamental.
    evidence:
    - source_id: nibn-sansho
      relation: supports
      locator: 植物名; ラテン名; 科名; 形態的特徴
  - id: sex
    kind: descriptive
    statement: The species is described as dioecious, with male and female plants.
    applicability:
      conditions: Confirm sex and fruiting behavior for the actual selection.
    evidence:
    - source_id: nibn-sansho
      relation: supports
      locator: 形態的特徴
  - id: kinome
    kind: descriptive
    statement: Young spring shoots called kinome are used as a garnish.
    applicability:
      conditions: Tender young foliage, not a requirement to wait for fruit.
    evidence:
    - source_id: ja-sansho
      relation: supports
      locator: サンショウ（木の芽） introductory text
  - id: fruit-food
    kind: descriptive
    statement: Immature sansho fruit is used in tsukudani; dried mature fruit peel is ground as a spice.
    applicability:
      conditions: Different harvest and processing endpoints.
    evidence:
    - source_id: wakayama-sansho
      relation: supports
      locator: 食べ方、用途
---

# Sansho

<a id="identity"></a>
Sansho is Zanthoxylum piperitum, a deciduous shrub in the Rutaceae family.[^nibn-sansho]

<a id="sex"></a>
The species is described as dioecious, with male and female plants.[^nibn-sansho]

<a id="kinome"></a>
Young spring shoots called kinome are used as a garnish.[^ja-sansho]

<a id="fruit-food"></a>
Immature sansho fruit is used in tsukudani; dried mature fruit peel is ground as a spice.[^wakayama-sansho]

Buy identified culinary nursery stock and retain selection, sex, rootstock and treatment records. A common name such as Sichuan pepper does not resolve species or edible purpose. The RHS ornamental listing carries a conflicting fruit warning; [source notes](../sources/sansho-research.md) preserve it. Do not use an unidentified ornamental or rootstock sucker for food.

For Chinese red and green huajiao branches, see [Sichuan pepper](sichuan-pepper.md).

## Quick reference

| Decision | Guidance |
| --- | --- |
| Named selection | [Budo sansho](../cultivars/budo-sansho.md), with documented clonal origin |
| Establish | [Dormant nursery-tree planting](../procedures/establish-and-care-for-sansho.md#plant-time) |
| Field spacing | [4 m between positions](../procedures/establish-and-care-for-sansho.md#spacing), Japanese cultivation branch |
| Moisture / shade | [Avoid summer drying](../procedures/establish-and-care-for-sansho.md#dry-summer) |
| Pruning | [Thin crowded branches during dormancy](../procedures/establish-and-care-for-sansho.md#prune); avoid severe cuts |
| Leaf harvest | [Sound green young shoots](../procedures/harvest-sansho-leaves-and-fruit.md#leaves) |
| Fruit harvest | [Separate green fruit and colored fruit for dry peel](../procedures/harvest-sansho-leaves-and-fruit.md#green) |
| Container / protected | Root volume, seasonal environment and productive yield unresolved |

[Care](../procedures/establish-and-care-for-sansho.md) · [Harvest](../procedures/harvest-sansho-leaves-and-fruit.md). This initial Japanese field route does not establish global cold tolerance, a lone-tree fruiting guarantee or shelf-stable processing. Korean culinary/species distinctions, greenhouse forcing, hydroponics, aquaponics and aeroponics remain research tasks.


[^nibn-sansho]: [NIBN Medicinal Plant Database — Sansho plant record](https://mpdb.nibn.go.jp/mpdb-bin/view_plant_data.cgi?id=34&lang=ja).
[^ja-sansho]: [JA Group — Sansho (kinome)](https://life.ja-group.jp/food/shun/detail?id=66).
[^wakayama-sansho]: [Wakayama Prefecture — Sansho](https://www.pref.wakayama.lg.jp/prefg/130100/shokuzai-kaisou/sannsyou.html).
