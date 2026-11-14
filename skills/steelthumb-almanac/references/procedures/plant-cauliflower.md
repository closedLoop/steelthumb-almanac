---
type: Procedure
title: Plant cauliflower
description: UK summer/autumn cauliflower for curds; mini varieties have a separate, partly specified
  pot route.
status: draft
sources:
- id: rhs-cauliflower
  title: How to grow cauliflowers — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/cauliflower/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/cauliflower.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: site
    kind: recommendation
    statement: Choose a sunny site with fertile, moist, well-drained, firm soil.
    applicability:
      conditions: RHS UK cauliflower; summer/autumn ground route or explicitly mini types in pots.
    evidence:
    - source_id: rhs-cauliflower
      relation: supports
      locator: Preparing The Ground
  - id: seed
    kind: recommendation
    statement: Sow summer/autumn varieties indoors in spring, 1.5 cm deep in individual modules of seed
      compost at 12–22°C; emergence usually takes about two weeks.
    applicability:
      conditions: RHS UK cauliflower; summer/autumn ground route or explicitly mini types in pots.
    evidence:
    - source_id: rhs-cauliflower
      relation: supports
      locator: Sowing indoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 1.5
      basis: Summer/autumn types; source setting 12–22°C, emergence about two weeks.
  - id: transplant
    kind: recommendation
    statement: Harden plants when roots fill modules and plants are 10–15 cm tall, usually around six
      weeks; transplant without disturbing roots, lowest leaves at soil level, then firm and water.
    applicability:
      conditions: RHS UK cauliflower; summer/autumn ground route or explicitly mini types in pots.
    evidence:
    - source_id: rhs-cauliflower
      relation: supports
      locator: Transplanting
    quantity:
      property: transplant_height
      unit: cm
      min: 10
      max: 15
      basis: Roots fill modules; about six weeks old; hardened.
  - id: spacing
    kind: recommendation
    statement: For summer/autumn types, space plants 45–60 cm apart in rows 60 cm apart; mini types can
      be 15 cm apart.
    applicability:
      conditions: RHS UK cauliflower; summer/autumn ground route or explicitly mini types in pots.
    evidence:
    - source_id: rhs-cauliflower
      relation: supports
      locator: Transplanting
    quantity:
      property: plant_spacing
      unit: cm
      min: 45
      max: 60
      basis: Summer/autumn ground types; 60 cm rows. Mini route differs.
  - id: pot
    kind: recommendation
    statement: 'For pots choose mini cauliflowers: up to four plants in a deep pot 40 cm in diameter,
      using peat-free multipurpose compost.'
    applicability:
      conditions: RHS UK cauliflower; summer/autumn ground route or explicitly mini types in pots.
    evidence:
    - source_id: rhs-cauliflower
      relation: supports
      locator: Planting in containers
    quantity:
      property: container_diameter
      unit: cm
      value: 40
      basis: Deep pot for up to four mini cauliflowers; numeric depth unknown.
---

# Plant cauliflower

Establish the chosen planting material.

Scope: UK summer/autumn cauliflower for curds; mini varieties have a separate, partly specified pot route.

## Before starting

Choose a summer/autumn cultivar, or a named mini selection for pots. Have individual modules, seed compost, water and a harvest knife. Confirm the packet’s season before sowing. For containers, follow the [grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and exposure. Consult the crop’s remaining decisions before choosing a container; pot dimensions alone do not establish fabric-bag suitability.

## Steps and supported decisions

<a id="site"></a>
Choose a sunny site with fertile, moist, well-drained, firm soil.[^rhs-cauliflower]

<a id="seed"></a>
Sow summer/autumn varieties indoors in spring, 1.5 cm deep in individual modules of seed compost at 12–22°C; emergence usually takes about two weeks.[^rhs-cauliflower]

<a id="transplant"></a>
Harden plants when roots fill modules and plants are 10–15 cm tall, usually around six weeks; transplant without disturbing roots, lowest leaves at soil level, then firm and water.[^rhs-cauliflower]

<a id="spacing"></a>
For summer/autumn types, space plants 45–60 cm apart in rows 60 cm apart; mini types can be 15 cm apart.[^rhs-cauliflower]

<a id="pot"></a>
For pots choose mini cauliflowers: up to four plants in a deep pot 40 cm in diameter, using peat-free multipurpose compost.[^rhs-cauliflower]

## Follow-up and unresolved decisions

Check establishment and spacing, then follow [care](care-for-cauliflower.md). 

[Crop card and remaining gaps](../crops/cauliflower.md) · [Growing system](../systems/outdoor-grow-bags.md). [Source context and shared evidence limits](../sources/next-crops2-research.md).

[^rhs-cauliflower]: [How to grow cauliflowers — RHS Advice Team](https://www.rhs.org.uk/vegetables/cauliflower/grow-your-own).
