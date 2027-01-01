---
type: Procedure
title: Grow jute mallow for leaves
description: South African and Kenyan transplant branches and a Japanese direct-sown branch for jute mallow,
  with regional limits.
status: draft
sources:
- id: wrc-alv-2012
  title: Production Guidelines for African Leafy Vegetables — Jansen van Rensburg, van Averbeke, Beletse
    and Slabbert; WRC TT 536/12 (2012)
  resource: https://amanziforfood.co.za/wp-content/uploads/2017/08/PGALV.pdf
- id: worldveg-kenya2024
  title: 'Nancy Rapando, Lukas Pawera, Martin Barare, Carolyne Wangungu and Srinivasan Ramasamy — Agroecological
    vegetable production: A field manual for Kenya, June 2024, WorldVeg Publication 24-1077'
  resource: https://worldveg.org/wp-content/uploads/2024/06/24-1077_Agroecology-Kenya_compressed-82.pdf
- id: sakata-moroheiya
  title: Sakata Seed — モロヘイヤ, product code 923083; date unspecified
  resource: https://www.sakataseed.co.jp/product/item/?code=923083
- id: nara-moroheiya
  title: Nara Prefecture — モロヘイヤづくりのポイント; page updated 2026-07-30
  resource: https://www.pref.nara.lg.jp/n120/16298.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use a warm summer growing period and well-drained soil; the manual favors sandy clay loam
      while noting a wider soil range.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Corchorus olitorius for young leafy growth; starts with identified
        transplants.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 20, Water requirements
  - id: stage
    kind: recommendation
    statement: Transplant seedlings about 7–10 cm tall; the manual cautions that older plants establish
      poorly.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Corchorus olitorius for young leafy growth; starts with identified
        transplants.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 20, Sowing and Transplanting
    quantity:
      property: transplant_height
      unit: cm
      min: 7
      max: 10
      basis: Seedling height, not sowing depth or plant spacing.
  - id: tall-spacing
    kind: recommendation
    statement: For tall varieties, space plants 10 cm apart in rows 30–50 cm apart.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Corchorus olitorius for young leafy growth; starts with identified
        transplants.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 20, Management
    quantity:
      property: plant_spacing
      unit: cm
      value: 10
      basis: Tall variety within-row distance; separate row distance 30–50 cm.
  - id: branching-spacing
    kind: recommendation
    statement: For broad varieties with many side shoots, use a 30 × 50 cm layout.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Corchorus olitorius for young leafy growth; starts with identified
        transplants.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 20, Management
    quantity:
      property: plant_spacing
      unit: cm
      value: 30
      basis: Broad branching variety layout; paired row distance 50 cm.
  - id: moisture
    kind: recommendation
    statement: Transplant into wet soil; maintain frequent watering for leaf production, with irrigation
      adjusted to stage, soil and weather.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Corchorus olitorius for young leafy growth; starts with identified
        transplants.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 20, Management; Water requirements
  - id: harvest
    kind: recommendation
    statement: Pick growing tops or cut young growth about 15 cm above ground; renewed side shoots provide
      the next picking opportunity.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Corchorus olitorius for young leafy growth; starts with identified
        transplants.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 20, Harvesting
    quantity:
      property: cutback_height
      unit: cm
      value: 15
      basis: Height above soil for cutback alternative, not length of a harvested shoot.
  - id: pest-check
    kind: recommendation
    statement: Leaf-feeding armyworms are among the listed pests; remove weeds and crop residues to reduce
      their egg-laying sites.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Corchorus olitorius for young leafy growth; starts with identified
        transplants.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 21, Pest and disease
  - id: kenya-soak
    kind: descriptive
    statement: WorldVeg’s Kenyan manual describes a 4–6 hour soak in lukewarm water.
    applicability:
      conditions: WorldVeg June 2024 Kenyan Corchorus olitorius ground-bed guidance; record actual vegetable
        selection and growth habit.
    evidence:
    - source_id: worldveg-kenya2024
      relation: supports
      locator: Printed page 26 (PDF page 30), Seed treatment and Transplanting
    quantity:
      property: seed_soak_duration
      unit: hour
      basis: Duration only; the source supplies no numeric water temperature.
      min: 4
      max: 6
  - id: kenya-stage
    kind: recommendation
    statement: The Kenyan manual transplants seedlings at 4–6 weeks old.
    applicability:
      conditions: WorldVeg June 2024 Kenyan Corchorus olitorius ground-bed guidance; record actual vegetable
        selection and growth habit.
    evidence:
    - source_id: worldveg-kenya2024
      relation: supports
      locator: Printed page 26 (PDF page 30), Seed treatment and Transplanting
    quantity:
      property: transplant_age
      unit: week
      basis: Seedling age; do not substitute for the separate South African height criterion.
      min: 4
      max: 6
  - id: kenya-tall
    kind: recommendation
    statement: For tall varieties, the Kenyan manual uses 15–20 cm between plants and 30–50 cm between
      rows.
    applicability:
      conditions: WorldVeg June 2024 Kenyan Corchorus olitorius ground-bed guidance; record actual vegetable
        selection and growth habit.
    evidence:
    - source_id: worldveg-kenya2024
      relation: supports
      locator: Printed page 26 (PDF page 30), Seed treatment and Transplanting
    quantity:
      property: tall_in_row_spacing
      unit: cm
      basis: Kenyan tall-variety branch; rows remain 30–50 cm apart.
      min: 15
      max: 20
  - id: kenya-broad
    kind: recommendation
    statement: For large broad varieties, it uses 30 cm between plants and 30–50 cm between rows.
    applicability:
      conditions: WorldVeg June 2024 Kenyan Corchorus olitorius ground-bed guidance; record actual vegetable
        selection and growth habit.
    evidence:
    - source_id: worldveg-kenya2024
      relation: supports
      locator: Printed page 26 (PDF page 30), Seed treatment and Transplanting
    quantity:
      property: broad_in_row_spacing
      unit: cm
      basis: Kenyan broad-variety branch; rows remain 30–50 cm apart.
      value: 30
  - id: japan-warm
    kind: recommendation
    statement: Sow once the soil has warmed sufficiently.
    applicability:
      conditions: Japanese moroheiya ground cultivation; identified Corchorus olitorius vegetable seed.
        Supplier sowing route, not a global calendar.
    evidence:
    - source_id: sakata-moroheiya
      relation: supports
      locator: タネまき
  - id: japan-layout
    kind: recommendation
    statement: Use a 1 m bed with 50 cm rows and 25 cm between sowing stations.
    applicability:
      conditions: Japanese moroheiya ground cultivation; identified Corchorus olitorius vegetable seed.
        Supplier sowing route, not a global calendar.
    evidence:
    - source_id: sakata-moroheiya
      relation: supports
      locator: タネまき
    quantity:
      property: sowing_station_spacing
      value: 25
      unit: cm
      basis: Within rows; row spacing 50 cm, bed width 1 m.
  - id: japan-sow
    kind: recommendation
    statement: Sow 3–4 seeds per station about 5 mm deep, lightly cover and press the soil.
    applicability:
      conditions: Japanese moroheiya ground cultivation; identified Corchorus olitorius vegetable seed.
        Supplier sowing route, not a global calendar.
    evidence:
    - source_id: sakata-moroheiya
      relation: supports
      locator: タネまき
    quantity:
      property: sowing_depth
      value: 5
      unit: mm
      basis: Approximate; light cover just hides seed. Seed count is 3–4 per station.
  - id: japan-thin
    kind: recommendation
    statement: At 3–4 true leaves, thin to one plant per station.
    applicability:
      conditions: Japanese moroheiya ground cultivation; identified Corchorus olitorius vegetable seed.
        Supplier sowing route, not a global calendar.
    evidence:
    - source_id: sakata-moroheiya
      relation: supports
      locator: 栽培管理
    quantity:
      property: thinning_true_leaf_stage
      min: 3
      max: 4
      unit: leaf
      basis: True leaves, excluding cotyledons; retain one plant per station.
  - id: japan-water
    kind: recommendation
    statement: Water when the soil is drying.
    applicability:
      conditions: Japanese moroheiya ground cultivation; identified Corchorus olitorius vegetable seed.
        Supplier sowing route, not a global calendar.
    evidence:
    - source_id: nara-moroheiya
      relation: supports
      locator: 一般管理
  relations:
  - predicate: applies_to
    target: /crops/jute-mallow.md
