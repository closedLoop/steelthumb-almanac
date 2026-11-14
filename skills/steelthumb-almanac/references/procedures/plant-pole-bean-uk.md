---
type: Procedure
title: 'Plant climbing French beans: UK direct-sowing route'
description: Establish supported common snap beans in ground or a large stable container.
status: draft
sources:
- id: rhs-french
  title: RHS Advice Team — How to grow French beans
  resource: https://www.rhs.org.uk/vegetables/french-beans/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site-season
    kind: recommendation
    statement: Choose sunny, well-drained ground; sow after frost risk when soil warms.
    applicability:
      conditions: RHS UK climbing French-bean direct-sowing route; garden soil or a supported large container.
    evidence:
    - source_id: rhs-french
      relation: supports
      locator: Preparing The Ground; Sowing outdoors
  - id: support
    kind: recommendation
    statement: Before sowing, tie four or five canes into a wigwam, bases 15 cm apart.
    applicability:
      conditions: RHS UK climbing French-bean direct-sowing route; garden soil or a supported large container.
    evidence:
    - source_id: rhs-french
      relation: supports
      locator: Putting up supports, wigwam paragraph
    quantity:
      property: cane_base_spacing
      unit: cm
      value: 15
      basis: RHS wigwam bases; four or five canes, not row spacing.
  - id: sow
    kind: recommendation
    statement: Sow 5 cm deep beside each cane; thin to one strong seedling per cane.
    applicability:
      conditions: RHS UK climbing French-bean direct-sowing route; garden soil or a supported large container.
    evidence:
    - source_id: rhs-french
      relation: supports
      locator: Sowing outdoors, Climbing beans; Sowing into pots, climbing varieties
    quantity:
      property: sowing_depth
      unit: cm
      value: 5
      basis: RHS climbing-bean direct sowing, not the California branch.
  - id: pot
    kind: recommendation
    statement: For climbers, use a stable pot at least 75 cm wide and 45 cm deep, with 2.5 m canes.
    applicability:
      conditions: RHS UK climbing French-bean direct-sowing route; garden soil or a supported large container.
    evidence:
    - source_id: rhs-french
      relation: supports
      locator: Sowing into pots, For climbing varieties
    quantity:
      property: minimum_container_width
      unit: cm
      value: 75
      basis: Container also at least 45 cm deep; 2.5 m is cane length, not insertion depth.
  - id: medium
    kind: recommendation
    statement: Use peat-free multipurpose compost for direct sowing in pots.
    applicability:
      conditions: RHS UK climbing French-bean direct-sowing route; garden soil or a supported large container.
    evidence:
    - source_id: rhs-french
      relation: supports
      locator: Sowing into pots, opening paragraph
  relations:
  - predicate: applies_to
    target: /crops/pole-bean.md
---

# Plant climbing French beans: UK direct-sowing route

## Prepare

Use labeled climbing common snap-bean seed, canes and ties, a suitable bed or container, water, and a planting-depth measure. Resolve local frost risk, packet suitability and container drainage before sowing. The pot route also requires the product-label feeding decision in [care](care-for-pole-bean.md#pot-feed).

<a id="site-season"></a>
Choose sunny, well-drained ground; sow after frost risk when soil warms.[^rhs-french]

<a id="support"></a>
Before sowing, tie four or five canes into a wigwam, bases 15 cm apart.[^rhs-french]

<a id="sow"></a>
Sow 5 cm deep beside each cane; thin to one strong seedling per cane.[^rhs-french]

The source permits one or two seeds by each ground cane and two in pots to allow for losses; final thinning is the same.[^rhs-french] Editorial layout check: mark cane positions before planting and ensure the support is stable in the actual exposure. The source does not specify engineering anchorage or wind-load limits; resolve those for a tall crop before using an exposed patio or fabric bag.

## Container branch

<a id="pot"></a>
For climbers, use a stable pot at least 75 cm wide and 45 cm deep, with 2.5 m canes.[^rhs-french]

<a id="medium"></a>
Use peat-free multipurpose compost for direct sowing in pots.[^rhs-french]

Editorial follow-up: label cultivar and sowing date, inspect emergence and support stability, and retain the strongest established plant at each cane. Refer failed emergence to the packet/supplier with temperature and moisture records rather than adopting an unresearched soaking treatment. [Care and investigation](care-for-pole-bean.md) owns watering, nutrition and training. [Crop hub](../crops/pole-bean.md).


[^rhs-french]: [RHS Advice Team — How to grow French beans](https://www.rhs.org.uk/vegetables/french-beans/grow-your-own).
