---
type: Procedure
title: Harvest nagaimo from buried pipes
description: Recognize the supplier’s harvest stage and remove tubers from the buried equipment.
status: draft
sources:
- id: plusys-pipe
  title: Plus Y’s — Nagaimo and jinenjo Clever Pipe instructions
  resource: https://plusys.blog/cleverpipe.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: recommendation
    statement: Wait at least 10 days after vines have completely died before harvesting.
    applicability:
      conditions: Plus Y’s nagaimo-specific Clever Pipe branch, inspected 2026-09-28; locally permitted
        Japanese ground cultivation with matching equipment.
    evidence:
    - source_id: plusys-pipe
      relation: supports
      locator: 長芋の栽培方法, STEP5
    quantity:
      property: minimum_post_dieback_wait
      unit: day
      value: 10
      basis: After complete vine dieback in supplier nagaimo route; not days after planting or a universal
        climate rule.
  - id: lift-open
    kind: recommendation
    statement: Carefully excavate the pipe, open it, and remove the tuber.
    applicability:
      conditions: Plus Y’s nagaimo-specific Clever Pipe branch, inspected 2026-09-28; locally permitted
        Japanese ground cultivation with matching equipment.
    evidence:
    - source_id: plusys-pipe
      relation: supports
      locator: 長芋の栽培方法, STEP5
  relations:
  - predicate: applies_to
    target: /crops/chinese-yam.md
---

# Harvest nagaimo from buried pipes


## Scope and preparation

For identified nagaimo in the [matching prepared pipe bed](prepare-nagaimo-pipe-bed.md). Retain its location map, stock identity and date of full vine dieback. Have digging tools and a stable surface for the opened pipe. Check the [crop’s regional restrictions and spread pathways](../crops/chinese-yam.md) before moving material.

<a id="ready"></a>
Wait at least 10 days after vines have completely died before harvesting.[^plusys-pipe]

<a id="lift-open"></a>
Carefully excavate the pipe, open it, and remove the tuber.[^plusys-pipe]

## Inspect and follow up

Editorial handling sequence: locate the pipe from the retained map, expose it sufficiently to release it from surrounding soil, and follow the actual model’s opening instructions. Avoid treating an unfamiliar closure as interchangeable with another pipe design. Once exposed, record whether the tuber entered the receiver, where it formed, and any damage visible before versus after removal.

Distinguish a tuber that missed the receiver from one that entered but became misshapen, and from a straight tuber broken while lifting. Compare each observation with the planting alignment and equipment record. The [reported grower failure](../guides/nagaimo-pipe-decisions.md#outcome) does not establish the cause of this harvest’s shape.

Keep loose propagules accounted for and obtain locally applicable disposal guidance. This task supplies no storage duration, food-safety assessment or assurance that ground overwintering is suitable in another climate. Premature vine death from injury or disease should not be assumed equivalent to ordinary seasonal maturity; obtain local diagnosis if decline was unexpected.

[Source review](../sources/chinese-yam-research.md) · [Planting task](plant-nagaimo-pipe-bed.md).


[^plusys-pipe]: [Plus Y’s — Nagaimo and jinenjo Clever Pipe instructions](https://plusys.blog/cleverpipe.html).
