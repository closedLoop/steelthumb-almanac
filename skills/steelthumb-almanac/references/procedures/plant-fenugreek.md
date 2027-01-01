---
type: Procedure
title: Plant fenugreek for the chosen harvest
description: Keep regional seed and leafy establishment decisions separate.
status: draft
sources:
- id: pau-rabi
  title: Punjab Agricultural University — Package of Practices for Crops of Punjab, Rabi 2025–26, p. 94
  resource: https://www.pau.edu/content/ccil/pf/pp_rabi.pdf
- id: tnau-fenugreek
  title: TNAU Agritech — Fenugreek production guidance
  resource: https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_fenugreek.html
- id: uc-fenugreek
  title: UC Master Gardeners of Santa Clara County — Fenugreek
  resource: https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/fenugreek
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use well-drained loamy soil; PAU excludes waterlogged, alkaline and saline sites from its
      recommendation.
    applicability:
      conditions: PAU Punjab, India, rabi 2025–26 fenugreek seed-crop guidance; not a universal leaf/microgreen
        layout.
    evidence:
    - source_id: pau-rabi
      relation: supports
      locator: p. 94 (PDF p. 102), Fenugreek, opening
  - id: punjab-layout
    kind: recommendation
    statement: For the Punjab seed route, sow in the last week of October to first week of November, 3–4
      cm deep in rows 22.5 cm apart.
    applicability:
      conditions: PAU Punjab, India, rabi 2025–26 fenugreek seed-crop guidance; not a universal leaf/microgreen
        layout.
    evidence:
    - source_id: pau-rabi
      relation: supports
      locator: p. 94, Fenugreek, sowing paragraph
    quantity:
      property: sowing_depth
      unit: cm
      min: 3
      max: 4
      basis: Seed depth; row spacing retained separately in statement.
  - id: seed-rate
    kind: recommendation
    statement: PAU specifies 12 kg seed per acre for this route.
    applicability:
      conditions: PAU Punjab, India, rabi 2025–26 fenugreek seed-crop guidance; not a universal leaf/microgreen
        layout.
    evidence:
    - source_id: pau-rabi
      relation: supports
      locator: p. 94, sowing paragraph
    quantity:
      property: seed_rate
      unit: kg/acre
      value: 12
      basis: Field seed-crop rate, not a microgreen tray rate.
  - id: tamil-layout
    kind: recommendation
    statement: TNAU specifies 20 × 15 cm spacing and June–July or October–November sowing for its regional
      route.
    applicability:
      conditions: TNAU Tamil Nadu fenugreek soil-crop guidance; no container or worldwide calendar inferred.
    evidence:
    - source_id: tnau-fenugreek
      relation: supports
      locator: Season; Field preparation and sowing
    quantity:
      property: row_spacing
      unit: cm
      value: 20
      basis: 20 × 15 cm source layout; other dimension is plant spacing.
  - id: california
    kind: recommendation
    statement: Santa Clara County guidance calls for direct sowing in late summer in full sun; fenugreek
      is treated there as a cool-season herb.
    applicability:
      conditions: Santa Clara County, California, home-garden route.
    evidence:
    - source_id: uc-fenugreek
      relation: supports
      locator: How to grow; When to plant/propagate
  relations:
  - predicate: applies_to
    target: /crops/fenugreek.md
---

# Plant fenugreek for the chosen harvest


## Prerequisites

Identify [fenugreek](../crops/fenugreek.md) and choose leaves or seed. Have a labeled seed lot, a prepared fine soil bed, ruler, water, and a soil-test/local nutrient recommendation. The Punjab seed route names ML-150 in the source; it does not prove that all cultivars share its performance. [CO 1](../cultivars/fenugreek-co1.md) is a separately documented dual-purpose option, not a tested substitute in the PAU route.

## Regional branches

<a id="site"></a>
Use well-drained loamy soil; PAU excludes waterlogged, alkaline and saline sites from its recommendation.[^pau-rabi]

<a id="punjab-layout"></a>
For the Punjab seed route, sow in the last week of October to first week of November, 3–4 cm deep in rows 22.5 cm apart.[^pau-rabi]

<a id="seed-rate"></a>
PAU specifies 12 kg seed per acre for this route.[^pau-rabi]

<a id="tamil-layout"></a>
TNAU specifies 20 × 15 cm spacing and June–July or October–November sowing for its regional route.[^tnau-fenugreek]

<a id="california"></a>
Santa Clara County guidance calls for direct sowing in late summer in full sun; fenugreek is treated there as a cool-season herb.[^uc-fenugreek]

For the Punjab branch, distribute the measured seed along the prepared rows at the stated depth, cover and maintain establishment moisture under [care](care-for-fenugreek.md). Arithmetic scaling to a small plot gives about 2.97 g seed/m² from 12 kg per 4046.86 m²; this is a field-rate conversion, not an optimized hand-sowing density. Retain the original lot germination information rather than inventing seeds per hole.

TNAU does not give sowing depth on the inspected HTML page; obtain depth from the selected packet or regional extension before executing that branch. Santa Clara supplies season and site, not a complete numeric planting layout. Do not silently import Punjab's seed-field layout into a dense leaf bed.

## Follow-up

Record location, purpose, variety, date, actual depth/rate and emergence. Inspect failed patches for seed condition, moisture and collapsed seedlings using [care](care-for-fenugreek.md#collapse). Pot depth, pot count and a complete soilless medium/feed recipe are unresolved; this procedure does not claim those routes.


[^pau-rabi]: [Punjab Agricultural University — Package of Practices for Crops of Punjab, Rabi 2025–26, p. 94](https://www.pau.edu/content/ccil/pf/pp_rabi.pdf).
[^tnau-fenugreek]: [TNAU Agritech — Fenugreek production guidance](https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_fenugreek.html).
[^uc-fenugreek]: [UC Master Gardeners of Santa Clara County — Fenugreek](https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/fenugreek).

## UK leaf-bed alternative

For UK garden leaf production, use the separate [leaf sowing task](sow-fenugreek-leaves-uk.md). Its layout does not replace these seed-field or regional instructions.
