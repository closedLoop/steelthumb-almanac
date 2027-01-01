---
type: Procedure
title: Grow spider plant (leaf vegetable) for leaves
description: Separate South African transplant and Kenyan direct-sown soil-bed routes for identified Cleome
  gynandra leaf vegetables.
status: draft
sources:
- id: wrc-alv-2012
  title: Production Guidelines for African Leafy Vegetables — Jansen van Rensburg, van Averbeke, Beletse
    and Slabbert; WRC TT 536/12 (2012)
  resource: https://amanziforfood.co.za/wp-content/uploads/2017/08/PGALV.pdf
- id: bvat-spider-guide
  title: Biovision Africa Trust and Ecological Organic Agriculture Initiative — Spider Plant Growing Guide;
    publication date unspecified
  resource: https://eoai-africa.org/wp-content/uploads/2020/03/Spider-plant.pdf
- id: infonet-spider
  title: Infonet Biovision — Spider plant (revised); publication date unspecified
  resource: https://infonet-biovision.org/indigenous-plants/spider-plant-revised
- id: worldveg-kenya2024
  title: Rapando, Pawera, Barare, Wangungu and Ramasamy — Agroecological vegetable production;
    A field manual for Kenya (June 2024)
  resource: https://www.worldveg.org/wp-content/uploads/2024/06/24-1077_Agroecology-Kenya_compressed-82.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Grow in the warm season; the manual reports poor growth below 15 °C.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Cleome gynandra leaf crop; starting route is identified seedlings.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 18, Management
    quantity:
      property: poor_growth_below_temperature
      unit: degC
      value: 15
      basis: Ambient growing-season context; source does not define a calibrated air/soil measurement
        method.
  - id: soil
    kind: recommendation
    statement: Choose soil rich in organic matter; the manual favors sandy loam and advises weeding between
      the rows.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Cleome gynandra leaf crop; starting route is identified seedlings.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 18, Management
  - id: spacing
    kind: recommendation
    statement: Set plants 15 cm apart in rows 25–50 cm apart, taking care not to damage the taproots during
      transplanting.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Cleome gynandra leaf crop; starting route is identified seedlings.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 18, Transplant/thinning
    quantity:
      property: plant_spacing
      unit: cm
      value: 15
      basis: Within-row distance; separate row distance is 25–50 cm.
  - id: moisture
    kind: recommendation
    statement: Transplant into wet soil and provide water through growth, adjusting irrigation for stage,
      soil and weather.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Cleome gynandra leaf crop; starting route is identified seedlings.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed pp. 18–19, Water requirements
  - id: harvest
    kind: recommendation
    statement: Harvest individual leaves or growing tips; the cutback alternative leaves shoots 10–40
      cm above the ground to produce side shoots.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Cleome gynandra leaf crop; starting route is identified seedlings.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 19, Harvesting
    quantity:
      property: cutback_height
      unit: cm
      min: 10
      max: 40
      basis: Alternative cutback range above soil; source does not assign one height to every cultivar
        or stage.
  - id: bagrada
    kind: recommendation
    statement: Bagrada bugs feed on young leaves; inspect white puncture patches beginning near leaf edges
      for aggregations of adults or nymphs.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Cleome gynandra leaf crop; starting route is identified seedlings.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 19, Pest and disease
  - id: response
    kind: recommendation
    statement: Monitor frequently, remove old crop debris and weeds, and handpick confirmed bagrada bugs
      to reduce damage, especially on young plants.
    applicability:
      conditions: South African homestead soil-bed guidance, WRC 2012; labeled vegetable planting material,
        not wild-plant identification. Cleome gynandra leaf crop; starting route is identified seedlings.
    evidence:
    - source_id: wrc-alv-2012
      relation: supports
      locator: Printed p. 19, Control pests and diseases
  - id: kenya-sow
    kind: recommendation
    statement: Sow directly 1 cm deep in rows 30 cm apart.
    applicability:
      conditions: BvAT/EOA Kenyan direct-sown Cleome gynandra leaf-vegetable beds; labeled cultivated
        seed, not wild identification.
    evidence:
    - source_id: bvat-spider-guide
      relation: supports
      locator: PDF page 2, section 4 Propagation and Planting; thinning attributed to EcoPort
    quantity:
      property: sowing_depth
      unit: cm
      basis: Below prepared seedbed surface; separate row spacing is 30 cm.
      value: 1
  - id: kenya-emergence
    kind: descriptive
    statement: The guide reports emergence 6–8 days after sowing.
    applicability:
      conditions: BvAT/EOA Kenyan direct-sown Cleome gynandra leaf-vegetable beds; labeled cultivated
        seed, not wild identification.
    evidence:
    - source_id: bvat-spider-guide
      relation: supports
      locator: PDF page 2, section 4 Propagation and Planting; thinning attributed to EcoPort
    quantity:
      property: reported_emergence_interval
      unit: day
      basis: After sowing; advisory interval, not guaranteed for every seed lot.
      min: 6
      max: 8
  - id: kenya-thin
    kind: recommendation
    statement: Three weeks after emergence, thin to 10–15 cm between plants.
    applicability:
      conditions: BvAT/EOA Kenyan direct-sown Cleome gynandra leaf-vegetable beds; labeled cultivated
        seed, not wild identification.
    evidence:
    - source_id: bvat-spider-guide
      relation: supports
      locator: PDF page 2, section 4 Propagation and Planting; thinning attributed to EcoPort
    quantity:
      property: thinned_in_row_spacing
      unit: cm
      basis: Within direct-sown rows; timing starts at emergence, not sowing.
      min: 10
      max: 15
  - id: kenya-water
    kind: recommendation
    statement: Sow at the onset of rains; water during vegetative growth when rainfall is inadequate.
    applicability:
      conditions: BvAT/EOA Kenyan direct-sown Cleome gynandra leaf-vegetable beds; labeled cultivated
        seed, not wild identification.
    evidence:
    - source_id: bvat-spider-guide
      relation: supports
      locator: PDF page 2, section 4 Propagation and Planting; thinning attributed to EcoPort
  - id: kenya-cutback
    kind: recommendation
    statement: For the Kenyan monocrop branch, cut tops 10 cm above the soil to encourage side shoots.
    applicability:
      conditions: BvAT/EOA advisory for cultivated Cleome gynandra leaf vegetables in soil beds;
        cultivar and first-cut stage unspecified.
    evidence:
    - source_id: bvat-spider-guide
      relation: supports
      locator: PDF page 1, section 7 Harvesting and Post-harvest Management
    quantity:
      property: cutback_height
      unit: cm
      value: 10
      basis: Remaining height above ground in the monocrop harvest branch.
  - id: kenya-repeat
    kind: descriptive
    statement: Repeat harvests depend on soil fertility and moisture; the guide supplies no fixed interval.
    applicability:
      conditions: BvAT/EOA advisory for cultivated Cleome gynandra leaf vegetables in soil beds.
    evidence:
    - source_id: bvat-spider-guide
      relation: supports
      locator: PDF page 1, section 7 Harvesting and Post-harvest Management
  - id: kenya-moisture
    kind: recommendation
    statement: Keep soil moist without making it soggy, watering especially during dry periods.
    applicability:
      conditions: WorldVeg 2024 Kenyan Cleome gynandra soil-grown vegetable guidance; not a measured irrigation dose.
    evidence:
    - source_id: worldveg-kenya2024
      relation: supports
      locator: Printed p. 18, Soil, nutrient, and water management
  - id: infonet-first-harvest
    kind: descriptive
    statement: Infonet describes thinning at 15 cm plant height as a first harvest.
    applicability:
      conditions: Infonet cultivated Cleome gynandra leaf-vegetable guidance; cultivar and seed-lot age unspecified.
    evidence:
    - source_id: infonet-spider
      relation: supports
      locator: Harvest, post-harvest practices and markets — Harvesting, first paragraph
    quantity:
      property: thinning_harvest_plant_height
      unit: cm
      value: 15
      basis: Plant height before thinning; not remaining stem height after cutting.
  - id: infonet-pick
    kind: descriptive
    statement: After thinning, Infonet describes top-shoot picking and harvesting tender leaves and young shoots.
    applicability:
      conditions: Infonet cultivated Cleome gynandra leaf-vegetable guidance; selective harvest alternative, not a cutback-height rule.
    evidence:
    - source_id: infonet-spider
      relation: supports
      locator: Harvest, post-harvest practices and markets — Harvesting, first paragraph
  relations:
  - predicate: applies_to
    target: /crops/spider-plant.md
