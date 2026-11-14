---
type: Procedure
title: Plant cilantro (coriander leaf)
description: Fresh-leaf coriander; Utah sowing route, UK care/picking guidance, and NC Piedmont pot-depth
  example combined editorially.
status: draft
sources:
- id: usu-cilantro
  title: Cilantro/Coriander in the Garden — USU Extension
  resource: https://extension.usu.edu/yardandgarden/research/cilantro-coriander-in-the-garden
- id: rhs-coriander
  title: How to grow coriander — RHS Advice Team
  resource: https://www.rhs.org.uk/herbs/coriander/grow-your-own
- id: ncsu-container-edibles
  title: How to Create a Container Garden for Edibles in the North Carolina Piedmont — NC State Extension
  resource: https://content.ces.ncsu.edu/how-to-create-a-container-garden-for-edibles-in-the-north-carolina-piedmont
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/cilantro.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: selection
    kind: recommendation
    statement: For leaves choose a slow-bolting cultivar, such as Leisure or Slow Bolting.
    applicability:
      conditions: Utah cilantro grown for leaves, not seed.
    evidence:
    - source_id: usu-cilantro
      relation: supports
      locator: Varieties
  - id: seed
    kind: recommendation
    statement: For the Utah leaf route, sow ½ inch deep, 2 inches apart, with rows at least 15 inches
      apart.
    applicability:
      conditions: Utah cilantro grown for leaves, not seed.
    evidence:
    - source_id: usu-cilantro
      relation: supports
      locator: Planting and Spacing
    quantity:
      property: sowing_depth
      unit: in
      value: 0.5
      basis: Utah leaf route; 2 inches apart, rows at least 15 inches apart.
  - id: season
    kind: recommendation
    statement: In cooler Utah locations, sow in early spring; in warmer locations, sow in fall for spring
      harvest.
    applicability:
      conditions: Utah cilantro grown for leaves, not seed.
    evidence:
    - source_id: usu-cilantro
      relation: supports
      locator: Plants
  - id: site
    kind: recommendation
    statement: Sow directly in sun or light shade; give summer plants shade from strong midday sun and
      avoid unnecessary transplanting.
    applicability:
      conditions: RHS UK coriander grown for fresh leaves.
    evidence:
    - source_id: rhs-coriander
      relation: supports
      locator: Sowing outdoors
  - id: depth
    kind: recommendation
    statement: The NC Piedmont single-container cilantro example uses a container at least 8 inches deep.
    applicability:
      conditions: NC Piedmont single-container cilantro example; transferred as an editorial container-depth
        choice.
    evidence:
    - source_id: ncsu-container-edibles
      relation: supports
      locator: 'Example Container Designs — Example: Single Container'
    quantity:
      property: minimum_container_depth
      unit: in
      value: 8
  - id: medium
    kind: recommendation
    statement: Use peat-free multipurpose compost for containers.
    applicability:
      conditions: RHS UK coriander grown for fresh leaves.
    evidence:
    - source_id: rhs-coriander
      relation: supports
      locator: Sowing in containers
  - id: emergence
    kind: descriptive
    statement: Outdoor emergence may take 1–3 weeks depending on temperature.
    applicability:
      conditions: RHS UK coriander grown for fresh leaves.
    evidence:
    - source_id: rhs-coriander
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: emergence_interval
      unit: week
      min: 1
      max: 3
      basis: Outdoor sowing; temperature-dependent, numeric temperature unspecified.
---

# Plant cilantro (coriander leaf)

Establish the chosen planting material.

Scope: Fresh-leaf coriander; Utah sowing route, UK care/picking guidance, and NC Piedmont pot-depth example combined editorially.

## Before starting

Choose a labeled slow-bolting leaf cultivar, a cool-season sowing window, prepared soil or the specified potting compost, and water. For a pot, measure depth and arrange the selected leaf spacing across the available surface. For containers, follow the [grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and exposure. Consult the crop’s remaining decisions before choosing a container; pot dimensions alone do not establish fabric-bag suitability.

## Steps and supported decisions

<a id="selection"></a>
For leaves choose a slow-bolting cultivar, such as Leisure or Slow Bolting.[^usu-cilantro]

<a id="seed"></a>
For the Utah leaf route, sow ½ inch deep, 2 inches apart, with rows at least 15 inches apart.[^usu-cilantro]

<a id="season"></a>
In cooler Utah locations, sow in early spring; in warmer locations, sow in fall for spring harvest.[^usu-cilantro]

<a id="site"></a>
Sow directly in sun or light shade; give summer plants shade from strong midday sun and avoid unnecessary transplanting.[^rhs-coriander]

<a id="depth"></a>
The NC Piedmont single-container cilantro example uses a container at least 8 inches deep.[^ncsu-container-edibles]

<a id="medium"></a>
Use peat-free multipurpose compost for containers.[^rhs-coriander]

<a id="emergence"></a>
Outdoor emergence may take 1–3 weeks depending on temperature.[^rhs-coriander]

## Follow-up and unresolved decisions

Check establishment and spacing, then follow [care](care-for-cilantro.md). 

[Crop card and remaining gaps](../crops/cilantro.md) · [Growing system](../systems/outdoor-grow-bags.md). [Source context and shared evidence limits](../sources/next-crops2-research.md).

[^usu-cilantro]: [Cilantro/Coriander in the Garden — USU Extension](https://extension.usu.edu/yardandgarden/research/cilantro-coriander-in-the-garden).
[^rhs-coriander]: [How to grow coriander — RHS Advice Team](https://www.rhs.org.uk/herbs/coriander/grow-your-own).
[^ncsu-container-edibles]: [How to Create a Container Garden for Edibles in the North Carolina Piedmont — NC State Extension](https://content.ces.ncsu.edu/how-to-create-a-container-garden-for-edibles-in-the-north-carolina-piedmont).
