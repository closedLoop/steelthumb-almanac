---
type: Procedure
title: Grow leaf lettuce in aerated deep-water culture
description: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
  Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
status: draft
sources:
- id: umn-small-hydro
  title: Small-scale hydroponics — University of Minnesota Extension
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/small-scale-hydroponics
- id: cornell-home-hydro
  title: A Guide to Home Hydroponics for Leafy Greens — Ryan Ronzoni and Neil Mattson (May 2020)
  resource: https://cpb-us-e1.wpmucdn.com/blogs.cornell.edu/dist/8/8824/files/2020/05/Guide-To-Home-Hydroponics-For-Leafy-Greens.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: select
    kind: recommendation
    statement: Select a lettuce cultivar identified by its seed supplier as suitable for hydroponics;
      retain the cultivar’s mature spacing guidance.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: umn-small-hydro
      relation: supports
      locator: Plant selection; Managing disease — ventilation and spacing
  - id: seed
    kind: recommendation
    statement: For the Cornell rockwool branch, soak cubes in nutrient solution for 10–15 minutes, then
      sow one lettuce seed per cube and place under light.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: cornell-home-hydro
      relation: supports
      locator: Printed pp. 42–45, Seed starting and Quick Guide
    quantity:
      property: cube_presoak_time
      unit: min
      min: 10
      max: 15
      basis: Rockwool before seeding; not the source’s separate overnight coir treatment.
  - id: seedling-moisture
    kind: recommendation
    statement: Water the seed cubes daily or as needed to prevent drying; remove accidental double lettuce
      seedlings.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: cornell-home-hydro
      relation: supports
      locator: Printed pp. 43 and 45, Seed starting
    quantity:
      property: seedling_water_check_interval
      unit: day
      value: 1
      basis: Daily source watering guidance, adjusted so cubes do not dry; not a fixed water dose.
  - id: transplant
    kind: recommendation
    statement: Transplant when seedlings have three to four true leaves and roots are visible at the bottom
      of the cube; keep the cube bottom in contact with nutrient solution when placed in the floating
      support.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: cornell-home-hydro
      relation: supports
      locator: Printed pp. 44 and 52, Seed starting; DWC Quick Guide
    quantity:
      property: transplant_true_leaf_count
      unit: leaf
      min: 3
      max: 4
      basis: Observable general transplant stage with visible roots; not the separate commercial day-11
        schedule.
  - id: mix
    kind: recommendation
    statement: Use a complete conventional hydroponic fertilizer and its vegetative or general-growth
      recipe for the measured water volume; dissolve each component separately into water before adding
      the next.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: cornell-home-hydro
      relation: supports
      locator: Printed pp. 25–26 and 39–40, Mixing a Solution; Fertilizer Quick Guide
  - id: ph
    kind: recommendation
    statement: For the Cornell home leafy-green route, adjust the mixed nutrient solution to pH 5.5–6.0
      using a hydroponic pH kit or calibrated meter and suitable adjustment products.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: cornell-home-hydro
      relation: supports
      locator: Printed pp. 22 and 40, pH; Fertilizer Quick Guide
    quantity:
      property: nutrient_solution_ph
      unit: pH
      min: 5.5
      max: 6
      basis: Cornell home leafy-green target; not a synthesis of all published lettuce pH ranges.
  - id: monitor
    kind: recommendation
    statement: Check pH and EC once or twice per week if possible; Cornell’s DWC guide calls for nutrient-solution
      top-ups every one to two weeks or as needed.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: cornell-home-hydro
      relation: supports
      locator: Printed p. 52, DWC Quick Guide, steps 5–6
    quantity:
      property: solution_check_frequency
      unit: check/week
      min: 1
      max: 2
      basis: Cornell home DWC monitoring guidance; top-up timing is separately conditional on level.
  - id: ec-meaning
    kind: descriptive
    statement: EC measures all dissolved salts, including those already present in source water; measure
      the source water before mixing fertilizer.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: cornell-home-hydro
      relation: supports
      locator: Printed p. 23, Electrical Conductivity
  - id: temperature
    kind: recommendation
    statement: For lettuce bolting management, Cornell gives air below 80 °F or water below 68 °F as control
      measures.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: cornell-home-hydro
      relation: supports
      locator: Printed p. 77, Physiological Disorders — Bolting
    quantity:
      property: bolting_control_air_temperature_below
      unit: degF
      value: 80
      basis: Air-temperature branch; separate water-temperature branch is below 68 °F. Not a seed-germination
        optimum.
  - id: stretch
    kind: recommendation
    statement: Thin, stretched plants can reflect insufficient light or crowding; examine spacing and
      increase available light when low light is the problem.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: cornell-home-hydro
      relation: supports
      locator: Printed p. 78, Stringy and Stretched Plants
  - id: harvest
    kind: recommendation
    statement: For repeated leaf-lettuce harvest, cut mature lower leaves and allow the plant to continue
      growing.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: umn-small-hydro
      relation: supports
      locator: Harvesting — Continuous vs. single harvest
  - id: hygiene
    kind: recommendation
    statement: Harvest with clean hands, cleaned and sanitized tools and containers, and minimize nutrient-water
      splashes onto edible leaves.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: umn-small-hydro
      relation: supports
      locator: Harvesting — Food safety at harvest
  - id: reset
    kind: recommendation
    statement: Between plantings, remove residues, wash system components with detergent, rinse with potable
      water, and sanitize the equipment.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: umn-small-hydro
      relation: supports
      locator: Harvesting — Food safety between plantings
  - id: disease-response
    kind: recommendation
    statement: Remove infected plants; when root rot affects a shared solution, Cornell advises considering
      ending the crop, sanitizing and restarting with new plants and solution.
    applicability:
      conditions: Small home aerated deep-water culture, conventional hydroponic fertilizer, leafy lettuce;
        Cornell 2020 guidance, with separately identified UMN hygiene/harvest additions.
    evidence:
    - source_id: cornell-home-hydro
      relation: supports
      locator: Printed pp. 73–74, Pathogen Control Methods
  relations:
  - predicate: applies_to
    target: /crops/leaf-lettuce.md
  - predicate: applies_to
    target: /systems/aerated-deep-water-culture.md
