---
type: Procedure
title: Sow mâche
description: Cool-season direct sowing with source-specific calendar and density branches.
status: draft
sources:
- id: wcs-mache
  title: West Coast Seeds — How to Grow Corn Salad, 6 April 2021
  resource: https://www.westcoastseeds.com/blogs/wcs-academy/grow-corn-salad
- id: vital-mache
  title: Vital Seeds — How to Grow Corn Salad
  resource: https://vitalseeds.co.uk/growing-resources/growing-resources/how-to-grow-corn-salad/
- id: johnny-vit
  title: Johnny’s Selected Seeds — Vit, 419.11
  resource: https://www.johnnyseeds.com/vegetables/greens/specialty-greens/vit-green-seed-419.11.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use full sun to partial shade and light, fertile soil.
    applicability:
      conditions: Cultivated mâche/corn salad for leaves and rosettes; source-specific temperate cool-season
        guidance.
    evidence:
    - source_id: wcs-mache
      relation: supports
      locator: Season & Zone; Growing
  - id: season
    kind: recommendation
    statement: West Coast Seeds recommends early-spring and September sowing.
    applicability:
      conditions: West Coast Seeds calendar; local adaptation required outside its temperate cool-season
        context.
    evidence:
    - source_id: wcs-mache
      relation: supports
      locator: Timing
  - id: uk-season
    kind: recommendation
    statement: Vital Seeds gives July–October sowing for autumn through early-spring harvests.
    applicability:
      conditions: UK supplier seasonal alternative; not a universal protected-crop calendar.
    evidence:
    - source_id: vital-mache
      relation: supports
      locator: Seed Sowing
  - id: sow
    kind: recommendation
    statement: In the West Coast Seeds route, sow 3 seeds per inch, 1 cm deep, in rows 30 cm apart.
    applicability:
      conditions: Cultivated mâche/corn salad for leaves and rosettes; source-specific temperate cool-season
        guidance.
    evidence:
    - source_id: wcs-mache
      relation: supports
      locator: Starting
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: WCS route; linear density 3 seeds/in, rows 30 cm apart.
  - id: thin
    kind: recommendation
    statement: Thin the West Coast Seeds sowing to 5 cm between plants.
    applicability:
      conditions: Cultivated mâche/corn salad for leaves and rosettes; source-specific temperate cool-season
        guidance.
    evidence:
    - source_id: wcs-mache
      relation: supports
      locator: Starting
    quantity:
      property: final_plant_spacing
      unit: cm
      value: 5
      basis: WCS direct-sown route.
  - id: temperature
    kind: recommendation
    statement: Johnny’s advises sowing when soil is 41–68°F (5–20°C), avoiding warmer soil.
    applicability:
      conditions: Johnny’s mâche guidance on Vit product page.
    evidence:
    - source_id: johnny-vit
      relation: supports
      locator: CULTURE
    quantity:
      property: sowing_soil_temperature
      unit: degF
      min: 41
      max: 68
      basis: Supplier sowing window; source conversion 5–20°C.
  - id: vit-layout
    kind: recommendation
    statement: Johnny’s Vit instructions instead sow one inch apart in rows 4–18 inches apart, thinning
      to three inches.
    applicability:
      conditions: Johnny’s Vit product page direct-seeding branch; separate from WCS route.
    evidence:
    - source_id: johnny-vit
      relation: supports
      locator: DIRECT SEEDING
    quantity:
      property: final_plant_spacing
      unit: in
      value: 3
      basis: Johnny’s branch; seed spacing 1 in, rows 4–18 in.
  relations:
  - predicate: applies_to
    target: /crops/mache.md
---

# Sow mâche

Select labeled corn-salad seed, a cool-season bed, water and row markers. Measure soil temperature and choose the applicable calendar before sowing. The main depth/layout below comes from West Coast Seeds; the temperature screen and UK calendar are disclosed additions from other suppliers, not a tested combined treatment.

<a id="site"></a>
Use full sun to partial shade and light, fertile soil.[^wcs-mache]

<a id="season"></a>
West Coast Seeds recommends early-spring and September sowing.[^wcs-mache]

<a id="uk-season"></a>
Vital Seeds gives July–October sowing for autumn through early-spring harvests.[^vital-mache]

<a id="sow"></a>
In the West Coast Seeds route, sow 3 seeds per inch, 1 cm deep, in rows 30 cm apart.[^wcs-mache]

<a id="thin"></a>
Thin the West Coast Seeds sowing to 5 cm between plants.[^wcs-mache]

<a id="temperature"></a>
Johnny’s advises sowing when soil is 41–68°F (5–20°C), avoiding warmer soil.[^johnny-vit]

## Alternative density and follow-up

<a id="vit-layout"></a>
Johnny’s Vit instructions instead sow one inch apart in rows 4–18 inches apart, thinning to three inches.[^johnny-vit] This is a separate layout; do not average it with the WCS branch. Follow the actual packet when its cultivar/system differs.

Record sowing, soil temperature, moisture and emergence. Maintain the [care checks](care-for-mache.md) and select [whole-rosette or repeat-cut harvest](harvest-mache.md). The current route does not specify nursery modules, transplant depth or container geometry. Neither supplier density establishes an optimum for every head size or system. Check a local planting guide before moving these temperate calendars into another hemisphere or climate.

[Crop hub](../crops/mache.md).


[^wcs-mache]: [West Coast Seeds — How to Grow Corn Salad, 6 April 2021](https://www.westcoastseeds.com/blogs/wcs-academy/grow-corn-salad).
[^vital-mache]: [Vital Seeds — How to Grow Corn Salad](https://vitalseeds.co.uk/growing-resources/growing-resources/how-to-grow-corn-salad/).
[^johnny-vit]: [Johnny’s Selected Seeds — Vit, 419.11](https://www.johnnyseeds.com/vegetables/greens/specialty-greens/vit-green-seed-419.11.html).
