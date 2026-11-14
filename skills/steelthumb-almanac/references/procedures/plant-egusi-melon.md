---
type: Procedure
title: Plant Citrullus egusi melon for seed
description: Direct sowing and thinning in a sole-crop ground plot.
status: draft
sources:
- id: prota-egusi
  title: van der Vossen, Denton and El Tahir (2004) — Citrullus lanatus, PROTA
  resource: https://plantuse.plantnet.org/en/Citrullus_lanatus_(PROTA)
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use well-drained sandy loam for the seed-melon route.
    applicability:
      conditions: West African Citrullus seed-melon route in PROTA; older C. lanatus subsp. mucosospermus
        terminology. Not dessert watermelon or other egusi genera.
    evidence:
    - source_id: prota-egusi
      relation: supports
      locator: Ecology
  - id: depth
    kind: recommendation
    statement: Direct-sow seed melon 3–4 cm deep.
    applicability:
      conditions: West African Citrullus seed-melon route in PROTA; older C. lanatus subsp. mucosospermus
        terminology. Not dessert watermelon or other egusi genera.
    evidence:
    - source_id: prota-egusi
      relation: supports
      locator: Propagation and planting, seed-melon paragraph
    quantity:
      property: sowing_depth
      unit: cm
      min: 3
      max: 4
      basis: Below soil surface; direct sowing in ridges or flat plots.
  - id: seed-count
    kind: recommendation
    statement: Sow 3–4 seeds per planting station.
    applicability:
      conditions: West African Citrullus seed-melon route in PROTA; older C. lanatus subsp. mucosospermus
        terminology. Not dessert watermelon or other egusi genera.
    evidence:
    - source_id: prota-egusi
      relation: supports
      locator: Propagation and planting, seed-melon paragraph
    quantity:
      property: seeds_per_station
      unit: seed
      min: 3
      max: 4
      basis: Initial sowing count; thin later.
  - id: layout
    kind: recommendation
    statement: A 2 m × 2 m station grid is one PROTA sole-crop layout.
    applicability:
      conditions: West African Citrullus seed-melon route in PROTA; older C. lanatus subsp. mucosospermus
        terminology. Not dessert watermelon or other egusi genera.
    evidence:
    - source_id: prota-egusi
      relation: supports
      locator: Propagation and planting, seed-melon paragraph
    quantity:
      property: station_spacing
      unit: m
      value: 2
      basis: Both row and within-row station spacing in selected square-grid alternative.
  - id: thin
    kind: recommendation
    statement: Thin to 1–2 seedlings per station at the 2–4 leaf stage.
    applicability:
      conditions: West African Citrullus seed-melon route in PROTA; older C. lanatus subsp. mucosospermus
        terminology. Not dessert watermelon or other egusi genera.
    evidence:
    - source_id: prota-egusi
      relation: supports
      locator: Propagation and planting, seed-melon paragraph
    quantity:
      property: plants_per_station
      unit: plant
      min: 1
      max: 2
      basis: Retained count at 2–4 leaf stage; not initial seed count.
  relations:
  - predicate: applies_to
    target: /crops/egusi-melon-seed.md
---

# Plant Citrullus egusi melon for seed

Before sowing, confirm the seed lot's species and local selection, a suitable local season, and sufficient space for the chosen ground layout. This is a West African seed-melon route, not the dessert-watermelon transplant branch in the same reference. Obtain local watering and soil-fertility guidance; the reference does not establish a universal calendar or a small-container alternative.

<a id="site"></a>
Use well-drained sandy loam for the seed-melon route.[^prota-egusi]

<a id="depth"></a>
Direct-sow seed melon 3–4 cm deep.[^prota-egusi]

<a id="seed-count"></a>
Sow 3–4 seeds per planting station.[^prota-egusi]

<a id="layout"></a>
A 2 m × 2 m station grid is one PROTA sole-crop layout.[^prota-egusi]

<a id="thin"></a>
Thin to 1–2 seedlings per station at the 2–4 leaf stage.[^prota-egusi]

Editorial implementation: mark the selected grid on prepared ground, make each station at the stated depth, place the seed count, cover, and label the row/lot/date. Observe emergence and thin at the supported stage. Preserve access for care without routing footsteps through the future vine area.

PROTA lists other layouts and an approximate population that does not resolve the choice between one and two retained plants per station. This collection preserves the station grid and count separately and does not repeat a conflicting implied plants-per-area total. Choose and record the retained count for the actual lot and conditions; comparative layout performance remains unknown.

Check actual seed placement and soil moisture where emergence is missing before sowing again. Seed treatment, irrigation amount, nutrient doses, emergence timing and local cultivar fit remain open inputs. The ground route does not establish trellis loading, pot volume or controlled-environment settings. [Care](care-for-egusi-melon.md) · [Crop hub](../crops/egusi-melon-seed.md).


[^prota-egusi]: [van der Vossen, Denton and El Tahir (2004) — Citrullus lanatus, PROTA](https://plantuse.plantnet.org/en/Citrullus_lanatus_(PROTA)).