---

# Grow leaf lettuce in aerated deep-water culture

This route combines Cornell’s aerated home DWC guidance with UMN’s leaf harvest and hygiene guidance. It is an editorial synthesis, not a tested combined protocol. Cornell’s experiments used head lettuce as a proxy for leafy greens; no named loose-leaf trial or guaranteed picking count is asserted.

## Prerequisites and establishment

Assemble the [aerated floating-support system](../systems/aerated-deep-water-culture.md). Obtain identified lettuce seed, fresh rockwool seed cubes and their instructions, a seed flat, clean suitable water, a complete hydroponic fertilizer with a readable recipe, pH/EC equipment, suitable pH adjustment products, and harvest tools. Record cultivar, reservoir volume, lamp setup, actual spacing and product recipe. Resolve missing product instructions before dosing.

<a id="select"></a>
Select a lettuce cultivar identified by its seed supplier as suitable for hydroponics; retain the cultivar’s mature spacing guidance.[^umn-small-hydro]

<a id="seed"></a>
For the Cornell rockwool branch, soak cubes in nutrient solution for 10–15 minutes, then sow one lettuce seed per cube and place under light.[^cornell-home-hydro]

<a id="seedling-moisture"></a>
Water the seed cubes daily or as needed to prevent drying; remove accidental double lettuce seedlings.[^cornell-home-hydro]

<a id="transplant"></a>
Transplant when seedlings have three to four true leaves and roots are visible at the bottom of the cube; keep the cube bottom in contact with nutrient solution when placed in the floating support.[^cornell-home-hydro]

