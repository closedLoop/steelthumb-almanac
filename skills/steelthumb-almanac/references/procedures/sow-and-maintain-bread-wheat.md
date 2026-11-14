---
type: Procedure
title: Sow and maintain bread wheat
description: Choose spring or winter material and retain regional settings and unresolved inputs.
status: draft
sources:
- id: rhs-wheat
  title: Triticum aestivum — RHS, undated
  resource: https://www.rhs.org.uk/plants/142255/triticum-aestivum/details
- id: johnny-grains
  title: 'Spring Grains: Key Growing Information — Johnny’s Selected Seeds, undated'
  resource: https://www.johnnyseeds.com/growers-library/farm-seed-cover-crops/grasses-millets-and-sorghums/grains-key-growing-information.html
- id: umn-depth
  title: Seeding depth — Jochum Wiersma, Joel Ransom and Vern Hofman, reviewed 2018
  resource: https://extension.umn.edu/agriculture/crop-production/small-grains/seeding-depth
- id: umn-rate
  title: Seeding rate for small grains — UMN Extension
  resource: https://extension.umn.edu/agriculture/crop-production/small-grains/seeding-rate-for-small-grains
- id: umn-winter-dates
  title: Winter wheat seeding dates — Jochum Wiersma, reviewed 2018
  resource: https://extension.umn.edu/agriculture/crop-production/small-grains/winter-wheat-seeding-dates
- id: umn-winter-rate
  title: Winter wheat seeding rate and depth — Jochum Wiersma, reviewed 2021
  resource: https://extension.umn.edu/agriculture/crop-production/small-grains/winter-wheat-seeding-rate-and-depth
- id: kalro-wheat2016
  title: Kenya Wheat Production Handbook — KALRO, 2016; public text mirror
  resource: https://www.scribd.com/document/653965056/Wheat-Handbook-2016
- id: tnau-wheat-season
  title: 'Wheat: Season and Varieties — TNAU, undated'
  resource: https://agritech.tnau.ac.in/agriculture/agri_cropproduction_wheat_season.html
- id: tnau-wheat-field
  title: 'Wheat: Field Preparation — TNAU, undated'
  resource: https://agritech.tnau.ac.in/agriculture/agri_cropproduction_wheat_fieldpreparation.html
- id: tnau-wheat-care
  title: 'Wheat: After Cultivation — TNAU, undated'
  resource: https://agritech.tnau.ac.in/agriculture/agri_cropproduction_wheat_aftercultivation.html
