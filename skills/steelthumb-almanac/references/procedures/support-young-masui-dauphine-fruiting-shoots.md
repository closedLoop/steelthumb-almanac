---
type: Procedure
title: Support young Masui Dauphine fruiting shoots
description: Seasonal support and tipping after young horizontal arms have been established.
status: draft
sources:
- id: ja-fig-second
  title: JA Saitama Chuo — いちじくの栽培について (2011)
  resource: https://www.ja-sc.or.jp/garden/ichijikunosaibai/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: lower-support
    kind: recommendation
    statement: Guide fruiting shoots to horizontal supports 40–50 cm above ground.
    applicability:
      conditions: Hiki/Kawajima, Saitama; outdoor Masui Dauphine ichimonji trees in their second/third
        growing seasons.
    evidence:
    - source_id: ja-fig-second
      relation: supports
      locator: 1 枝管理; June paragraph and Figure 4
    quantity:
      property: lower_fruiting_support_height
      unit: cm
      min: 40
      max: 50
      basis: Support height above ground, not shoot length or planting depth.
  - id: upper-support
    kind: recommendation
    statement: As shoots lengthen, secure them again at horizontal supports approximately 160–170 cm above
      ground.
    applicability:
      conditions: Hiki/Kawajima, Saitama; outdoor Masui Dauphine ichimonji trees in their second/third
        growing seasons.
    evidence:
    - source_id: ja-fig-second
      relation: supports
      locator: 1 枝管理; paragraph following Figure 4 reference
    quantity:
      property: upper_fruiting_support_height
      unit: cm
      min: 160
      max: 170
      basis: Second support level above ground; regional trained-tree example.
  - id: tip
    kind: recommendation
    statement: Pinch fruiting shoots at eighteen to twenty nodes in the regional late-July routine.
    applicability:
      conditions: Hiki/Kawajima, Saitama; outdoor Masui Dauphine ichimonji trees in their second/third
        growing seasons.
    evidence:
    - source_id: ja-fig-second
      relation: supports
      locator: 1 枝管理; final paragraph
    quantity:
      property: fruiting_nodes_before_tipping
      unit: node/shoot
      min: 18
      max: 20
      basis: Source counts one leaf as one node; second-year regional fruiting-shoot routine.
  relations:
  - predicate: applies_to
    target: /crops/fig.md
  - predicate: applies_to
    target: /cultivars/masui-dauphine-fig.md
---

# Support young Masui Dauphine fruiting shoots

## Scope and preparation

Continue [second-year arm lowering and shoot selection](lower-young-masui-dauphine-fig-arms.md) for [Masui Dauphine](../cultivars/masui-dauphine-fig.md) [fig](../crops/fig.md). The support frame must already be sound. The inspected diagram shows fruiting shoots guided away from the arm to parallel supports; this page supplies growing guidance, not frame construction or load calculations.

Identify ordinary fruiting shoots separately from terminal arm extensions before work. The source describes the terminal shoot's dual role but does not explicitly resolve whether its general summer tipping rule should be modified while framework length is still needed. **Apply this tipping task only to identified ordinary fruiting shoots; obtain a local plan for terminal extensions.** This restriction is an editorial response to that missing distinction.

## Guide and tip

<a id="lower-support"></a>
Guide fruiting shoots to horizontal supports 40–50 cm above ground.[^ja-fig-second]

<a id="upper-support"></a>
As shoots lengthen, secure them again at horizontal supports approximately 160–170 cm above ground.[^ja-fig-second]

<a id="tip"></a>
Pinch fruiting shoots at eighteen to twenty nodes in the regional late-July routine.[^ja-fig-second]

The lower-support step is placed in June in the Saitama article. Use regional development and the actual shoot's reach; do not force a short shoot to a support. These dates are not a worldwide calendar.[^ja-fig-second]

Editorial execution: guide gently and tie without constriction. Recheck tie contact as stems thicken. Count nodes on the individual selected shoot and remove its soft growing tip at the stated stage. Stop to reassess if a shoot is damaged or its framework role is uncertain. Record support and tipping dates, node counts and any injury; inspect the remaining growth afterward.

[Japanese care and maturity](../guides/fig-japan-care.md) remains separate from training. Resume [framework renewal](renew-young-masui-dauphine-fig-framework.md) after winter only with branch roles identified. [Source inspection](../sources/fig-young-training-research.md). No harvest quantity, ripening guarantee or field efficacy is established.


[^ja-fig-second]: [JA Saitama Chuo — いちじくの栽培について (2011)](https://www.ja-sc.or.jp/garden/ichijikunosaibai/).
