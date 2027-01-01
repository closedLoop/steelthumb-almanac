---
type: Procedure
title: Fruit a Field & Forest lion’s mane block
description: Purchased-block opening, environmental care and harvest with a separate DIY handoff.
status: draft
sources:
- id: ff-lion-ready
  title: Field & Forest Products — How to Grow Lion’s Mane from Ready-to-Fruit Blocks; undated instruction
    sheet
  resource: https://fieldforest.net/how-to-grow-lion-s-mane-from-ready-to-fruit-blocks/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: temperature
    kind: recommendation
    statement: For purchased ready-to-fruit blocks, target 55–65°F.
    applicability:
      conditions: Field & Forest purchased ready-to-fruit lion’s mane blocks in a controlled growing space;
        named strain unspecified.
    evidence:
    - source_id: ff-lion-ready
      relation: supports
      locator: Select a growing space
    quantity:
      property: fruiting_temperature
      unit: degF
      basis: Supplier instructions for its purchased ready-to-fruit lion’s mane blocks; not a DIY block
        or named-strain optimum.
      min: 55
      max: 65
  - id: humidity
    kind: recommendation
    statement: The supplier’s overview specifies 70–80% humidity.
    applicability:
      conditions: Field & Forest purchased ready-to-fruit lion’s mane blocks in a controlled growing space;
        named strain unspecified.
    evidence:
    - source_id: ff-lion-ready
      relation: supports
      locator: At a Glance
    quantity:
      property: fruiting_relative_humidity
      unit: '%'
      basis: Supplier instructions for its purchased ready-to-fruit lion’s mane blocks; not a DIY block
        or named-strain optimum.
      min: 70
      max: 80
  - id: light-air
    kind: recommendation
    statement: Provide indirect light or supplemental lighting and regular fresh air exchange.
    applicability:
      conditions: Field & Forest purchased ready-to-fruit lion’s mane blocks in a controlled growing space;
        named strain unspecified.
    evidence:
    - source_id: ff-lion-ready
      relation: supports
      locator: Select a growing space
  - id: side-cuts
    kind: recommendation
    statement: Cut a one-inch X through the bag on each of its four sides.
    applicability:
      conditions: Field & Forest purchased ready-to-fruit lion’s mane blocks in a controlled growing space;
        named strain unspecified.
    evidence:
    - source_id: ff-lion-ready
      relation: supports
      locator: Setting up your Lion’s Mane blocks
    quantity:
      property: side_cut_length
      unit: in
      basis: Supplier instructions for its purchased ready-to-fruit lion’s mane blocks; not a DIY block
        or named-strain optimum.
      value: 1
  - id: bottom-cuts
    kind: recommendation
    statement: Expel excess air, fold the bag top underneath, invert the block and cut two more Xs in
      the exposed bottom.
    applicability:
      conditions: Field & Forest purchased ready-to-fruit lion’s mane blocks in a controlled growing space;
        named strain unspecified.
    evidence:
    - source_id: ff-lion-ready
      relation: supports
      locator: Setting up your Lion’s Mane blocks
    quantity:
      property: additional_bottom_cuts
      unit: cut
      basis: Supplier instructions for its purchased ready-to-fruit lion’s mane blocks; not a DIY block
        or named-strain optimum.
      value: 2
  - id: mist
    kind: recommendation
    statement: When humidity is too low, mist daily with fresh water.
    applicability:
      conditions: Field & Forest purchased ready-to-fruit lion’s mane blocks in a controlled growing space;
        named strain unspecified.
    evidence:
    - source_id: ff-lion-ready
      relation: supports
      locator: Maintaining and monitoring
    quantity:
      property: low_humidity_misting_frequency
      unit: session/day
      basis: Supplier instructions for its purchased ready-to-fruit lion’s mane blocks; not a DIY block
        or named-strain optimum.
      value: 1
  - id: dry
    kind: recommendation
    statement: If developing mushrooms look dry and yellow, increase humidity or misting.
    applicability:
      conditions: Field & Forest purchased ready-to-fruit lion’s mane blocks in a controlled growing space;
        named strain unspecified.
    evidence:
    - source_id: ff-lion-ready
      relation: supports
      locator: Maintaining and monitoring
  - id: tent
    kind: recommendation
    statement: Lift any plastic humidity tent during misting to allow fresh air.
    applicability:
      conditions: Field & Forest purchased ready-to-fruit lion’s mane blocks in a controlled growing space;
        named strain unspecified.
    evidence:
    - source_id: ff-lion-ready
      relation: supports
      locator: Maintaining and monitoring
  - id: harvest
    kind: recommendation
    statement: Harvest when spines reach about a quarter-inch and mushrooms feel spongy under gentle pressure.
    applicability:
      conditions: Field & Forest purchased ready-to-fruit lion’s mane blocks in a controlled growing space;
        named strain unspecified.
    evidence:
    - source_id: ff-lion-ready
      relation: supports
      locator: Lion’s Mane Mushroom harvest and storage
    quantity:
      property: harvest_spine_length
      unit: in
      basis: Supplier instructions for its purchased ready-to-fruit lion’s mane blocks; not a DIY block
        or named-strain optimum.
      value: 0.25
  - id: pick
    kind: recommendation
    statement: Grasp, twist and pull the mushroom from the block.
    applicability:
      conditions: Field & Forest purchased ready-to-fruit lion’s mane blocks in a controlled growing space;
        named strain unspecified.
    evidence:
    - source_id: ff-lion-ready
      relation: supports
      locator: Lion’s Mane Mushroom harvest and storage
  - id: repeat
    kind: recommendation
    statement: For another flush, retain the block in the growing space and maintain conditions.
    applicability:
      conditions: Field & Forest purchased ready-to-fruit lion’s mane blocks in a controlled growing space;
        named strain unspecified.
    evidence:
    - source_id: ff-lion-ready
      relation: supports
      locator: Second and subsequent crops
  relations:
  - predicate: applies_to
    target: /crops/lions-mane.md
  - predicate: applies_to
    target: /systems/indoor-mushroom-fruiting-blocks.md