- id: sjv-west-grains2018
  title: Så odlar du ekologisk spannmål i västra Sverige — Sofia Kämpe and Katarina Holstmark, Jordbruksverket,
    June 2018
  resource: https://www2.jordbruksverket.se/download/18.22694a23164caa518b84f5e/1532416218064/ovr300_3v3.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Grow bread wheat in full sun with fertile soil that holds moisture but drains well.
    applicability:
      conditions: RHS UK garden guidance.
    evidence:
    - source_id: rhs-wheat
      relation: supports
      locator: How to Grow — Cultivation
  - id: spring-season
    kind: recommendation
    statement: For mature spring-grain seed, sow early in spring; these spring types do not need vernalization
      to produce seed.
    applicability:
      conditions: Johnny’s US spring-grain guidance applied to spring bread wheat for mature grain; not
        an autumn cover-crop termination route.
    evidence:
    - source_id: johnny-grains
      relation: supports
      locator: Culture, paragraph beginning Spring grains do not require vernalization
  - id: spring-depth
    kind: recommendation
    statement: Johnny’s gives a drilled sowing depth of ¾–1½ inches for spring grains.
    applicability:
      conditions: Johnny’s US spring-grain guidance applied to spring bread wheat for mature grain; not
        an autumn cover-crop termination route.
    evidence:
    - source_id: johnny-grains
      relation: supports
      locator: Culture
    quantity:
      property: sowing_depth
      unit: in
      min: 0.75
      max: 1.5
      basis: Push seeder or grain drill; supplier spring-grain guidance.
  - id: umn-depth
    kind: recommendation
    statement: UMN gives 1½–2 inches as the usual small-grain sowing depth, with seed placed in moisture
      and actual depth checked.
    applicability:
      conditions: UMN small-grain field guidance; spring wheat context. Not a universal wheat depth.
    evidence:
    - source_id: umn-depth
      relation: supports
      locator: How deep do I drill wheat, barley and oats down to find moisture?
    quantity:
      property: sowing_depth
      unit: in
      min: 1.5
      max: 2
      basis: UMN usual field conditions; not the winter-specific depth below.
  - id: seed-rate
    kind: recommendation
    statement: Calculate seed mass from the desired plant stand, expected stand loss, lot germination
      and seeds per unit mass; calibrate the sowing equipment for that lot.
    applicability:
      conditions: UMN small-grain calculation; population must be selected for cultivar, season and environment.
    evidence:
    - source_id: umn-rate
      relation: supports
      locator: 'Calculating the number of seeds; General formula: Seeding rate'
  - id: stubble
    kind: recommendation
    statement: In Minnesota, direct-seed winter wheat into standing crop stubble to retain insulating
      snow.
    applicability:
      conditions: UMN Minnesota winter wheat field guidance; identified winter cultivar, standing-stubble
        system and local season required.
    evidence:
    - source_id: umn-winter-dates
      relation: supports
      locator: Opening paragraph
  - id: winter-depth
    kind: recommendation
    statement: Place winter wheat seed 1–1½ inches below the soil surface.
    applicability:
      conditions: UMN Minnesota winter wheat field guidance; identified winter cultivar, standing-stubble
        system and local season required.
    evidence:
    - source_id: umn-winter-rate
      relation: supports
      locator: Opening paragraph
    quantity:
      property: sowing_depth
      unit: in
      min: 1
      max: 1.5
      basis: Minnesota winter wheat, not a spring-wheat depth.
  - id: winter-stand
    kind: recommendation
    statement: UMN targets 21–23 winter wheat plants per square foot, increasing the target to 23–25 for
      delayed sowing or poor emergence conditions.
    applicability:
      conditions: UMN Minnesota winter wheat field guidance; identified winter cultivar, standing-stubble
        system and local season required.
    evidence:
    - source_id: umn-winter-rate
      relation: supports
      locator: Optimal stand
    quantity:
      property: target_plant_population
      unit: plant/ft2
      min: 21
      max: 23
      basis: Desired stand, not seed count; delayed/unfavorable conditions use 23–25 plants/ft2.
  - id: winter-timing
    kind: descriptive
    statement: Planting too late increases winterkill risk; planting too early can encourage excessive
      growth and allow pests to move from volunteer wheat into the new crop.
    applicability:
      conditions: UMN Minnesota winter wheat field guidance; identified winter cultivar, standing-stubble
        system and local season required.
    evidence:
    - source_id: umn-winter-dates
      relation: supports
      locator: Optimal direct seeding dates, prose before and after Table 2
  - id: emergence
    kind: descriptive
    statement: Deep sowing can hinder emergence, especially in short-coleoptile semi-dwarf wheat; cold
      and soil crusting add risk.
    applicability:
      conditions: UMN small-grain field guidance; spring wheat context. Not a universal wheat depth.
    evidence:
    - source_id: umn-depth
      relation: supports
      locator: Deep seeding; How variety affects planting depth
  - id: winter-recovery
    kind: recommendation
    statement: Wait for dormancy to end and spring green-up before deciding whether to replant an apparently
      damaged winter stand.
    applicability:
      conditions: UMN Minnesota winter wheat field guidance; identified winter cultivar, standing-stubble
        system and local season required.
    evidence:
    - source_id: umn-winter-rate
      relation: supports
      locator: Winter kill — Deciding whether to replant
  - id: kenya-soil-test
    kind: recommendation
    statement: Use soil-test results to select fertilizer type and amount.
    applicability:
      conditions: KALRO 2016 Kenyan bread-wheat field guidance, Chapter 3; regional cultivar and rainfall
        context. Public mirror text, not publisher PDF.
    evidence:
    - source_id: kalro-wheat2016
      relation: supports
      locator: Chapter 3, printed pp. 21–23, Soil Sampling; Fertilizer and Fertilization
  - id: kenya-rate
    kind: recommendation
    statement: The handbook gives 125 kg/ha seed at full germination, adjusted for germination, seedbed
      and cultivar tillering.
    applicability:
      conditions: KALRO 2016 Kenyan bread-wheat field guidance, Chapter 3; regional cultivar and rainfall
        context. Public mirror text, not publisher PDF.
    evidence:
    - source_id: kalro-wheat2016
      relation: supports
      locator: Chapter 3, printed p. 24, Seed rate and seeding
    quantity:
      property: seed_rate
      unit: kg/ha
      value: 125
      basis: Baseline for most varieties at 100% germination; adjust to actual lot, seedbed and tillering;
        not the separate broadcast rate.
  - id: kenya-depth
    kind: recommendation
    statement: Sow 2–3 cm deep into moist soil.
    applicability:
      conditions: KALRO 2016 Kenyan bread-wheat field guidance, Chapter 3; regional cultivar and rainfall
        context. Public mirror text, not publisher PDF.
    evidence:
    - source_id: kalro-wheat2016
      relation: supports
      locator: Chapter 3, printed p. 25, continuation of Seed rate and seeding
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 3
      basis: Kenyan field sowing into moist soil.
  - id: kenya-moisture
    kind: recommendation
    statement: Avoid wet, poorly aerated seedbeds and dry planting followed by a seedling-killing dry
      spell.
    applicability:
      conditions: KALRO 2016 Kenyan bread-wheat field guidance, Chapter 3; regional cultivar and rainfall
        context. Public mirror text, not publisher PDF.
    evidence:
    - source_id: kalro-wheat2016
      relation: supports
      locator: Chapter 3, printed p. 25, paragraph beginning The time of seeding
  - id: kenya-season
    kind: recommendation
    statement: Match sowing to local rainfall and plan for maturity during dry weather; planting dates
      change with weather.
    applicability:
      conditions: KALRO 2016 Kenyan bread-wheat field guidance, Chapter 3; regional cultivar and rainfall
        context. Public mirror text, not publisher PDF.
    evidence:
    - source_id: kalro-wheat2016
      relation: supports
      locator: Chapter 3, printed p. 25, paragraph before Table 3
  - id: tnau-season
    kind: recommendation
    statement: TNAU recommends sowing from mid-October through the first week of November, completing
      sowing within November’s first fortnight.
    applicability:
      conditions: TNAU Tamil Nadu wheat field guidance; identified locally suited bread-wheat material
        and irrigation access. Not all India or a container recipe.
    evidence:
    - source_id: tnau-wheat-season
      relation: supports
      locator: Season prose
  - id: tnau-rate
    kind: recommendation
    statement: TNAU specifies 100 kg of wheat seed per hectare.
    applicability:
      conditions: TNAU Tamil Nadu wheat field guidance; identified locally suited bread-wheat material
        and irrigation access. Not all India or a container recipe.
    evidence:
    - source_id: tnau-wheat-field
      relation: supports
      locator: Seed Rate
    quantity:
      property: seed_rate
      unit: kg/ha
      value: 100
      basis: TNAU field guidance; not a seed-count density or Kenyan baseline.
  - id: tnau-layout
    kind: recommendation
    statement: Sow continuously in rows 20 cm apart, placing seed 5 cm deep.
    applicability:
      conditions: TNAU Tamil Nadu wheat field guidance; identified locally suited bread-wheat material
        and irrigation access. Not all India or a container recipe.
    evidence:
    - source_id: tnau-wheat-field
      relation: supports
      locator: Sowing
    quantity:
      property: row_spacing
      unit: cm
      value: 20
      basis: Continuous line sowing; depth separately 5 cm; no within-row plant interval supplied.
  - id: tnau-nutrients
    kind: recommendation
    statement: Prefer soil-test-based fertilizer recommendations.
    applicability:
      conditions: TNAU Tamil Nadu wheat field guidance; identified locally suited bread-wheat material
        and irrigation access. Not all India or a container recipe.
    evidence:
    - source_id: tnau-wheat-field
      relation: supports
      locator: Application of Fertilizers, first bullet
  - id: tnau-weed
    kind: recommendation
    statement: Without herbicide, hand-weed on days 20 and 35 after sowing.
    applicability:
      conditions: TNAU Tamil Nadu wheat field guidance; identified locally suited bread-wheat material
        and irrigation access. Not all India or a container recipe.
    evidence:
    - source_id: tnau-wheat-care
      relation: supports
      locator: Weed Management, second bullet
    quantity:
      property: first_hand_weeding
      unit: day
      value: 20
      basis: Elapsed from sowing; second hand weeding day 35.
  - id: tnau-water-stages
    kind: descriptive
    statement: TNAU identifies crown-root initiation and flowering as especially critical irrigation stages.
    applicability:
      conditions: TNAU Tamil Nadu wheat field guidance; identified locally suited bread-wheat material
        and irrigation access. Not all India or a container recipe.
    evidence:
    - source_id: tnau-wheat-care
      relation: supports
      locator: Water Management, concluding prose
  - id: tnau-drain
    kind: recommendation
    statement: Avoid standing water during germination.
    applicability:
      conditions: TNAU Tamil Nadu wheat field guidance; identified locally suited bread-wheat material
        and irrigation access. Not all India or a container recipe.
    evidence:
    - source_id: tnau-wheat-care
      relation: supports
      locator: Water Management, concluding prose
  - id: sweden-drainage
    kind: recommendation
    statement: Prioritize functioning drainage, good soil structure and a varied rotation in western Sweden’s
      wet conditions.
    applicability:
      conditions: Western Sweden organic field guidance, June 2018; regionally suited bread-wheat cultivar.
        Seed densities count germinable kernels, not established plants.
    evidence:
    - source_id: sjv-west-grains2018
      relation: supports
      locator: PDF p. 1, introduction
  - id: sweden-spring-site
    kind: recommendation
    statement: The guide favors clay soils and relatively weed-free fields for spring wheat.
    applicability:
      conditions: Western Sweden organic field guidance, June 2018; regionally suited bread-wheat cultivar.
        Seed densities count germinable kernels, not established plants.
    evidence:
    - source_id: sjv-west-grains2018
      relation: supports
      locator: PDF p. 3, Vårvete bäst på lerjord
  - id: sweden-spring-density
    kind: recommendation
    statement: For April 10–25 sowing on light clay, use 600 germinable kernels/m² with 12.5 cm rows and
      one or two weed-harrowing passes.
    applicability:
      conditions: Western Sweden organic field guidance, June 2018; regionally suited bread-wheat cultivar.
        Seed densities count germinable kernels, not established plants.
    evidence:
    - source_id: sjv-west-grains2018
      relation: supports
      locator: 'PDF p. 3, Etablering av vårsäd and Vårvete table: Normalt × Lättlera'
    quantity:
      property: viable_seed_density
      unit: kernel/m2
      value: 600
      basis: Normal sowing April 10–25; light clay; 12.5 cm rows and 1–2 weed-harrowings. Not plant stand
        or bulk seed density.
  - id: sweden-winter-density
    kind: recommendation
    statement: For September 1–10 winter-wheat sowing, the guide gives 400 germinable kernels/m² on light
      clay or 420 on heavy clay.
    applicability:
      conditions: Western Sweden organic field guidance, June 2018; regionally suited bread-wheat cultivar.
        Seed densities count germinable kernels, not established plants.
    evidence:
    - source_id: sjv-west-grains2018
      relation: supports
      locator: PDF p. 2, Höstvete table, September 1–10 row
    quantity:
      property: viable_seed_density
      unit: kernel/m2
      value: 400
      basis: Light clay; separate heavy-clay value 420 kernels/m2. September 1–10 in western Sweden.
  - id: sweden-winter-harrow
    kind: recommendation
    statement: Spring weed-harrowing of winter grain requires workable soil and actively growing plants,
      without frost heaving or other growth setbacks.
    applicability:
      conditions: Western Sweden organic field guidance, June 2018; regionally suited bread-wheat cultivar.
        Seed densities count germinable kernels, not established plants.
    evidence:
    - source_id: sjv-west-grains2018
      relation: supports
      locator: PDF p. 4, Ogräsharva höstsäd tidigt
  relations:
  - predicate: applies_to
    target: /crops/bread-wheat.md
