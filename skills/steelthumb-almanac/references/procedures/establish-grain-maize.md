---
type: Procedure
title: Establish maize for food grain
description: Regional field establishment decisions with cultivar and garden-layout gaps.
status: draft
sources:
- id: umn-corn-plant2022
  title: Jeff Coulter — Strategies for successful corn planting, University of Minnesota Extension, 4
    April 2022
  resource: https://blog-crop-news.extension.umn.edu/2022/04/strategies-for-successful-corn-planting.html
- id: nss-corn-seed
  title: Native Seeds/SEARCH — Saving Seed from Corn; adapted from Joy Hought and Melissa Kruse-Peeples,
    Saving Seeds in the South West
  resource: https://cdn.shopify.com/s/files/1/0157/0808/files/Saving_Seed_from_Corn.pdf?v=1601932929
- id: hoss-indian-flour
  title: Hoss — Indian Flour Corn, product description and growing information
  resource: https://growhoss.com/products/indian-flour-corn
- id: kalro-maize-land
  title: KALRO — Maize Land preparation
  resource: https://www.kalro.org/maize/maize-land-preparation/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: depth
    kind: recommendation
    statement: Minnesota recommends 2-inch planting depth in most situations, allowing 2.5 inches to reach
      moisture in very dry soil.
    applicability:
      conditions: Minnesota Extension grain-corn field guidance, April 2022; regional agronomy, not a
        tested layout for every flour/flint landrace, container or soilless system.
    evidence:
    - source_id: umn-corn-plant2022
      relation: supports
      locator: Planting depth
    quantity:
      property: sowing_depth
      unit: in
      value: 2
      basis: Usual field recommendation; 2.5 inches is a separate very-dry-soil branch, not a general
        range.
  - id: temperature
    kind: recommendation
    statement: The article gives 50°F as the minimum soil temperature for corn germination.
    applicability:
      conditions: Minnesota Extension grain-corn field guidance, April 2022; regional agronomy, not a
        tested layout for every flour/flint landrace, container or soilless system.
    evidence:
    - source_id: umn-corn-plant2022
      relation: supports
      locator: Soil temperature
    quantity:
      property: germination_soil_temperature
      unit: degF
      value: 50
      basis: Minimum stated threshold in seed-zone soil; not an air-temperature threshold or optimum.
  - id: wet-soil
    kind: recommendation
    statement: Avoid tillage and planting while soil is too wet.
    applicability:
      conditions: Minnesota Extension grain-corn field guidance, April 2022; regional agronomy, not a
        tested layout for every flour/flint landrace, container or soilless system.
    evidence:
    - source_id: umn-corn-plant2022
      relation: supports
      locator: Soil moisture at tillage and planting
  - id: population
    kind: recommendation
    statement: Match planting rate to soil productivity, expected yield and the hybrid’s specific guidance.
    applicability:
      conditions: Minnesota Extension grain-corn field guidance, April 2022; regional agronomy, not a
        tested layout for every flour/flint landrace, container or soilless system.
    evidence:
    - source_id: umn-corn-plant2022
      relation: supports
      locator: Planting rate
  - id: check
    kind: recommendation
    statement: Dig up planted seed at multiple positions across the planter to check depth and seed-to-soil
      contact.
    applicability:
      conditions: Minnesota Extension grain-corn field guidance, April 2022; regional agronomy, not a
        tested layout for every flour/flint landrace, container or soilless system.
    evidence:
    - source_id: umn-corn-plant2022
      relation: supports
      locator: Planting depth
  - id: wind
    kind: descriptive
    statement: Corn is wind-pollinated, and each silk connects to an individual immature kernel.
    applicability:
      conditions: Native Seeds/SEARCH corn seed-stewardship guidance, undated two-page handout inspected
        2026-09-28; includes Southwestern landraces. Pollination management, not proof of varietal purity
        or a complete food-grain production system.
    evidence:
    - source_id: nss-corn-seed
      relation: supports
      locator: Page 1, How Corn Reproduces
  - id: block
    kind: recommendation
    statement: Arrange plants in a block to improve pollen exchange over short distances.
    applicability:
      conditions: Native Seeds/SEARCH corn seed-stewardship guidance, undated two-page handout inspected
        2026-09-28; includes Southwestern landraces. Pollination management, not proof of varietal purity
        or a complete food-grain production system.
    evidence:
    - source_id: nss-corn-seed
      relation: supports
      locator: Page 1, How Corn Reproduces
  - id: crossing
    kind: descriptive
    statement: Nearby corn types can cross-pollinate, affecting harvested kernels as well as subsequent
      seed generations.
    applicability:
      conditions: Native Seeds/SEARCH corn seed-stewardship guidance, undated two-page handout inspected
        2026-09-28; includes Southwestern landraces. Pollination management, not proof of varietal purity
        or a complete food-grain production system.
    evidence:
    - source_id: nss-corn-seed
      relation: supports
      locator: Page 1, How Corn Reproduces, final paragraph
  - id: hoss-depth
    kind: recommendation
    statement: Hoss directs sowing this selection after the last frost at 1 inch deep.
    applicability:
      conditions: Hoss seed selection sold as Indian Flour Corn, undated supplier page inspected 2026-09-28.
        Retain supplier/lot identity; no tribal provenance or equivalence to other Rainbow Corn listings
        established.
    evidence:
    - source_id: hoss-indian-flour
      relation: supports
      locator: Indian Flour Corn Planting Information
    quantity:
      property: sowing_depth
      unit: in
      value: 1
      basis: Named supplier selection, direct sowing after frost; separate from the Minnesota field branch.
  - id: hoss-thin
    kind: recommendation
    statement: After emergence, thin to 8–12 inches between plants; the supplier calls for wider spacing
      where water is scarce.
    applicability:
      conditions: Hoss seed selection sold as Indian Flour Corn, undated supplier page inspected 2026-09-28.
        Retain supplier/lot identity; no tribal provenance or equivalence to other Rainbow Corn listings
        established.
    evidence:
    - source_id: hoss-indian-flour
      relation: supports
      locator: Growing Information, planting paragraph
    quantity:
      property: retained_plant_spacing
      unit: in
      min: 8
      max: 12
      basis: Final in-row spacing after thinning; source permits the close end with drip irrigation and
        calls for wider spacing under scarcity.
  - id: hoss-rows
    kind: recommendation
    statement: Hoss places rows 30–36 inches apart in a square planting for pollination.
    applicability:
      conditions: Hoss seed selection sold as Indian Flour Corn, undated supplier page inspected 2026-09-28.
        Retain supplier/lot identity; no tribal provenance or equivalence to other Rainbow Corn listings
        established.
    evidence:
    - source_id: hoss-indian-flour
      relation: supports
      locator: Growing Information, planting paragraph
    quantity:
      property: row_spacing
      unit: in
      min: 30
      max: 36
      basis: Rows within a square planting for the named selection; not a minimum block area or row count.
  - id: kenya-highland
    kind: recommendation
    statement: KALRO gives highland pure maize stands 75 cm between rows and 25 cm between hills, retaining
      one plant per hill.
    applicability:
      conditions: Kenyan KALRO regional guidance, undated HTML inspected 2026-09-28. Pure maize stands;
        highland and medium-altitude branches kept distinct. Select locally suited planting material.
    evidence:
    - source_id: kalro-maize-land
      relation: supports
      locator: Table 3, Highland row, pure stand
    quantity:
      property: hill_spacing
      unit: cm
      value: 25
      basis: Highland pure stand, 75 cm rows, one retained plant per hill.
  - id: kenya-medium
    kind: recommendation
    statement: For medium-altitude pure stands, KALRO gives 75 cm rows and 30 cm between hills, with one
      plant per hill.
    applicability:
      conditions: Kenyan KALRO regional guidance, undated HTML inspected 2026-09-28. Pure maize stands;
        highland and medium-altitude branches kept distinct. Select locally suited planting material.
    evidence:
    - source_id: kalro-maize-land
      relation: supports
      locator: Table 3, Medium row, pure stand
    quantity:
      property: hill_spacing
      unit: cm
      value: 30
      basis: Medium-altitude pure stand, 75 cm rows, one retained plant per hill.
  - id: kenya-depth
    kind: recommendation
    statement: In highland and medium-altitude well-drained sandy-loam soils, KALRO gives a planting depth
      of 2–3 cm.
    applicability:
      conditions: Kenyan KALRO regional guidance, undated HTML inspected 2026-09-28. Pure maize stands;
        highland and medium-altitude branches kept distinct. Select locally suited planting material.
    evidence:
    - source_id: kalro-maize-land
      relation: supports
      locator: Planting depth
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 3
      basis: Highland/medium-altitude well-drained sandy-loam soil; not all Kenyan soils.
  relations:
  - predicate: applies_to
    target: /crops/maize-grain.md
