---
type: Procedure
title: Establish kacholam in Kerala-style beds
description: Regional field branch kept separate from Singapore container settings.
status: draft
sources:
- id: kau-plant
  title: 'KAU Agri-Infotech — Kacholam: landplant'
  resource: https://www.celkau.in/Crops/medicinal/Kacholam/landplant.php
- id: kau-climate
  title: 'KAU Agri-Infotech — Kacholam: climate'
  resource: https://www.celkau.in/Crops/medicinal/Kacholam/climate.php
- id: kau-feed
  title: 'KAU Agri-Infotech — Kacholam: manuring'
  resource: https://www.celkau.in/Crops/medicinal/Kacholam/manuring.php
- id: kau-care
  title: 'KAU Agri-Infotech — Kacholam: aftercultivation'
  resource: https://www.celkau.in/Crops/medicinal/Kacholam/aftercultivation.php
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: recommendation
    statement: Use well-developed healthy rhizomes with at least one viable sprout or bud.
    applicability:
      conditions: KAU Kerala kacholam route.
    evidence:
    - source_id: kau-plant
      relation: supports
      locator: Seed Materials; Planting
    quantity:
      property: minimum_viable_buds
      unit: bud/rhizome
      value: 1
      basis: Planting piece minimum, not multiplication rate.
  - id: season
    kind: recommendation
    statement: KAU places planting with May pre-monsoon showers.
    applicability:
      conditions: Kerala seasonal guidance; not a global calendar.
    evidence:
    - source_id: kau-climate
      relation: supports
      locator: Season
  - id: planting
    kind: recommendation
    statement: Plant bud-up in 4–5 cm deep pits at 20 × 15 cm spacing.
    applicability:
      conditions: Kerala bed geometry; spacing axes not separately labeled by source.
    evidence:
    - source_id: kau-plant
      relation: supports
      locator: Planting
    quantity:
      property: planting_pit_depth
      unit: cm
      min: 4
      max: 5
      basis: Pit depth; 20 × 15 cm layout.
  - id: basal
    kind: recommendation
    statement: KAU specifies 20 tonnes per hectare of farmyard manure or compost as a basal amendment.
    applicability:
      conditions: Kerala field recommendation; not a pot dose or complete nutrient balance.
    evidence:
    - source_id: kau-feed
      relation: supports
      locator: Fertilizer Application
    quantity:
      property: basal_amendment_rate
      unit: t/ha
      value: 20
      basis: Farmyard manure or compost; field area basis.
  - id: care
    kind: recommendation
    statement: Weed as needed, earth up at the first two weedings, and avoid standing water in the beds.
    applicability:
      conditions: KAU bed maintenance; nutrient timing requires separate clarification.
    evidence:
    - source_id: kau-care
      relation: supports
      locator: Weeding
  relations:
  - predicate: applies_to
    target: /crops/sand-ginger.md
---

# Establish kacholam in Kerala-style beds

<a id="stock"></a>
Use well-developed healthy rhizomes with at least one viable sprout or bud.[^kau-plant]

<a id="season"></a>
KAU places planting with May pre-monsoon showers.[^kau-climate]

<a id="planting"></a>
Plant bud-up in 4–5 cm deep pits at 20 × 15 cm spacing.[^kau-plant]

<a id="basal"></a>
KAU specifies 20 tonnes per hectare of farmyard manure or compost as a basal amendment.[^kau-feed]

<a id="care"></a>
Weed as needed, earth up at the first two weedings, and avoid standing water in the beds.[^kau-care]

Have labeled stock, prepared drained loamy beds, suitable amendment and a local nutrient plan. Editorial implementation: measure the bed and planting positions, make pits, set budded stock, cover and record date and material. Plan working access and rainfall drainage before planting. KAU's preparation page describes earlier pre-monsoon bed preparation; use local rainfall and readiness, not the calendar alone.

The fertilizer page names an N/P₂O₅/K₂O program at the first and second weedings but does not clearly state the split allocation. Obtain clarification and a locally appropriate soil-based product calculation before applying it; do not double the stated program by assumption. The source catalog records this unresolved input. This limits the page to establishment and maintenance structure rather than a complete commercial nutrient program.

Check new growth and moisture after rain. For persistent decline, distinguish saturated beds from dry soil and refer unexplained rhizome decay for local diagnosis. The [pot procedure's observational checks](grow-sand-ginger-in-pots.md#investigate-decline) can organize that inspection, but its pot settings do not replace this field layout. Document any transfer as an adaptation.

[Harvest by regional endpoint](harvest-sand-ginger.md) · [Sand ginger hub](../crops/sand-ginger.md).


[^kau-plant]: [KAU Agri-Infotech — Kacholam: landplant](https://www.celkau.in/Crops/medicinal/Kacholam/landplant.php).
[^kau-climate]: [KAU Agri-Infotech — Kacholam: climate](https://www.celkau.in/Crops/medicinal/Kacholam/climate.php).
[^kau-feed]: [KAU Agri-Infotech — Kacholam: manuring](https://www.celkau.in/Crops/medicinal/Kacholam/manuring.php).
[^kau-care]: [KAU Agri-Infotech — Kacholam: aftercultivation](https://www.celkau.in/Crops/medicinal/Kacholam/aftercultivation.php).
