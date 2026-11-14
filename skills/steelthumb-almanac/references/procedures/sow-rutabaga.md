---
type: Procedure
title: Sow rutabaga for autumn roots
description: Direct-sown Iowa ground route, with local timing kept explicit.
status: draft
sources:
- id: iowa-turnip-rutabaga
  title: Aaron Steil and Richard Jauron — Growing Turnips and Rutabagas in the Home Garden (reviewed July
    2024)
  resource: https://yardandgarden.extension.iastate.edu/how-to/growing-turnips-and-rutabagas-home-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: In Iowa, sow rutabaga from June 15 to July 15 for autumn harvest.
    applicability:
      conditions: Iowa soil-grown rutabaga home-garden guidance; calendar not transferable to all climates.
    evidence:
    - source_id: iowa-turnip-rutabaga
      relation: supports
      locator: Planting, Rutabagas
  - id: site
    kind: recommendation
    statement: Use full sun and moist, well-drained, uncompacted soil.
    applicability:
      conditions: Iowa soil-grown rutabaga home-garden guidance; calendar not transferable to all climates.
    evidence:
    - source_id: iowa-turnip-rutabaga
      relation: supports
      locator: Growing Conditions
  - id: depth
    kind: recommendation
    statement: Sow ¼–½ inch deep in rows 18–24 inches apart.
    applicability:
      conditions: Iowa soil-grown rutabaga home-garden guidance; calendar not transferable to all climates.
    evidence:
    - source_id: iowa-turnip-rutabaga
      relation: supports
      locator: Planting, Rutabagas
    quantity:
      property: sowing_depth
      unit: in
      min: 0.25
      max: 0.5
      basis: Seed depth; separate row spacing preserved in statement.
  - id: thin
    kind: recommendation
    statement: After germination, Iowa thins rutabagas to 6 inches apart.
    applicability:
      conditions: Iowa soil-grown rutabaga home-garden guidance; calendar not transferable to all climates.
    evidence:
    - source_id: iowa-turnip-rutabaga
      relation: supports
      locator: Planting, Rutabagas
    quantity:
      property: final_plant_spacing
      unit: in
      value: 6
      basis: Iowa route; not averaged with Minnesota spacing.
  relations:
  - predicate: applies_to
    target: /crops/rutabaga.md
---

# Sow rutabaga for autumn roots

Use a labeled rutabaga cultivar selected for autumn roots. Have seed, prepared soil, a ruler and watering equipment. Obtain [soil-test fertility advice](care-for-rutabaga.md#soil-test) before planting. Outside Iowa, establish a local season rather than importing these dates.

<a id="season"></a>
In Iowa, sow rutabaga from June 15 to July 15 for autumn harvest.[^iowa-turnip-rutabaga]

<a id="site"></a>
Use full sun and moist, well-drained, uncompacted soil.[^iowa-turnip-rutabaga]

<a id="depth"></a>
Sow ¼–½ inch deep in rows 18–24 inches apart.[^iowa-turnip-rutabaga]

<a id="thin"></a>
After germination, Iowa thins rutabagas to 6 inches apart.[^iowa-turnip-rutabaga]

Prepare a level seedbed, mark rows and sow at the documented depth. Cover and water gently; this handling sequence is an editorial implementation of direct sowing. Thin after emergence, recording the actual stand and weather. Avoid using turnip's shorter calendar as a substitute.

The source leaves packet-specific seed intervals and germination limits open; retain the actual packet rather than inventing them. Use [care guidance](care-for-rutabaga.md) as plants establish. Record failed emergence separately from later wilting so subsequent diagnosis has a useful timeline.

[Crop hub](../crops/rutabaga.md) · [Source context](../sources/rutabaga-research.md).


[^iowa-turnip-rutabaga]: [Aaron Steil and Richard Jauron — Growing Turnips and Rutabagas in the Home Garden (reviewed July 2024)](https://yardandgarden.extension.iastate.edu/how-to/growing-turnips-and-rutabagas-home-garden).


[Ontario field-production branch and storage discrepancy](../guides/rutabaga-ontario.md).


[Swedish establishment and frost-harvest context](../guides/rutabaga-sweden.md).
