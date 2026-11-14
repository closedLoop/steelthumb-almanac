---
type: Procedure
title: Harvest cultivated paddy straw mushrooms
description: Stage-based picking from an established, identified cultivated crop.
status: draft
sources:
- id: nrcm-paddy2007
  title: O. P. Ahlawat and R. P. Tewari — Cultivation Technology of Paddy Straw Mushroom, NRCM (ICAR),
    2007
  resource: https://dmrsolan.res.in/Bull_PSM.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: Harvest at the button or egg stage, before the volva breaks or just after it ruptures.
    applicability:
      conditions: Cultivated Volvariella volvacea; labeled spawn, not identification of wild fruit bodies.
    evidence:
    - source_id: nrcm-paddy2007
      relation: supports
      locator: Printed p. 27, Harvesting, first paragraph
  - id: frequency
    kind: recommendation
    statement: The bulletin advises harvesting two or three times daily to catch the rapidly developing
      crop at the intended stage.
    applicability:
      conditions: Cultivated Volvariella volvacea; labeled spawn, not identification of wild fruit bodies.
    evidence:
    - source_id: nrcm-paddy2007
      relation: supports
      locator: Printed p. 27, Harvesting, first paragraph
    quantity:
      property: harvest_frequency
      unit: time/day
      min: 2
      max: 3
      basis: Warm growing crop; inspect stage rather than guarantee a fixed maturation interval.
  - id: pick
    kind: recommendation
    statement: Gently lift, rock slightly left or right, then twist the mushroom free; avoid cutting off
      the stalk and leaving its base in the bed.
    applicability:
      conditions: Cultivated Volvariella volvacea; labeled spawn, not identification of wild fruit bodies.
    evidence:
    - source_id: nrcm-paddy2007
      relation: supports
      locator: Printed p. 27, Harvesting, second paragraph
  relations:
  - predicate: applies_to
    target: /crops/paddy-straw-mushroom.md
---

# Harvest cultivated paddy straw mushrooms

Begin with an established, labeled [Volvariella volvacea crop](../crops/paddy-straw-mushroom.md) managed under its selected cultivation method. This procedure does not identify unknown mushrooms appearing in straw. Resolve crop contamination or uncertain identity before including fruit bodies in a food harvest.

## Inspect and pick

<a id="stage"></a>
Harvest at the button or egg stage, before the volva breaks or just after it ruptures.[^nrcm-paddy2007]

<a id="frequency"></a>
The bulletin advises harvesting two or three times daily to catch the rapidly developing crop at the intended stage.[^nrcm-paddy2007]

<a id="pick"></a>
Gently lift, rock slightly left or right, then twist the mushroom free; avoid cutting off the stalk and leaving its base in the bed.[^nrcm-paddy2007]

Editorial follow-up: record harvest date, developmental stage and batch; check that the picked base separates cleanly and that adjacent developing mushrooms remain undisturbed. Return for later ready mushrooms according to observed development. Record failures or abnormal growth separately rather than counting all harvested material as usable food.

Have a suitable food-handling plan ready before picking. Cooking, storage temperature/time, drying and canning are outside this task; the historical bulletin's preservation discussion has not been adopted as a modern food-safety procedure. [Indoor planning](../guides/paddy-straw-mushroom-indoor-planning.md) retains moisture/air-management gaps. [Source notes](../sources/paddy-straw-mushroom-research.md).


[^nrcm-paddy2007]: [O. P. Ahlawat and R. P. Tewari — Cultivation Technology of Paddy Straw Mushroom, NRCM (ICAR), 2007](https://dmrsolan.res.in/Bull_PSM.pdf).
