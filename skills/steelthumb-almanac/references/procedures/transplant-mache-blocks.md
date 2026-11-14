---
type: Procedure
title: Transplant mâche soil blocks
description: Supplier-specific outdoor establishment of purchased corn-salad soil blocks.
status: draft
sources:
- id: ortomio-mache
  title: Orto Mio — Valeriana
  resource: https://www.ortomio.it/piante-da-orto/valeriana/valeriana
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use drained soil and a sunny position, with partial shade during hot summer conditions.
    applicability:
      conditions: Orto Mio purchased mâche soil blocks in a prepared outdoor soil bed; supplier Italian
        guidance, separated-block layout.
    evidence:
    - source_id: ortomio-mache
      relation: supports
      locator: ESPOSIZIONE; TERRENO
  - id: spacing
    kind: recommendation
    statement: For the separated-block layout, space plants 5 cm within rows and rows 25 cm apart.
    applicability:
      conditions: Orto Mio purchased mâche soil blocks in a prepared outdoor soil bed; supplier Italian
        guidance, separated-block layout.
    evidence:
    - source_id: ortomio-mache
      relation: supports
      locator: TRAPIANTO — Distanze
    quantity:
      property: within_row_spacing
      unit: cm
      value: 5
      basis: Separated-block route; rows 25 cm apart.
  - id: depth
    kind: recommendation
    statement: Leave at least one-third of each Orto Mio soil block projecting above the soil surface.
    applicability:
      conditions: Orto Mio purchased mâche soil blocks in a prepared outdoor soil bed; supplier Italian
        guidance, separated-block layout.
    evidence:
    - source_id: ortomio-mache
      relation: supports
      locator: TRAPIANTO — Tecnica
    quantity:
      property: minimum_exposed_block_fraction
      unit: fraction
      value: 0.3333333333333333
      basis: Minimum fraction of soil block above ground; not a depth in cm.
  - id: water
    kind: recommendation
    statement: Apply small amounts of water frequently enough to keep soil moist without standing water.
    applicability:
      conditions: Orto Mio purchased mâche soil blocks in a prepared outdoor soil bed; supplier Italian
        guidance, separated-block layout.
    evidence:
    - source_id: ortomio-mache
      relation: supports
      locator: IRRIGAZIONE
  relations:
  - predicate: applies_to
    target: /crops/mache.md
---

# Transplant mâche soil blocks

## Before planting

Use labeled Orto Mio mâche soil-block plants and the supplier’s current local planting advice. Have a prepared bed, water and shade available where needed. This route starts with transplant-ready plants; it does not raise seed or establish a container layout. Other suppliers’ plugs, bare-root plants and the [Bavarian seasonal route](../guides/mache-bavaria.md) need their own establishment instructions before adopting this depth.

## Establish the plants

<a id="site"></a>
Use drained soil and a sunny position, with partial shade during hot summer conditions.[^ortomio-mache]

<a id="spacing"></a>
For the separated-block layout, space plants 5 cm within rows and rows 25 cm apart.[^ortomio-mache]

<a id="depth"></a>
Leave at least one-third of each Orto Mio soil block projecting above the soil surface.[^ortomio-mache]

<a id="water"></a>
Apply small amounts of water frequently enough to keep soil moist without standing water.[^ortomio-mache]

The supplier also describes planting an unseparated strip; this procedure selects its separated layout. Do not mix the strip’s within-row arrangement with these settings. Block dimensions and a universal planting date are not established here. For soil preparation and feeding, obtain site/soil and actual product directions rather than infer a fertilizer dose from spacing.

## Follow up

Editorial observation: record cultivar, planting date, block position and moisture. Inspect after watering and during establishment. If wilting occurs, distinguish a dry block from persistently wet soil and examine the plant base before changing watering. Persistent collapse or lesions need supplier or local plant-health assessment; this source does not establish a diagnostic or rescue treatment. Record whether subsequent leaves develop normally.

Continue with the [care checks](care-for-mache.md) and choose a supported [harvest method](harvest-mache.md), preserving their different sources. No fixed survival rate, establishment interval or winter harvest guarantee is supplied.

[Crop hub](../crops/mache.md) · [Source inspection notes](../sources/mache-research.md).


[^ortomio-mache]: [Orto Mio — Valeriana](https://www.ortomio.it/piante-da-orto/valeriana/valeriana).