---

# Sow and maintain bread wheat

## Before sowing

Choose identified [bread wheat](../crops/bread-wheat.md) planting material and the intended grain product. Confirm the local sowing window and cultivar habit with its supplier or regional adviser. Arrange a soil-test-based nutrient plan, water access and weed-control method; no complete input schedule is established here. Prepare a measured area and a sowing tool that can control seed delivery and depth. Row width remains unresolved for the US and Kenyan branches; the Tamil Nadu branch below supplies its own row setting. Do not derive spacing from grain mass.

<a id="site"></a>
Grow bread wheat in full sun with fertile soil that holds moisture but drains well.[^rhs-wheat]

## Spring alternatives

<a id="spring-season"></a>
For mature spring-grain seed, sow early in spring; these spring types do not need vernalization to produce seed.[^johnny-grains]

<a id="spring-depth"></a>
Johnny’s gives a drilled sowing depth of ¾–1½ inches for spring grains.[^johnny-grains]

<a id="umn-depth"></a>
UMN gives 1½–2 inches as the usual small-grain sowing depth, with seed placed in moisture and actual depth checked.[^umn-depth]

The supplier and UMN depths are alternatives, not one combined interval. Select the guidance appropriate to the actual cultivar and seedbed. The supplier's autumn cover-crop calendar and termination steps are excluded from this mature-grain route.