---

# Grow spider plant (leaf vegetable) for leaves

For the South African transplant branch, start with identified Cleome gynandra vegetable seedlings, an organic-rich soil bed, water and a small lifting tool. “Spider plant” alone is insufficient material identification: this procedure only applies to the scientific identity named here. Do not use it as an identification guide for a wild or ornamental plant. Obtain seedlings locally for this branch, or use the separately attributed Kenyan direct-sown branch below.

<a id="season"></a>
Grow in the warm season; the manual reports poor growth below 15 °C.[^wrc-alv-2012]

<a id="soil"></a>
Choose soil rich in organic matter; the manual favors sandy loam and advises weeding between the rows.[^wrc-alv-2012]

<a id="spacing"></a>
Set plants 15 cm apart in rows 25–50 cm apart, taking care not to damage the taproots during transplanting.[^wrc-alv-2012]

<a id="moisture"></a>
Transplant into wet soil and provide water through growth, adjusting irrigation for stage, soil and weather.[^wrc-alv-2012]

<a id="harvest"></a>
Harvest individual leaves or growing tips; the cutback alternative leaves shoots 10–40 cm above the ground to produce side shoots.[^wrc-alv-2012]

<a id="bagrada"></a>
Bagrada bugs feed on young leaves; inspect white puncture patches beginning near leaf edges for aggregations of adults or nymphs.[^wrc-alv-2012]

