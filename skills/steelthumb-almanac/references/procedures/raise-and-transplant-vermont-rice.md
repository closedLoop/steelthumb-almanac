---
type: Procedure
title: 'Raise and transplant paddy rice: Vermont example'
description: Akaogi nursery-to-field sequence with explicit missing nursery inputs.
status: draft
sources:
- id: akaogi-rice2009
  title: Takeshi and Linda Akaogi — Rice Growing Manual for the Northeast USA, March 6, 2009
  resource: https://www.sare.org/wp-content/uploads/FNE08-624Akaogiricegrowingmanual.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soak
    kind: recommendation
    statement: Soak seed at 50°F for 7–10 days, replacing water every other day.
    applicability:
      conditions: Akaogi Farm, southeastern Vermont; 2009 historical nursery and paddy-transplant method.
        Regional example, not a universal rice protocol or evidence that the later Maine trial used identical
        settings.
    evidence:
    - source_id: akaogi-rice2009
      relation: supports
      locator: Printed page 7, Raising Seedlings, step 1
    quantity:
      property: soaking_temperature
      unit: °F
      value: 50
      basis: Source route; duration varies with cultivar and temperature.
  - id: tray
    kind: recommendation
    statement: Sow 2–3 seeds per cell in a 128-cell tray using ordinary potting soil.
    applicability:
      conditions: Akaogi Farm, southeastern Vermont; 2009 historical nursery and paddy-transplant method.
        Regional example, not a universal rice protocol or evidence that the later Maine trial used identical
        settings.
    evidence:
    - source_id: akaogi-rice2009
      relation: supports
      locator: Printed page 7, Raising Seedlings, step 2
    quantity:
      property: seeds_per_cell
      unit: seed/cell
      min: 2
      max: 3
      basis: Nursery tray; not seeds per whole flat.
  - id: flood
    kind: recommendation
    statement: After two weeks, fill the lined nursery frames with water to the tops of the plug trays.
    applicability:
      conditions: Akaogi Farm, southeastern Vermont; 2009 historical nursery and paddy-transplant method.
        Regional example, not a universal rice protocol or evidence that the later Maine trial used identical
        settings.
    evidence:
    - source_id: akaogi-rice2009
      relation: supports
      locator: Printed page 8, Raising Seedlings continuation
    quantity:
      property: nursery_flooding_start
      unit: week
      value: 2
      basis: Nursery sequence after sowing; source frame arrangement.
  - id: harden
    kind: recommendation
    statement: During week four, transition seedlings toward outdoor conditions.
    applicability:
      conditions: Akaogi Farm, southeastern Vermont; 2009 historical nursery and paddy-transplant method.
        Regional example, not a universal rice protocol or evidence that the later Maine trial used identical
        settings.
    evidence:
    - source_id: akaogi-rice2009
      relation: supports
      locator: Printed page 8, Hardening
    quantity:
      property: hardening_week
      unit: week
      value: 4
      basis: Nursery sequence, not four weeks after transplanting.
  - id: layout
    kind: recommendation
    statement: Transplant 2–3 plants per hill at 12 × 8 inch spacing.
    applicability:
      conditions: Akaogi Farm, southeastern Vermont; 2009 historical nursery and paddy-transplant method.
        Regional example, not a universal rice protocol or evidence that the later Maine trial used identical
        settings.
    evidence:
    - source_id: akaogi-rice2009
      relation: supports
      locator: Printed page 8, Transplanting
    quantity:
      property: transplant_layout_dimension
      unit: in
      value: 12
      basis: One dimension of a 12 × 8 inch layout; trial starting layout, not an optimum.
  - id: depth
    kind: recommendation
    statement: Set the top of each plug half an inch below the soil surface.
    applicability:
      conditions: Akaogi Farm, southeastern Vermont; 2009 historical nursery and paddy-transplant method.
        Regional example, not a universal rice protocol or evidence that the later Maine trial used identical
        settings.
    evidence:
    - source_id: akaogi-rice2009
      relation: supports
      locator: Printed page 8, Transplanting
    quantity:
      property: plug_top_depth
      unit: in
      value: 0.5
      basis: Measured from soil surface to top of plug, not seed depth or total root depth.
  relations:
  - predicate: applies_to
    target: ../crops/lowland-rice.md
---

# Raise and transplant paddy rice: Vermont example

## Scope and prerequisites

This historical farm route adds a nursery sequence to the [lowland-rice collection](../crops/lowland-rice.md). Use identified rice seed, plug trays, potting medium, a water-retaining nursery frame and a prepared paddy. Confirm local seed suitability and obtain the missing nursery inputs below before treating this as an executable complete protocol. The farm calendar is not a planting calendar for another hemisphere or climate.

## Nursery and transplant sequence

<a id="soak"></a>
Soak seed at 50°F for 7–10 days, replacing water every other day.[^akaogi-rice2009]

<a id="tray"></a>
Sow 2–3 seeds per cell in a 128-cell tray using ordinary potting soil.[^akaogi-rice2009]

<a id="flood"></a>
After two weeks, fill the lined nursery frames with water to the tops of the plug trays.[^akaogi-rice2009]

<a id="harden"></a>
During week four, transition seedlings toward outdoor conditions.[^akaogi-rice2009]

<a id="layout"></a>
Transplant 2–3 plants per hill at 12 × 8 inch spacing.[^akaogi-rice2009]

<a id="depth"></a>
Set the top of each plug half an inch below the soil surface.[^akaogi-rice2009]

## Decisions still required

The inspected directions do not specify seed-cover depth, early nursery watering volume/frequency, or a measurable hardening endpoint. Frame flooding is a later stage; it does not fill the earlier watering gap. Temperature protection and ventilation need to be designed for the actual nursery. The greenhouse is not an aeroponic, hydroponic or aquaponic grain-production route.

Before moving plants, choose a locally suitable weather window and a prepared field with a soil-specific nutrient plan and controllable water. This page does not authorize using untreated nutrient products or a universal fertilizer dose. Field water management, weed control, maturity, cutting and measured drying still need linked, source-qualified tasks.

## Inspect and follow up

Editorial attempt record: retain seed lot, sowing/soaking dates, emerged plants per cell, nursery temperature, water changes, hardening observations, transplant date and actual plug-top depth. If plugs tip over, inspect placement and anchorage before changing depth; record subsequent survival and new growth. No survival percentage or diagnostic deadline is established here.

Keep this rectangular layout separate from the [Maine farm’s square layout](../systems/maine-rice-paddies.md#spacing). The manual’s clear per-cell count does not prove what the later Maine report meant by its ambiguous nursery sentence. [Comparison limits](../guides/lowland-rice-maine-establishment.md) · [Source inspection](../sources/lowland-rice-research.md).


[^akaogi-rice2009]: [Takeshi and Linda Akaogi — Rice Growing Manual for the Northeast USA, March 6, 2009](https://www.sare.org/wp-content/uploads/FNE08-624Akaogiricegrowingmanual.pdf).

For a distinct field-nursery option, see the [New York protocol](raise-rice-diolla-nursery.md) and its [comparison limits](../guides/rice-nursery-trial-new-york.md). These do not retroactively supply missing inputs for this Vermont method.
