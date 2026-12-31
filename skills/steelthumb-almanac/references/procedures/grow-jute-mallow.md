---
type: Procedure
title: Grow jute mallow for leaves
description: Separate South African and Kenyan ground transplant guidance, with seed-treatment limitations
  for Corchorus olitorius.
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
  relations:
  - predicate: applies_to
    target: /crops/jute-mallow.md
---

# Grow jute mallow for leaves

For the South African branch, start with identified Corchorus olitorius seedlings at the stated height, a prepared drained soil bed, water and a small lifting tool. Ask the supplier whether the selection is tall or broad and branching before choosing the layout. This procedure starts with seedlings; it does not supply a complete germination protocol.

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

## Actions and follow-up

Use the [shared transplant steps](transplant-african-leafy-vegetables.md) and the layout for the actual variety. Start harvesting when plants are growing well; retain new side growth for subsequent picks. Record regrowth instead of promising the source’s possible repeat-harvest count.

For chewed leaves, inspect both leaf surfaces and nearby stems for caterpillars and fresh feeding damage. Holes alone do not identify armyworms. The cited weed/residue response reduces egg-laying sites; it does not establish control of an active severe infestation. Photograph present larvae for local identification, apply the source-supported hygiene measure, and compare new damage at subsequent checks. Seek local crop protection advice for continuing damage rather than using the manual’s uncalibrated spray recipes.

## Inputs and unresolved routes

Before planting, resolve nutrient inputs through soil assessment and local vegetable fertilizer instructions; no universal fertilizer dose is established here. Daily liters per square metre from the historic source are not adopted as a climate-independent schedule. The Kenyan soak description leaves temperature unspecified; sowing depth, seed-lot dormancy and emergence conditions still need a complete inspected propagation protocol. Named cultivar choice, harvest intervals, food preparation and storage, container geometry and nutrient-solution production remain open. The warm-season source gives no defensible global sowing calendar.

[Crop card](../crops/jute-mallow.md) · [Source scope and irrigation conflict](../sources/african-leafy-vegetables-research.md).

[^wrc-alv-2012]: [Production Guidelines for African Leafy Vegetables — Jansen van Rensburg, van Averbeke, Beletse and Slabbert; WRC TT 536/12 (2012)](https://amanziforfood.co.za/wp-content/uploads/2017/08/PGALV.pdf).

[^worldveg-kenya2024]: [Nancy Rapando, Lukas Pawera, Martin Barare, Carolyne Wangungu and Srinivasan Ramasamy — Agroecological vegetable production: A field manual for Kenya, June 2024](https://www.worldveg.org/wp-content/uploads/2024/06/24-1077_Agroecology-Kenya_compressed-82.pdf).
