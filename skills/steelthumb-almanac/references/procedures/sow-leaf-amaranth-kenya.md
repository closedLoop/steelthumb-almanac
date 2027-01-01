---
type: Procedure
title: Direct-sow leaf amaranth in a Kenyan soil bed
description: Direct-seeded furrows, row layout and thinning with explicit water and
  seed-rate limits.
status: draft
sources:
- id: kenya-urban-leafy
  title: 'Cecilia M. Onyango et al. — Sustainable Urban Agriculture Food Systems in
    Kenya: A manual on the production and utilization of traditional leafy vegetables
    (undated; PDF metadata October 2023)'
  resource: https://www.kisumu.go.ke/wp-content/uploads/SUSTAINABLE-URBAN-AGRICULTURE-FOOD-SYSTEMS-IN-KENYA0210202301-final-copy.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: drills
    kind: recommendation
    statement: Sow in 0.5–1 cm furrows, with rows 30–40 cm apart; cover lightly with
      soil.
    applicability:
      conditions: Kenyan small-scale vegetable-amaranth ground guidance; labeled leaf-purpose
        material, not a named cultivar trial, grain route or raw microgreen protocol.
    evidence:
    - source_id: kenya-urban-leafy
      relation: supports
      locator: Printed p. 11 / PDF p. 17, Direct seeding
    quantity:
      property: sowing_furrow_depth
      unit: cm
      min: 0.5
      max: 1
      basis: Depth of sowing furrow; row spacing separately 30–40 cm.
  - id: thin
    kind: recommendation
    statement: Thin to 10–15 cm between plants 2–3 weeks after planting.
    applicability:
      conditions: Kenyan small-scale vegetable-amaranth ground guidance; labeled leaf-purpose
        material, not a named cultivar trial, grain route or raw microgreen protocol.
    evidence:
    - source_id: kenya-urban-leafy
      relation: supports
      locator: Printed p. 11 / PDF p. 17, Direct seeding
    quantity:
      property: within_row_spacing_after_thinning
      unit: cm
      min: 10
      max: 15
      basis: Final within-row distance in this direct-seeded branch; thinning age
        measured from planting.
  relations:
  - predicate: applies_to
    target: /crops/leaf-amaranth.md
---

# Direct-sow leaf amaranth in a Kenyan soil bed

Use labeled [leaf-amaranth](../crops/leaf-amaranth.md) seed with species/selection information. Confirm its local season and leaf-production use with the supplier. Prepare a fine seedbed, sowing tool and a reliable water source. This branch concerns outdoor ground rows, not nursery trays or dense transplant layouts.

<a id="drills"></a>
Sow in 0.5–1 cm furrows, with rows 30–40 cm apart; cover lightly with soil.[^kenya-urban-leafy]

<a id="thin"></a>
Thin to 10–15 cm between plants 2–3 weeks after planting.[^kenya-urban-leafy]

Mark the selected rows, distribute seed and cover as above. The manual describes a seed/sand mix but does not state whether its ratio is by mass or volume; this page does not turn it into a calibrated seed-rate recipe. Obtain the seed lot’s sowing-rate instructions where a measured rate is needed. Select a layout within this branch with the supplier; do not average it with the older South African square layouts.

For watering, the existing [gentle seedbed wetting and regular leaf-production moisture guidance](grow-leaf-amaranth.md#sow) is from South Africa. Applying those physical principles here is an editorial cross-region adaptation, not a Kenyan irrigation trial. No fixed liters, frequency or nutrient dose is supplied. Resolve soil-test and local vegetable-input choices before establishing the bed.

Editorial follow-up: record seed identity, actual furrow depth, sowing date and stand before/after thinning. Check shallow soil moisture and whether water has displaced seed when emergence is uneven. Inspect collapsed seedlings at their bases and check drainage/airflow through the [existing nursery investigation](grow-leaf-amaranth.md#seedling-health); obtain local diagnosis if losses persist. Reassess the replacement stand after correcting an observed wetting or drainage problem.

Continue to the [Kenyan shoot-harvest branch](harvest-leaf-amaranth-kenya.md). The planting operation is specified through thinning, but local nutrition, named-cultivar response, germination conditions, protected structures, pots and water-based systems remain separate research decisions. [Source inspection](../sources/leaf-amaranth-kenyan-research.md).

[^kenya-urban-leafy]: [Onyango et al. — Sustainable Urban Agriculture Food Systems in Kenya](https://www.kisumu.go.ke/wp-content/uploads/SUSTAINABLE-URBAN-AGRICULTURE-FOOD-SYSTEMS-IN-KENYA0210202301-final-copy.pdf).
