---
type: Procedure
title: Grow and lift arrowroot in the Indian field route
description: Rhizome-piece establishment and rainfed field care with supplemental irrigation and manual
  harvest.
status: draft
sources:
- id: ctcri-agrotech2023
  title: Sunitha, Suja and Jaganathan — Agrotechniques of Tropical Tuber Crops (2023)
  resource: https://www.ctcri.org/public/publications/2025-01/7-agrotechniques.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose partial shade and fertile, deep, well-drained sandy loam; avoid waterlogging.
    applicability:
      conditions: ICAR-CTCRI November 2023 Indian rainfed arrowroot guidance; rhizome-piece field route,
        not every climate or cultivar.
    evidence:
    - source_id: ctcri-agrotech2023
      relation: supports
      locator: Printed p.49, Climate and Soil
  - id: material
    kind: recommendation
    statement: Use rhizome tips with 2–4 nodes, avoiding very thin pieces.
    applicability:
      conditions: ICAR-CTCRI November 2023 Indian rainfed arrowroot guidance; rhizome-piece field route,
        not every climate or cultivar.
    evidence:
    - source_id: ctcri-agrotech2023
      relation: supports
      locator: Printed p.49, Planting material
    quantity:
      property: propagule_node_count
      unit: node
      min: 2
      max: 4
      basis: Rhizome-tip planting pieces.
  - id: bed
    kind: recommendation
    statement: Prepare beds 15–20 cm high and 1 m wide, separated by 50 cm.
    applicability:
      conditions: ICAR-CTCRI November 2023 Indian rainfed arrowroot guidance; rhizome-piece field route,
        not every climate or cultivar.
    evidence:
    - source_id: ctcri-agrotech2023
      relation: supports
      locator: Printed p.49, Method of planting
    quantity:
      property: bed_height
      unit: cm
      min: 15
      max: 20
      basis: Raised-bed height, not rhizome burial depth; width 1 m and separation 50 cm.
  - id: layout
    kind: descriptive
    statement: The guide includes a 30 × 15 cm rhizome-piece layout.
    applicability:
      conditions: ICAR-CTCRI November 2023 Indian rainfed arrowroot guidance; rhizome-piece field route,
        not every climate or cultivar.
    evidence:
    - source_id: ctcri-agrotech2023
      relation: supports
      locator: Printed p.49, Method of planting
    quantity:
      property: planting_grid_first_axis
      unit: cm
      value: 30
      basis: Grid second axis 15 cm; source also describes a 30 cm apart option.
  - id: plant
    kind: recommendation
    statement: Plant rhizome pieces 5–7.5 cm deep, cover with soil, and mulch after planting.
    applicability:
      conditions: ICAR-CTCRI November 2023 Indian rainfed arrowroot guidance; rhizome-piece field route,
        not every climate or cultivar.
    evidence:
    - source_id: ctcri-agrotech2023
      relation: supports
      locator: Printed pp.49–50, Method of planting
    quantity:
      property: planting_depth
      unit: cm
      min: 5
      max: 7.5
      basis: Source planting depth; top-versus-base datum not explicit.
  - id: water
    kind: recommendation
    statement: During dry spells in the first 3–4 months, provide supplementary irrigation weekly.
    applicability:
      conditions: ICAR-CTCRI November 2023 Indian rainfed arrowroot guidance; rhizome-piece field route,
        not every climate or cultivar.
    evidence:
    - source_id: ctcri-agrotech2023
      relation: supports
      locator: Printed p.50, Irrigation, weeding and intercultural operation
    quantity:
      property: supplementary_irrigation_interval
      unit: day
      value: 7
      basis: Dry-spell guidance during first 3–4 months; no fixed volume supplied.
  - id: care
    kind: recommendation
    statement: Keep weeds controlled during establishment, earth up while weeding, and remove flowers
      as they appear.
    applicability:
      conditions: ICAR-CTCRI November 2023 Indian rainfed arrowroot guidance; rhizome-piece field route,
        not every climate or cultivar.
    evidence:
    - source_id: ctcri-agrotech2023
      relation: supports
      locator: Printed p.50, Irrigation, weeding and intercultural operation
  - id: harvest
    kind: recommendation
    statement: At maturity, indicated by yellowing, wilting and drying leaves, dig plants and separate
      rhizomes.
    applicability:
      conditions: ICAR-CTCRI November 2023 Indian rainfed arrowroot guidance; rhizome-piece field route,
        not every climate or cultivar.
    evidence:
    - source_id: ctcri-agrotech2023
      relation: supports
      locator: Printed p.50, Harvesting and yield
  relations:
  - predicate: applies_to
    target: /crops/arrowroot.md
---

# Grow and lift arrowroot in the Indian field route


## Scope and inputs

For identified [Maranta arrowroot](../crops/arrowroot.md), in a locally suitable warm growing season. Obtain stock orientation and depth-datum instructions, a soil-based fertilizer plan and reliable irrigation access before planting. CTCRI's seasonal example follows onset of Indian monsoon rains; it is not a planting calendar for every country. This route excludes its separate sucker nursery and clump methods.

## Establish

<a id="site"></a>
Choose partial shade and fertile, deep, well-drained sandy loam; avoid waterlogging.[^ctcri-agrotech2023]

<a id="material"></a>
Use rhizome tips with 2–4 nodes, avoiding very thin pieces.[^ctcri-agrotech2023]

<a id="bed"></a>
Prepare beds 15–20 cm high and 1 m wide, separated by 50 cm.[^ctcri-agrotech2023]

<a id="layout"></a>
The guide includes a 30 × 15 cm rhizome-piece layout.[^ctcri-agrotech2023]

<a id="plant"></a>
Plant rhizome pieces 5–7.5 cm deep, cover with soil, and mulch after planting.[^ctcri-agrotech2023]

Editorial route choice: use the explicitly stated rectangular layout for this branch. The source's alternative distance is not averaged with it, and its comparative-yield wording is not adopted as an independently verified optimum. Record actual placement and stock identity. Nursery preparation, pot volume and artificial-light settings cannot be inferred from the field bed dimensions.

## Maintain and harvest

<a id="water"></a>
During dry spells in the first 3–4 months, provide supplementary irrigation weekly.[^ctcri-agrotech2023]

<a id="care"></a>
Keep weeds controlled during establishment, earth up while weeding, and remove flowers as they appear.[^ctcri-agrotech2023]

<a id="harvest"></a>
At maturity, indicated by yellowing, wilting and drying leaves, dig plants and separate rhizomes.[^ctcri-agrotech2023]

Use soil moisture and rainfall observations to adjust the amount of supplemental water; a weekly interval alone does not specify dose. Record seasonal development and check local cultivar guidance before interpreting declining foliage. A single wilting plant with damaged roots or saturated soil requires investigation rather than automatic harvest. Seek local diagnosis for unexplained losses and retain observations separately from proposed causes.

The sources give differing maturity estimates; see [source boundaries](../sources/arrowroot-research.md). Record planting and lifting dates, rhizome condition and mechanical damage. This procedure ends with raw rhizomes, not finished starch. A separately supported food-processing route is still needed.


[^ctcri-agrotech2023]: [Sunitha, Suja and Jaganathan — Agrotechniques of Tropical Tuber Crops (2023)](https://www.ctcri.org/public/publications/2025-01/7-agrotechniques.pdf).
