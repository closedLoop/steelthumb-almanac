---
type: Procedure
title: Plant heading broccoli
description: Heading broccoli (calabrese), excluding sprouting broccoli and broccoli raab; UK ground and
  Oregon compact-pot guidance.
status: draft
sources:
- id: osu-broccoli
  title: Broccoli — OSU Extension
  resource: https://extension.oregonstate.edu/imported-publication/broccoli
- id: rhs-calabrese
  title: How to grow calabrese — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/calabrese/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/broccoli.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: site
    kind: recommendation
    statement: Choose full sun and fertile, well-drained soil; plan for a cool-season harvest.
    applicability:
      conditions: Oregon broccoli guidance; compact varieties for containers.
    evidence:
    - source_id: osu-broccoli
      relation: supports
      locator: Season and Location
  - id: seed
    kind: recommendation
    statement: For UK March/April indoor sowing, place two seeds per module 2 cm deep and retain one seedling.
    applicability:
      conditions: UK heading broccoli (calabrese).
    evidence:
    - source_id: rhs-calabrese
      relation: supports
      locator: Sowing indoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 2
      basis: UK indoor modules, two seeds thinned to one.
  - id: direct
    kind: recommendation
    statement: For UK April–June direct sowing, sow 2 cm deep and thin to 30 cm apart, or 45 cm for larger
      varieties, with rows at least 45 cm apart.
    applicability:
      conditions: UK heading broccoli (calabrese).
    evidence:
    - source_id: rhs-calabrese
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 2
      basis: UK direct-sown heading broccoli.
  - id: transplant
    kind: recommendation
    statement: Harden rooted transplants at 10–15 cm tall; plant without disturbing roots, lowest leaves
      at soil level, 30 cm apart for compact varieties or 45 cm for larger ones, rows 45 cm apart.
    applicability:
      conditions: UK heading broccoli (calabrese).
    evidence:
    - source_id: rhs-calabrese
      relation: supports
      locator: Transplanting
    quantity:
      property: transplant_height
      unit: cm
      min: 10
      max: 15
      basis: Rooted and hardened plants; spacing depends on mature size.
  - id: pot
    kind: recommendation
    statement: Choose a compact variety such as Small Miracle or Green Comet and a draining container
      of at least 5 US gallons.
    applicability:
      conditions: Oregon broccoli guidance; compact varieties for containers.
    evidence:
    - source_id: osu-broccoli
      relation: supports
      locator: Container Gardening
    quantity:
      property: minimum_container_volume
      unit: US gal
      value: 5
---

# Plant heading broccoli

Establish the chosen planting material.

Scope: Heading broccoli (calabrese), excluding sprouting broccoli and broccoli raab; UK ground and Oregon compact-pot guidance.

## Before starting

Select a heading/compact variety suited to your local cool season, seed or healthy young plants, seed compost for modules, and prepared soil or potting medium. Have a cane if the site is exposed. For containers, follow the [grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and exposure. Consult the crop’s remaining decisions before choosing a container; pot dimensions alone do not establish fabric-bag suitability.

## Steps and supported decisions

<a id="site"></a>
Choose full sun and fertile, well-drained soil; plan for a cool-season harvest.[^osu-broccoli]

<a id="seed"></a>
For UK March/April indoor sowing, place two seeds per module 2 cm deep and retain one seedling.[^rhs-calabrese]

<a id="direct"></a>
For UK April–June direct sowing, sow 2 cm deep and thin to 30 cm apart, or 45 cm for larger varieties, with rows at least 45 cm apart.[^rhs-calabrese]

<a id="transplant"></a>
Harden rooted transplants at 10–15 cm tall; plant without disturbing roots, lowest leaves at soil level, 30 cm apart for compact varieties or 45 cm for larger ones, rows 45 cm apart.[^rhs-calabrese]

<a id="pot"></a>
Choose a compact variety such as Small Miracle or Green Comet and a draining container of at least 5 US gallons.[^osu-broccoli]

## Follow-up and unresolved decisions

Check establishment and spacing, then follow [care](care-for-broccoli.md). 

[Crop card and remaining gaps](../crops/broccoli.md) · [Growing system](../systems/outdoor-grow-bags.md). [Source context and shared evidence limits](../sources/next-crops2-research.md).

[^osu-broccoli]: [Broccoli — OSU Extension](https://extension.oregonstate.edu/imported-publication/broccoli).
[^rhs-calabrese]: [How to grow calabrese — RHS Advice Team](https://www.rhs.org.uk/vegetables/calabrese/grow-your-own).
