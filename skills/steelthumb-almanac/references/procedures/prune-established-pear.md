---
type: Procedure
title: Prune an established pear in winter
description: A scoped UK maintenance task for established bush and standard pears, with cut-placement
  and regrowth checks.
status: draft
sources:
- id: rhs-winter
  title: 'RHS Advice Team — Apples and pears: winter pruning'
  resource: https://www.rhs.org.uk/fruit/apples/winter-pruning
- id: rhs-easy
  title: 'RHS Advice Team — Apples and pears: pruning made easy'
  resource: https://www.rhs.org.uk/fruit/apples/pruning-made-easy
- id: rhs-trees
  title: RHS Advice Team — How to prune a tree
  resource: https://www.rhs.org.uk/plants/types/trees/pruning-guide
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: form
    kind: recommendation
    statement: Use this winter routine for established bush, standard or half-standard pears.
    applicability:
      conditions: UK established European pear bush, standard or half-standard; excludes young training,
        restricted forms and major renovation.
    evidence:
    - source_id: rhs-winter
      relation: supports
      locator: Before you start — Which trees to winter prune
  - id: dormancy
    kind: recommendation
    statement: Prune after leaf fall and before bud burst, while the tree is dormant.
    applicability:
      conditions: UK established European pear bush, standard or half-standard; excludes young training,
        restricted forms and major renovation.
    evidence:
    - source_id: rhs-winter
      relation: supports
      locator: Before you start
  - id: amount
    kind: recommendation
    statement: RHS suggests removing about 10–20% of the overall canopy in one winter.
    applicability:
      conditions: UK established European pear bush, standard or half-standard; excludes young training,
        restricted forms and major renovation.
    evidence:
    - source_id: rhs-easy
      relation: supports
      locator: Five tips — How much do I prune off?
    quantity:
      property: canopy_removed
      unit: '%'
      min: 10
      max: 20
      basis: Approximate whole canopy per winter; not a compulsory minimum quota
  - id: crowding
    kind: recommendation
    statement: Distribute selective cuts around crowded parts of the canopy instead of cutting only its
      top.
    applicability:
      conditions: UK established European pear bush, standard or half-standard; excludes young training,
        restricted forms and major renovation.
    evidence:
    - source_id: rhs-easy
      relation: supports
      locator: Five tips — Avoid a haircut
  - id: large
    kind: recommendation
    statement: Avoid large-limb removals; where possible, choose a narrower branch junction and leave
      no stub.
    applicability:
      conditions: UK established European pear bush, standard or half-standard; excludes young training,
        restricted forms and major renovation.
    evidence:
    - source_id: rhs-easy
      relation: supports
      locator: Five tips — Avoid very big and very little pruning cuts
  - id: collar
    kind: recommendation
    statement: Place branch-removal cuts just outside the collar, not flush with the trunk.
    applicability:
      conditions: General tree cut placement applied to European pear; accessible manageable removals
        only.
    evidence:
    - source_id: rhs-trees
      relation: supports
      locator: How to prune a tree — Remove pruning stubs
  - id: paint
    kind: recommendation
    statement: Pear pruning cuts do not require wound paint.
    applicability:
      conditions: UK established European pear bush, standard or half-standard; excludes young training,
        restricted forms and major renovation.
    evidence:
    - source_id: rhs-easy
      relation: supports
      locator: Five tips — Should I use a pruning paint?
  - id: regrowth
    kind: descriptive
    statement: Excessive pruning can provoke vigorous upright watershoots.
    applicability:
      conditions: UK established European pear bush, standard or half-standard; excludes young training,
        restricted forms and major renovation.
    evidence:
    - source_id: rhs-easy
      relation: supports
      locator: Five tips — How much do I prune off?
  relations:
  - predicate: applies_to
    target: ../crops/pear-european.md
---

# Prune an established pear in winter

## Purpose and prerequisites

Maintain an established [European pear](../crops/pear-european.md) in its existing bush or standard form. Record cultivar, rootstock, form, approximate age and recent pruning. Have sharp secateurs, loppers or a pruning saw matched to the planned cuts, plus gloves and eye protection. Limit this task to accessible, manageable branches; heavy limbs and work beyond stable access need qualified help.

<a id="form"></a>
Use this winter routine for established bush, standard or half-standard pears.[^rhs-winter]

<a id="dormancy"></a>
Prune after leaf fall and before bud burst, while the tree is dormant.[^rhs-winter]

[Young bush formation](train-pear-bush-framework.md), cordons, espaliers, fans, pyramids and neglected-tree renovation require their own methods. Do not use this routine to convert a central-leader orchard tree into a bush. If form or stage is uncertain, resolve that before cutting.

## Plan a modest set of removals

Editorial sequence: walk around the tree, identify crowded zones and mark the proposed branches mentally or on a photograph. Reassess from another angle before the first cut.

<a id="amount"></a>
RHS suggests removing about 10–20% of the overall canopy in one winter.[^rhs-easy]

<a id="crowding"></a>
Distribute selective cuts around crowded parts of the canopy instead of cutting only its top.[^rhs-easy]

Treat the percentage as an approximate planning check, not a reason to remove healthy wood without a purpose. Watch the accumulated pruning pile and remaining canopy as you work; stop when the planned allowance is reached. Exact canopy-volume measurement is not supplied.

## Make the selected cuts

<a id="large"></a>
Avoid large-limb removals; where possible, choose a narrower branch junction and leave no stub.[^rhs-easy]

<a id="collar"></a>
Place branch-removal cuts just outside the collar, not flush with the trunk.[^rhs-trees]

<a id="paint"></a>
Pear pruning cuts do not require wound paint.[^rhs-easy]

The collar is the swelling where a branch meets the trunk or a larger branch. Identify it and the intended cut before starting. If the junction is unclear, or the weight could tear the bark during removal, leave the cut pending and obtain a practical demonstration. This uses general tree cut-placement guidance explicitly; it does not supply a heavy-limb undercut sequence.

## Observe the response

<a id="regrowth"></a>
Excessive pruning can provoke vigorous upright watershoots.[^rhs-easy]

Photograph the result and record removed branches. During the next growing season, compare upright regrowth with the location and severity of cuts. Record flowering and fruiting separately from appearance. Persistent excessive vigor may need a separate summer method; repeatedly removing only the top does not constitute a resolved management plan.

Inspect unexplained dieback, lesions or damaged main limbs before treating them as routine crowding. This task does not prescribe disease-cut margins or a fire-blight sanitation protocol. Continue [seasonal care](../guides/pear-seasonal-care.md) and use [fruit thinning](thin-european-pear-fruit.md) only when its conditions apply.

[Source scope](../sources/pear-pruning-research.md). Local climate and restricted forms remain open; no observed pruning outcome or guaranteed yield is claimed.


[^rhs-winter]: [RHS Advice Team — Apples and pears: winter pruning](https://www.rhs.org.uk/fruit/apples/winter-pruning).
[^rhs-easy]: [RHS Advice Team — Apples and pears: pruning made easy](https://www.rhs.org.uk/fruit/apples/pruning-made-easy).
[^rhs-trees]: [RHS Advice Team — How to prune a tree](https://www.rhs.org.uk/plants/types/trees/pruning-guide).