---

# Grow jute mallow for leaves

For the South African branch, start with identified Corchorus olitorius seedlings at the stated height, a prepared drained soil bed, water and a small lifting tool. Ask the supplier whether the selection is tall or broad and branching before choosing the layout. This South African branch starts with seedlings; see the Japanese branch below for direct sowing.

<a id="site"></a>
Use a warm summer growing period and well-drained soil; the manual favors sandy clay loam while noting a wider soil range.[^wrc-alv-2012]

<a id="stage"></a>
Transplant seedlings about 7–10 cm tall; the manual cautions that older plants establish poorly.[^wrc-alv-2012]

<a id="tall-spacing"></a>
For tall varieties, space plants 10 cm apart in rows 30–50 cm apart.[^wrc-alv-2012]

<a id="branching-spacing"></a>
For broad varieties with many side shoots, use a 30 × 50 cm layout.[^wrc-alv-2012]

<a id="moisture"></a>
Transplant into wet soil; maintain frequent watering for leaf production, with irrigation adjusted to stage, soil and weather.[^wrc-alv-2012]

Before using cut material as food, check the [growth-stage and pod/seed boundaries](../guides/jute-mallow-food-stage-boundaries.md). Cutting height alone does not establish food suitability.

<a id="harvest"></a>
Pick growing tops or cut young growth about 15 cm above ground; renewed side shoots provide the next picking opportunity.[^wrc-alv-2012]

