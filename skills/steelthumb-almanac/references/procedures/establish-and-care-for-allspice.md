---
type: Procedure
title: Establish and care for allspice trees
description: Jamaican field layout and young-tree care, with explicit pollen uncertainty.
status: draft
sources:
- id: nparks-allspice
  title: NParks — Pimenta dioica
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/6/0/6085
- id: jacra-pimento
  title: JACRA — Growing of Pimento Trees
  resource: https://jacra.org/wp-content/uploads/2022/10/Pimento-Training-Material_April4.pdf
- id: tnau-allspice
  title: TNAU — Allspice
  resource: https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_allspice.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Provide full sun and fertile, well-drained loamy soil.
    applicability:
      conditions: Species care guidance; not proof of frost tolerance.
    evidence:
    - source_id: nparks-allspice
      relation: supports
      locator: Plant Care and Propagation
  - id: layout
    kind: recommendation
    statement: JACRA recommends 7.5 × 7.5 m spacing for a pure stand.
    applicability:
      conditions: Jamaican field route; intercropping can change layout.
    evidence:
    - source_id: jacra-pimento
      relation: supports
      locator: PDF page 4 — Spacing
    quantity:
      property: plant_spacing
      unit: m
      value: 7.5
      basis: Metric spacing as printed; paired 25 ft is approximate.
  - id: moisture
    kind: recommendation
    statement: Monitor soil moisture especially in the first year; mulch and water as needed to prevent
      wilting.
    applicability:
      conditions: Young trees; check drainage before adding water.
    evidence:
    - source_id: jacra-pimento
      relation: supports
      locator: PDF page 5 — Soil Moisture
  - id: shade
    kind: recommendation
    statement: Temporary shade can help establishment in dry or windy areas; remove it once plants establish.
    applicability:
      conditions: Establishment aid, not permanent shade requirement.
    evidence:
    - source_id: jacra-pimento
      relation: supports
      locator: PDF page 5 — Shading
  - id: pollen
    kind: recommendation
    statement: TNAU recommends one male tree for ten female trees in an allspice plantation.
    applicability:
      conditions: Indian guidance retained separately; not a tested Jamaican or greenhouse ratio.
    evidence:
    - source_id: tnau-allspice
      relation: supports
      locator: Spacing
    quantity:
      property: female_trees_per_male
      unit: tree
      value: 10
      basis: TNAU plantation ratio, distinct from field spacing.
  relations:
  - predicate: applies_to
    target: /crops/allspice.md
---

# Establish and care for allspice trees

Start with healthy, authenticated nursery trees and a site with access to water. Record known sex, seedling versus clonal origin and nursery recommendations. Plan space for fruit-bearing trees and a pollen source; do not assume an unidentified solitary tree will produce spice berries.

<a id="site"></a>
Provide full sun and fertile, well-drained loamy soil.[^nparks-allspice]

<a id="layout"></a>
JACRA recommends 7.5 × 7.5 m spacing for a pure stand.[^jacra-pimento]

<a id="moisture"></a>
Monitor soil moisture especially in the first year; mulch and water as needed to prevent wilting.[^jacra-pimento]

<a id="shade"></a>
Temporary shade can help establishment in dry or windy areas; remove it once plants establish.[^jacra-pimento]

Editorial planting sequence: mark positions, prepare holes suitable for intact nursery root balls, remove containers, position at the nursery soil level, backfill and water to settle. Keep the collar visible and label the plants. The JACRA guide has conflicting pit dimensions, so this task does not prescribe one numerical pit size. Protect young trees from livestock and damaging wind; monitor any supports for abrasion.

Keep competing vines and dense vegetation from crowding trees. Inspect new growth and moisture regularly, including after dry or windy weather. Record wilting, leaf damage and fruiting changes before choosing a response. A wet root zone with wilting is not a reason to keep adding water. Persistent decline, rust-like damage or insects require local diagnosis; the old chemical recipes in the source are not a treatment plan here.

Choose nutrients from local soil assessment and actual product composition. No rate from the Jamaican fertilizer-mixture examples is interchangeable with TNAU's NPK amounts. Irrigation volumes and full nutrition remain site-specific research gaps.

## Pollen provision and regional branches

<a id="pollen"></a>
TNAU recommends one male tree for ten female trees in an allspice plantation.[^tnau-allspice]

Record flowering overlap, pollen-source identity and later fruit set separately. This is a planning lead rather than proof of transfer or fertilization. TNAU's 6 m square planting branch is not substituted for JACRA's layout. Nursery propagation, sex verification and enclosed pollination need further evidence before recommending a minimal home fruiting collection.

[Harvest](harvest-green-allspice-berries.md) · [Crop](../crops/allspice.md) · [Source conflicts](../sources/allspice-research.md).


[^nparks-allspice]: [NParks — Pimenta dioica](https://www.nparks.gov.sg/florafaunaweb/flora/6/0/6085).
[^jacra-pimento]: [JACRA — Growing of Pimento Trees](https://jacra.org/wp-content/uploads/2022/10/Pimento-Training-Material_April4.pdf).
[^tnau-allspice]: [TNAU — Allspice](https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_allspice.html).
