---
type: Procedure
title: 'Harvest leaf-amaranth shoots: Kenyan branch'
description: Direct-sown harvest window and shoot-tip measurement, distinct from basal
  cutback.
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
  - id: timing
    kind: recommendation
    statement: The manual gives 40–60 days after direct planting for the later harvest,
      while also describing harvest during thinning.
    applicability:
      conditions: Kenyan small-scale vegetable-amaranth ground guidance; labeled leaf-purpose
        material, not a named cultivar trial, grain route or raw microgreen protocol.
    evidence:
    - source_id: kenya-urban-leafy
      relation: supports
      locator: Printed p. 14 / PDF p. 20, Harvesting and harvest methods
    quantity:
      property: harvest_interval_after_direct_planting
      unit: day
      min: 40
      max: 60
      basis: Attributed general interval; excludes earlier thinning harvest and does
        not guarantee named cultivar maturity.
  - id: tips
    kind: recommendation
    statement: Cut terminal and lateral stems 5–10 cm from their tips.
    applicability:
      conditions: Kenyan small-scale vegetable-amaranth ground guidance; labeled leaf-purpose
        material, not a named cultivar trial, grain route or raw microgreen protocol.
    evidence:
    - source_id: kenya-urban-leafy
      relation: supports
      locator: Printed p. 14 / PDF p. 20, Harvesting and harvest methods
    quantity:
      property: harvested_shoot_tip_length
      unit: cm
      min: 5
      max: 10
      basis: Measured back from the shoot tip, not height above soil or basal stubble
        height.
  relations:
  - predicate: applies_to
    target: /crops/leaf-amaranth.md
---

# Harvest leaf-amaranth shoots: Kenyan branch

Start with identified [leaf-amaranth](../crops/leaf-amaranth.md) plants raised for leafy food use, a clean cutting tool and a collection container. Use this with the [direct-sown Kenyan branch](sow-leaf-amaranth-kenya.md); do not infer a grain or microgreen harvest from these instructions.

<a id="timing"></a>
The manual gives 40–60 days after direct planting for the later harvest, while also describing harvest during thinning.[^kenya-urban-leafy]

<a id="tips"></a>
Cut terminal and lateral stems 5–10 cm from their tips.[^kenya-urban-leafy]

The interval is an inspection window, not permission to cut an unhealthy or poorly established plant. The earlier thinning event and later harvest are not a single contradictory maturity deadline. No minimum plant height or universal maturity age is invented.

Editorial sequence: select growing plants with tender shoots, identify the terminal or lateral tip, measure back along that shoot and cut at the selected point. Preserve the rest of the plant for observation. This tip-length instruction is not the unsupported ground-level cutback alternative on the South African page. Keep the two operations distinct.

Record harvest date, shoot length removed and subsequent side-shoot growth. If regrowth stalls, check flowering, repeated soil drying and visible injury using [leaf-production care](grow-leaf-amaranth.md#moisture). That diagnostic linkage remains an editorial adaptation of the South African source, not a validated Kenyan response. Inspect again after a justified moisture correction or seek local diagnosis; do not promise that watering reverses flowering.

This procedure ends at collected shoots. It does not establish raw edibility, cooking, storage life or a guaranteed repeat-harvest duration. Consult the separately scoped [Pacific plain preparation](cook-leaf-amaranth-pacific.md) and retain its identity and batch limitations; it is not a Kenyan recipe validation. [Source inspection and harvest distinctions](../sources/leaf-amaranth-kenyan-research.md).

[^kenya-urban-leafy]: [Onyango et al. — Sustainable Urban Agriculture Food Systems in Kenya](https://www.kisumu.go.ke/wp-content/uploads/SUSTAINABLE-URBAN-AGRICULTURE-FOOD-SYSTEMS-IN-KENYA0210202301-final-copy.pdf).
