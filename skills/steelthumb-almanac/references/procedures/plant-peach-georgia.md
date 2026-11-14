---
type: Procedure
title: Plant a peach tree in Georgia
description: Site and nursery-stock decisions through ground planting, with ongoing care still requiring
  a local plan.
status: draft
sources:
- id: uga-peach
  title: Chavez and Cook — UGA Home Garden Peaches, Circular 1063 (reviewed 2018)
  resource: https://fieldreport.caes.uga.edu/publications/C1063/home-garden-peaches/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: select
    kind: recommendation
    statement: Choose a nursery cultivar/rootstock suited to the site and match cultivar chilling needs
      to local records.
    applicability:
      conditions: Georgia home-garden peach guidance; nursery tree in ground.
    evidence:
    - source_id: uga-peach
      relation: supports
      locator: Knowing your Fruit Tree; Planting, Culture, and Fertilization
  - id: site
    kind: recommendation
    statement: Use well-drained soil with 8–10 hours of daily sun.
    applicability:
      conditions: Georgia home-garden peach guidance; nursery tree in ground.
    evidence:
    - source_id: uga-peach
      relation: supports
      locator: Choosing a Site
    quantity:
      property: sun_duration
      unit: h/day
      min: 8
      max: 10
      basis: Outdoor sunlight in Georgia guidance, not lamp photoperiod.
  - id: test
    kind: recommendation
    statement: Test soil before planting to guide amendments.
    applicability:
      conditions: Georgia home-garden peach guidance; nursery tree in ground.
    evidence:
    - source_id: uga-peach
      relation: supports
      locator: Preparing the Soil
  - id: season
    kind: recommendation
    statement: Plant dormant trees December–February; keep bare roots moist and shaded until planting.
    applicability:
      conditions: Georgia home-garden peach guidance; nursery tree in ground.
    evidence:
    - source_id: uga-peach
      relation: supports
      locator: Planting, Culture, and Fertilization
  - id: space
    kind: recommendation
    statement: Allow 18–20 ft between trees.
    applicability:
      conditions: Georgia home-garden peach guidance; nursery tree in ground.
    evidence:
    - source_id: uga-peach
      relation: supports
      locator: Planting, Culture, and Fertilization
    quantity:
      property: tree_spacing
      unit: ft
      min: 18
      max: 20
      basis: UGA general ground spacing; resolve actual rootstock canopy before layout.
  - id: hole
    kind: recommendation
    statement: Dig twice the rootball width and preserve nursery planting depth.
    applicability:
      conditions: Georgia home-garden peach guidance; nursery tree in ground.
    evidence:
    - source_id: uga-peach
      relation: supports
      locator: Planting, Culture, and Fertilization
    quantity:
      property: hole_width_factor
      unit: ratio
      value: 2
      basis: Relative to rootball width; no new depth in centimetres.
  - id: finish
    kind: recommendation
    statement: Spread roots, backfill without compost or other amendment, firm, and water thoroughly.
    applicability:
      conditions: Georgia home-garden peach guidance; nursery tree in ground.
    evidence:
    - source_id: uga-peach
      relation: supports
      locator: Planting, Culture, and Fertilization
  - id: suckers
    kind: recommendation
    statement: Remove shoots originating below the graft once growth starts.
    applicability:
      conditions: Georgia home-garden peach guidance; nursery tree in ground.
    evidence:
    - source_id: uga-peach
      relation: supports
      locator: Planting, Culture, and Fertilization
  relations:
  - predicate: applies_to
    target: /crops/peach.md
---

# Plant a peach tree in Georgia

Use an identified [peach](../crops/peach.md), nursery label, soil-test recommendation, spade and water. Before buying, obtain the supplier's training/support instructions and confirm the nursery soil line; an obscured landmark requires clarification. Resolve a local ongoing irrigation, nutrition and pest plan before treating establishment as a complete growing route.

<a id="select"></a>
Choose a nursery cultivar/rootstock suited to the site and match cultivar chilling needs to local records.[^uga-peach]

<a id="site"></a>
Use well-drained soil with 8–10 hours of daily sun.[^uga-peach]

<a id="test"></a>
Test soil before planting to guide amendments.[^uga-peach]

<a id="season"></a>
Plant dormant trees December–February; keep bare roots moist and shaded until planting.[^uga-peach]

<a id="space"></a>
Allow 18–20 ft between trees.[^uga-peach]

<a id="hole"></a>
Dig twice the rootball width and preserve nursery planting depth.[^uga-peach]

<a id="finish"></a>
Spread roots, backfill without compost or other amendment, firm, and water thoroughly.[^uga-peach]

<a id="suckers"></a>
Remove shoots originating below the graft once growth starts.[^uga-peach]

UGA defines its chill-hour calculation using 32–45°F and an October 1–February 15 comparison window. This is the source's Georgia method, not an interchangeable chill-unit model or a universal season. Obtain the cultivar requirement in the same model as the local records. Named cultivar tables have not been visually reviewed and supply no adopted selections.

The no-amendment backfill instruction is the selected Georgia route. RHS allows organic matter in poor UK soil and wall sites; do not combine the two as a single recipe. See [source differences](../sources/peach-research.md).

Editorial follow-up: record planting depth, stock, test results and moisture condition. Check settling, lean and new growth; distinguish a dry rootball from wet surrounding soil before responding to wilt. Seek local diagnosis for persistent decline. For suitable untrained stock, continue with [Georgia open-centre formation](train-peach-open-centre-georgia.md). Support installation, repeat irrigation quantities and soil-specific fertilizer rates remain unresolved; obtain nursery and local extension instructions for those decisions.


[^uga-peach]: [Chavez and Cook — UGA Home Garden Peaches, Circular 1063 (reviewed 2018)](https://fieldreport.caes.uga.edu/publications/C1063/home-garden-peaches/).