Use the seed/cube supplier’s directions for seed placement; the inspected guide does not establish one numerical depth for every cube. Use observable transplant readiness rather than assuming the commercial day-11 schedule. Keep the [air pump running](../systems/aerated-deep-water-culture.md#aeration) and the float moving freely.

## Nutrients and care

<a id="mix"></a>
Use a complete conventional hydroponic fertilizer and its vegetative or general-growth recipe for the measured water volume; dissolve each component separately into water before adding the next.[^cornell-home-hydro]

<a id="ph"></a>
For the Cornell home leafy-green route, adjust the mixed nutrient solution to pH 5.5–6.0 using a hydroponic pH kit or calibrated meter and suitable adjustment products.[^cornell-home-hydro]

<a id="monitor"></a>
Check pH and EC once or twice per week if possible; Cornell’s DWC guide calls for nutrient-solution top-ups every one to two weeks or as needed.[^cornell-home-hydro]

<a id="ec-meaning"></a>
EC measures all dissolved salts, including those already present in source water; measure the source water before mixing fertilizer.[^cornell-home-hydro]

Use the product-label dilution and mixing order; do not mix undiluted concentrates together. Follow the adjustment product’s label, mix and remeasure. No acid/base dose is established without the actual product and source-water chemistry. EC is not a nutrient recipe: confirm the expected final EC with the chosen lettuce-fertilizer instructions. Investigate unexpectedly high source-water EC through water analysis before adding more fertilizer. The [source comparison](../sources/home-hydroponic-lettuce-research.md) preserves different published targets and check frequencies.

Editorial daily observation plan: inspect bubbles, float movement, cube/root contact, solution level and leaf condition. The source’s longer top-up interval does not justify letting roots lose water contact. Record each top-up’s volume, nutrient recipe and measurements. Unexpected drift or wilting calls for an immediate check, not waiting for the routine interval. This aerated method does not use a passive no-refill rule.

## Climate and investigation

<a id="temperature"></a>
For lettuce bolting management, Cornell gives air below 80 °F or water below 68 °F as control measures.[^cornell-home-hydro]

<a id="stretch"></a>
Thin, stretched plants can reflect insufficient light or crowding; examine spacing and increase available light when low light is the problem.[^cornell-home-hydro]

Distinguish a flower stalk from generally stretched thin foliage. Without a stalk, check crowding and canopy light against the [light target](../systems/aerated-deep-water-culture.md#lighting); adjust the identified problem and compare subsequent leaf growth. With flowering, review air/water temperatures and cultivar suitability and plan replacement plants; cooling does not promise to reverse flowering.

For wilt, first inspect bubbles, root contact and solution measurements. Brown roots with continued decline need diagnosis; color alone does not establish Pythium. Record root appearance and operating conditions and seek local plant-disease assistance for unexplained decline. The disease response below applies to diseased plants, not every wilt episode.

<a id="disease-response"></a>
Remove infected plants; when root rot affects a shared solution, Cornell advises considering ending the crop, sanitizing and restarting with new plants and solution.[^cornell-home-hydro]

## Harvest and reset

<a id="harvest"></a>
For repeated leaf-lettuce harvest, cut mature lower leaves and allow the plant to continue growing.[^umn-small-hydro]

<a id="hygiene"></a>
Harvest with clean hands, cleaned and sanitized tools and containers, and minimize nutrient-water splashes onto edible leaves.[^umn-small-hydro]

Observe whether new usable leaves continue to form; there is no guaranteed harvest count. Editorial endpoint: replace plants when continued harvest is no longer useful or plants bolt. Rinse produce before consumption as UMN advises; rinsing is not a remedy for known contamination.[^umn-small-hydro]

<a id="reset"></a>
Between plantings, remove residues, wash system components with detergent, rinse with potable water, and sanitize the equipment.[^umn-small-hydro]

Follow a sanitizer label appropriate for the equipment and food-growing use, including concentration, contact time and any required rinse. The inspected source’s generic bleach spoon-volume example is not adopted because the actual product strength must be known. Keep cleaning products separate from crop nutrient mixing.

## Remaining work

Confirm cultivar performance, source-water composition, nutrient product and lamp coverage for the actual site. The route does not size an air pump from a dissolved-oxygen test, establish full climate control or promise year-round production in an uncontrolled room. Regional energy feasibility, detailed pathogen differentials, NFT, aeroponics and aquaponics remain separate research. [Leaf-lettuce crop hub](../crops/leaf-lettuce.md).

[^umn-small-hydro]: [Small-scale hydroponics — University of Minnesota Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/small-scale-hydroponics).
[^cornell-home-hydro]: [A Guide to Home Hydroponics for Leafy Greens — Ryan Ronzoni and Neil Mattson (May 2020)](https://cpb-us-e1.wpmucdn.com/blogs.cornell.edu/dist/8/8824/files/2020/05/Guide-To-Home-Hydroponics-For-Leafy-Greens.pdf).
