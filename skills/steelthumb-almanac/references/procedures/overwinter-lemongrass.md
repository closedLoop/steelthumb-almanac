---
type: Procedure
title: Overwinter a lemongrass pot
description: Retain a tender clump in a bright, temperature-monitored shelter.
status: draft
sources:
- id: rhs-lemongrass
  title: RHS Advice Team — How to Grow Lemon Grass
  resource: https://www.rhs.org.uk/herbs/lemongrass/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: shelter
    kind: recommendation
    statement: For the RHS winter route, bring pots into a bright place before nights fall below 7°C and
      keep the shelter above 7°C.
    applicability:
      conditions: Cymbopogon citratus, RHS UK container/home-garden route.
    evidence:
    - source_id: rhs-lemongrass
      relation: supports
      locator: Winter protection
    quantity:
      property: winter_shelter_temperature_boundary
      unit: degC
      value: 7
      basis: Move before outdoor nights fall below this; maintain indoor temperature above it. Not a frost-kill
        threshold.
  - id: winter-water
    kind: recommendation
    statement: Water sparingly indoors in winter as low light slows growth.
    applicability:
      conditions: Cymbopogon citratus, RHS UK container/home-garden route.
    evidence:
    - source_id: rhs-lemongrass
      relation: supports
      locator: Watering
  - id: cutback
    kind: recommendation
    statement: If space requires autumn trimming, or when spring growth starts, RHS cuts leaves to 5–10
      cm above the base.
    applicability:
      conditions: Cymbopogon citratus, RHS UK container/home-garden route.
    evidence:
    - source_id: rhs-lemongrass
      relation: supports
      locator: Cutting back
    quantity:
      property: foliage_cutback_height
      unit: cm
      min: 5
      max: 10
      basis: Foliage maintenance; distinct from culinary stalk harvest.
  relations:
  - predicate: applies_to
    target: /crops/lemongrass.md
---

# Overwinter a lemongrass pot

Plan space, light and a thermometer before autumn cooling. Retain the plant in its [root-ball-sized container](establish-lemongrass.md#pot). RHS advises gloves when handling sharp mature foliage.[^rhs-lemongrass]

<a id="shelter"></a>
For the RHS winter route, bring pots into a bright place before nights fall below 7°C and keep the shelter above 7°C.[^rhs-lemongrass]

<a id="winter-water"></a>
Water sparingly indoors in winter as low light slows growth.[^rhs-lemongrass]

<a id="cutback"></a>
If space requires autumn trimming, or when spring growth starts, RHS cuts leaves to 5–10 cm above the base.[^rhs-lemongrass]

Check the actual shelter's nightly minimum; an unheated greenhouse is not automatically warm enough. Record moisture and new growth, reduce watering according to slow growth rather than deliberately drying out the root ball, and inspect for [leaf damage or pests](care-for-lemongrass.md#investigate). These monitoring actions implement the source's seasonal guidance; no numeric watering volume is supplied.

The indoor temperature boundary is a protection decision, not an experimentally established mortality threshold or guarantee of winter yield. Keep it separate from California field-cover advice. When warmth returns, resolve gradual outdoor acclimatization and resume active-growth care. If a clump is divided, use the spring [rooted division method](establish-lemongrass.md#divide). No fixed winter harvest schedule or artificial-light prescription is established.

[Crop](../crops/lemongrass.md) · [Sources](../sources/lemongrass-research.md).


[^rhs-lemongrass]: [RHS Advice Team — How to Grow Lemon Grass](https://www.rhs.org.uk/herbs/lemongrass/grow-your-own).
