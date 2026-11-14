---
type: Procedure
title: Train first-year Masui Dauphine fig arms
description: Select and guide two young framework candidates in the Saitama horizontal-arm system.
status: draft
sources:
- id: ja-fig-first
  title: JA Saitama Chuo — いちじくの栽培について (2010)
  resource: https://www.ja-sc.or.jp/garden/ichijikusaibai/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: select
    kind: recommendation
    statement: Retain two similarly vigorous arm candidates and remove competing shoots.
    applicability:
      conditions: JA Saitama Chuo, Hiki/Kawajima outdoor Masui Dauphine ichimonji training; first year
        after planting.
    evidence:
    - source_id: ja-fig-first
      relation: supports
      locator: 3 枝管理; Figure 2
    quantity:
      property: arm_candidate_count
      unit: shoot/plant
      value: 2
      basis: First-year framework candidates, not annual fruiting-shoot count.
  - id: shape
    kind: recommendation
    statement: Allow about 20 cm of horizontal growth before guiding each candidate upward at approximately
      45 degrees.
    applicability:
      conditions: JA Saitama Chuo, Hiki/Kawajima outdoor Masui Dauphine ichimonji training; first year
        after planting.
    evidence:
    - source_id: ja-fig-first
      relation: supports
      locator: 3 枝管理; Figure 2
    quantity:
      property: initial_horizontal_extension
      unit: cm
      value: 20
      basis: Approximate first-year horizontal section; 45-degree upward angle also retained in statement.
  - id: extend
    kind: recommendation
    statement: Tie candidates to supports as they lengthen; do not pinch their tips.
    applicability:
      conditions: JA Saitama Chuo, Hiki/Kawajima outdoor Masui Dauphine ichimonji training; first year
        after planting.
    evidence:
    - source_id: ja-fig-first
      relation: supports
      locator: 3 枝管理; Figure 2
  - id: remove-fruit
    kind: recommendation
    statement: Remove first-year fruit and side shoots, retaining the candidate arms and their leaves.
    applicability:
      conditions: JA Saitama Chuo, Hiki/Kawajima outdoor Masui Dauphine ichimonji training; first year
        after planting.
    evidence:
    - source_id: ja-fig-first
      relation: supports
      locator: 3 枝管理; Figure 2
  relations:
  - predicate: applies_to
    target: /crops/fig.md
  - predicate: applies_to
    target: /cultivars/masui-dauphine-fig.md
---

# Train first-year Masui Dauphine fig arms

## Scope and prerequisites

For an already planted and headed [Masui Dauphine fig](../cultivars/masui-dauphine-fig.md), with new shoots available for selection. [Fig crop hub](../crops/fig.md). Initial planting depth, heading and wound treatment are outside this task. Confirm the nursery plant and planned training form before cutting.

Have a stable support for each candidate and soft ties. The regional article places selection in mid-May and guiding in late May to early June; these are Saitama calendar cues, not a global schedule. Its support example uses two approximately 2 m stakes per plant; support anchoring and loading require a site-specific decision.[^ja-fig-first]

## Select and guide

<a id="select"></a>
Retain two similarly vigorous arm candidates and remove competing shoots.[^ja-fig-first]

<a id="shape"></a>
Allow about 20 cm of horizontal growth before guiding each candidate upward at approximately 45 degrees.[^ja-fig-first]

<a id="extend"></a>
Tie candidates to supports as they lengthen; do not pinch their tips.[^ja-fig-first]

<a id="remove-fruit"></a>
Remove first-year fruit and side shoots, retaining the candidate arms and their leaves.[^ja-fig-first]

Editorial execution: mark the two selected candidates before removing competitors. Follow the direction shown by each support without forcing stiff wood. Check ties during subsequent growth and loosen any that begin to constrict. If only one suitable candidate remains, do not improvise a replacement cut from this task; obtain a local formative-training assessment.

## Follow-up and limits

Record the retained candidates, branch geometry and any injury. Reinspect lateral regrowth and fruit, and maintain the intended two-arm structure. This task ends with growing candidates, not mature fruiting arms. Arrange locally appropriate winter protection before cold weather; protection effectiveness and minimum safe temperature are unresolved here. Resume with [second-year lowering](lower-young-masui-dauphine-fig-arms.md).

The instruction to retain growing tips belongs to the young framework stage. Do not substitute the [mature fruiting-shoot tipping task](train-masui-dauphine-fig-shoots.md). [Source inspection and exclusions](../sources/fig-young-training-research.md). No field outcome is claimed.


[^ja-fig-first]: [JA Saitama Chuo — いちじくの栽培について (2010)](https://www.ja-sc.or.jp/garden/ichijikusaibai/).
