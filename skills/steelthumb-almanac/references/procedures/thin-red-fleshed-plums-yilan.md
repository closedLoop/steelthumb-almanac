---
type: Procedure
title: 'Thin red-fleshed plums: Yilan branch'
description: Purpose-specific fruit-load adjustment for the local 紅肉李 material.
status: draft
sources:
- id: yilan-thin
  title: '劉彥彤 and 李建瑩 — 紅肉李的栽培與利用: 整枝修剪與疏果, ministry knowledge portal, 22 November 2016'
  resource: https://kmweb.moa.gov.tw/knowledgebase.php?func=2&id=320486&type=12821
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: Thin between the second physiological fruit drop and pit hardening.
    applicability:
      conditions: Taiwan ministry-hosted author guidance for red-fleshed plum (紅肉李) in Yingshi and Leshui,
        Datong Township, Yilan; not every red-fleshed cultivar.
    evidence:
    - source_id: yilan-thin
      relation: supports
      locator: Final paragraph — 疏花、疏果
  - id: remove
    kind: recommendation
    statement: Remove crowded, small, malformed and pest- or disease-damaged fruit; for large quality
      fruit, make a second pass to correct uneven size and overcropping.
    applicability:
      conditions: Taiwan ministry-hosted author guidance for red-fleshed plum (紅肉李) in Yingshi and Leshui,
        Datong Township, Yilan; not every red-fleshed cultivar.
    evidence:
    - source_id: yilan-thin
      relation: supports
      locator: Final paragraph — removal priorities and second thinning
  - id: load
    kind: recommendation
    statement: For large red-fleshed plums, retain one fruit per short fruiting spur, with retained spurs
      about 10–15 cm apart.
    applicability:
      conditions: Taiwan ministry-hosted author guidance for red-fleshed plum (紅肉李) in Yingshi and Leshui,
        Datong Township, Yilan; not every red-fleshed cultivar. Spacing describes retained short fruiting
        spurs, not tree spacing.
    evidence:
    - source_id: yilan-thin
      relation: supports
      locator: Final paragraph — 生產大果的紅肉李
    quantity:
      property: retained_spur_spacing
      unit: cm
      min: 10
      max: 15
      basis: Approximate spacing between retained fruiting spurs; one fruit per spur accompanies the setting.
  relations:
  - predicate: applies_to
    target: /crops/japanese-plum.md
---

# Thin red-fleshed plums: Yilan branch

## Before starting

Use locally identified 紅肉李 planting material matching the Yilan source context; flesh color alone is not identification. The [Japanese plum hub](../crops/japanese-plum.md) groups this regional branch without declaring it equivalent to Shiro, Soldam or African Rose. Confirm nursery identity and intended large fresh-fruit versus small/processing-fruit purpose.

Identify short fruiting spurs and the local second-drop/pit-hardening stages with an advisor before intervening. Work on reachable bearing trees; do not apply this retained load to newly planted trees awaiting framework development. Obtain a demonstrated removal technique if detachment risks tearing the fruiting wood.

<a id="stage"></a>
Thin between the second physiological fruit drop and pit hardening.[^yilan-thin]

<a id="remove"></a>
Remove crowded, small, malformed and pest- or disease-damaged fruit; for large quality fruit, make a second pass to correct uneven size and overcropping.[^yilan-thin]

<a id="load"></a>
For large red-fleshed plums, retain one fruit per short fruiting spur, with retained spurs about 10–15 cm apart.[^yilan-thin]

Editorial sequence: assess natural drop and crowding first, select retained fruit before removal, and work through each reachable cluster while supporting its shoot. Stop if removal damages bark or buds. Reassess remaining load after the first pass before a second pass for the large-fruit objective. Do not mix this retained-spur layout with the [California fruit-to-fruit spacing](thin-japanese-plums-california.md).

## Follow-up

Record material, fruit stage, intended use, thinning date and retained pattern. Revisit branch strain, fruit damage and continued drop. Compare eventual fruit size and quality as observations, not guaranteed benefits. If drop continues without crowding, use the [care investigation](../guides/japanese-plum-care.md) and obtain local diagnosis.

Detailed spur-pruning technique, numeric final crop load per tree and application outside the source locality remain unresolved. Preservation recipes, wound chemicals and a complete annual pruning schedule are outside this task. [Source inspection](../sources/japanese-plum-yilan-research.md).


[^yilan-thin]: [劉彥彤 and 李建瑩 — 紅肉李的栽培與利用: 整枝修剪與疏果, ministry knowledge portal, 22 November 2016](https://kmweb.moa.gov.tw/knowledgebase.php?func=2&id=320486&type=12821).
