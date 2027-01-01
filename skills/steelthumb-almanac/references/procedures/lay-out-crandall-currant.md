---
type: Procedure
title: Lay out a Crandall currant row
description: Mark a supplier-described layout before planting; transplant inputs must be obtained separately.
status: draft
sources:
- id: groene-crandall
  title: Groene Kruidenvelden — Gele ribes Crandall (undated Dutch nursery instructions)
  resource: https://groenekruidenvelden.nl/product/gele-ribes-crandall/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /cultivars/clove-currant-crandall.md
  claims:
  - id: plant-spacing
    kind: descriptive
    statement: Groene Kruidenvelden spaces Crandall plants 1.25 metres apart within a row.
    applicability:
      conditions: English paraphrase of Dutch supplier directions for Ribes odoratum Crandall; not a replicated
        density/yield trial or universal soil recipe.
    evidence:
    - source_id: groene-crandall
      relation: supports
      locator: Description, paragraph beginning Bij het planten
    quantity:
      property: plant_spacing
      unit: m
      value: 1.25
      basis: Between plants in a row; nursery layout.
  - id: row-spacing
    kind: descriptive
    statement: Groene Kruidenvelden leaves 2–2.5 metres between Crandall rows.
    applicability:
      conditions: English paraphrase of Dutch supplier directions for Ribes odoratum Crandall; not a replicated
        density/yield trial or universal soil recipe.
    evidence:
    - source_id: groene-crandall
      relation: supports
      locator: Description, paragraph beginning Bij het planten
    quantity:
      property: row_spacing
      unit: m
      min: 2
      max: 2.5
      basis: Between rows; nursery layout.
  - id: soil
    kind: descriptive
    statement: Groene Kruidenvelden prefers well-drained soil rich in organic matter for Crandall.
    applicability:
      conditions: English paraphrase of Dutch supplier directions for Ribes odoratum Crandall; not a replicated
        density/yield trial or universal soil recipe.
    evidence:
    - source_id: groene-crandall
      relation: supports
      locator: Description, soil paragraph
---

# Lay out a Crandall currant row

## Scope and prerequisites

For documented [Crandall nursery plants](../cultivars/clove-currant-crandall.md), use this task to mark planting positions. Have a measuring tape, markers and a site sketch. The measurements below come from one Dutch nursery; suitability for another region or system is untested. Confirm local site constraints and the actual stock before committing to the layout.

<a id="soil"></a>
Groene Kruidenvelden prefers well-drained soil rich in organic matter for Crandall.[^groene-crandall] No amendment quantity, pH target or drainage-test threshold is specified here. If drainage is uncertain, investigate the site with the nursery before planting.

## Mark the layout

<a id="plant-spacing"></a>
Groene Kruidenvelden spaces Crandall plants 1.25 metres apart within a row.[^groene-crandall]

<a id="row-spacing"></a>
Groene Kruidenvelden leaves 2–2.5 metres between Crandall rows.[^groene-crandall]

Mark positions on the ground and record the chosen row separation. Walk the proposed access route with the tools you intend to use. If access or site constraints do not fit, revise the plan with the supplier; do not silently compress the spacing and describe it as source-tested. These distances are not plant heights, container sizes or evidence of an optimal fruit yield.

## Before planting

Retain the sketch, cultivar record and any deviations. Obtain stock-specific planting season, depth, root preparation and establishment watering instructions. The [container planting branch](plant-crandall-currant.md) now supplies these within its explicit source and stock limits; bare-root handling remains unresolved. A nursery delivery window is not a planting calendar. This task finishes at a checked layout; planting remains pending until those inputs are available.

Later observations should record growth and access problems separately from any presumed spacing effect. See the [crop's open fruit-growing tasks](../crops/clove-currant.md) and [source review](../sources/clove-currant-research.md).

[^groene-crandall]: [Groene Kruidenvelden — Gele ribes Crandall (undated Dutch nursery instructions)](https://groenekruidenvelden.nl/product/gele-ribes-crandall/).
