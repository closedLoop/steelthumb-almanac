---
type: Procedure
title: Direct sow food pumpkins
description: Named supplier spacing and direct-seed settings for New England Pie.
status: draft
sources:
- id: johnnys-new-england-pie
  title: Johnny’s Selected Seeds — New England Pie, product 592G.11
  resource: https://www.johnnyseeds.com/vegetables/pumpkins/pie-pumpkins/new-england-pie-organic-pumpkin-seed-592G.11.html
- id: johnnys-pie-chart
  title: Johnny’s Selected Seeds — Pie Pumpkin Comparison Chart, January 13, 2026
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw133d1429/assets/information/pumpkins-pie-varieties-comparison-chart.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: After frost danger passes and soil reaches at least 70°F, sow two seeds per position, ½–1
      inch deep; thin to one established plant.
    applicability:
      conditions: Supplier pumpkin guidance used for New England Pie; soil, not air temperature.
    evidence:
    - source_id: johnnys-new-england-pie
      relation: supports
      locator: Growing Information — Direct seeding
    quantity:
      property: sowing_depth
      unit: in
      min: 0.5
      max: 1
      basis: Two seeds/position; soil at least 70°F.
  - id: covers
    kind: recommendation
    statement: Remove seedling row covers when plants begin flowering.
    applicability:
      conditions: Outdoor insect-pollinated pumpkin route; does not specify a greenhouse pollinator system.
    evidence:
    - source_id: johnnys-new-england-pie
      relation: supports
      locator: Growing Information — Culture
  - id: spacing
    kind: recommendation
    statement: For New England Pie, Johnny’s specifies 36–48 inches within rows for beds spaced 6 feet
      apart.
    applicability:
      conditions: Named 592G cultivar chart; long-vine selection, not every pumpkin.
    evidence:
    - source_id: johnnys-pie-chart
      relation: supports
      locator: PDF page 1, New England Pie row; dagger footnote beneath table
    quantity:
      property: plant_spacing
      unit: in
      min: 36
      max: 48
      basis: Within row; chart footnote specifies beds 6 ft apart.
  relations:
  - predicate: applies_to
    target: /crops/pumpkin.md
---

# Direct sow food pumpkins

Choose labeled [food-pumpkin](../crops/pumpkin.md) seed, initially [New England Pie](../cultivars/new-england-pie-pumpkin.md), a soil thermometer, water and labels. Use a sunny prepared bed and a soil-test/product-based fertility plan from the shared [winter-squash care task](care-for-winter-squash.md).

<a id="spacing"></a>
For New England Pie, Johnny’s specifies 36–48 inches within rows for beds spaced 6 feet apart.[^johnnys-pie-chart]

Use this named chart layout for the supplier route. It supersedes the earlier regional fallback in this procedure. The product page’s generic long-vine row category differs; the named chart and its bed-spacing footnote own this cultivar layout. No yield optimum is claimed.

<a id="sow"></a>
After frost danger passes and soil reaches at least 70°F, sow two seeds per position, ½–1 inch deep; thin to one established plant.[^johnnys-new-england-pie]

<a id="covers"></a>
Remove seedling row covers when plants begin flowering.[^johnnys-new-england-pie]

Mark positions, sow and cover seed, then check the seed zone for moisture and emergence. Thin after establishment; review cold soil, dryness and damaged seedlings if stands fail. These checks are editorial workflow rather than a validated emergence schedule. Continue with [care and fruit-failure investigation](care-for-winter-squash.md#investigate).

Indoor propagation, container depth and local performance remain research inputs. [Sources](../sources/pumpkin-research.md).


[^johnnys-new-england-pie]: [Johnny’s Selected Seeds — New England Pie, product 592G.11](https://www.johnnyseeds.com/vegetables/pumpkins/pie-pumpkins/new-england-pie-organic-pumpkin-seed-592G.11.html).

[^johnnys-pie-chart]: [Johnny’s Selected Seeds — Pie Pumpkin Comparison Chart, January 13, 2026](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw133d1429/assets/information/pumpkins-pie-varieties-comparison-chart.pdf).