## Determine the seed amount

<a id="seed-rate"></a>
Calculate seed mass from the desired plant stand, expected stand loss, lot germination and seeds per unit mass; calibrate the sowing equipment for that lot.[^umn-rate]

The source formula is seed mass per area = target plants per area ÷ (1 − expected stand-loss fraction) ÷ (seeds per unit mass × germination fraction). Use decimal fractions and consistent area/mass units. This restates the general formula, not its inconsistent worked example. Have the local adviser confirm target population and expected loss before calculating. The supplier's conflicting mass rates and UMN spring-stand discrepancies are documented in the [source notes](../sources/bread-wheat-research.md); no universal spring rate is selected.

## Minnesota winter branch

<a id="stubble"></a>
In Minnesota, direct-seed winter wheat into standing crop stubble to retain insulating snow.[^umn-winter-dates]

<a id="winter-depth"></a>
Place winter wheat seed 1–1½ inches below the soil surface.[^umn-winter-rate]

<a id="winter-stand"></a>
UMN targets 21–23 winter wheat plants per square foot, increasing the target to 23–25 for delayed sowing or poor emergence conditions.[^umn-winter-rate]

<a id="winter-timing"></a>
Planting too late increases winterkill risk; planting too early can encourage excessive growth and allow pests to move from volunteer wheat into the new crop.[^umn-winter-dates]

