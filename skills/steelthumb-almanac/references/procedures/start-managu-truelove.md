---
type: Procedure
title: Start Truelove Managu for a frost-free field season
description: Supplier-specific Solanum scabrum sowing and field-spacing branch with diaspora grower credit.
status: draft
sources:
- id: truelove-managu
  title: Truelove Seeds — Managu (Kenyan Nightshade Leaf), Solanum scabrum; supplier planting notes and
    grower credit
  resource: https://trueloveseeds.com/products/copy-of-mnavu-leafy-green-nightshade
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: descriptive
    statement: Truelove labels this Managu seed Solanum scabrum and describes it as originating in Kenya.
    applicability:
      conditions: Truelove Seeds Managu (Kenyan Nightshade Leaf) product labeled Solanum scabrum, cooler-climate
        indoor-start branch. Not a registered cultivar claim, all nightshades or all climates.
    evidence:
    - source_id: truelove-managu
      relation: supports
      locator: Product heading and description
  - id: grower-credit
    kind: descriptive
    statement: The supplier credits Paul Mauti and Estache Sibomana, Kenyan and Burundian farmers growing
      in Mason, Michigan.
    applicability:
      conditions: Truelove Seeds Managu (Kenyan Nightshade Leaf) product labeled Solanum scabrum, cooler-climate
        indoor-start branch. Not a registered cultivar claim, all nightshades or all climates.
    evidence:
    - source_id: truelove-managu
      relation: supports
      locator: Description, paragraph beginning Managu was grown for Truelove Seeds
  - id: depth
    kind: recommendation
    statement: For its indoor-start branch, sow seed ¼ inch deep.
    applicability:
      conditions: Truelove Seeds Managu (Kenyan Nightshade Leaf) product labeled Solanum scabrum, cooler-climate
        indoor-start branch. Not a registered cultivar claim, all nightshades or all climates.
    evidence:
    - source_id: truelove-managu
      relation: supports
      locator: Planting / harvesting notes
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: Named supplier indoor-start branch.
  - id: timing
    kind: recommendation
    statement: Start indoors 3–4 weeks before the last frost.
    applicability:
      conditions: Truelove Seeds Managu (Kenyan Nightshade Leaf) product labeled Solanum scabrum, cooler-climate
        indoor-start branch. Not a registered cultivar claim, all nightshades or all climates.
    evidence:
    - source_id: truelove-managu
      relation: supports
      locator: Planting / harvesting notes
    quantity:
      property: indoor_sowing_lead_time
      unit: week
      min: 3
      max: 4
      basis: Before expected local last frost; supplier cooler-climate branch.
  - id: field
    kind: recommendation
    statement: Transplant 2–3 feet apart when soil is warm after frost.
    applicability:
      conditions: Truelove Seeds Managu (Kenyan Nightshade Leaf) product labeled Solanum scabrum, cooler-climate
        indoor-start branch. Not a registered cultivar claim, all nightshades or all climates.
    evidence:
    - source_id: truelove-managu
      relation: supports
      locator: Planting / harvesting notes
    quantity:
      property: field_plant_spacing
      unit: ft
      min: 2
      max: 3
      basis: Supplier plant spacing; separate row spacing and numeric soil-temperature threshold unspecified.
  relations:
  - predicate: applies_to
    target: ../crops/african-nightshade-vegetables.md
---

# Start Truelove Managu for a frost-free field season

## Select and retain planting material

This is one named product branch within [African nightshade vegetables](../crops/african-nightshade-vegetables.md). Retain the actual supplier label and seed lot; the product name is not an independently established cultivar identity.

<a id="material"></a>
Truelove labels this Managu seed Solanum scabrum and describes it as originating in Kenya.[^truelove-managu]

<a id="grower-credit"></a>
The supplier credits Paul Mauti and Estache Sibomana, Kenyan and Burundian farmers growing in Mason, Michigan.[^truelove-managu]

## Indoor start and destination

<a id="depth"></a>
For its indoor-start branch, sow seed ¼ inch deep.[^truelove-managu]

<a id="timing"></a>
Start indoors 3–4 weeks before the last frost.[^truelove-managu]

<a id="field"></a>
Transplant 2–3 feet apart when soil is warm after frost.[^truelove-managu]

Obtain a suitable nursery medium, watering/light instructions and local frost estimate before sowing. The product page does not specify those settings, a numerical soil-temperature threshold, or root placement at transplanting. These remain inputs, not invented settings. Its field spacing is kept separate from the denser [WorldVeg home-garden layout](raise-african-nightshade.md#home-layout). No claim that one is optimal or equivalent is made.

A separate outdoor-nursery anecdote on the supplier page describes other growers’ practice; it is not folded into this indoor branch. The supplier’s maturity card lacks a starting event, so no generic maturity countdown is adopted.

## Connect care and harvest

The [WorldVeg nursery/hardening and transplant-day guidance](raise-african-nightshade.md) and [Kenyan care/investigation](tend-african-nightshade.md) can inform further planning, but transferring them to this supplier branch is an editorial adaptation. Record the actual seed lot, sowing date, cover, nursery conditions, field spacing and losses. Investigate failed emergence from those records; unexplained collapse needs local diagnosis.

Continue to [tender-shoot harvest](harvest-african-nightshade-leaves.md) once established. Species-appropriate cooking remains separately unresolved. The supplier’s berry and medicinal statements are not adopted. [Sources and scope](../sources/african-nightshade-research.md).


[^truelove-managu]: [Truelove Seeds — Managu (Kenyan Nightshade Leaf), Solanum scabrum; supplier planting notes and grower credit](https://trueloveseeds.com/products/copy-of-mnavu-leafy-green-nightshade).

The [culinary-source comparison](../guides/african-nightshade-culinary-sources.md) distinguishes a Tanzanian S. villosum recipe from unspecified-species leaf guidance; a complete S. scabrum cooking route remains open.
