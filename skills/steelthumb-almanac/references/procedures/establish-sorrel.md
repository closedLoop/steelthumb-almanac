---
type: Procedure
title: Establish culinary sorrel
description: Direct sow for bunching or plant labeled young sorrel in ground or a container.
status: draft
sources:
- id: rhs-sorrel
  title: RHS Advice Team — How to Grow Sorrel
  resource: https://www.rhs.org.uk/herbs/sorrel/grow-your-own
- id: johnny-sorrel
  title: 'Johnny’s Selected Seeds — Sorrel: Key Growing Information'
  resource: https://www.johnnyseeds.com/growers-library/vegetables/greens/sorrel-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose sun or partial shade and fertile, moisture-retentive soil.
    applicability:
      conditions: RHS UK guidance for common, French and red-veined culinary sorrels; retain species and
        local season.
    evidence:
    - source_id: rhs-sorrel
      relation: supports
      locator: Preparing The Ground
  - id: seed-depth
    kind: recommendation
    statement: For bunching sorrel, Johnny’s advises sowing from mid-spring through midsummer, ¼ inch
      deep with seeds 1 inch apart.
    applicability:
      conditions: Johnny’s Rumex spp. seed-crop guidance; intended bunching route, not every wild Rumex.
    evidence:
    - source_id: johnny-sorrel
      relation: supports
      locator: Direct Seeding
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: Bunching seed route; initial seed spacing retained in statement.
  - id: seed-layout
    kind: recommendation
    statement: Thin bunching plants to 8 inches apart in rows 12–18 inches apart.
    applicability:
      conditions: Johnny’s Rumex spp. seed-crop guidance; intended bunching route, not every wild Rumex.
    evidence:
    - source_id: johnny-sorrel
      relation: supports
      locator: Direct Seeding
    quantity:
      property: final_plant_spacing
      unit: in
      value: 8
      basis: Bunching route; row spacing retained separately in statement.
  - id: plant
    kind: recommendation
    statement: Plant acclimatized young sorrel in spring to early summer, at its previous depth, 20–30
      cm apart; firm and water.
    applicability:
      conditions: RHS UK guidance for common, French and red-veined culinary sorrels; retain species and
        local season.
    evidence:
    - source_id: rhs-sorrel
      relation: supports
      locator: Planting
    quantity:
      property: plant_spacing
      unit: cm
      min: 20
      max: 30
      basis: RHS young-plant route.
  - id: pot
    kind: recommendation
    statement: Use a container at least 30 cm wide and 20 cm deep, with equal parts peat-free soil-based
      and multipurpose compost.
    applicability:
      conditions: RHS UK guidance for common, French and red-veined culinary sorrels; retain species and
        local season.
    evidence:
    - source_id: rhs-sorrel
      relation: supports
      locator: 'Planting: container paragraph'
    quantity:
      property: minimum_container_width
      unit: cm
      value: 30
      basis: Depth minimum 20 cm; mix equal parts as stated by RHS, mixing basis not specified.
  relations:
  - predicate: applies_to
    target: /crops/sorrel.md
---

# Establish culinary sorrel

Choose one starting route and retain species, supplier and date. Have labeled seed or a young culinary plant, water and a prepared growing site. For a pot, use drainage openings and room for the specified medium; drainage openings are an editorial setup precaution. A single plant in the minimum-sized pot is the editorial layout here, not a trial-derived optimum.

<a id="site"></a>
Choose sun or partial shade and fertile, moisture-retentive soil.[^rhs-sorrel]

<a id="seed-depth"></a>
For bunching sorrel, Johnny’s advises sowing from mid-spring through midsummer, ¼ inch deep with seeds 1 inch apart.[^johnny-sorrel]

<a id="seed-layout"></a>
Thin bunching plants to 8 inches apart in rows 12–18 inches apart.[^johnny-sorrel]

<a id="plant"></a>
Plant acclimatized young sorrel in spring to early summer, at its previous depth, 20–30 cm apart; firm and water.[^rhs-sorrel]

<a id="pot"></a>
Use a container at least 30 cm wide and 20 cm deep, with equal parts peat-free soil-based and multipurpose compost.[^rhs-sorrel]

## Execute the selected route

For the seed route, prepare a fine seedbed and follow the depth, thinning and row settings above. Seedbed preparation is editorial implementation; use the seed supplier's packet for emergence conditions and calendar adjustment. This route does not invent an indoor propagation temperature.

For purchased plants, confirm they are acclimatized for outdoor planting. Indoor-raised plants still need a hardening-off plan before transfer. Place in the prepared soil or pot medium, retain the previous growing level, firm and water as above. Use the [care task](care-for-sorrel.md) immediately afterward and record subsequent new growth. Neither sparse emergence nor lack of immediate growth justifies an unresearched fertilizer dose.

## Alternatives and limits

RHS also gives a 1 cm direct-sowing depth, whereas this seed branch retains Johnny’s ¼-inch depth. These are source alternatives, not an exact unit conversion; do not average them. Plant spacing also belongs to its selected route. RHS allows wider French-sorrel spacing, but no new universal spread allowance is inferred here. For a larger permanent layout, obtain species/cultivar-specific dimensions.

Pot feeding depends on the chosen compost and its label; no complete perennial nutrient programme was established. Bag geometry, indoor seed raising and climate-controlled establishment remain incomplete. [Crop](../crops/sorrel.md) · [Sources](../sources/sorrel-research.md).


[^rhs-sorrel]: [RHS Advice Team — How to Grow Sorrel](https://www.rhs.org.uk/herbs/sorrel/grow-your-own).
[^johnny-sorrel]: [Johnny’s Selected Seeds — Sorrel: Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/greens/sorrel-key-growing-information.html).