---

# Fruit a Field & Forest lion’s mane block

Start with a labeled, purchased ready-to-fruit block and its current supplier instructions. Retain the batch identity. Have a clean growing shelf, knife, mister, fresh water, thermometer and hygrometer available. This task does not determine culture identity from appearance or certify a questionable block as fit for food; obtain supplier assessment for unexpected discoloration, odor or stalled growth before proceeding.

## Set up the growing area and block

<a id="temperature"></a>For purchased ready-to-fruit blocks, target 55–65°F.[^ff-lion-ready]

<a id="humidity"></a>The supplier’s overview specifies 70–80% humidity.[^ff-lion-ready]

<a id="light-air"></a>Provide indirect light or supplemental lighting and regular fresh air exchange.[^ff-lion-ready]

<a id="side-cuts"></a>Cut a one-inch X through the bag on each of its four sides.[^ff-lion-ready]

<a id="bottom-cuts"></a>Expel excess air, fold the bag top underneath, invert the block and cut two more Xs in the exposed bottom.[^ff-lion-ready]

Record measured conditions at the block rather than relying only on a room controller display. The humidity range above is the supplier’s overview; its detailed room section says above 70% without supplying an upper limit. Neither statement specifies instrument placement, fan capacity or irrigation volume. Use the [monitoring task](check-lions-mane-fruiting-environment.md) for measurement practice, retaining this product’s settings rather than substituting its M9514 branch.

## Maintain and investigate

<a id="mist"></a>When humidity is too low, mist daily with fresh water.[^ff-lion-ready]

<a id="dry"></a>If developing mushrooms look dry and yellow, increase humidity or misting.[^ff-lion-ready]

<a id="tent"></a>Lift any plastic humidity tent during misting to allow fresh air.[^ff-lion-ready]

Check actual surface moisture, recorded humidity and cover ventilation before acting on yellow color alone. If the surface is already persistently wet or the cause is uncertain, seek supplier assessment instead of automatically adding more water. Record the adjustment and subsequent growth. No pathogen diagnosis or affected-food rescue is established here.

## Harvest and continue

<a id="harvest"></a>Harvest when spines reach about a quarter-inch and mushrooms feel spongy under gentle pressure.[^ff-lion-ready]

<a id="pick"></a>Grasp, twist and pull the mushroom from the block.[^ff-lion-ready]

<a id="repeat"></a>For another flush, retain the block in the growing space and maintain conditions.[^ff-lion-ready]

Record harvest date, condition and measured mass. Follow the separate [refrigeration and preparation task](store-lions-mane.md) with its own source scope; no storage lifetime or uncooked consumption recommendation is supplied here. A repeat flush is an attempt, not a promised count or yield. Obtain disposal guidance for a deteriorating block rather than carrying contamination into another batch.

## Keep DIY blocks separate

The [DIY pellet-block task](start-lions-mane-pellet-block.md#open) now includes its own opening instructions and environmental range. That source uses a different opening pattern and broader environmental ranges. This purchased-block procedure is not evidence that the two materials, cultures or yields are identical. Confirm finishing instructions for the actual DIY lot before transferring this route. See [source comparison](../sources/lions-mane-diy-research.md).

[^ff-lion-ready]: [Field & Forest Products — How to Grow Lion’s Mane from Ready-to-Fruit Blocks; undated instruction sheet](https://fieldforest.net/how-to-grow-lion-s-mane-from-ready-to-fruit-blocks/).

[Crop profile](../crops/lions-mane.md) · [Indoor block system](../systems/indoor-mushroom-fruiting-blocks.md).
