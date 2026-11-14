---
type: Procedure
title: Sow and care for cucamelon
description: A UK nursery route with disclosed cross-source spacing and care.
status: draft
sources:
- id: kings-cucamelon
  title: Kings Seeds — Cucamelon, product 85280
  resource: https://www.kingsseeds.com/85280-Cucamelon
- id: rhsplants-cucamelon
  title: RHS Plants — Cucamelon, SD30001129
  resource: https://www.rhsplants.co.uk/plants/_/cucamelon/classid.2000024345/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: depth
    kind: recommendation
    statement: Kings instructs sowing cucamelon seed on edge, 1.5 cm deep.
    applicability:
      conditions: Product 85280; source imperial equivalent is rounded.
    evidence:
    - source_id: kings-cucamelon
      relation: supports
      locator: Where to Sow
    quantity:
      property: sowing_depth
      unit: cm
      value: 1.5
      basis: Use source metric depth, not an exact conversion from its half-inch text.
  - id: pot
    kind: recommendation
    statement: Use individual 9 cm pots for the Kings nursery branch.
    applicability:
      conditions: Starter pot size, not a final fruiting container.
    evidence:
    - source_id: kings-cucamelon
      relation: supports
      locator: Where to Sow
    quantity:
      property: starter_pot_size
      unit: cm
      value: 9
      basis: Supplier nursery pot designation.
  - id: warmth
    kind: recommendation
    statement: Kings specifies a constant day and night temperature of 21 °C under glass for sowing.
    applicability:
      conditions: Supplier 85280 route; not an inferred outdoor minimum.
    evidence:
    - source_id: kings-cucamelon
      relation: supports
      locator: Where to Sow
    quantity:
      property: nursery_temperature
      unit: degC
      value: 21
      basis: Constant supplier sowing setting.
  - id: transplant
    kind: recommendation
    statement: When plants are about 10 cm tall, harden them off and plant outdoors after frost risk has
      passed.
    applicability:
      conditions: Kings UK route; hardening duration not specified.
    evidence:
    - source_id: kings-cucamelon
      relation: supports
      locator: What to do next
    quantity:
      property: transplant_height
      unit: cm
      value: 10
      basis: Approximate height alongside hardening and frost conditions.
  - id: spacing
    kind: recommendation
    statement: RHS Plants gives 60 cm between cucamelon plants at the final growing site.
    applicability:
      conditions: Retailer final spacing, combined here editorially with Kings nursery guidance.
    evidence:
    - source_id: rhsplants-cucamelon
      relation: supports
      locator: Sowing instructions
    quantity:
      property: plant_spacing
      unit: cm
      value: 60
      basis: Between plants; not container count or row-width evidence.
  - id: care
    kind: recommendation
    statement: Keep cucamelons well watered, especially in dry weather, and train vines up a support.
    applicability:
      conditions: Moist but drained growing medium; amount depends on site.
    evidence:
    - source_id: rhsplants-cucamelon
      relation: supports
      locator: How to care for Cucamelon
  - id: feed
    kind: recommendation
    statement: Begin regular high-potash feeding when flowering starts.
    applicability:
      conditions: Retailer guidance; actual product dilution and interval require its label.
    evidence:
    - source_id: rhsplants-cucamelon
      relation: supports
      locator: How to care for Cucamelon
  relations:
  - predicate: applies_to
    target: /crops/cucamelon.md
---

# Sow and care for cucamelon

Use labeled [cucamelon](../crops/cucamelon.md) seed, seed compost, drained starter pots, warmth, water and labels. The Kings sowing branch below is kept intact; final spacing and care are an editorial combination with RHS Plants directions.

<a id="depth"></a>
Kings instructs sowing cucamelon seed on edge, 1.5 cm deep.[^kings-cucamelon]

<a id="pot"></a>
Use individual 9 cm pots for the Kings nursery branch.[^kings-cucamelon]

<a id="warmth"></a>
Kings specifies a constant day and night temperature of 21 °C under glass for sowing.[^kings-cucamelon]

<a id="transplant"></a>
When plants are about 10 cm tall, harden them off and plant outdoors after frost risk has passed.[^kings-cucamelon]

<a id="spacing"></a>
RHS Plants gives 60 cm between cucamelon plants at the final growing site.[^rhsplants-cucamelon]

<a id="care"></a>
Keep cucamelons well watered, especially in dry weather, and train vines up a support.[^rhsplants-cucamelon]

<a id="feed"></a>
Begin regular high-potash feeding when flowering starts.[^rhsplants-cucamelon]

Editorial sequence: prepare pots, sow at the stated depth, label and inspect compost moisture and emergence. Maintain moisture without leaving the medium waterlogged. Follow the actual packet for seed count and any thinning, which Kings does not specify. At transplant stage, acclimate plants gradually, prepare the final site and move them with the rootball supported. The exact hardening duration needs local conditions rather than an invented interval.

Check growing-medium moisture and drainage before watering; choose labeled feed suitable for the actual soil or compost. Install and secure support before vines become tangled. The nursery pot measurement cannot size a fruiting container.

## Investigate poor establishment

Editorial checks: distinguish no emergence, a collapsed stem and a living slow-growing seedling. Review seed condition, sowing warmth, moisture and drainage before repeating the sowing. Check young plants for feeding damage; RHS Plants specifically flags slugs.[^rhsplants-cucamelon] No disease-free guarantee or diagnosis from slow growth alone is made.

Use [harvest guidance](harvest-cucamelon.md). Container geometry, complete protected-crop pollination and overwintering remain open. [Sources](../sources/cucamelon-research.md).


[^kings-cucamelon]: [Kings Seeds — Cucamelon, product 85280](https://www.kingsseeds.com/85280-Cucamelon).
[^rhsplants-cucamelon]: [RHS Plants — Cucamelon, SD30001129](https://www.rhsplants.co.uk/plants/_/cucamelon/classid.2000024345/).
