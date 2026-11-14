---
type: Procedure
title: 'Thin Japanese plums: California branch'
description: Reduce crowded developing fruit with source-scoped spacing and priorities.
status: draft
sources:
- id: uc-thin
  title: UC IPM — Thinning Plums
  resource: https://ipm.ucanr.edu/home-and-landscape/thinning-plums/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: UC advises hand thinning as soon as developing fruit can be seen.
    applicability:
      conditions: UC California home-orchard Japanese plum guidance; established bearing tree, not a first-year
        tree awaiting structural training.
    evidence:
    - source_id: uc-thin
      relation: supports
      locator: First paragraph
  - id: spacing
    kind: recommendation
    statement: Break up fruit clusters, leaving fruit about 4–6 inches apart along the branch.
    applicability:
      conditions: UC California home-orchard Japanese plum guidance; established bearing tree, not a first-year
        tree awaiting structural training.
    evidence:
    - source_id: uc-thin
      relation: supports
      locator: Second paragraph
    quantity:
      property: fruit_spacing
      unit: in
      min: 4
      max: 6
      basis: UC approximate retained-fruit spacing along a branch.
  - id: priority
    kind: recommendation
    statement: Remove damaged fruit first, then fruit at branch ends vulnerable to heavy loading.
    applicability:
      conditions: UC California home-orchard Japanese plum guidance; established bearing tree, not a first-year
        tree awaiting structural training.
    evidence:
    - source_id: uc-thin
      relation: supports
      locator: Second paragraph
  relations:
  - predicate: applies_to
    target: /crops/japanese-plum.md
---

# Thin Japanese plums: California branch

## Prerequisites

Confirm [Japanese plum identity](../crops/japanese-plum.md) and a bearing tree with crowded fruit. Use safely reachable branches; resolve existing cracks or unstable limbs with qualified help before handling fruit. This is not an instruction to retain fruit on newly planted trees awaiting training.

<a id="stage"></a>
UC advises hand thinning as soon as developing fruit can be seen.[^uc-thin]

<a id="spacing"></a>
Break up fruit clusters, leaving fruit about 4–6 inches apart along the branch.[^uc-thin]

<a id="priority"></a>
Remove damaged fruit first, then fruit at branch ends vulnerable to heavy loading.[^uc-thin]

Editorial execution: inspect each cluster before removing fruit by hand. Support the fruiting shoot and stop if detachment tears bark or buds; obtain a demonstrated nursery technique rather than forcing removal. Recheck retained spacing and limb condition as you move through the canopy.

Record date, fruit stage, crowded areas and removal. Revisit for remaining crowding, branch strain and damage. Compare eventual fruit size as an observation, not proof that thinning alone caused an outcome. For small fruit without crowding or continued loss, use the [care investigation](../guides/japanese-plum-care.md). [Source review](../sources/japanese-plum-research.md) notes that two UC pages repeat the same advice.


[^uc-thin]: [UC IPM — Thinning Plums](https://ipm.ucanr.edu/home-and-landscape/thinning-plums/).
