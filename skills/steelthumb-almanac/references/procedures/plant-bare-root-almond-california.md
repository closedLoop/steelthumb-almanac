---
type: Procedure
title: Plant a bare-root almond in California
description: Initial placement and establishment checks for identified grafted nursery stock.
status: draft
sources:
- id: uc-almond
  title: UC IPM — Cultural Tips for Growing Almond
  resource: https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-almond/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose a sunny, well-drained site outside wet low spots.
    applicability:
      conditions: UC IPM California home-orchard guidance; dormant grafted bare-root almond in well-drained
        ground.
    evidence:
    - source_id: uc-almond
      relation: supports
      locator: Site Selection
  - id: timing
    kind: recommendation
    statement: Plant dormant bare-root trees promptly in winter or early spring; protect roots from drying.
    applicability:
      conditions: UC IPM California home-orchard guidance; dormant grafted bare-root almond in well-drained
        ground.
    evidence:
    - source_id: uc-almond
      relation: supports
      locator: Planting
  - id: roots
    kind: recommendation
    statement: Remove damaged roots, soak in cool water for 6–12 hours, and spread roots without curling.
    applicability:
      conditions: UC IPM California home-orchard guidance; dormant grafted bare-root almond in well-drained
        ground.
    evidence:
    - source_id: uc-almond
      relation: supports
      locator: Planting
    quantity:
      property: preplant_root_soak
      unit: h
      min: 6
      max: 12
      basis: Bare-root stock before planting; cool water.
  - id: backfill
    kind: recommendation
    statement: Refill with original soil without fertilizer or organic amendments; settle soil and keep
      the graft 2 inches above ground.
    applicability:
      conditions: UC IPM California home-orchard guidance; dormant grafted bare-root almond in well-drained
        ground.
    evidence:
    - source_id: uc-almond
      relation: supports
      locator: Planting
    quantity:
      property: graft_union_height
      unit: in
      value: 2
      basis: Above final soil line, grafted bare-root tree.
  - id: water
    kind: recommendation
    statement: Water after planting; maintain even moisture without prolonged saturation.
    applicability:
      conditions: UC IPM California home-orchard guidance; dormant grafted bare-root almond in well-drained
        ground.
    evidence:
    - source_id: uc-almond
      relation: supports
      locator: Planting; Watering
  relations:
  - predicate: applies_to
    target: /crops/almond.md
---

# Plant a bare-root almond in California

## Before starting

Resolve cultivar/rootstock, pollen requirements, mature spacing and nursery planting instructions using the [crop hub](../crops/almond.md). Obtain a local training/support plan before planting. This procedure does not size drainage repairs or prescribe heading cuts. If the graft or root flare cannot be identified, ask the nursery to demonstrate placement.

## Plant

Follow these steps in order. Fit the hole to naturally spread roots and the supported final graft position; do not use a fixed hole depth to bury a mismatched root system.

<a id="site"></a>
Choose a sunny, well-drained site outside wet low spots.[^uc-almond]

<a id="timing"></a>
Plant dormant bare-root trees promptly in winter or early spring; protect roots from drying.[^uc-almond]

<a id="roots"></a>
Remove damaged roots, soak in cool water for 6–12 hours, and spread roots without curling.[^uc-almond]

<a id="backfill"></a>
Refill with original soil without fertilizer or organic amendments; settle soil and keep the graft 2 inches above ground.[^uc-almond]

<a id="water"></a>
Water after planting; maintain even moisture without prolonged saturation.[^uc-almond]

## Follow up

Editorial checks: recheck settlement, graft visibility, root-zone moisture and stability after watering and wind. Log observations and adjust irrigation to measured drying and weather; unexplained wilting in wet soil calls for root/drainage assessment, not automatic extra water. Refer damaged or decayed stock to the nursery before proceeding. For bloom or cropping failure, use the [selection guide](../guides/almond-selection-and-fruiting-utah.md). Exact irrigation volume, complete training, nutrition and drainage engineering are unresolved inputs. [Source limits](../sources/almond-research.md).


[^uc-almond]: [UC IPM — Cultural Tips for Growing Almond](https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-almond/).
