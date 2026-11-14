---
type: Procedure
title: Sow garden cress for leaf picking
description: Named seed depth and spacing, with local season and nutrient decisions explicit.
status: draft
sources:
- id: uprising-cress
  title: Uprising Seeds — Cress, Wrinkled Crinkled Crumpled
  resource: https://www.uprisingorganics.com/products/cress-wrinkled-crinkled-crumpled
- id: usu-cress
  title: Bonnie Allan and Dan Drost — Garden Cress in the Garden, USU, April 2020
  resource: https://extension.usu.edu/yardandgarden/research/garden-cress-in-the-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Uprising specifies full sun to partial shade and well-drained, evenly moist, fertile soil.
    applicability:
      conditions: Uprising Seeds Wrinkled Crinkled Crumpled garden cress, Lepidium sativum; leaf crop
        in soil.
    evidence:
    - source_id: uprising-cress
      relation: supports
      locator: LIGHT; FERTILITY
  - id: sowing
    kind: recommendation
    statement: Uprising gives a sowing depth of ⅛–¼ inch and emergence in 4–10 days at soil temperatures
      of 50–85°F.
    applicability:
      conditions: Uprising Seeds Wrinkled Crinkled Crumpled garden cress, Lepidium sativum; leaf crop
        in soil.
    evidence:
    - source_id: uprising-cress
      relation: supports
      locator: PLANTING DEPTH; EMERGENCE
    quantity:
      property: sowing_depth
      unit: in
      min: 0.125
      max: 0.25
      basis: Named supplier route; emergence range is a soil-temperature context, not an optimal-growth
        set point.
  - id: layout
    kind: recommendation
    statement: Uprising lists plants 2–12 inches apart and rows 12–18 inches apart.
    applicability:
      conditions: Uprising Seeds Wrinkled Crinkled Crumpled garden cress, Lepidium sativum; leaf crop
        in soil.
    evidence:
    - source_id: uprising-cress
      relation: supports
      locator: SPACING
    quantity:
      property: plant_spacing
      unit: in
      min: 2
      max: 12
      basis: Supplier range; harvest-purpose-specific optimum is not assigned.
  - id: fertility
    kind: recommendation
    statement: USU recommends determining garden cress fertilizer needs from a soil test and following
      its recommendations.
    applicability:
      conditions: Garden cress leaf production in Utah State University garden guidance, April 2020.
    evidence:
    - source_id: usu-cress
      relation: supports
      locator: Soil Preparation
  relations:
  - predicate: applies_to
    target: /crops/garden-cress.md
---

# Sow garden cress for leaf picking

Have labeled Wrinkled Crinkled Crumpled seed, prepared soil, water and a soil-test recommendation. Choose a local sowing window with the stock provider: the general Utah guide and this supplier disagree on frost timing. A post-frost spring sowing is an editorial option that avoids relying on disputed frost tolerance, not a new optimum.

<a id="site"></a>
Uprising specifies full sun to partial shade and well-drained, evenly moist, fertile soil.[^uprising-cress]

<a id="sowing"></a>
Uprising gives a sowing depth of ⅛–¼ inch and emergence in 4–10 days at soil temperatures of 50–85°F.[^uprising-cress]

<a id="layout"></a>
Uprising lists plants 2–12 inches apart and rows 12–18 inches apart.[^uprising-cress]

<a id="fertility"></a>
USU recommends determining garden cress fertilizer needs from a soil test and following its recommendations.[^usu-cress]

For a small initial leaf-picking bed, a single row with plants ultimately 8 inches apart is an editorial layout within the supplier’s range; it is not a measured yield optimum. If adding rows, retain the stated row spacing. Sow at the source depth, gently cover and keep the seed zone evenly moist through emergence as the supplier directs. Initial seeds per station are not specified: retain the packet instruction and thin established seedlings to the chosen final layout. Record sowing and emergence dates separately.

The soil test determines whether amendments are needed and their actual rates. A fertility category alone is not a dose. Watering and harvest guidance from USU is a disclosed cross-source adaptation to the named selection, not a combined trial.

For no emergence, compare soil temperature, actual moisture, sowing depth and seed-lot guidance before reseeding. Distinguish seed failure from emerged seedlings that disappeared through feeding. Do not extend the observed emergence window outside the specified temperature range as a guarantee.

A mature container route remains partial: pot depth/width, media and product-specific feeding are not resolved. Johnny’s indoor dense-band route is a separate young-green method with ambiguous density basis and incomplete substrate/light settings; it is not supplied here as a complete microgreen method. [Care](care-for-garden-cress.md) · [Crop](../crops/garden-cress.md) · [Sources](../sources/garden-cress-research.md).


[^uprising-cress]: [Uprising Seeds — Cress, Wrinkled Crinkled Crumpled](https://www.uprisingorganics.com/products/cress-wrinkled-crinkled-crumpled).
[^usu-cress]: [Bonnie Allan and Dan Drost — Garden Cress in the Garden, USU, April 2020](https://extension.usu.edu/yardandgarden/research/garden-cress-in-the-garden).