<a id="response"></a>
Monitor frequently, remove old crop debris and weeds, and handpick confirmed bagrada bugs to reduce damage, especially on young plants.[^wrc-alv-2012]

## Kenyan direct-sown bed branch

Use labeled Cleome gynandra vegetable seed and prepare a weed-free, fine seedbed. Resolve local soil/nutrient inputs and water access first. This branch starts from seed and does not require transplanting. Its source is a Kenyan practical guide, not a cultivar-specific trial.

<a id="kenya-sow"></a>
Sow directly 1 cm deep in rows 30 cm apart.[^bvat-spider-guide]

<a id="kenya-emergence"></a>
The guide reports emergence 6–8 days after sowing.[^bvat-spider-guide]

<a id="kenya-thin"></a>
Three weeks after emergence, thin to 10–15 cm between plants.[^bvat-spider-guide]

<a id="kenya-water"></a>
Sow at the onset of rains; water during vegetative growth when rainfall is inadequate.[^bvat-spider-guide]

Editorial sequence: mark the rows, sow and cover, record the sowing date and seed lot, check moisture and emergence, then record the emergence date for the thinning interval. Use this branch's spacing rather than overlaying the transplant layout. Keep weeds from crowding the young stand and continue moisture checks through leaf growth. Do not treat delayed emergence alone as proof of seed failure: inspect moisture, crusting and seed condition before deciding whether to resow. Use the [seed-lot investigation guide](../guides/spider-plant-seed-emergence.md) for dormancy and test-method limitations.

Local rain onset is an input, not a fixed calendar month. Exact irrigation amounts, seed-lot dormancy/viability, local nutrient products and cultivar performance remain unresolved. Use the Kenyan cutback branch below for its separately sourced harvest setting. The bagrada investigation remains South African guidance; its performance in this Kenyan seed-grown route has not been verified. For food preparation, see the separately scoped [mgagani draft](prepare-mgagani-spider-plant.md).

<a id="kenya-moisture"></a>
Keep soil moist without making it soggy, watering especially during dry periods.[^worldveg-kenya2024] This adds a qualitative target to the rain-dependent branch, not a universal frequency or volume. Inspect the actual bed before watering; local soil and weather still determine delivery.

## Selective harvest alternative

<a id="infonet-first-harvest"></a>
Infonet describes thinning at 15 cm plant height as a first harvest.[^infonet-spider]

<a id="infonet-pick"></a>
After thinning, Infonet describes top-shoot picking and harvesting tender leaves and young shoots.[^infonet-spider]

