---
type: Procedure
title: Renew a young Masui Dauphine fig framework
description: Separate annual fruiting-branch renewal from continuing permanent-arm extension.
status: draft
sources:
- id: ja-fig-second
  title: JA Saitama Chuo — いちじくの栽培について (2011)
  resource: https://www.ja-sc.or.jp/garden/ichijikunosaibai/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fruiting-cut
    kind: recommendation
    statement: Around winter-cover removal, shorten last season’s fruiting branches to approximately two
      basal buds.
    applicability:
      conditions: Hiki/Kawajima, Saitama; outdoor Masui Dauphine ichimonji trees in their second/third
        growing seasons.
    evidence:
    - source_id: ja-fig-second
      relation: supports
      locator: 4 防寒対策及びその後の管理; paragraph starting 前年の結果枝
    quantity:
      property: retained_basal_buds
      unit: bud/fruiting_branch
      value: 2
      basis: Approximate count on previous fruiting branches; excludes permanent arms and their extensions.
  - id: replacement
    kind: recommendation
    statement: Retain one good shoot from each shortened fruiting-branch base as the new fruiting shoot.
    applicability:
      conditions: Hiki/Kawajima, Saitama; outdoor Masui Dauphine ichimonji trees in their second/third
        growing seasons.
    evidence:
    - source_id: ja-fig-second
      relation: supports
      locator: 4 防寒対策及びその後の管理; same paragraph
    quantity:
      property: replacement_fruiting_shoot_count
      unit: shoot/base
      value: 1
      basis: One selected replacement from each retained fruiting-branch base.
  - id: extend-arm
    kind: recommendation
    statement: Remove cold-killed portions of arm extensions, then guide their surviving lengths onto
      the horizontal pipe as additions to the permanent arms.
    applicability:
      conditions: Hiki/Kawajima, Saitama; outdoor Masui Dauphine ichimonji trees in their second/third
        growing seasons.
    evidence:
    - source_id: ja-fig-second
      relation: supports
      locator: 4 防寒対策及びその後の管理; arm-extension sentences
  - id: end-extension
    kind: recommendation
    statement: End arm extension when the allocated framework meets the neighboring tree’s arm.
    applicability:
      conditions: Hiki/Kawajima, Saitama; outdoor Masui Dauphine ichimonji trees in their second/third
        growing seasons.
    evidence:
    - source_id: ja-fig-second
      relation: supports
      locator: 4 防寒対策及びその後の管理; extension endpoint sentence
  relations:
  - predicate: applies_to
    target: /crops/fig.md
  - predicate: applies_to
    target: /cultivars/masui-dauphine-fig.md
---

# Renew a young Masui Dauphine fig framework

## Scope and prerequisites

For a [Masui Dauphine](../cultivars/masui-dauphine-fig.md) [fig](../crops/fig.md) trained through the [young-arm sequence](lower-young-masui-dauphine-fig-arms.md). Identify the trunk, permanent arms, previous fruiting branches and terminal extensions before cutting. This task assumes the tree has survived winter and that cover removal is appropriate locally; it does not prescribe winter protection.

The Saitama advisory places cover removal and fruiting-branch cuts around early March as cold eases, followed by extension lowering in April. These dates are regional context.[^ja-fig-second]

## Two distinct cutting decisions

<a id="fruiting-cut"></a>
Around winter-cover removal, shorten last season’s fruiting branches to approximately two basal buds.[^ja-fig-second]

<a id="replacement"></a>
Retain one good shoot from each shortened fruiting-branch base as the new fruiting shoot.[^ja-fig-second]

<a id="extend-arm"></a>
Remove cold-killed portions of arm extensions, then guide their surviving lengths onto the horizontal pipe as additions to the permanent arms.[^ja-fig-second]

Editorial execution: mark extensions before counting basal buds on ordinary fruiting branches. Do not cut the framework back to the fruiting-branch bud count. If live/dead tissue or branch role is uncertain, defer that cut for a local assessment. Use the [gradual lowering rule](lower-young-masui-dauphine-fig-arms.md#gradual) if an extension cannot be brought down without strain; inspect ties and the trunk junction afterward.

## Finish the framework

<a id="end-extension"></a>
End arm extension when the allocated framework meets the neighboring tree’s arm.[^ja-fig-second]

For an isolated tree or a different row layout, the neighboring-arm cue does not determine a usable length. Establish the allocated space with local training guidance before extending further. The source's approximate arm length is not copied into a universal tree-spacing rule.

Mark which surviving extension has become permanent structure; record the retained buds and later replacement shoot. Recheck competing growth and damaged cuts. Resume [seasonal fruiting-shoot support](support-young-masui-dauphine-fruiting-shoots.md). Once the framework is established, use the [mature shoot-selection task](train-masui-dauphine-fig-shoots.md), retaining the distinction between permanent wood and annually renewed fruiting growth.

Weak or dead bases without a suitable replacement require a recovery plan beyond this source. Support engineering, wound treatments, disease diagnosis and cultivar transfer remain unresolved. [Source notes](../sources/fig-young-training-research.md). This is an advisory task, not an observed outcome.


[^ja-fig-second]: [JA Saitama Chuo — いちじくの栽培について (2011)](https://www.ja-sc.or.jp/garden/ichijikunosaibai/).
