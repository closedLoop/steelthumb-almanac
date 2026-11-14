---
type: Procedure
title: Sow ajwain in the Indian field route
description: Region- and water-system-specific seedbed layout.
status: draft
sources:
- id: dasd-ajwain
  title: Directorate of Arecanut and Spices Development — Nursery practices for Ajwain; date unspecified
  resource: https://spicenurseries.in/variety-description.php?PL=T936a96d3c8bd1f8f2ff3M9bf31c7ff062U&View=description
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use well-drained loamy soil; in the northern Indian plains the DASD rabi route is sown
      in September–October.
    applicability:
      conditions: DASD Indian ajwain field guidance; distinguish northern-plains rabi from other seasons
        and irrigated from rainfed layouts.
    evidence:
    - source_id: dasd-ajwain
      relation: supports
      locator: Soil and Sowing time
  - id: depth
    kind: recommendation
    statement: Sow ajwain about 1.0–1.5 cm deep in a finely prepared seedbed with adequate moisture.
    applicability:
      conditions: DASD Indian ajwain field guidance; distinguish northern-plains rabi from other seasons
        and irrigated from rainfed layouts.
    evidence:
    - source_id: dasd-ajwain
      relation: supports
      locator: Preparation of land and Sowing method
    quantity:
      property: seed_depth
      unit: cm
      min: 1
      max: 1.5
      basis: Field seed depth; not a container depth.
  - id: spacing
    kind: recommendation
    statement: Use rows 45 cm apart under irrigation or 30 cm apart under rainfed production, maintaining
      20–30 cm between plants.
    applicability:
      conditions: DASD Indian ajwain field guidance; distinguish northern-plains rabi from other seasons
        and irrigated from rainfed layouts.
    evidence:
    - source_id: dasd-ajwain
      relation: supports
      locator: Sowing method
    quantity:
      property: within_row_plant_spacing
      unit: cm
      min: 20
      max: 30
      basis: Final between-plant distance; row spacing differs by water system.
  relations:
  - predicate: applies_to
    target: /crops/ajwain.md
---

# Sow ajwain in the Indian field route

Start with labeled [Trachyspermum ammi](../crops/ajwain.md) seed and a site nutrient/irrigation plan appropriate to the chosen season. A packet's cultivar and germination information should accompany the seed. This initial route does not set a seed mass per bed or fertilizer dose.

<a id="site"></a>
Use well-drained loamy soil; in the northern Indian plains the DASD rabi route is sown in September–October.[^dasd-ajwain]

<a id="depth"></a>
Sow ajwain about 1.0–1.5 cm deep in a finely prepared seedbed with adequate moisture.[^dasd-ajwain]

<a id="spacing"></a>
Use rows 45 cm apart under irrigation or 30 cm apart under rainfed production, maintaining 20–30 cm between plants.[^dasd-ajwain]

Editorial execution: mark the chosen row layout, place seed at the stated depth, cover and settle without compacting the bed heavily. Record sowing date and the actual moisture/irrigation. Use the supplying packet's density or seed-rate instructions pending a locally matched sowing-rate decision; final spacing is a thinning target, not an instruction to assume every seed will emerge.

After emergence use [early care](tend-ajwain-india.md). If emergence is uneven, compare seed lot, depth, surface crust and wet/dry patches before resowing. Persistent losses require a local assessment. The source's chemical seed treatments are not incorporated; current treatment decisions need the exact locally applicable label.

Other Indian seasons, pots and protected systems need separate route evidence. [Harvest](harvest-ajwain.md) · [Sources](../sources/ajwain-research.md).


[^dasd-ajwain]: [Directorate of Arecanut and Spices Development — Nursery practices for Ajwain; date unspecified](https://spicenurseries.in/variety-description.php?PL=T936a96d3c8bd1f8f2ff3M9bf31c7ff062U&View=description).
