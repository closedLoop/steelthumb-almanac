---
type: Procedure
title: Sow sesame
description: Choose a regional method and retain its seed-depth and layout settings.
status: draft
sources:
- id: tnau-sesame-sow
  title: 'Tamil Nadu Agricultural University — Sesame: Sowing (revision unspecified)'
  resource: https://agritech.tnau.ac.in/agriculture/oilseeds_cropproduction_sowing.html
- id: tnau-sesame
  title: Tamil Nadu Agricultural University — Gingelly / Sesame crop management (March 2014)
  resource: https://agritech.tnau.ac.in/agriculture/2/oilseeds_gingelly.html
- id: uf-sesame
  title: UF/IFAS Gardening Solutions — Sesame (revision unspecified)
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/sesame/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: depth
    kind: recommendation
    statement: For the TNAU line-sown route, place seed 3 cm deep.
    applicability:
      conditions: Tamil Nadu field-grown sesame; confirm local cultivar, season and water regime. Not
        a container or global calendar.
    evidence:
    - source_id: tnau-sesame-sow
      relation: supports
      locator: Sowing, final bullet
    quantity:
      property: sowing_depth
      unit: cm
      value: 3
      basis: Seed depth for this regional route.
  - id: spacing
    kind: recommendation
    statement: Use 30 cm between plants and between rows for the TNAU line-sown route.
    applicability:
      conditions: Tamil Nadu field-grown sesame; confirm local cultivar, season and water regime. Not
        a container or global calendar.
    evidence:
    - source_id: tnau-sesame
      relation: supports
      locator: 6. Spacing
    quantity:
      property: plant_spacing
      unit: cm
      value: 30
      basis: Final plant spacing; row spacing also 30 cm in the statement.
  - id: sand
    kind: recommendation
    statement: Mix seed with four times its volume of dry sand to distribute it along the furrow.
    applicability:
      conditions: Tamil Nadu field-grown sesame; confirm local cultivar, season and water regime. Not
        a container or global calendar.
    evidence:
    - source_id: tnau-sesame
      relation: supports
      locator: 9. Sowing, sand bullet
    quantity:
      property: sand_to_seed_volume_ratio
      unit: ratio
      value: 4
      basis: Four volumes of dry sand to one volume of seed.
  - id: florida-site
    kind: recommendation
    statement: In the Florida home-garden route, use full sun and ensure seed-to-soil contact and sufficient
      germination moisture.
    applicability:
      conditions: Florida home gardens; cultivar and local season still required.
    evidence:
    - source_id: uf-sesame
      relation: supports
      locator: Planting and Care
  - id: florida-depth
    kind: recommendation
    statement: The Florida home-garden guide gives a sowing depth of half an inch.
    applicability:
      conditions: Florida guidance; not converted into the TNAU method.
    evidence:
    - source_id: uf-sesame
      relation: supports
      locator: Planting and Care
    quantity:
      property: sowing_depth
      unit: inch
      value: 0.5
      basis: UF/IFAS home-garden seed depth.
  relations:
  - predicate: applies_to
    target: /crops/sesame.md
---

# Sow sesame

Before sowing, obtain labeled planting seed, a region-suited cultivar/season, a prepared soil bed, water and a measured layout. Confirm capsule behavior with the supplier. Nutrient amounts need a soil-test-based local recommendation; no fertilizer package is supplied here.

## Tamil Nadu line-sown method

<a id="depth"></a>
For the TNAU line-sown route, place seed 3 cm deep.[^tnau-sesame-sow]

<a id="spacing"></a>
Use 30 cm between plants and between rows for the TNAU line-sown route.[^tnau-sesame]

<a id="sand"></a>
Mix seed with four times its volume of dry sand to distribute it along the furrow.[^tnau-sesame]

Cover the placed seed with soil as directed by TNAU. The final layout is not an instruction to place an unspecified mass of seed at each station. Seed-lot germination, initial distribution and thinning need attention; this collection does not yet prescribe a complete thinning schedule.

## Separate Florida method

<a id="florida-site"></a>
In the Florida home-garden route, use full sun and ensure seed-to-soil contact and sufficient germination moisture.[^uf-sesame]

<a id="florida-depth"></a>
The Florida home-garden guide gives a sowing depth of half an inch.[^uf-sesame]

The Florida depth differs from the Indian method; do not average them or silently attach Indian spacing to the Florida branch. The Florida page's temperature number lacks a displayed unit, so it is not adopted as a calibrated threshold. Confirm the current local sowing window and cultivar instructions before execution.

After sowing, record emergence by row and investigate missing sections through [care checks](care-for-sesame.md). Pots, transplants and soilless propagation remain open. [Crop hub](../crops/sesame.md).


[^tnau-sesame-sow]: [Tamil Nadu Agricultural University — Sesame: Sowing (revision unspecified)](https://agritech.tnau.ac.in/agriculture/oilseeds_cropproduction_sowing.html).
[^tnau-sesame]: [Tamil Nadu Agricultural University — Gingelly / Sesame crop management (March 2014)](https://agritech.tnau.ac.in/agriculture/2/oilseeds_gingelly.html).
[^uf-sesame]: [UF/IFAS Gardening Solutions — Sesame (revision unspecified)](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/sesame/).

See [Sudan regional establishment](../guides/sesame-sudan.md) for distinct calendar and layout evidence; its local depth remains unresolved.
