---
type: Procedure
title: Raise and establish African nightshade for leaves
description: WorldVeg nursery and home-garden branch with a separate Kenyan field layout.
status: draft
sources:
- id: worldveg-nightshade
  title: AVRDC–The World Vegetable Center, Regional Center for Africa — How to Grow African Nightshade;
    publication date unspecified
  resource: https://avrdc.org/download/project-support/v4pp/training-farmers/1-6-other-gap/1-6-1-production-guides/Grow_African_nightshade.pdf
- id: afa-nightshade
  title: Kenya Agriculture and Food Authority, Horticultural Crops Directorate — African Nightshade (Solanum
    spp.) Growers Manual; publication date unspecified
  resource: https://www.afa.go.ke/wp-content/uploads/2025/05/African-Nigntshades-Growers-Manual.pdf
- id: worldveg-kenya2024
  title: 'Nancy Rapando, Lukas Pawera, Martin Barare, Carolyne Wangungu and Srinivasan Ramasamy — Agroecological
    vegetable production: A field manual for Kenya, June 2024, WorldVeg Publication 24-1077'
  resource: https://worldveg.org/wp-content/uploads/2024/06/24-1077_Agroecology-Kenya_compressed-82.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: nursery-site
    kind: recommendation
    statement: Use a fertile nursery near water; WorldVeg allows dry-season shade but specifies an unshaded
      rainy-season nursery.
    applicability:
      conditions: Identified cultivated African-nightshade vegetable seed for leaves in East African open-ground
        guidance. Species and local selection must be recorded; no wild-plant identification, berry, microgreen
        or raw-leaf food-use claim.
    evidence:
    - source_id: worldveg-nightshade
      relation: supports
      locator: PDF page 1, Nursery preparation
  - id: sow
    kind: recommendation
    statement: Space nursery seed about 1 cm apart in rows 15–20 cm apart; cover lightly with soil and
      water.
    applicability:
      conditions: Identified cultivated African-nightshade vegetable seed for leaves in East African open-ground
        guidance. Species and local selection must be recorded; no wild-plant identification, berry, microgreen
        or raw-leaf food-use claim.
    evidence:
    - source_id: worldveg-nightshade
      relation: supports
      locator: PDF page 1, Sowing and thinning
    quantity:
      property: nursery_row_spacing
      unit: cm
      min: 15
      max: 20
      basis: Nursery rows, not final field spacing; seed interval about 1 cm.
  - id: thin
    kind: recommendation
    statement: Thin crowded nursery seedlings to 2–4 cm apart.
    applicability:
      conditions: Identified cultivated African-nightshade vegetable seed for leaves in East African open-ground
        guidance. Species and local selection must be recorded; no wild-plant identification, berry, microgreen
        or raw-leaf food-use claim.
    evidence:
    - source_id: worldveg-nightshade
      relation: supports
      locator: PDF page 1, Sowing and thinning
    quantity:
      property: nursery_thinned_spacing
      unit: cm
      min: 2
      max: 4
      basis: Nursery plants after emergence.
  - id: harden
    kind: recommendation
    statement: Begin hardening around three weeks after sowing by slightly reducing watering frequency.
    applicability:
      conditions: Identified cultivated African-nightshade vegetable seed for leaves in East African open-ground
        guidance. Species and local selection must be recorded; no wild-plant identification, berry, microgreen
        or raw-leaf food-use claim.
    evidence:
    - source_id: worldveg-nightshade
      relation: supports
      locator: PDF page 1, Transplanting and crop management
    quantity:
      property: approximate_hardening_start
      unit: week
      value: 3
      basis: After sowing; not transplant date.
  - id: ready
    kind: descriptive
    statement: WorldVeg describes transplant readiness at 4–6 weeks with 4–7 true leaves.
    applicability:
      conditions: Identified cultivated African-nightshade vegetable seed for leaves in East African open-ground
        guidance. Species and local selection must be recorded; no wild-plant identification, berry, microgreen
        or raw-leaf food-use claim.
    evidence:
    - source_id: worldveg-nightshade
      relation: supports
      locator: PDF page 1, Transplanting and crop management
    quantity:
      property: transplant_age
      unit: week
      min: 4
      max: 6
      basis: After sowing, together with 4–7 true leaves; regional guidance, not guaranteed growth.
  - id: home-layout
    kind: recommendation
    statement: For repeated home-garden leaf picking, WorldVeg uses 20 × 20 cm plant spacing.
    applicability:
      conditions: Identified cultivated African-nightshade vegetable seed for leaves in East African open-ground
        guidance. Species and local selection must be recorded; no wild-plant identification, berry, microgreen
        or raw-leaf food-use claim.
    evidence:
    - source_id: worldveg-nightshade
      relation: supports
      locator: PDF page 2, opening plant-spacing paragraph
    quantity:
      property: home_garden_square_spacing
      unit: cm
      value: 20
      basis: Within and between rows; home leaf-picking branch.
  - id: afa-layout
    kind: descriptive
    statement: AFA separately specifies 30 cm between transplant rows and 10–15 cm between plants.
    applicability:
      conditions: Identified cultivated African-nightshade vegetable seed for leaves in East African open-ground
        guidance. Species and local selection must be recorded; no wild-plant identification, berry, microgreen
        or raw-leaf food-use claim.
    evidence:
    - source_id: afa-nightshade
      relation: supports
      locator: Printed page 2 (PDF page 4), Transplanting and spacing
    quantity:
      property: afa_transplant_in_row_spacing
      unit: cm
      min: 10
      max: 15
      basis: Separate AFA field branch with 30 cm rows.
  - id: transplant-day
    kind: recommendation
    statement: WorldVeg’s general seedling guidance recommends transplanting on a cloudy day and irrigating
      afterward.
    applicability:
      conditions: General Kenyan vegetable seedling guidance applied editorially to the identified African-nightshade
        nursery branch; not species-specific root placement.
    evidence:
    - source_id: worldveg-kenya2024
      relation: supports
      locator: Printed page 14 (PDF page 18), 3.4 Healthy seedling production, Hardening off
  relations:
  - predicate: applies_to
    target: ../crops/african-nightshade-vegetables.md
