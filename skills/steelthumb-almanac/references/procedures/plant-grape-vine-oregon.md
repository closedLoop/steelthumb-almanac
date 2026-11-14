---
type: Procedure
title: 'Plant a grapevine: Oregon establishment'
description: Young-vine planting and initial support, with type-specific layout and explicit training
  limits.
status: draft
sources:
- id: osu-table-grapes2023
  title: Bernadine Strik — Growing table grapes, OSU EC 1639; May 2011, reviewed 2023
  resource: https://extension.oregonstate.edu/catalog/ec-1639-growing-table-grapes
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose a sunny site with well-drained soil and a cultivar adapted to the local climate.
    applicability:
      conditions: OSU home/small-scale Oregon table-grape establishment; not a leaf-yield experiment or
        a universal training system.
    evidence:
    - source_id: osu-table-grapes2023
      relation: supports
      locator: Choosing a site; Choosing a cultivar
  - id: stock
    kind: recommendation
    statement: Use dormant bare-root vines or young, well-rooted potted plants.
    applicability:
      conditions: OSU home/small-scale Oregon table-grape establishment; not a leaf-yield experiment or
        a universal training system.
    evidence:
    - source_id: osu-table-grapes2023
      relation: supports
      locator: Choosing plants
  - id: spacing
    kind: recommendation
    statement: OSU spaces European vines 6 feet apart and American types or hybrids 6–8 feet apart within
      rows.
    applicability:
      conditions: OSU home/small-scale Oregon table-grape establishment; not a leaf-yield experiment or
        a universal training system.
    evidence:
    - source_id: osu-table-grapes2023
      relation: supports
      locator: Spacing
    quantity:
      property: american_hybrid_in_row_spacing
      unit: ft
      min: 6
      max: 8
      basis: American types/hybrids; European branch is 6 ft, with soil and training system qualifications.
  - id: plant
    kind: recommendation
    statement: Plant in early spring at the nursery depth, spreading roots without bending; firm the soil
      and water thoroughly.
    applicability:
      conditions: OSU home/small-scale Oregon table-grape establishment; not a leaf-yield experiment or
        a universal training system.
    evidence:
    - source_id: osu-table-grapes2023
      relation: supports
      locator: Planting
  - id: moisture
    kind: recommendation
    statement: Maintain adequate moisture without saturation and keep competing weeds out during establishment.
    applicability:
      conditions: OSU home/small-scale Oregon table-grape establishment; not a leaf-yield experiment or
        a universal training system.
    evidence:
    - source_id: osu-table-grapes2023
      relation: supports
      locator: Planting; Fertilizing and irrigating
  - id: train
    kind: recommendation
    statement: Train the strongest new shoot to a stake or twine attached to the trellis to develop the
      trunk.
    applicability:
      conditions: OSU home/small-scale Oregon table-grape establishment; not a leaf-yield experiment or
        a universal training system.
    evidence:
    - source_id: osu-table-grapes2023
      relation: supports
      locator: Training the young vine
  relations:
  - predicate: applies_to
    target: /crops/grape.md
---

# Plant a grapevine: Oregon establishment

## Prerequisites

Use identified [cultivated grape stock](../crops/grape.md). Retain cultivar, rootstock/graft status and nursery directions. Have an appropriate prepared planting area, water, support and a selected training system. Row width depends on that system and working access; obtain its layout before setting a multi-row vineyard. This task does not specify trellis engineering or a complete annual pruning system.

## Establish the vine

<a id="site"></a>
Choose a sunny site with well-drained soil and a cultivar adapted to the local climate.[^osu-table-grapes2023]

<a id="stock"></a>
Use dormant bare-root vines or young, well-rooted potted plants.[^osu-table-grapes2023]

<a id="spacing"></a>
OSU spaces European vines 6 feet apart and American types or hybrids 6–8 feet apart within rows.[^osu-table-grapes2023]

<a id="plant"></a>
Plant in early spring at the nursery depth, spreading roots without bending; firm the soil and water thoroughly.[^osu-table-grapes2023]

<a id="moisture"></a>
Maintain adequate moisture without saturation and keep competing weeds out during establishment.[^osu-table-grapes2023]

<a id="train"></a>
Train the strongest new shoot to a stake or twine attached to the trellis to develop the trunk.[^osu-table-grapes2023]

The nursery-depth direction should be checked against any graft-specific supplier requirements; graft-union placement is not independently resolved here. Type-based spacing is a regional starting point, not a culinary-leaf density optimum. Do not copy Oregon calendar timing directly into a different hemisphere or climate.

## Follow-up and investigation

Editorial checks: record new shoot growth, soil moisture, drainage, support attachment and stock condition. Distinguish absent bud growth from shoots that emerged and later wilted. Review dry roots before planting, saturation, competing vegetation and recent frost as possible contributors; obtain local diagnosis for persistent decline. Resolve soil-based fertility with current local guidance rather than adding an unsourced dose.

The source contains fuller pruning and nutrient branches that still need an independently maintained task and source review. Establishment here does not authorize leaf stripping from young vines. Use [leaf collection](harvest-grape-leaves.md) only when an established culinary vine meets its prerequisites. [Evidence scope](../sources/grape-research.md).


[^osu-table-grapes2023]: [Bernadine Strik — Growing table grapes, OSU EC 1639; May 2011, reviewed 2023](https://extension.oregonstate.edu/catalog/ec-1639-growing-table-grapes).