---

# Establish maize for food grain

## Purpose and prerequisites

Establish a named food-grain maize crop. Retain cultivar, seed-lot germination, treatment status and supplier instructions. Resolve local season length, row/plant layout, pollen supply and isolation before sowing. Obtain a soil assessment and nutrient/water plan. Arrange harvesting and drying capacity before scaling.

## Minnesota field branch

<a id="depth"></a>
Minnesota recommends 2-inch planting depth in most situations, allowing 2.5 inches to reach moisture in very dry soil.[^umn-corn-plant2022]

<a id="temperature"></a>
The article gives 50°F as the minimum soil temperature for corn germination.[^umn-corn-plant2022]

<a id="wet-soil"></a>
Avoid tillage and planting while soil is too wet.[^umn-corn-plant2022]

<a id="population"></a>
Match planting rate to soil productivity, expected yield and the hybrid’s specific guidance.[^umn-corn-plant2022]

<a id="check"></a>
Dig up planted seed at multiple positions across the planter to check depth and seed-to-soil contact.[^umn-corn-plant2022]

The stated minimum temperature is not an instruction to ignore a cooling forecast. Use seed-zone measurements and local seed instructions. Do not import this branch’s depth into the existing sweet-corn procedure or apply modern hybrid field populations to an unidentified flour-corn landrace.

