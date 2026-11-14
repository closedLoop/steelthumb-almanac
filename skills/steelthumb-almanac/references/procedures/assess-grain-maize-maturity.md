---
type: Procedure
title: Assess grain-maize maturity
description: Recognize the physiological endpoint while retaining harvest and drying gaps.
status: draft
sources:
- id: umn-corn-growth
  title: Jeff Coulter, Dale R. Hicks, Seth L. Naeve and David Nicolai — Corn growth and development, University
    of Minnesota Extension, reviewed 2021
  resource: https://extension.umn.edu/agriculture/crop-production/corn/growth-and-development
- id: hoss-indian-flour
  title: Hoss — Indian Flour Corn, product description and growing information
  resource: https://growhoss.com/products/indian-flour-corn
- id: sese-flour-processing2018
  title: Jordan Charbonneau — Processing Flour Corn at Home, Southern Exposure Seed Exchange, 26 June
    2018
  resource: https://blog.southernexposure.com/2018/06/processing-flour-corn-at-home/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: maturity
    kind: descriptive
    statement: Physiological maturity marks maximum kernel dry weight; Minnesota places it after the milk
      line disappears and just before black-layer formation at the kernel tip.
    applicability:
      conditions: University of Minnesota corn-development guidance, reviewed 2021; physiological stages
        in its field-corn context, not a cultivar-specific home harvest calendar.
    evidence:
    - source_id: umn-corn-growth
      relation: supports
      locator: 'Reproductive growth stages; R6: Physiological maturity'
  - id: timing
    kind: descriptive
    statement: Temperature, soil water, nutrients and hybrid maturity affect the time taken through reproductive
      stages.
    applicability:
      conditions: University of Minnesota corn-development guidance, reviewed 2021; physiological stages
        in its field-corn context, not a cultivar-specific home harvest calendar.
    evidence:
    - source_id: umn-corn-growth
      relation: supports
      locator: 'R6: Physiological maturity, closing paragraphs'
  - id: hoss-dry-grain
    kind: descriptive
    statement: Hoss describes using this corn for meal after it has dried on the stalk, with a coarser
      grind for grits.
    applicability:
      conditions: Hoss seed selection sold as Indian Flour Corn, undated supplier page inspected 2026-09-28.
        Retain supplier/lot identity; no tribal provenance or equivalence to other Rainbow Corn listings
        established.
    evidence:
    - source_id: hoss-indian-flour
      relation: supports
      locator: Description, food-use paragraph
  - id: sese-husk
    kind: descriptive
    statement: Southern Exposure describes papery, dry husks as the harvest cue for mature flour corn.
    applicability:
      conditions: Southern Exposure home flour-corn guidance, 2018, inspected 2026-09-28. Small-batch
        handling of dried grain; not seed sanitation, storage certification or a validated food-safety
        process.
    evidence:
    - source_id: sese-flour-processing2018
      relation: supports
      locator: Harvesting, first paragraph
  - id: sese-hang
    kind: descriptive
    statement: Its postharvest method pulls back the husks and hangs the ears to continue drying.
    applicability:
      conditions: Southern Exposure home flour-corn guidance, 2018, inspected 2026-09-28. Small-batch
        handling of dried grain; not seed sanitation, storage certification or a validated food-safety
        process.
    evidence:
    - source_id: sese-flour-processing2018
      relation: supports
      locator: Harvesting, second paragraph
  relations:
  - predicate: applies_to
    target: /crops/maize-grain.md
---

# Assess grain-maize maturity

## Purpose and prerequisites

Distinguish grain maturity from the fresh-ear endpoint. Retain cultivar and sowing information, and arrange local guidance for inspecting representative ears. This is a partial maturity reference, not a harvesting or storage procedure.

## Supported interpretation

<a id="maturity"></a>
Physiological maturity marks maximum kernel dry weight; Minnesota places it after the milk line disappears and just before black-layer formation at the kernel tip.[^umn-corn-growth]

<a id="timing"></a>
Temperature, soil water, nutrients and hybrid maturity affect the time taken through reproductive stages.[^umn-corn-growth]

## Named flour-corn use cue

<a id="hoss-dry-grain"></a>
Hoss describes using this corn for meal after it has dried on the stalk, with a coarser grind for grits.[^hoss-indian-flour]

This distinguishes the supplier’s dry-grain use from its fresh roasting-ear option. It does not specify measured moisture, shelling readiness, drying conditions or storage acceptance. Resolve those before treating visibly dry ears as ready for storage.

## Flour-corn husk and postharvest cues

<a id="sese-husk"></a>
Southern Exposure describes papery, dry husks as the harvest cue for mature flour corn.[^sese-flour-processing2018]

<a id="sese-hang"></a>
Its postharvest method pulls back the husks and hangs the ears to continue drying.[^sese-flour-processing2018]

These qualitative cues do not specify air conditions, elapsed drying time or a measured endpoint. A complete ear-removal and drying protocol remains unresolved. Once drying is established separately, use the [shelling and winnowing task](shell-and-winnow-grain-maize.md).

## Record and follow up

Record the kernel stage and its variation across the planting. Do not use one ear or a nominal number of days as proof that all grain is ready. Confirm the appropriate maturity cue for the actual grain type; this field guide does not establish identical visible denting in every flour or flint cultivar.

Physiological maturity does not establish drying completion, storage readiness or food acceptance. Ear removal, controlled drying, moisture sampling and meter calibration, drying target, storage duration and quality checks require additional sources. The linked shelling/winnowing procedure supplies mechanical separation only. Obtain those before collecting grain for storage or processing.

[Crop](../crops/maize-grain.md) · [Establishment](establish-grain-maize.md) · [Sources](../sources/maize-grain-research.md).


[^umn-corn-growth]: [Jeff Coulter, Dale R. Hicks, Seth L. Naeve and David Nicolai — Corn growth and development, University of Minnesota Extension, reviewed 2021](https://extension.umn.edu/agriculture/crop-production/corn/growth-and-development).

[^hoss-indian-flour]: [Hoss — Indian Flour Corn, product description and growing information](https://growhoss.com/products/indian-flour-corn).

[^sese-flour-processing2018]: [Jordan Charbonneau — Processing Flour Corn at Home, Southern Exposure Seed Exchange, 26 June 2018](https://blog.southernexposure.com/2018/06/processing-flour-corn-at-home/).
