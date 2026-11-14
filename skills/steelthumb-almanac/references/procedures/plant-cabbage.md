---
type: Procedure
title: Plant heading cabbage
description: Heading cabbage for fresh use; ground route and compact summer pot branch. Fabric-bag suitability
  unresolved.
status: draft
sources:
- id: usu-cabbage
  title: Cabbage in the Garden — USU Extension
  resource: https://extension.usu.edu/yardandgarden/research/cabbage-in-the-garden
- id: rhs-cabbage
  title: How to grow cabbages — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/cabbages/grow-your-own?type=v
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/cabbage.md
  claims:
  - id: site
    kind: recommendation
    statement: Choose a sunny site with fertile, well-drained soil.
    applicability:
      conditions: Utah heading cabbage in garden soil.
    evidence:
    - source_id: usu-cabbage
      relation: supports
      locator: Summary
  - id: seed
    kind: recommendation
    statement: Sow two seeds per module 1 cm deep, thin to one, and choose the sowing season from the
      cultivar packet.
    applicability:
      conditions: RHS UK heading cabbage; compact summer types for pots.
    evidence:
    - source_id: rhs-cabbage
      relation: supports
      locator: Sowing indoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: Modules; thin to one plant per module.
  - id: transplant
    kind: recommendation
    statement: Harden plants at 10–15 cm tall with five or six true leaves; preserve roots and plant lowest
      leaves at soil level, then firm and water.
    applicability:
      conditions: RHS UK heading cabbage; compact summer types for pots.
    evidence:
    - source_id: rhs-cabbage
      relation: supports
      locator: Transplanting
    quantity:
      property: transplant_height
      unit: cm
      min: 10
      max: 15
      basis: Hardened plants with five or six true leaves.
  - id: spacing
    kind: recommendation
    statement: Space ground plants 12–18 inches apart in rows 2–3 feet apart.
    applicability:
      conditions: Utah heading cabbage in garden soil.
    evidence:
    - source_id: usu-cabbage
      relation: supports
      locator: Planting and Spacing
    quantity:
      property: plant_spacing
      unit: in
      min: 12
      max: 18
      basis: Utah ground plants; rows 2–3 feet apart.
  - id: pot
    kind: recommendation
    statement: Choose compact summer types; plant one in a 30 cm pot, or up to three in a deep 50 cm pot,
      using peat-free multipurpose compost.
    applicability:
      conditions: RHS UK heading cabbage; compact summer types for pots.
    evidence:
    - source_id: rhs-cabbage
      relation: supports
      locator: Planting in containers
    quantity:
      property: single_plant_pot_size
      unit: cm
      value: 30
      basis: One compact plant; numeric pot depth unspecified; separate 50 cm layout in statement.
  - id: bag-limit
    kind: recommendation
    statement: RHS excludes growing bags from its cabbage container recommendation; its pot instructions
      do not establish fabric-bag suitability.
    applicability:
      conditions: RHS UK heading cabbage; compact summer types for pots.
    evidence:
    - source_id: rhs-cabbage
      relation: supports
      locator: Planting in containers
---

# Plant heading cabbage

Establish the chosen planting material.

Scope: Heading cabbage for fresh use; ground route and compact summer pot branch. Fabric-bag suitability unresolved.

## Before starting

Choose a heading cultivar suited to the local season; use a compact summer cultivar for the RHS pot branch. Have prepared soil or peat-free multipurpose compost, modules if starting seed, water and a knife. For containers, follow the [grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and exposure. Consult the crop’s remaining decisions before choosing a container; pot dimensions alone do not establish fabric-bag suitability.

## Steps and supported decisions

<a id="site"></a>
Choose a sunny site with fertile, well-drained soil.[^usu-cabbage]

<a id="seed"></a>
Sow two seeds per module 1 cm deep, thin to one, and choose the sowing season from the cultivar packet.[^rhs-cabbage]

<a id="transplant"></a>
Harden plants at 10–15 cm tall with five or six true leaves; preserve roots and plant lowest leaves at soil level, then firm and water.[^rhs-cabbage]

<a id="spacing"></a>
Space ground plants 12–18 inches apart in rows 2–3 feet apart.[^usu-cabbage]

<a id="pot"></a>
Choose compact summer types; plant one in a 30 cm pot, or up to three in a deep 50 cm pot, using peat-free multipurpose compost.[^rhs-cabbage]

<a id="bag-limit"></a>
RHS excludes growing bags from its cabbage container recommendation; its pot instructions do not establish fabric-bag suitability.[^rhs-cabbage]

## Follow-up and unresolved decisions

Check establishment and spacing, then follow [care](care-for-cabbage.md). 

[Crop card and remaining gaps](../crops/cabbage.md) · [Growing system](../systems/outdoor-grow-bags.md). [Source context and shared evidence limits](../sources/next-crops2-research.md).

[^usu-cabbage]: [Cabbage in the Garden — USU Extension](https://extension.usu.edu/yardandgarden/research/cabbage-in-the-garden).
[^rhs-cabbage]: [How to grow cabbages — RHS Advice Team](https://www.rhs.org.uk/vegetables/cabbages/grow-your-own?type=v).