<a id="pest-check"></a>
Leaf-feeding armyworms are among the listed pests; remove weeds and crop residues to reduce their egg-laying sites.[^wrc-alv-2012]

## Kenyan seed-treatment and transplant branch

This is a separate regional option from WorldVeg's 2024 Kenyan manual. Retain the source branch in your planting record rather than merging its ages and spacing with the South African recommendations.

<a id="kenya-soak"></a>
WorldVeg’s Kenyan manual describes a 4–6 hour soak in lukewarm water.[^worldveg-kenya2024]

<a id="kenya-stage"></a>
The Kenyan manual transplants seedlings at 4–6 weeks old.[^worldveg-kenya2024]

<a id="kenya-tall"></a>
For tall varieties, the Kenyan manual uses 15–20 cm between plants and 30–50 cm between rows.[^worldveg-kenya2024]

<a id="kenya-broad"></a>
For large broad varieties, it uses 30 cm between plants and 30–50 cm between rows.[^worldveg-kenya2024]

The soak is a description of incomplete source instructions, not a calibrated hot-water treatment. Obtain seed-lot guidance specifying treatment temperature, sowing depth, medium and emergence conditions before starting from seed. Do not substitute boiling water or a longer soak by analogy with another source.

For purchased seedlings, confirm species, habit and age with the supplier; prepare the local soil/nutrient and watering plan, select the Kenyan layout for that habit, and use locally demonstrated root placement. Record survival and new growth before judging establishment. This manual's age criterion does not resolve lifting/root placement or prove a transplant success rate. Preserve the existing South African harvest instructions as a separate source branch; regional harvest timing and cooking still need research.

## Japanese direct-sown ground branch

Obtain labeled vegetable seed matching the supplier guidance, a prepared bed, water and a local soil/nutrient plan. Keep the seed-lot identity and sowing date. This branch starts in the final bed; it does not require lifting seedlings or adopting the Kenyan soak. The source's silence about soaking does not prove every seed lot is nondormant.

<a id="japan-warm"></a>
Sow once the soil has warmed sufficiently.[^sakata-moroheiya]

<a id="japan-layout"></a>
Use a 1 m bed with 50 cm rows and 25 cm between sowing stations.[^sakata-moroheiya]

<a id="japan-sow"></a>
Sow 3–4 seeds per station about 5 mm deep, lightly cover and press the soil.[^sakata-moroheiya]