Use a local winter-wheat calendar for the exact location and preceding crop. The source's date table is not converted into one statewide date here. Standing stubble is part of the source system; a clean garden bed does not inherit its winter-survival expectations. The winter stand target feeds the seed calculation; it is not a count of seeds to put in the soil.

## Kenyan rainfed field branch

<a id="kenya-soil-test"></a>
Use soil-test results to select fertilizer type and amount.[^kalro-wheat2016]

<a id="kenya-rate"></a>
The handbook gives 125 kg/ha seed at full germination, adjusted for germination, seedbed and cultivar tillering.[^kalro-wheat2016]

<a id="kenya-depth"></a>
Sow 2–3 cm deep into moist soil.[^kalro-wheat2016]

<a id="kenya-moisture"></a>
Avoid wet, poorly aerated seedbeds and dry planting followed by a seedling-killing dry spell.[^kalro-wheat2016]

<a id="kenya-season"></a>
Match sowing to local rainfall and plan for maturity during dry weather; planting dates change with weather.[^kalro-wheat2016]

Select a locally recommended cultivar and obtain a current location-specific calendar. Keep this branch separate from both US alternatives. The mass rate is a conditional baseline, not a universal sowing density; record the actual germination result and get the final rate confirmed for the seed lot and equipment. Row width remains unestablished here. This branch does not supply a broadcast layout or a fertilizer dose.

