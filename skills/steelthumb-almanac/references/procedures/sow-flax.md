---
type: Procedure
title: Sow seed flax
description: Separate field depth and stand targets from a Pacific Northwest grower layout.
status: draft
sources:
- id: ndsu-flax
  title: NDSU Extension — Flax Production for Oil and Seed in North Dakota, A1038 (revised September 2026)
  resource: https://www.ndsu.edu/agriculture/extension/publications/flax-production-oil-and-seed-north-dakota
- id: bbgp-flax
  title: 'Backyard Beans and Grains Project / Resilient Seeds — Growing Info Sheet: Flax (revision unspecified)'
  resource: https://www.resilientseeds.com/uploads/7/1/8/6/7186781/flax.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Avoid poorly drained or highly saline soils for seed flax.
    applicability:
      conditions: NDSU North Dakota seed-flax field guidance, September 2026; confirm local cultivar and
        growing conditions.
    evidence:
    - source_id: ndsu-flax
      relation: supports
      locator: Growing Flax
  - id: depth
    kind: recommendation
    statement: Sow flax 0.75–1.5 inches deep into firm, moist soil.
    applicability:
      conditions: NDSU North Dakota seed-flax field guidance, September 2026; confirm local cultivar and
        growing conditions.
    evidence:
    - source_id: ndsu-flax
      relation: supports
      locator: Seeding Flax
    quantity:
      property: sowing_depth
      unit: inch
      min: 0.75
      max: 1.5
      basis: Seed placement depth for this field route.
  - id: stand
    kind: descriptive
    statement: NDSU gives a desired stand of 70 plants per square foot.
    applicability:
      conditions: NDSU North Dakota seed-flax field guidance, September 2026; confirm local cultivar and
        growing conditions.
    evidence:
    - source_id: ndsu-flax
      relation: supports
      locator: Seeding Flax, stand paragraph
    quantity:
      property: desired_stand
      unit: plant/ft2
      value: 70
      basis: Established plants, not seeds sown.
  - id: pnw-layout
    kind: descriptive
    statement: BBGP aims for one seed per inch in rows 12 inches apart.
    applicability:
      conditions: BBGP Pacific Northwest small-scale seed-flax guidance; cultivar and revision unspecified,
        not a replicated global result.
    evidence:
    - source_id: bbgp-flax
      relation: supports
      locator: Page 1, Planting
    quantity:
      property: row_spacing
      unit: inch
      value: 12
      basis: Between rows; one seed per linear inch is the source sowing layout.
  relations:
  - predicate: applies_to
    target: /crops/flax.md
---

# Sow seed flax

Have labeled seed-purpose flax, a region-suited sowing window, prepared soil, a measured bed and water. Obtain a soil-based nutrient plan before fertilizing. The references do not establish a universal home-garden seed rate.

<a id="site"></a>
Avoid poorly drained or highly saline soils for seed flax.[^ndsu-flax]

<a id="depth"></a>
Sow flax 0.75–1.5 inches deep into firm, moist soil.[^ndsu-flax]

<a id="stand"></a>
NDSU gives a desired stand of 70 plants per square foot.[^ndsu-flax]

<a id="pnw-layout"></a>
BBGP aims for one seed per inch in rows 12 inches apart.[^bbgp-flax]

Do not combine the NDSU final stand with the BBGP seed layout: they describe substantially different growing arrangements. BBGP does not specify seed depth in the inspected sheet, so its home-scale route still needs that input. The NDSU route needs seed-lot germination and local sowing equipment/layout to translate final stand into seed quantity. Neither setting determines container size.

Editorial follow-up: record emergence and actual stand separately from seed sown. Inspect uneven patches for crust, moisture and seedling damage before automatically increasing depth or replanting. [Care](care-for-flax.md) · [Crop hub](../crops/flax.md).


[^ndsu-flax]: [NDSU Extension — Flax Production for Oil and Seed in North Dakota, A1038 (revised September 2026)](https://www.ndsu.edu/agriculture/extension/publications/flax-production-oil-and-seed-north-dakota).
[^bbgp-flax]: [Backyard Beans and Grains Project / Resilient Seeds — Growing Info Sheet: Flax (revision unspecified)](https://www.resilientseeds.com/uploads/7/1/8/6/7186781/flax.pdf).

[Swedish establishment evidence](../guides/flax-sweden.md) keeps historical organic field settings separate from the US routes.

[Polish establishment evidence](../guides/flax-poland.md) distinguishes organic institute and breeder methods.

[Ontario field guidance](../guides/flax-ontario.md) keeps drilled sowing settings and mechanized harvest endpoints separate.