<a id="japan-thin"></a>
At 3–4 true leaves, thin to one plant per station.[^sakata-moroheiya]

<a id="japan-water"></a>
Water when the soil is drying.[^nara-moroheiya]

Editorial sequence: mark the bed and sowing stations, sow and lightly cover, monitor soil moisture and emergence, then count true leaves before thinning. Record emergence and surviving plants. Avoid combining this layout with either transplant branch. Nara's moisture instruction is a separately attributed regional companion, not a measured irrigation schedule for Sakata's product.

The supplier gives no numeric soil-temperature threshold or emergence deadline here. Resolve season, seed-lot treatment and nutrient inputs with the actual supplier or local extension service; investigate soil moisture, crusting and seed condition if emergence is poor. This route supplies sowing operations and a thinning endpoint, not guaranteed establishment. Container dimensions and protected/soilless recipes remain unresearched.

Continue care using the selected regional source. Existing South African cutting instructions are not automatically Japanese harvest instructions. The [Japanese source review](../sources/jute-mallow-japan-research.md) records a stem-food-use disagreement; the linked stage-boundary guide adds public safety context but does not provide a cooking method.

## Actions and follow-up

Use the [shared transplant steps](transplant-african-leafy-vegetables.md) and the layout for the actual variety. Start harvesting when plants are growing well; retain new side growth for subsequent picks. Record regrowth instead of promising the source’s possible repeat-harvest count.

For chewed leaves, inspect both leaf surfaces and nearby stems for caterpillars and fresh feeding damage. Holes alone do not identify armyworms. The cited weed/residue response reduces egg-laying sites; it does not establish control of an active severe infestation. Photograph present larvae for local identification, apply the source-supported hygiene measure, and compare new damage at subsequent checks. Seek local crop protection advice for continuing damage rather than using the manual’s uncalibrated spray recipes.

## Inputs and unresolved routes

Before planting, resolve nutrient inputs through soil assessment and local vegetable fertilizer instructions; no universal fertilizer dose is established here. Daily liters per square metre from the historic source are not adopted as a climate-independent schedule. The Kenyan soak description leaves temperature unspecified; the Japanese branch now supplies sowing depth and thinning, while seed-lot dormancy and emergence conditions remain unresolved. Named cultivar choice, harvest intervals, food preparation and storage, container geometry and nutrient-solution production remain open. The warm-season source gives no defensible global sowing calendar.

[Crop card](../crops/jute-mallow.md) · [Source scope and irrigation conflict](../sources/african-leafy-vegetables-research.md).

[^wrc-alv-2012]: [Production Guidelines for African Leafy Vegetables — Jansen van Rensburg, van Averbeke, Beletse and Slabbert; WRC TT 536/12 (2012)](https://amanziforfood.co.za/wp-content/uploads/2017/08/PGALV.pdf).

[^worldveg-kenya2024]: [Nancy Rapando, Lukas Pawera, Martin Barare, Carolyne Wangungu and Srinivasan Ramasamy — Agroecological vegetable production: A field manual for Kenya, June 2024](https://www.worldveg.org/wp-content/uploads/2024/06/24-1077_Agroecology-Kenya_compressed-82.pdf).

[^sakata-moroheiya]: [Sakata Seed — モロヘイヤ, product code 923083; date unspecified](https://www.sakataseed.co.jp/product/item/?code=923083).

[^nara-moroheiya]: [Nara Prefecture — モロヘイヤづくりのポイント; page updated 2026-07-30](https://www.pref.nara.lg.jp/n120/16298.html).

For a separately scoped regional branch, see [East New York Farms! market planning](../guides/jute-mallow-northeast-market.md) and [stem cutting above a node](harvest-jute-mallow-northeast.md). Collected stem length is not the South African retained cutting height; no combined harvest schedule is inferred.

One separately sourced preparation option is now available: [Japanese leaf ohitashi](prepare-jute-mallow-ohitashi.md). It requires an accepted culinary leaf lot and does not resolve food-stage assays or crop-specific storage.