The handbook is older guidance inspected through a public mirror. Its pesticide directions, cultivar rankings and numerical tables are not adopted. Before using this as a complete route, resolve the local weed plan, water contingencies, cultivar suitability and harvest/food-quality handling with current regional evidence. [Source-access notes](../sources/bread-wheat-research.md) identify exactly what was read.

## Tamil Nadu irrigated field branch

<a id="tnau-season"></a>
TNAU recommends sowing from mid-October through the first week of November, completing sowing within November’s first fortnight.[^tnau-wheat-season]

<a id="tnau-rate"></a>
TNAU specifies 100 kg of wheat seed per hectare.[^tnau-wheat-field]

<a id="tnau-layout"></a>
Sow continuously in rows 20 cm apart, placing seed 5 cm deep.[^tnau-wheat-field]

<a id="tnau-nutrients"></a>
Prefer soil-test-based fertilizer recommendations.[^tnau-wheat-field]

<a id="tnau-weed"></a>
Without herbicide, hand-weed on days 20 and 35 after sowing.[^tnau-wheat-care]

<a id="tnau-water-stages"></a>
TNAU identifies crown-root initiation and flowering as especially critical irrigation stages.[^tnau-wheat-care]

<a id="tnau-drain"></a>
Avoid standing water during germination.[^tnau-wheat-care]

Confirm site and cultivar suitability before adopting this calendar. The season page limits its scope to listed Tamil Nadu districts; it is not an India-wide or elevation-only rule. Retain the supplied seed identity; do not infer that every named wheat on a mixed variety page belongs in this bread-wheat profile.

Use the row layout and mass rate together within this source branch, with calibrated equipment. There is no thinning interval derived from continuous sowing. Prepare the seedbed and obtain local nutrient and seed-treatment decisions before sowing; historical pesticide rates and the blanket fertilizer recipe are not adopted. Tool choice for a hand-sown garden plot would be an editorial adaptation.