## Pollination layout and nearby corn

<a id="wind"></a>
Corn is wind-pollinated, and each silk connects to an individual immature kernel.[^nss-corn-seed]

<a id="block"></a>
Arrange plants in a block to improve pollen exchange over short distances.[^nss-corn-seed]

<a id="crossing"></a>
Nearby corn types can cross-pollinate, affecting harvested kernels as well as subsequent seed generations.[^nss-corn-seed]

This supplies a block-layout principle, not numerical row/plant spacing. Identify nearby maize and overlapping flowering before planting. For an attempt to control parentage, see [bagged hand pollination](hand-pollinate-grain-maize.md). Food production and maintaining genetic diversity across seed generations are distinct goals; do not treat a small productive plot as adequate for long-term seed stewardship.

## Hoss flour-corn garden branch

<a id="hoss-depth"></a>
Hoss directs sowing this selection after the last frost at 1 inch deep.[^hoss-indian-flour]

<a id="hoss-thin"></a>
After emergence, thin to 8–12 inches between plants; the supplier calls for wider spacing where water is scarce.[^hoss-indian-flour]

<a id="hoss-rows"></a>
Hoss places rows 30–36 inches apart in a square planting for pollination.[^hoss-indian-flour]

Use this branch with the [named Hoss selection](../cultivars/maize-indian-flour-hoss.md). Its depth differs from Minnesota’s field reference; do not average them into a new recommendation. The listing also labels 8–12 inches as seed spacing, while its prose uses that range after thinning. Initial seed count per station is not established here. Water volume, final block dimensions and complete local care remain unresolved.

## Kenyan highland and medium-altitude branch

<a id="kenya-highland"></a>
KALRO gives highland pure maize stands 75 cm between rows and 25 cm between hills, retaining one plant per hill.[^kalro-maize-land]

<a id="kenya-medium"></a>
For medium-altitude pure stands, KALRO gives 75 cm rows and 30 cm between hills, with one plant per hill.[^kalro-maize-land]

<a id="kenya-depth"></a>
In highland and medium-altitude well-drained sandy-loam soils, KALRO gives a planting depth of 2–3 cm.[^kalro-maize-land]

Use the matching regional row and soil condition, rather than averaging these settings with Minnesota or Hoss guidance. Retained plants per hill are not initial seeds per hole. Thinning timing, a locally suitable cultivar and complete nutrient/water management still need evidence. The source’s dryland density table contains an arithmetic inconsistency, so no dryland population recommendation is adopted here.

## Inspect and follow up

Editorial check: compare the timing and pattern of emergence with measured seed depth, moisture and seed-to-soil contact. Investigate gaps before increasing seed rate or assigning a disease diagnosis. Record observations and corrective actions separately.

The Hoss branch supplies plant/row spacing for its selection. Locally reliable pollen supply, irrigation volume, feeding, weed control and pest diagnosis remain unresolved. These missing inputs prevent a complete home-bed protocol.

[Crop](../crops/maize-grain.md) · [Maturity assessment](assess-grain-maize-maturity.md) · [Sources](../sources/maize-grain-research.md).


[^umn-corn-plant2022]: [Jeff Coulter — Strategies for successful corn planting, University of Minnesota Extension, 4 April 2022](https://blog-crop-news.extension.umn.edu/2022/04/strategies-for-successful-corn-planting.html).

[^nss-corn-seed]: [Native Seeds/SEARCH — Saving Seed from Corn; adapted from Joy Hought and Melissa Kruse-Peeples, Saving Seeds in the South West](https://cdn.shopify.com/s/files/1/0157/0808/files/Saving_Seed_from_Corn.pdf?v=1601932929).

[^hoss-indian-flour]: [Hoss — Indian Flour Corn, product description and growing information](https://growhoss.com/products/indian-flour-corn).

[^kalro-maize-land]: [KALRO — Maize Land preparation](https://www.kalro.org/maize/maize-land-preparation/).
