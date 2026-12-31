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
- id: shep-nightshade2019
  title: MOALF, AFA/HCD and JICA, SHEP PLUS — Black Nightshade Production, revised 2019, Version 6
  resource: https://www.jica.go.jp/project/english/kenya/015/materials/c8h0vm0000f7o8cj-att/materials_19.pdf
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
  - id: direct-depth
    kind: recommendation
    statement: WorldVeg’s Kenyan manual specifies direct sowing into prepared beds at 0.5–1 cm depth.
    applicability:
      conditions: Kenyan open-ground guidance for identified cultivated African-nightshade vegetables
        grown for leaves; species and selection recorded. No wild identification or berry-food claim.
    evidence:
    - source_id: worldveg-kenya2024
      relation: supports
      locator: African nightshade, Seeding and planting, printed page 16 (PDF page 20)
    quantity:
      property: sowing_depth
      unit: cm
      basis: Below prepared bed surface; direct seed, not transplant placement.
      min: 0.5
      max: 1
  - id: direct-rows
    kind: recommendation
    statement: SHEP PLUS drills direct-sown seed thinly in rows 30–40 cm apart.
    applicability:
      conditions: Kenyan open-ground guidance for identified cultivated African-nightshade vegetables
        grown for leaves; species and selection recorded. No wild identification or berry-food claim.
    evidence:
    - source_id: shep-nightshade2019
      relation: supports
      locator: 3.3.2 Recommended Spacing, slide 11/23, PDF page 24
    quantity:
      property: direct_sown_row_spacing
      unit: cm
      basis: Between direct-sown rows; separate from the transplant layouts.
      min: 30
      max: 40
  - id: direct-emergence
    kind: descriptive
    statement: SHEP PLUS reports germination in 4–7 days.
    applicability:
      conditions: Kenyan open-ground guidance for identified cultivated African-nightshade vegetables
        grown for leaves; species and selection recorded. No wild identification or berry-food claim.
    evidence:
    - source_id: shep-nightshade2019
      relation: supports
      locator: 3.3.2 Recommended Spacing, slide 11/23, PDF page 24
    quantity:
      property: reported_germination_interval
      unit: day
      basis: After sowing in the source context; not a guarantee for every seed lot or temperature.
      min: 4
      max: 7
  - id: direct-thin
    kind: recommendation
    statement: SHEP PLUS thins direct-sown seedlings to 15 cm between plants after 30 days.
    applicability:
      conditions: Kenyan open-ground guidance for identified cultivated African-nightshade vegetables
        grown for leaves; species and selection recorded. No wild identification or berry-food claim.
    evidence:
    - source_id: shep-nightshade2019
      relation: supports
      locator: 3.3.2 Recommended Spacing, slide 11/23, PDF page 24
    quantity:
      property: thinned_in_row_spacing
      unit: cm
      basis: Within direct-sown rows; source timing is 30 days after sowing.
      value: 15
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

## Direct-sown Kenyan bed alternative

Choose direct sowing before beginning the nursery sequence above. Obtain labeled vegetable seed, a prepared fine seedbed, a local soil/nutrient plan and a reliable water source. This branch combines separately attributed instructions from two Kenyan manuals; the combination has not been field-tested here.

<a id="direct-depth"></a>
WorldVeg’s Kenyan manual specifies direct sowing into prepared beds at 0.5–1 cm depth.[^worldveg-kenya2024]

<a id="direct-rows"></a>
SHEP PLUS drills direct-sown seed thinly in rows 30–40 cm apart.[^shep-nightshade2019]

<a id="direct-emergence"></a>
SHEP PLUS reports germination in 4–7 days.[^shep-nightshade2019]

<a id="direct-thin"></a>
SHEP PLUS thins direct-sown seedlings to 15 cm between plants after 30 days.[^shep-nightshade2019]

Editorial task sequence: mark the chosen rows, sow, cover to the selected source depth, and record the date and seed lot. Use the [moisture and waterlogging checks](tend-african-nightshade.md) while seedlings establish. Thin the direct-sown stand using its own spacing; do not apply the home-transplant square layout at the same time. Continue [leaf harvest](harvest-african-nightshade-leaves.md) when the supported harvest criteria are met.

The reported germination interval is a check-in point, not a re-sowing deadline. If emergence is poor, inspect moisture, surface crusting and seed condition before changing the sowing date or rate; these are investigation prompts, not a confirmed diagnosis. Record emergence and losses. Exact irrigation quantities, local sowing season and nutrient inputs remain site decisions. Direct sowing avoids the unresolved lifting/root-placement operation; it does not establish species-specific cooking or suitability for other climates and controlled systems.

## Transplant day

<a id="transplant-day"></a>
WorldVeg’s general seedling guidance recommends transplanting on a cloudy day and irrigating afterward.[^worldveg-kenya2024]

The nursery directions give light soil cover but no numerical seed depth. The [Kenyan transfer branch](transplant-african-leafy-vegetables.md#kenya-afternoon) supplies soil-retaining lifting and watering-in guidance. Exact root placement and irrigation amount remain incomplete. Obtain the actual planting-stock instructions/local extension guidance for these operations before transplanting. Record actual age, true leaves and losses, then continue [care and investigation](tend-african-nightshade.md). No complete transplant-placement method or pot layout is claimed. A separate [Truelove Managu indoor branch](start-managu-truelove.md) supplies named-product seed depth and frost-relative timing; those settings do not replace this nursery layout.


[^worldveg-nightshade]: [AVRDC–The World Vegetable Center, Regional Center for Africa — How to Grow African Nightshade; publication date unspecified](https://avrdc.org/download/project-support/v4pp/training-farmers/1-6-other-gap/1-6-1-production-guides/Grow_African_nightshade.pdf).
[^afa-nightshade]: [Kenya Agriculture and Food Authority, Horticultural Crops Directorate — African Nightshade (Solanum spp.) Growers Manual; publication date unspecified](https://www.afa.go.ke/wp-content/uploads/2025/05/African-Nigntshades-Growers-Manual.pdf).

[^worldveg-kenya2024]: [Nancy Rapando, Lukas Pawera, Martin Barare, Carolyne Wangungu and Srinivasan Ramasamy — Agroecological vegetable production: A field manual for Kenya, June 2024, WorldVeg Publication 24-1077](https://worldveg.org/wp-content/uploads/2024/06/24-1077_Agroecology-Kenya_compressed-82.pdf).

[^shep-nightshade2019]: [MOALF, AFA/HCD and JICA, SHEP PLUS — Black Nightshade Production, revised 2019, Version 6](https://www.jica.go.jp/project/english/kenya/015/materials/c8h0vm0000f7o8cj-att/materials_19.pdf).