Editorial sequence: retain planting-material identity, observe plant height and tenderness, and choose thinning or selective picking according to the stand's stage. The height-based thinning account is separate from BvAT's three-weeks-after-emergence instruction; the sources do not establish that those endpoints coincide. Do not thin an already adequately spaced stand just to repeat a harvest. Observe new shoot growth before picking again. These cues support selective harvesting, not a maturity date or first-cut stage for the cutback branch below. Prepare harvested leaves using a separately supported food method.

## Kenyan cutback harvest

Use this branch for an established, identified vegetable stand; obtain local first-cut readiness guidance because this source does not define plant size or age for the initial cut. Have a cutting tool and collection container ready.

<a id="kenya-cutback"></a>
For the Kenyan monocrop branch, cut tops 10 cm above the soil to encourage side shoots.[^bvat-spider-guide]

<a id="kenya-repeat"></a>
Repeat harvests depend on soil fertility and moisture; the guide supplies no fixed interval.[^bvat-spider-guide]

Editorial follow-up: record the cut date and remaining height, observe side-shoot recovery, and assess moisture and plant condition before another cut. If regrowth is weak, investigate water availability and local nutrient needs before repeating. This is a regional alternative to the South African range above, not evidence that one height is optimal everywhere. Preparation and storage require a separate supported method; the source review records the [culinary evidence boundary](../sources/african-leafy-vegetables-research.md#spider-kenya-food).

## Actions and follow-up

The [source review records conflicting transplant guidance](../sources/african-leafy-vegetables-research.md#spider-transplant-conflict). Confirm the WRC transplant approach with a local supplier familiar with the actual seedlings; if that input is unavailable, the transplant branch remains unresolved. The Kenyan direct-sown alternative above avoids that operation without establishing a transplant success rate.

For the transplant branch only, use the [shared transplant steps](transplant-african-leafy-vegetables.md), preserving the taproots. Begin leaf/tip harvest when plants are growing well. Cutback is an alternative; the source’s broad height range is not evidence of one optimum. Observe renewed side growth before repeating cuts rather than assuming a fixed harvest count.

For scorched-looking leaves, distinguish dry soil from visible puncture patches and actual insects. The bagrada response is for confirmed bugs; an unexplained scorch needs local diagnosis. Record bug presence and new damage before and after handpicking and inspect new leaves at the next check. Do not infer a pest from damage alone.

## Inputs and unresolved routes

Before planting, resolve nutrient inputs through soil assessment and local vegetable fertilizer instructions; no universal fertilizer dose is established here. Daily liters per square metre from the historic source are not adopted as a climate-independent schedule. The Kenyan branch supplies seed depth, reported emergence and thinning; seed-lot conditions and transplant survival by seedling age still need evidence. Exact temperature measurement basis, named varieties, local season, nutrition and harvest interval remain unresolved. Containers, hydroponics, aquaponics, aeroponics, other Cleome species and standardized storage recipes are not covered.

[Crop card](../crops/spider-plant.md) · [Source scope and irrigation conflict](../sources/african-leafy-vegetables-research.md).

[^wrc-alv-2012]: [Production Guidelines for African Leafy Vegetables — Jansen van Rensburg, van Averbeke, Beletse and Slabbert; WRC TT 536/12 (2012)](https://amanziforfood.co.za/wp-content/uploads/2017/08/PGALV.pdf).

[^bvat-spider-guide]: [Biovision Africa Trust and Ecological Organic Agriculture Initiative — Spider Plant Growing Guide](https://eoai-africa.org/wp-content/uploads/2020/03/Spider-plant.pdf).

[^infonet-spider]: [Infonet Biovision — Spider plant (revised)](https://infonet-biovision.org/indigenous-plants/spider-plant-revised). Harvesting section; underlying AVRDC/IPGRI and Chweya/Mnzava references not independently inspected here.

[^worldveg-kenya2024]: [Rapando, Pawera, Barare, Wangungu and Ramasamy (June 2024) — Agroecological vegetable production: A field manual for Kenya](https://www.worldveg.org/wp-content/uploads/2024/06/24-1077_Agroecology-Kenya_compressed-82.pdf), printed p. 18.
