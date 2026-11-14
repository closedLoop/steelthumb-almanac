---
type: Procedure
title: Harvest and thresh ajwain
description: Observe maturity, cut plants and separate the culinary fruits.
status: draft
sources:
- id: sdau-ajwain
  title: 'Sardarkrushinagar Dantiwada Agricultural University — Technologies developed, Crop production:
    Value Addition, Ajwain; date unspecified'
  resource: https://www.sdau.edu.in/technologies-develop/84/2
- id: dasd-ajwain
  title: Directorate of Arecanut and Spices Development — Nursery practices for Ajwain; date unspecified
  resource: https://spicenurseries.in/variety-description.php?PL=T936a96d3c8bd1f8f2ff3M9bf31c7ff062U&View=description
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: recommendation
    statement: SDAU identifies ajwain harvest maturity when more than half the umbels are yellowish brown
      and the seeds appear grey brown.
    applicability:
      conditions: SDAU Gujarat recommendation; colour cue, not a guaranteed yield.
    evidence:
    - source_id: sdau-ajwain
      relation: supports
      locator: 'Crop production: Value Addition, Ajwain'
    quantity:
      property: umbels_at_harvest_colour
      unit: '%'
      value: 50
      basis: More than 50%, not exactly 50%; combine with seed colour.
  - id: cut
    kind: recommendation
    statement: Cut the mature crop with a sickle or by hand, dry bundles upside down, then beat them to
      separate the fruits.
    applicability:
      conditions: DASD field crop harvest sequence; drying endpoint unspecified.
    evidence:
    - source_id: dasd-ajwain
      relation: supports
      locator: Harvesting and yield
  relations:
  - predicate: applies_to
    target: /crops/ajwain.md
---

# Harvest and thresh ajwain

Use botanically labeled [ajwain](../crops/ajwain.md) and a clean cutting tool and collection surface.

<a id="ready"></a>
SDAU identifies ajwain harvest maturity when more than half the umbels are yellowish brown and the seeds appear grey brown.[^sdau-ajwain]

<a id="cut"></a>
Cut the mature crop with a sickle or by hand, dry bundles upside down, then beat them to separate the fruits.[^dasd-ajwain]

Editorial handling: collect detached fruits on a clean sheet or tray and separate visible plant debris. Record maturity distribution and losses during cutting/threshing so the next harvest can be adjusted. The source does not specify a food-safe drying moisture endpoint, drying duration or storage humidity; obtain a validated seed-spice drying/storage method before sealing or keeping the product long term.

Uneven colour needs further inspection across plants, not automatic harvesting by a generic day count. If umbels or fruits show unexplained mould/discolouration, separate the affected lot for identification rather than assuming it is mature. No chemical residue interval or suitability judgment for contaminated material is supplied.

The SDAU cue and DASD handling are a disclosed editorial combination. Their underlying trials were not inspected. No comparative oil yield or preservation claim is adopted. [Sources](../sources/ajwain-research.md).


[^sdau-ajwain]: [Sardarkrushinagar Dantiwada Agricultural University — Technologies developed, Crop production: Value Addition, Ajwain; date unspecified](https://www.sdau.edu.in/technologies-develop/84/2).
[^dasd-ajwain]: [Directorate of Arecanut and Spices Development — Nursery practices for Ajwain; date unspecified](https://spicenurseries.in/variety-description.php?PL=T936a96d3c8bd1f8f2ff3M9bf31c7ff062U&View=description).
