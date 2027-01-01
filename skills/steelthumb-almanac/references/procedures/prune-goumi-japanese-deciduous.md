---
type: Procedure
title: Prune deciduous goumi using the Japanese branch-selection method
description: Leafless-season selection that retains bud-bearing wood, distinct from evergreen hedge pruning.
status: draft
sources:
- id: kincho-gumi-ground
  title: KINCHO Engei, supervised by Yuji Kurashige — グミの仲間【地植え】の育て方; undated Japanese ground-growing
    guidance
  resource: https://www.kincho-engei.co.jp/cultivation/detail/5234/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: timing
    kind: recommendation
    statement: KINCHO places pruning of deciduous gumi in the leafless period.
    applicability:
      conditions: Japanese ground-growing guidance for deciduous gumi, including listed Bikkuri-gumi;
        excludes evergreen hedge forms.
    evidence:
    - source_id: kincho-gumi-ground
      relation: supports
      locator: 栽培管理 → 剪定, deciduous paragraph
  - id: buds
    kind: recommendation
    statement: Retain branches bearing buds when selecting cuts in this deciduous method.
    applicability:
      conditions: KINCHO deciduous gumi method; bud identification must be established on the actual plant.
    evidence:
    - source_id: kincho-gumi-ground
      relation: supports
      locator: 栽培管理 → 剪定, 蕾のついた枝を残して
  - id: remove
    kind: recommendation
    statement: Remove excessively vigorous shoots, dead branches and overlapping branches.
    applicability:
      conditions: KINCHO deciduous gumi method; no numerical removal fraction, branch diameter or cut
        length specified.
    evidence:
    - source_id: kincho-gumi-ground
      relation: supports
      locator: 栽培管理 → 剪定, 徒長枝、枯れ枝や重なった枝
  relations:
  - predicate: applies_to
    target: /crops/goumi.md
---

# Prune deciduous goumi using the Japanese branch-selection method

This is KINCHO’s deciduous ground-growing branch of its gumi guidance, applicable to a labeled [goumi](../crops/goumi.md), including the listed [Bikkuri-gumi selection](../cultivars/goumi-bikkuri-gumi.md). It is not the page’s evergreen hedge method or a measured fruit-yield trial. Confirm that the plant and training purpose match before cutting.

Have suitable pruning tools and identify live, dead, bud-bearing and overlapping growth on the actual shrub. If those distinctions or the cut positions are uncertain, obtain a nursery demonstration before proceeding. The source does not supply tool-specific technique or a maximum proportion to remove.

## Select and make cuts

<a id="timing"></a>KINCHO places pruning of deciduous gumi in the leafless period.[^kincho-gumi-ground]

<a id="buds"></a>Retain branches bearing buds when selecting cuts in this deciduous method.[^kincho-gumi-ground]

<a id="remove"></a>Remove excessively vigorous shoots, dead branches and overlapping branches.[^kincho-gumi-ground]

Work from a marked branch-selection plan so that retained bud-bearing wood remains visible. This is an editorial execution aid, not an additional pruning intensity. Do not convert “overlapping” into a blanket instruction to shorten every shoot. If a candidate branch fits both a retained and a removal category, the source supplies no priority rule; seek plant-specific guidance rather than inventing one.

## Inspect and follow up

Record which branches were removed and why, together with the date and the plant’s leaf/bud stage. Inspect for accidental loss of marked retained branches. If damage or unexplained dieback is present, pause further shaping and seek diagnosis; this method does not establish a disease treatment. Observe subsequent growth, flowering and fruit set separately. No supplied before/after result establishes that this pruning improves yield.

Choose this method or another appropriately scoped approach in [ground planning](../guides/goumi-ground-planning.md), rather than adding all sources’ cuts together. Evergreen hedge shearing, variegated reversions, nursery establishment trimming and rejuvenation remain outside this task. [Source comparison and unresolved inputs](../sources/goumi-japanese-research.md).

[^kincho-gumi-ground]: [KINCHO Engei, supervised by Yuji Kurashige — グミの仲間【地植え】の育て方; undated Japanese ground-growing guidance](https://www.kincho-engei.co.jp/cultivation/detail/5234/).
