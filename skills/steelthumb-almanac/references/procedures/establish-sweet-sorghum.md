---
type: Procedure
title: Establish and tend sweet sorghum
description: Separate historical Kentucky field and Sugar Drip supplier direct-sowing branches.
status: draft
sources:
- id: bitzer-agr122
  title: Morris J. Bitzer — Production of Sweet Sorghum for Syrup in Kentucky, AGR-122, revised November
    1994, copyright 1997
  resource: https://publications.ca.uky.edu/files/agr122.pdf
- id: driftless-sugardrip
  title: Driftless Seed Supply — Cereal Sugar Drip Sweet Sorghum, product description and direct-sowing
    directions
  resource: https://driftlessseeds.com/products/cereal-sugar-drip-sweet-sorghum-organic
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Choose a variety that can reach harvest before the local first killing frost.
    applicability:
      conditions: Historical Kentucky sweet-sorghum syrup-crop guidance; open ground, locally adapted
        sweet-stem seed. Not a current chemical label or guaranteed yield.
    evidence:
    - source_id: bitzer-agr122
      relation: supports
      locator: Page 1, variety-selection paragraphs
  - id: site
    kind: recommendation
    statement: Use deep, moderately to well-drained soil with good surface drainage.
    applicability:
      conditions: Historical Kentucky sweet-sorghum syrup-crop guidance; open ground, locally adapted
        sweet-stem seed. Not a current chemical label or guaranteed yield.
    evidence:
    - source_id: bitzer-agr122
      relation: supports
      locator: Page 3, Land Selection
  - id: soil-test
    kind: recommendation
    statement: Use soil tests to determine fertilizer type and amount.
    applicability:
      conditions: Historical Kentucky sweet-sorghum syrup-crop guidance; open ground, locally adapted
        sweet-stem seed. Not a current chemical label or guaranteed yield.
    evidence:
    - source_id: bitzer-agr122
      relation: supports
      locator: Page 3, Fertilization
  - id: soil-warmth
    kind: recommendation
    statement: For direct sowing, Kentucky guidance requires soil at least 65°F at 2 inches depth.
    applicability:
      conditions: Historical Kentucky sweet-sorghum syrup-crop guidance; open ground, locally adapted
        sweet-stem seed. Not a current chemical label or guaranteed yield.
    evidence:
    - source_id: bitzer-agr122
      relation: supports
      locator: Page 3, Date of Planting
    quantity:
      property: minimum_sowing_soil_temperature
      unit: °F
      value: 65
      basis: Soil measured at 2 inches, not air temperature; Kentucky direct-sown branch.
  - id: layout
    kind: recommendation
    statement: Use rows 36–40 inches apart; sow 3–4 seeds per row-foot for a final stand of 2–3 plants
      per row-foot.
    applicability:
      conditions: Historical Kentucky sweet-sorghum syrup-crop guidance; open ground, locally adapted
        sweet-stem seed. Not a current chemical label or guaranteed yield.
    evidence:
    - source_id: bitzer-agr122
      relation: supports
      locator: Page 3, Direct Seeding
    quantity:
      property: row_spacing
      unit: in
      min: 36
      max: 40
      basis: Historical field layout; sowing and final stand densities are distinct.
  - id: crowding
    kind: descriptive
    statement: Overcrowded stands can produce thinner canes with lower juice yield per unit stalk weight.
    applicability:
      conditions: Historical Kentucky sweet-sorghum syrup-crop guidance; open ground, locally adapted
        sweet-stem seed. Not a current chemical label or guaranteed yield.
    evidence:
    - source_id: bitzer-agr122
      relation: supports
      locator: Page 3, Direct Seeding
  - id: cultivate
    kind: recommendation
    statement: Begin cultivation when plants are 4–5 inches tall, avoiding root pruning as plants enlarge.
    applicability:
      conditions: Historical Kentucky sweet-sorghum syrup-crop guidance; open ground, locally adapted
        sweet-stem seed. Not a current chemical label or guaranteed yield.
    evidence:
    - source_id: bitzer-agr122
      relation: supports
      locator: Page 4, Weed Control
    quantity:
      property: cultivation_start_height
      unit: in
      min: 4
      max: 5
      basis: Direct-sown crop height; not days after sowing.
  - id: supplier-sow
    kind: recommendation
    statement: After the last frost, sow Sugar Drip ¼ inch deep, 6–8 inches apart in 12-inch rows; thin
      to 8–12 inches.
    applicability:
      conditions: Driftless Seed Supply Sugar Drip direct-sowing description; supplier branch kept separate
        from Kentucky field row layout. Current seed lot and regional suitability require confirmation.
    evidence:
    - source_id: driftless-sugardrip
      relation: supports
      locator: Description, direct-seeding paragraph
    quantity:
      property: supplier_sowing_depth
      unit: in
      value: 0.25
      basis: Named Sugar Drip supplier route; not the Kentucky row layout.
  - id: supplier-card
    kind: descriptive
    statement: The supplier’s summary card instead gives 12 inches within and between rows.
    applicability:
      conditions: Driftless Seed Supply Sugar Drip direct-sowing description; supplier branch kept separate
        from Kentucky field row layout. Current seed lot and regional suitability require confirmation.
    evidence:
    - source_id: driftless-sugardrip
      relation: supports
      locator: Seed Spacing card
    quantity:
      property: supplier_card_spacing
      unit: in
      value: 12
      basis: Card value differs from description sowing interval; may be a final layout, but source does
        not explain.
  relations:
  - predicate: applies_to
    target: ../crops/sweet-sorghum.md
