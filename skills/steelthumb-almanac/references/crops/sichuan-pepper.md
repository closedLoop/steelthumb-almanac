---
type: Crop
title: Sichuan pepper
description: Chinese huajiao with separate red Dahongpao and green-selection branches.
status: draft
sources:
- id: zafu-germplasm
  title: Li et al. (2019) — Development of chloroplast SSR markers of Zanthoxylum bungeanum and their
    generality for interspecies and intraspecies
  resource: https://zlxb.zafu.edu.cn/article/zjnldxxb/2019/6/1241
- id: guizhou-summary
  title: Hunan Forestry — Guizhou cultivation guidance, 2020
  resource: https://lyj.hunan.gov.cn/lyj/xxgk_71167/gzdt/gndt/202005/t20200512_12097410.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: red-identity
    kind: descriptive
    statement: The studied Fengxian and Hanyuan Dahongpao accessions are Zanthoxylum bungeanum.
    applicability:
      conditions: Identity of the study accessions; nursery plants still need provenance.
    evidence:
    - source_id: zafu-germplasm
      relation: supports
      locator: Table 1 — Origin of 16 germplasms
  - id: green-identity
    kind: descriptive
    statement: The studied Chongqing Jiuyeqing accession is Zanthoxylum armatum.
    applicability:
      conditions: A green-pepper selection, distinct from the Dahongpao accessions.
    evidence:
    - source_id: zafu-germplasm
      relation: supports
      locator: Table 1 — Chongqingjiuyeqing
  - id: product
    kind: descriptive
    statement: The Guizhou guidance distinguishes red and green pepper types and uses dried fruit peel
      as the spice product.
    applicability:
      conditions: Identified culinary huajiao; not all Zanthoxylum species.
    evidence:
    - source_id: guizhou-summary
      relation: supports
      locator: 花椒栽培管理技术 — types; harvest and storage
---

# Sichuan pepper

<a id="red-identity"></a>
The studied Fengxian and Hanyuan Dahongpao accessions are Zanthoxylum bungeanum.[^zafu-germplasm]

<a id="green-identity"></a>
The studied Chongqing Jiuyeqing accession is Zanthoxylum armatum.[^zafu-germplasm]

<a id="product"></a>
The Guizhou guidance distinguishes red and green pepper types and uses dried fruit peel as the spice product.[^guizhou-summary]

Keep the botanical name, original Chinese selection name, nursery origin and propagation method. A red or green trade label alone is insufficient to assign a species. [Japanese sansho](sansho.md) has its own crop profile. Neither its harvest calendar nor its pollen ratio is automatically applicable here.

## Quick reference

| Decision | Guidance |
| --- | --- |
| Named red material | [Fengxian Dahongpao](../cultivars/fengxian-dahongpao.md) |
| Initial growing route | [Dahongpao field establishment](../procedures/establish-dahongpao-sichuan-pepper.md), Guizhou guidance |
| Site | [Sunny sandy loam](../procedures/establish-dahongpao-sichuan-pepper.md#site) with drainage |
| Field density | [45–85 trees per mu](../procedures/establish-dahongpao-sichuan-pepper.md#density); local layout decision required |
| Planting window | [Rainy-season or irrigated spring/autumn branches](../procedures/establish-dahongpao-sichuan-pepper.md#timing) |
| Red harvest | [Red peel and raised oil glands](../procedures/harvest-red-sichuan-pepper.md#stage), selected Baoji branch |
| Green harvest | Selection-specific; do not wait for red color |
| Containers / protected | Root volume, productive environment and yield unresolved |

[Source review](../sources/sichuan-pepper-research.md). Complete green-selection protocols, pollination/reproductive biology, regional culinary preparations, measured drying and storage, hydroponics, aquaponics and aeroponics remain research tasks. A Chinese regional field route is not global crop coverage.


[^zafu-germplasm]: [Li et al. (2019) — Development of chloroplast SSR markers of Zanthoxylum bungeanum and their generality for interspecies and intraspecies](https://zlxb.zafu.edu.cn/article/zjnldxxb/2019/6/1241).
[^guizhou-summary]: [Hunan Forestry — Guizhou cultivation guidance, 2020](https://lyj.hunan.gov.cn/lyj/xxgk_71167/gzdt/gndt/202005/t20200512_12097410.html).