The water text says both a variable total and a minimum count of irrigations. No fixed count or universal day schedule is adopted. Confirm actual crop stage, rainfall, soil and delivery amount with local guidance, especially across cultivars. Hand-weeding dates are work checkpoints; monitor weeds between them. [Regional harvest cues](harvest-bread-wheat.md#tnau-ready) add readiness, while a physical hand-cutting method is still a disclosed cross-source adaptation.

## Western Sweden organic field branch

<a id="sweden-drainage"></a>
Prioritize functioning drainage, good soil structure and a varied rotation in western Sweden’s wet conditions.[^sjv-west-grains2018]

<a id="sweden-spring-site"></a>
The guide favors clay soils and relatively weed-free fields for spring wheat.[^sjv-west-grains2018]

<a id="sweden-spring-density"></a>
For April 10–25 sowing on light clay, use 600 germinable kernels/m² with 12.5 cm rows and one or two weed-harrowing passes.[^sjv-west-grains2018]

<a id="sweden-winter-density"></a>
For September 1–10 winter-wheat sowing, the guide gives 400 germinable kernels/m² on light clay or 420 on heavy clay.[^sjv-west-grains2018]

<a id="sweden-winter-harrow"></a>
Spring weed-harrowing of winter grain requires workable soil and actively growing plants, without frost heaving or other growth setbacks.[^sjv-west-grains2018]

Choose spring or winter material and confirm the local soil class and timing with regional advice. The selected table entries are conditional settings, not a whole-Sweden calendar or a complete density range. Convert germinable-kernel counts to bulk seed using the actual lot’s germination and seed size; do not equate these numbers to the UMN target plant stand.

Spring density is tied to the stated row width and mechanical-weeding plan. Other dates, soils or weeding methods require their own settings. Winter row width and both branches’ sowing depth remain unresolved here. Do not borrow those values from Tamil Nadu or Minnesota. A hand-sown bed or hand-weeded plot would require a disclosed adaptation and locally supported density.

For winter recovery, inspect soil workability, frost-heaved plants and renewed growth before deciding on harrowing. If plants are stressed, defer the operation and seek local assessment; recheck growth before proceeding. Equipment aggressiveness and speed are not specified here. Cultivar, nutrient inputs, water contingencies and regional harvest handling still need further evidence. The [source review](../sources/bread-wheat-research.md) preserves the soil-context difference and dated cultivar guidance.

## Observe establishment and recovery

<a id="emergence"></a>
Deep sowing can hinder emergence, especially in short-coleoptile semi-dwarf wheat; cold and soil crusting add risk.[^umn-depth]

<a id="winter-recovery"></a>
Wait for dormancy to end and spring green-up before deciding whether to replant an apparently damaged winter stand.[^umn-winter-rate]

Editorial investigation: compare missing and emerged patches, gently expose a few seed positions and record actual depth, moisture, crusting and seedling condition. Excess depth is a candidate cause, not a diagnosis of every missing plant. Check equipment depth before further sowing; obtain local advice before disturbing an established stand or reseeding. Observe subsequent emergence and record whether the suspected condition predicts the missing patches.

For winter damage, distinguish dormant-looking foliage from subsequent living regrowth; map persistent gaps and get a local stand assessment after green-up. No yield-based destruction threshold is supplied here. Continue moisture, weeds and crop-condition observations through heading. Routine irrigation amounts and nutrient doses remain unresolved. The Tamil Nadu branch supplies a hand-weeding schedule; the other branches still need local weed instructions. Obtain these inputs before relying on a branch as a complete production plan.

[Harvest](harvest-bread-wheat.md) supplies cutting and separation decisions. No local trial or garden outcome has been created by writing this procedure.


[^rhs-wheat]: [Triticum aestivum — RHS, undated](https://www.rhs.org.uk/plants/142255/triticum-aestivum/details).
[^johnny-grains]: [Spring Grains: Key Growing Information — Johnny’s Selected Seeds, undated](https://www.johnnyseeds.com/growers-library/farm-seed-cover-crops/grasses-millets-and-sorghums/grains-key-growing-information.html).
[^umn-depth]: [Seeding depth — Jochum Wiersma, Joel Ransom and Vern Hofman, reviewed 2018](https://extension.umn.edu/agriculture/crop-production/small-grains/seeding-depth).
[^umn-rate]: [Seeding rate for small grains — UMN Extension](https://extension.umn.edu/agriculture/crop-production/small-grains/seeding-rate-for-small-grains).
[^umn-winter-dates]: [Winter wheat seeding dates — Jochum Wiersma, reviewed 2018](https://extension.umn.edu/agriculture/crop-production/small-grains/winter-wheat-seeding-dates).
[^umn-winter-rate]: [Winter wheat seeding rate and depth — Jochum Wiersma, reviewed 2021](https://extension.umn.edu/agriculture/crop-production/small-grains/winter-wheat-seeding-rate-and-depth).

[^kalro-wheat2016]: [Kenya Wheat Production Handbook — KALRO, 2016; public text mirror](https://www.scribd.com/document/653965056/Wheat-Handbook-2016).

[^tnau-wheat-season]: [Wheat: Season and Varieties — TNAU, undated](https://agritech.tnau.ac.in/agriculture/agri_cropproduction_wheat_season.html).

[^tnau-wheat-field]: [Wheat: Field Preparation — TNAU, undated](https://agritech.tnau.ac.in/agriculture/agri_cropproduction_wheat_fieldpreparation.html).

[^tnau-wheat-care]: [Wheat: After Cultivation — TNAU, undated](https://agritech.tnau.ac.in/agriculture/agri_cropproduction_wheat_aftercultivation.html).

[^sjv-west-grains2018]: [Så odlar du ekologisk spannmål i västra Sverige — Sofia Kämpe and Katarina Holstmark, Jordbruksverket, June 2018](https://www2.jordbruksverket.se/download/18.22694a23164caa518b84f5e/1532416218064/ovr300_3v3.pdf).
