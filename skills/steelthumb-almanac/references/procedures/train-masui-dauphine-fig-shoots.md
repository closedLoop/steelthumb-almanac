---
type: Procedure
title: Select and train Masui Dauphine fig fruiting shoots
description: Seasonal shoot selection on existing mature horizontal arms, with diagram-checked spacing
  and tipping.
status: draft
sources:
- id: ja-saitama-fig
  title: JA Saitama Chuo — いちじくの栽培（植付け4年目以降）（桝井ドーフィンの一文字仕立て）, 2013 archive
  resource: https://www.ja-sc.or.jp/garden/ichijiku_yonenme/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: Select replacement fruiting shoots when new growth has three to four leaves.
    applicability:
      conditions: 'JA Saitama Chuo: Masui Dauphine figs in established ichimonji horizontal-arm training,
        fourth year onward; regional outdoor guidance.'
    evidence:
    - source_id: ja-saitama-fig
      relation: supports
      locator: 3. 芽かき — point (1)
    quantity:
      property: shoot_selection_stage
      unit: leaf/shoot
      min: 3
      max: 4
      basis: New shoots from previously pruned fruiting branches on established arms.
  - id: spacing
    kind: recommendation
    statement: Retain one shoot per approximately 40 cm on each side of the horizontal arm.
    applicability:
      conditions: 'JA Saitama Chuo: Masui Dauphine figs in established ichimonji horizontal-arm training,
        fourth year onward; regional outdoor guidance.'
    evidence:
    - source_id: ja-saitama-fig
      relation: supports
      locator: 3. 芽かき; Figure 2-1
    quantity:
      property: shoot_spacing_per_side
      unit: cm
      value: 40
      basis: Approximate along-arm spacing on each side, not plant spacing.
  - id: direction
    kind: recommendation
    statement: Prefer lateral or slightly downward buds and remove unwanted upward growth.
    applicability:
      conditions: 'JA Saitama Chuo: Masui Dauphine figs in established ichimonji horizontal-arm training,
        fourth year onward; regional outdoor guidance.'
    evidence:
    - source_id: ja-saitama-fig
      relation: supports
      locator: 3. 芽かき; Figure 2-2 and Photo 2
  - id: revisit
    kind: recommendation
    statement: Repeat shoot selection over two to three passes as later buds grow.
    applicability:
      conditions: 'JA Saitama Chuo: Masui Dauphine figs in established ichimonji horizontal-arm training,
        fourth year onward; regional outdoor guidance.'
    evidence:
    - source_id: ja-saitama-fig
      relation: supports
      locator: 3. 芽かき — point (4)
    quantity:
      property: selection_pass_count
      unit: pass
      min: 2
      max: 3
      basis: Regional shoot-selection sequence; no fixed day interval.
  - id: guide
    kind: recommendation
    statement: At eight to ten leaves, let shoots extend sideways 10–15 cm before guiding them upward
      along supports.
    applicability:
      conditions: 'JA Saitama Chuo: Masui Dauphine figs in established ichimonji horizontal-arm training,
        fourth year onward; regional outdoor guidance.'
    evidence:
    - source_id: ja-saitama-fig
      relation: supports
      locator: 4. 枝の管理 — Figure 3
    quantity:
      property: lateral_extension_before_training
      unit: cm
      min: 10
      max: 15
      basis: 'Figure 3: eight-to-ten-leaf stage retained in statement.'
  - id: tip
    kind: recommendation
    statement: Pinch the shoot tip when the fruiting shoot has eighteen to twenty nodes.
    applicability:
      conditions: 'JA Saitama Chuo: Masui Dauphine figs in established ichimonji horizontal-arm training,
        fourth year onward; regional outdoor guidance.'
    evidence:
    - source_id: ja-saitama-fig
      relation: supports
      locator: 4. 枝の管理 — paragraph after training
    quantity:
      property: nodes_before_tipping
      unit: node/shoot
      min: 18
      max: 20
      basis: Established Masui Dauphine ichimonji system; source equates each leaf with one node.
  relations:
  - predicate: applies_to
    target: /crops/fig.md
  - predicate: applies_to
    target: /cultivars/masui-dauphine-fig.md
---

# Select and train Masui Dauphine fig fruiting shoots

Use established [Masui Dauphine](../cultivars/masui-dauphine-fig.md) [fig](../crops/fig.md) plants already formed into the cited horizontal-arm system, with winter pruning completed and serviceable supports. This task starts at new-shoot selection. It does not establish the initial trunk/arms or prescribe winter cuts, wound treatments or support engineering.

<a id="stage"></a>
Select replacement fruiting shoots when new growth has three to four leaves.[^ja-saitama-fig]

<a id="spacing"></a>
Retain one shoot per approximately 40 cm on each side of the horizontal arm.[^ja-saitama-fig]

<a id="direction"></a>
Prefer lateral or slightly downward buds and remove unwanted upward growth.[^ja-saitama-fig]

<a id="revisit"></a>
Repeat shoot selection over two to three passes as later buds grow.[^ja-saitama-fig]

<a id="guide"></a>
At eight to ten leaves, let shoots extend sideways 10–15 cm before guiding them upward along supports.[^ja-saitama-fig]

<a id="tip"></a>
Pinch the shoot tip when the fruiting shoot has eighteen to twenty nodes.[^ja-saitama-fig]

Editorial execution: identify each arm and distinguish its two sides before marking retained shoots. Remove competing buds while small without damaging the selected growth. Guide retained shoots to the existing horizontal support, then upward as they extend; use ties that hold without constricting, and recheck contact and growth. Count nodes on the actual fruiting shoot before removing its soft tip. These tie/inspection details are editorial; no exact tie product or force was tested here.

Record selected positions, developmental stage, training and tipping dates. Reinspect later competing growth and any bends or tie injury. Do not apply the [UK bush five-to-six-leaf pinching routine](prune-fig-container-bush-uk.md) to these shoots: the plant form, regional crop strategy and intended stage differ.

This regional task assumes the established structure is correctly identified. A young plant, container bush, damaged scaffold or unverified cultivar needs a separate plan. Continue with [Japanese care and maturity guidance](../guides/fig-japan-care.md). [Source inspection](../sources/fig-japan-research.md) records prose/diagram agreement and excluded fertilizer directions. No observed efficacy or yield is claimed.


[^ja-saitama-fig]: [JA Saitama Chuo — いちじくの栽培（植付け4年目以降）（桝井ドーフィンの一文字仕立て）, 2013 archive](https://www.ja-sc.or.jp/garden/ichijiku_yonenme/).
