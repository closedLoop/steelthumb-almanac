---
type: Procedure
title: Plant arugula (salad rocket)
description: Annual salad rocket for repeated leaf picking; UK ground route and partial container setup.
  Wild rocket requires a separate profile.
status: draft
sources:
- id: rhs-rocket
  title: How to grow rocket — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/rocket/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/arugula.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: identity-choice
    kind: descriptive
    statement: Choose annual salad rocket, Eruca vesicaria subsp. sativa; wild rocket, Diplotaxis tenuifolia,
      is a different perennial crop.
    applicability:
      conditions: RHS UK annual salad rocket; perennial wild rocket explicitly excluded from growing route.
    evidence:
    - source_id: rhs-rocket
      relation: supports
      locator: Choosing What To Grow
  - id: seed
    kind: recommendation
    statement: Sow salad rocket outdoors in UK April–early September, up to 1 cm deep in rows 15 cm apart;
      thin plants to 15 cm.
    applicability:
      conditions: RHS UK annual salad rocket; perennial wild rocket explicitly excluded from growing route.
    evidence:
    - source_id: rhs-rocket
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: maximum_sowing_depth
      unit: cm
      value: 1
      basis: Up to this depth; UK salad rocket.
  - id: light
    kind: recommendation
    statement: Use sun in spring and late summer, and light shade in summer.
    applicability:
      conditions: RHS UK annual salad rocket; perennial wild rocket explicitly excluded from growing route.
    evidence:
    - source_id: rhs-rocket
      relation: supports
      locator: Sowing outdoors
  - id: pot
    kind: recommendation
    statement: Choose a pot at least 30 cm wide with peat-free multipurpose compost; sow lightly, cover,
      firm and water, retaining 15 cm plant spacing.
    applicability:
      conditions: RHS UK annual salad rocket; perennial wild rocket explicitly excluded from growing route.
    evidence:
    - source_id: rhs-rocket
      relation: supports
      locator: Sowing in containers
    quantity:
      property: minimum_container_width
      unit: cm
      value: 30
      basis: Width only; depth unresolved.
---

# Plant arugula (salad rocket)

Establish the chosen planting material.

Scope: Annual salad rocket for repeated leaf picking; UK ground route and partial container setup. Wild rocket requires a separate profile.

## Before starting

Confirm salad-rocket identity on the seed label; prepare soil or peat-free multipurpose potting compost and water. Choose a cooler or lightly shaded summer position. For containers, follow the [grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and exposure. Consult the crop’s remaining decisions before choosing a container; pot dimensions alone do not establish fabric-bag suitability.

## Steps and supported decisions

<a id="identity-choice"></a>
Choose annual salad rocket, Eruca vesicaria subsp. sativa; wild rocket, Diplotaxis tenuifolia, is a different perennial crop.[^rhs-rocket]

<a id="seed"></a>
Sow salad rocket outdoors in UK April–early September, up to 1 cm deep in rows 15 cm apart; thin plants to 15 cm.[^rhs-rocket]

<a id="light"></a>
Use sun in spring and late summer, and light shade in summer.[^rhs-rocket]

<a id="pot"></a>
Choose a pot at least 30 cm wide with peat-free multipurpose compost; sow lightly, cover, firm and water, retaining 15 cm plant spacing.[^rhs-rocket]

## Follow-up and unresolved decisions

Check establishment and spacing, then follow [care](care-for-arugula.md). 

[Crop card and remaining gaps](../crops/arugula.md) · [Growing system](../systems/outdoor-grow-bags.md). [Source context and shared evidence limits](../sources/next-crops2-research.md).

[^rhs-rocket]: [How to grow rocket — RHS Advice Team](https://www.rhs.org.uk/vegetables/rocket/grow-your-own).