---

# Raise and establish African nightshade for leaves

Start with labeled [cultivated vegetable seed](../crops/african-nightshade-vegetables.md), a prepared nursery, water and a destination bed. Keep seed-lot and species identity throughout. Resolve local season and [soil/nutrient preparation](tend-african-nightshade.md#soil-test) before sowing. Do not use the calendar intervals below as a frost-tolerance claim.

<a id="nursery-site"></a>
Use a fertile nursery near water; WorldVeg allows dry-season shade but specifies an unshaded rainy-season nursery.[^worldveg-nightshade]

<a id="sow"></a>
Space nursery seed about 1 cm apart in rows 15–20 cm apart; cover lightly with soil and water.[^worldveg-nightshade]

<a id="thin"></a>
Thin crowded nursery seedlings to 2–4 cm apart.[^worldveg-nightshade]

<a id="harden"></a>
Begin hardening around three weeks after sowing by slightly reducing watering frequency.[^worldveg-nightshade]

<a id="ready"></a>
WorldVeg describes transplant readiness at 4–6 weeks with 4–7 true leaves.[^worldveg-nightshade]

<a id="home-layout"></a>
For repeated home-garden leaf picking, WorldVeg uses 20 × 20 cm plant spacing.[^worldveg-nightshade]

<a id="afa-layout"></a>
AFA separately specifies 30 cm between transplant rows and 10–15 cm between plants.[^afa-nightshade]

The layouts serve different source contexts. Choose and record one rather than averaging them. WorldVeg also describes wider commercial/seed-production planting, which is outside this home leaf-picking branch. AFA’s nursery-readiness wording differs; this page retains the WorldVeg branch instead of merging its leaf count with AFA’s date.

## Transplant day

<a id="transplant-day"></a>
WorldVeg’s general seedling guidance recommends transplanting on a cloudy day and irrigating afterward.[^worldveg-kenya2024]

The nursery directions give light soil cover but no numerical seed depth. Lifting, root placement and irrigation amount remain incomplete. Obtain the actual planting-stock instructions/local extension guidance for these operations before transplanting. Record actual age, true leaves and losses, then continue [care and investigation](tend-african-nightshade.md). No complete transplant-placement method or pot layout is claimed. A separate [Truelove Managu indoor branch](start-managu-truelove.md) supplies named-product seed depth and frost-relative timing; those settings do not replace this nursery layout.


[^worldveg-nightshade]: [AVRDC–The World Vegetable Center, Regional Center for Africa — How to Grow African Nightshade; publication date unspecified](https://avrdc.org/download/project-support/v4pp/training-farmers/1-6-other-gap/1-6-1-production-guides/Grow_African_nightshade.pdf).
[^afa-nightshade]: [Kenya Agriculture and Food Authority, Horticultural Crops Directorate — African Nightshade (Solanum spp.) Growers Manual; publication date unspecified](https://www.afa.go.ke/wp-content/uploads/2025/05/African-Nigntshades-Growers-Manual.pdf).

[^worldveg-kenya2024]: [Nancy Rapando, Lukas Pawera, Martin Barare, Carolyne Wangungu and Srinivasan Ramasamy — Agroecological vegetable production: A field manual for Kenya, June 2024, WorldVeg Publication 24-1077](https://worldveg.org/wp-content/uploads/2024/06/24-1077_Agroecology-Kenya_compressed-82.pdf).
