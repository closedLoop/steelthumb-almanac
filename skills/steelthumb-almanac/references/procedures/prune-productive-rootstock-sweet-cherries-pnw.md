---
type: Procedure
title: 'Prune sweet cherries on productive rootstocks: PNW branch'
description: Manage fruiting wood and shoot renewal with an explicitly scoped dormant-season method.
status: draft
sources:
- id: pnw592
  title: Lynn E. Long — Four Simple Steps to Pruning Cherry Trees on Gisela and Other Productive Rootstocks;
    January 2007, PNW 592
  resource: https://extension.oregonstate.edu/sites/extd8/files/documents/pnw592.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: weak-wood
    kind: recommendation
    statement: Each dormant season, remove downward-hanging wood and weak shoots thinner than a pencil
      at their origins.
    applicability:
      conditions: PNW 592 productive-rootstock crop-load pruning, including Gisela 6/12; locally appropriate
        dormant-season branch, not Mazzard or every training form.
    evidence:
    - source_id: pnw592
      relation: supports
      locator: PDF pages 1–2, Thinning cuts and Step 1
  - id: renewal
    kind: recommendation
    statement: After the second year of significant fruiting, renew 20% of fruiting branches annually
      during dormancy.
    applicability:
      conditions: PNW 592 productive-rootstock crop-load pruning, including Gisela 6/12; locally appropriate
        dormant-season branch, not Mazzard or every training form.
    evidence:
    - source_id: pnw592
      relation: supports
      locator: PDF page 3, Step 2
    quantity:
      property: annual_fruiting_branch_renewal
      unit: '%'
      value: 20
      basis: Share of fruiting branches; begins after second significant fruiting year, not second year
        after planting.
  - id: stub
    kind: recommendation
    statement: Leave 3–5-inch renewal stubs near the top; retain longer stubs in lower or less-lit positions.
    applicability:
      conditions: PNW 592 productive-rootstock crop-load pruning, including Gisela 6/12; locally appropriate
        dormant-season branch, not Mazzard or every training form.
    evidence:
    - source_id: pnw592
      relation: supports
      locator: PDF page 3, Step 2; page 1, Stub cuts
    quantity:
      property: upper_canopy_renewal_stub_length
      unit: in
      min: 3
      max: 5
      basis: Upper position only; lower/less-lit branch length requires assessment.
  - id: thin-shoots
    kind: recommendation
    statement: During annual dormant pruning, thin new shoot clusters to a single branch, especially near
      the tree top.
    applicability:
      conditions: PNW 592 productive-rootstock crop-load pruning, including Gisela 6/12; locally appropriate
        dormant-season branch, not Mazzard or every training form.
    evidence:
    - source_id: pnw592
      relation: supports
      locator: PDF page 3, Step 3; page 1, Thinning cuts
  - id: head
    kind: recommendation
    statement: Starting in the first dormant season, shorten each new future fruiting shoot by one-third
      to one-half annually.
    applicability:
      conditions: PNW 592 productive-rootstock crop-load pruning, including Gisela 6/12; locally appropriate
        dormant-season branch, not Mazzard or every training form.
    evidence:
    - source_id: pnw592
      relation: supports
      locator: PDF pages 2–3, Heading cuts and Step 4
    quantity:
      property: new_fruiting_shoot_fraction_removed
      unit: fraction
      min: 0.3333333333333333
      max: 0.5
      basis: Fraction of each applicable new shoot removed, not total canopy or retained shoot length.
  relations:
  - predicate: applies_to
    target: /crops/sweet-cherry.md
---

# Prune sweet cherries on productive rootstocks: PNW branch

## Confirm the task fits

Use identified [sweet cherry](../crops/sweet-cherry.md) scion/rootstock material and an established training plan. The [rootstock guide](../guides/sweet-cherry-rootstock-selection-pnw.md) explains why size control and productivity require management. Resolve local disease risk and pruning season with extension before using this dormant-season branch; [regional timing differences](../sources/sweet-cherry-research.md) remain unresolved for a worldwide procedure.

Identify last season's shoots, older fruiting branches and the tree's significant-fruiting history. Obtain a practical demonstration if you cannot distinguish them or place cuts without damaging retained wood. Have suitable sharp pruning tools and safe access. Structural rehabilitation, diseased wood, ladder work and initial training-system construction need separate guidance.

## Prune in sequence

<a id="weak-wood"></a>
Each dormant season, remove downward-hanging wood and weak shoots thinner than a pencil at their origins.[^pnw592]

<a id="renewal"></a>
After the second year of significant fruiting, renew 20% of fruiting branches annually during dormancy.[^pnw592]

<a id="stub"></a>
Leave 3–5-inch renewal stubs near the top; retain longer stubs in lower or less-lit positions.[^pnw592]

<a id="thin-shoots"></a>
During annual dormant pruning, thin new shoot clusters to a single branch, especially near the tree top.[^pnw592]

<a id="head"></a>
Starting in the first dormant season, shorten each new future fruiting shoot by one-third to one-half annually.[^pnw592]

Editorial execution: mark the intended branches before cutting, separating removal, renewal and heading choices. Apply renewal only once its fruiting-history prerequisite is met. Confirm lower renewal-stub placement with an experienced local grower; the upper-canopy length is not a universal setting. Stop if branch identity, lighting or the training plan leaves a consequential cut uncertain. Do not apply shoot percentages to the trunk, scaffolds or whole canopy.

## Follow up

Record date, scion/rootstock, fruiting history, branches renewed and departures from the method. During subsequent growth, observe replacement shoots, canopy light access, crop load and fruit size. Compare poor regrowth with moisture, nutrition, injury and the original branch selection; seek diagnosis before escalating cuts. Lack of improvement does not justify automatically repeating more severe pruning.

This is a source-derived procedure with editorial execution/observation steps, not a recorded successful attempt. Irrigation and nutrition require their own locally supported plan. The historical bulletin's experimental foliar feed is not part of this task. Exact lower stub length, bud-relative cut placement and disease-specific timing must be resolved for the tree. [Source inspection](../sources/sweet-cherry-productive-rootstock-pruning-research.md).


[^pnw592]: [Lynn E. Long — Four Simple Steps to Pruning Cherry Trees on Gisela and Other Productive Rootstocks; January 2007, PNW 592](https://extension.oregonstate.edu/sites/extd8/files/documents/pnw592.pdf).
