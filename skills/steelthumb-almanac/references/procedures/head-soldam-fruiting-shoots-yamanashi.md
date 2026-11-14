---
type: Procedure
title: 'Head Soldam long fruiting shoots: Yamanashi branch'
description: A scoped cut-selection task with cultivar and vigor prerequisites.
status: draft
sources:
- id: yamanashi-prune
  title: Fruit Tree Technical Extension Center — スモモの整枝剪定について, JA Fruits Yamanashi, December 2014
  resource: https://www.pref.yamanashi.jp/documents/37076/sumomosentei.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: aim
    kind: recommendation
    statement: Soldam fruiting shoots are headed to encourage new growth nearer the thicker supporting
      wood.
    applicability:
      conditions: Yamanashi Soldam long-fruiting-shoot management, not removal of thick scaffold limbs.
    evidence:
    - source_id: yamanashi-prune
      relation: supports
      locator: Page 1, section 3 — ソルダム item 2
  - id: fraction
    kind: recommendation
    statement: The Soldam diagram shows removing approximately one-third to one-half of a long fruiting
      shoot, retaining the rest.
    applicability:
      conditions: Diagram interpreted with its cultivar paragraph; actual severity must reflect vigor.
    evidence:
    - source_id: yamanashi-prune
      relation: supports
      locator: Page 1, upper diagram under 長果枝の切り返しの目安, aligned with ソルダム
    quantity:
      property: removed_shoot_fraction
      unit: fraction
      min: 0.3333333333333333
      max: 0.5
      basis: Approximate removed proportion of long fruiting-shoot length; not a fraction of total canopy.
  relations:
  - predicate: applies_to
    target: /crops/japanese-plum.md
---

# Head Soldam long fruiting shoots: Yamanashi branch

## Prerequisites

Confirm Soldam identity within [Japanese plum](../crops/japanese-plum.md), and complete the [tree assessment](../guides/japanese-plum-pruning-yamanashi.md#assess). Identify long fruiting shoots and their supporting wood. Obtain locally appropriate pruning timing and a demonstrated bud/cut-placement technique before using this task. It does not prescribe dormant-season timing across climates or establish a new tree's framework.

Use suitable sharp pruning tools and safely reachable shoots. If you cannot distinguish the intended shoot from permanent structure or replacement growth, stop for a local assessment.

<a id="aim"></a>
Soldam fruiting shoots are headed to encourage new growth nearer the thicker supporting wood.[^yamanashi-prune]

<a id="fraction"></a>
The Soldam diagram shows removing approximately one-third to one-half of a long fruiting shoot, retaining the rest.[^yamanashi-prune]

Editorial execution: choose the retained part of the identified shoot within the illustrated range, applying the local bud-placement instruction. Make the heading cut on that shoot, not at the base of its thick supporting limb. The fraction is an approximate guide, not permission to remove a similar share of the whole tree. Stop and reassess if repeated cuts would strip needed replacement or shading growth.

## Follow-up

Record cultivar, tree condition, shoots treated and approximate severity. Review subsequent shoot emergence, vigor and fruiting. If growth remains weak or vigorous nonfruiting shoots dominate, reassess crop load, tree health and cut severity with an advisor rather than repeating cuts automatically. No outcome is guaranteed. Full framework renewal, sanitation and annual pruning remain separate tasks. [Source review](../sources/japanese-plum-pruning-japan-research.md).


[^yamanashi-prune]: [Fruit Tree Technical Extension Center — スモモの整枝剪定について, JA Fruits Yamanashi, December 2014](https://www.pref.yamanashi.jp/documents/37076/sumomosentei.pdf).
