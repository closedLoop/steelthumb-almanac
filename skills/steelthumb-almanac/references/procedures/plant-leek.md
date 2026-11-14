---
type: Procedure
title: Plant leek
description: UK leeks for shanks; direct sowing and deep-transplant blanching, with partial pot guidance.
status: draft
sources:
- id: rhs-leek
  title: How to grow leeks — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/leeks/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/leek.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: site
    kind: recommendation
    statement: Choose a sunny site with free-draining soil.
    applicability:
      conditions: RHS UK leeks, ground sowing/transplanting; container depth unresolved.
    evidence:
    - source_id: rhs-leek
      relation: supports
      locator: Preparing The Ground
  - id: sow
    kind: recommendation
    statement: Sow in UK March/April, 1.5 cm deep in rows 30 cm apart; thin to 15–20 cm or transplant.
    applicability:
      conditions: RHS UK leeks, ground sowing/transplanting; container depth unresolved.
    evidence:
    - source_id: rhs-leek
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 1.5
      basis: UK March/April; final spacing depends on route.
  - id: ready
    kind: recommendation
    statement: Transplant acclimated plants about 20 cm tall and pencil-thick.
    applicability:
      conditions: RHS UK leeks, ground sowing/transplanting; container depth unresolved.
    evidence:
    - source_id: rhs-leek
      relation: supports
      locator: Transplanting
    quantity:
      property: transplant_height
      unit: cm
      value: 20
      basis: About this height, pencil-thick and acclimated.
  - id: holes
    kind: recommendation
    statement: Make holes 15 cm deep and 5 cm wide, 15–20 cm apart, with rows 30 cm apart.
    applicability:
      conditions: RHS UK leeks, ground sowing/transplanting; container depth unresolved.
    evidence:
    - source_id: rhs-leek
      relation: supports
      locator: Transplanting
    quantity:
      property: transplant_hole_depth
      unit: cm
      value: 15
      basis: Deep-transplant method; 5 cm-wide holes.
  - id: puddle
    kind: recommendation
    statement: Trim roots to 2.5 cm, place one plant per hole, and fill with water; leave holes unbackfilled.
    applicability:
      conditions: RHS UK leeks, ground sowing/transplanting; container depth unresolved.
    evidence:
    - source_id: rhs-leek
      relation: supports
      locator: Transplanting
    quantity:
      property: trimmed_root_length
      unit: cm
      value: 2.5
      basis: Length retained before puddling into holes.
  - id: container
    kind: recommendation
    statement: RHS suggests four or five mature leeks in a roughly 40 cm-wide deep pot with peat-free
      multipurpose compost; numeric depth is unspecified.
    applicability:
      conditions: RHS UK leeks, ground sowing/transplanting; container depth unresolved.
    evidence:
    - source_id: rhs-leek
      relation: supports
      locator: Sowing in a container
    quantity:
      property: container_width
      unit: cm
      value: 40
      basis: Roughly this width; four or five mature leeks suggested; numeric depth unspecified.
---

# Plant leek

Establish the chosen planting material.

Scope: UK leeks for shanks; direct sowing and deep-transplant blanching, with partial pot guidance.

## Before starting

Choose a labeled leek cultivar and either seed or transplants. Prepare fertile soil, water, a dibber or trowel, and scissors for the cited deep-transplant method. For containers, follow the [grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and exposure. Consult the crop’s remaining decisions before choosing a container; pot dimensions alone do not establish fabric-bag suitability.

## Steps and supported decisions

<a id="site"></a>
Choose a sunny site with free-draining soil.[^rhs-leek]

<a id="sow"></a>
Sow in UK March/April, 1.5 cm deep in rows 30 cm apart; thin to 15–20 cm or transplant.[^rhs-leek]

<a id="ready"></a>
Transplant acclimated plants about 20 cm tall and pencil-thick.[^rhs-leek]

<a id="holes"></a>
Make holes 15 cm deep and 5 cm wide, 15–20 cm apart, with rows 30 cm apart.[^rhs-leek]

<a id="puddle"></a>
Trim roots to 2.5 cm, place one plant per hole, and fill with water; leave holes unbackfilled.[^rhs-leek]

<a id="container"></a>
RHS suggests four or five mature leeks in a roughly 40 cm-wide deep pot with peat-free multipurpose compost; numeric depth is unspecified.[^rhs-leek]

## Follow-up and unresolved decisions

Check establishment and spacing, then follow [care](care-for-leek.md). 

[Crop card and remaining gaps](../crops/leek.md) · [Growing system](../systems/outdoor-grow-bags.md). [Source context and shared evidence limits](../sources/next-crops2-research.md).

[^rhs-leek]: [How to grow leeks — RHS Advice Team](https://www.rhs.org.uk/vegetables/leeks/grow-your-own).