---

# Establish and tend sweet sorghum

## Select a route and prepare

For the [sweet-stalk crop](../crops/sweet-sorghum.md), retain cultivar and seed-lot identity, field history and local frost window. Arrange sunlight, water access and a processing destination. Exact light duration and an irrigation schedule have not been established here. The historical field route requires local soil-test interpretation; no old chemical application or generic fertilizer dose is imported.

## Kentucky ground reference

<a id="season"></a>
Choose a variety that can reach harvest before the local first killing frost.[^bitzer-agr122]

<a id="site"></a>
Use deep, moderately to well-drained soil with good surface drainage.[^bitzer-agr122]

<a id="soil-test"></a>
Use soil tests to determine fertilizer type and amount.[^bitzer-agr122]

<a id="soil-warmth"></a>
For direct sowing, Kentucky guidance requires soil at least 65°F at 2 inches depth.[^bitzer-agr122]

<a id="layout"></a>
Use rows 36–40 inches apart; sow 3–4 seeds per row-foot for a final stand of 2–3 plants per row-foot.[^bitzer-agr122]

<a id="crowding"></a>
Overcrowded stands can produce thinner canes with lower juice yield per unit stalk weight.[^bitzer-agr122]

<a id="cultivate"></a>
Begin cultivation when plants are 4–5 inches tall, avoiding root pruning as plants enlarge.[^bitzer-agr122]

This field source does not specify direct-sowing cover depth. Resolve it with the actual seed source instead of silently attaching a depth from an unrelated grain-sorghum protocol.

## Separate Sugar Drip supplier route

<a id="supplier-sow"></a>
After the last frost, sow Sugar Drip ¼ inch deep, 6–8 inches apart in 12-inch rows; thin to 8–12 inches.[^driftless-sugardrip]

<a id="supplier-card"></a>
The supplier’s summary card instead gives 12 inches within and between rows.[^driftless-sugardrip]

The final spacing range includes the card value, but the source does not explain the difference. Follow one documented branch and record actual spacing; seek packet clarification before treating the summary as a sowing-density correction. Its transplant-spacing text is malformed and is not repaired by guesswork. No maturity interval is adopted because its starting event and syrup-harvest endpoint are unstated.

## Investigate and follow up

Editorial check: distinguish poor emergence, a crowded stand of thin canes, and later leaning/broken stalks. Record seed lot, actual cover and stand density, soil moisture/temperature, weeds, storms and visible damage. Use the supported layout and weed control; obtain local plant-health help for unexplained lesions or collapse. Crowding is a possible contributor, not proof of the cause of a particular failure. Keep losses in the record.

Local irrigation quantities, named cultivar disease assessment, complete transplant nursery and container inputs remain open. Combining Kentucky care with the supplier layout is an editorial adaptation, not a trial of that combination. Continue to [stalk harvest](harvest-sweet-sorghum-stalks.md). [Sources](../sources/sweet-sorghum-research.md).


[^bitzer-agr122]: [Morris J. Bitzer — Production of Sweet Sorghum for Syrup in Kentucky, AGR-122, revised November 1994, copyright 1997](https://publications.ca.uky.edu/files/agr122.pdf).
[^driftless-sugardrip]: [Driftless Seed Supply — Cereal Sugar Drip Sweet Sorghum, product description and direct-sowing directions](https://driftlessseeds.com/products/cereal-sugar-drip-sweet-sorghum-organic).
