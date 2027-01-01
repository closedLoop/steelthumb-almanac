---
type: Procedure
title: Harvest cultivated goumi fruit
description: Assess fruit maturity and collect gently, keeping regional timing and food-processing gaps
  explicit.
status: draft
sources:
- id: isons-goumi
  title: Ison’s Nursery & Vineyard — Goumi Berry Planting Instructions; undated PDF
  resource: https://www.isons.com/wp-content/uploads/2021/06/Goumi-Berries-Planting-Instructions.pdf
- id: pop-goumi
  title: Sharon Appiah with Phil Forsyth — Spotlight on Goumi Berry, Philadelphia Orchard Project, June
    7 2021
  resource: https://www.phillyorchards.org/2021/06/07/spotlight-on-goumi-berry-nitrogen-fixer-extraordinaire/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ripe
    kind: recommendation
    statement: Ison’s describes harvest-ready fruit as deep scarlet with reduced acidity.
    applicability:
      conditions: Identified cultivated goumi fruit; cultivar and local harvest date unspecified.
    evidence:
    - source_id: isons-goumi
      relation: supports
      locator: p. 1, final harvest paragraph
  - id: collect
    kind: recommendation
    statement: Ison’s suggests collecting shaken fruit on a sheet while avoiding damage to tender shoots.
    applicability:
      conditions: Identified cultivated goumi; no mechanical shaking intensity or equipment specification.
    evidence:
    - source_id: isons-goumi
      relation: supports
      locator: p. 1, final harvest paragraph
  - id: astringency
    kind: recommendation
    statement: Philadelphia Orchard Project reports that fruit can still be too astringent when it first
      turns red.
    applicability:
      conditions: Philadelphia educational account; not a maturity measurement or a guarantee for every
        cultivar.
    evidence:
    - source_id: pop-goumi
      relation: supports
      locator: Plant Facts, fruit description
  relations:
  - predicate: applies_to
    target: /crops/goumi.md
---

# Harvest cultivated goumi fruit

Start only with fruit from an identified cultivated [goumi](../crops/goumi.md). Have a clean collection sheet and food container. This is a harvest task, not a wild-fruit identification method or a preservation process.

## Assess maturity

<a id="ripe"></a>Ison’s describes harvest-ready fruit as deep scarlet with reduced acidity.[^isons-goumi]

<a id="astringency"></a>Philadelphia Orchard Project reports that fruit can still be too astringent when it first turns red.[^pop-goumi]

Check the actual fruit rather than scheduling harvest from a month quoted for another climate. If the batch remains strongly astringent, retain it as not yet meeting the source’s palatability criterion and reassess later. Neither source supplies a soluble-solids threshold or a defined waiting interval. Overripe or damaged fruit is not made suitable by blending it into a batch.

## Collect and inspect

<a id="collect"></a>Ison’s suggests collecting shaken fruit on a sheet while avoiding damage to tender shoots.[^isons-goumi]

Spread the sheet before collection. As an editorial handling check, stop if the movement strains or damages shoots; do not increase force to dislodge unready fruit. Inspect both collected fruit and the affected branches, and record ripeness, collection date and any injury for the next attempt.

No seed-eating instruction, storage life, drying schedule or shelf-stable recipe is established here. Obtain an appropriate food-handling method for the intended use. The linked source notes do not endorse recipes merely because a horticultural article mentions them. See [source limits](../sources/goumi-research.md) and [ground planning](../guides/goumi-ground-planning.md).

[^isons-goumi]: [Ison’s Nursery & Vineyard — Goumi Berry Planting Instructions; undated PDF](https://www.isons.com/wp-content/uploads/2021/06/Goumi-Berries-Planting-Instructions.pdf).
[^pop-goumi]: [Sharon Appiah with Phil Forsyth — Spotlight on Goumi Berry, Philadelphia Orchard Project, June 7 2021](https://www.phillyorchards.org/2021/06/07/spotlight-on-goumi-berry-nitrogen-fixer-extraordinaire/).
