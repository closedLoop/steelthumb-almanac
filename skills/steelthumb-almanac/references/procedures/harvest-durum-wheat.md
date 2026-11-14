---
type: Procedure
title: Assess and harvest durum wheat
description: Saskatchewan swathing and direct-harvest alternatives with unresolved moisture-method inputs.
status: draft
sources:
- id: sask-irrig2025
  title: Irrigation Economics and Agronomics 2025 — Irrigation Saskatchewan
  resource: https://irrigationsask.com/wp-content/uploads/2025/02/Economics-And-Agronomics-Guide-2025-1.pdf
- id: cyprus-durum2022
  title: Investigating Stability Parameters for Agronomic and Quality Traits of Durum Wheat Grown under
    Mediterranean Conditions — Kyratzis, Pallides and Katsiotis, Agronomy 12, 1774, 2022
  resource: https://www.mdpi.com/2073-4395/12/8/1774
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: swath-moisture
    kind: descriptive
    statement: The guide places swathing at 30% kernel moisture.
    applicability:
      conditions: Irrigation Saskatchewan 2025, irrigated durum, Outlook-area context; commercial field
        operations, not small-plot validation.
    evidence:
    - source_id: sask-irrig2025
      relation: supports
      locator: Printed p. 4 (PDF p. 8), Durum — Harvest
    quantity:
      property: swathing_moisture
      unit: '%'
      value: 30
      basis: Source does not explicitly state moisture basis or measurement method; not the storage endpoint.
  - id: kernel-cue
    kind: descriptive
    statement: At that stage kernels dent under pressure; straw can remain green, so assess grain firmness
      and color.
    applicability:
      conditions: Irrigation Saskatchewan 2025, irrigated durum, Outlook-area context; commercial field
        operations, not small-plot validation.
    evidence:
    - source_id: sask-irrig2025
      relation: supports
      locator: Printed p. 4 (PDF p. 8), Durum — Harvest
  - id: direct-harvest
    kind: descriptive
    statement: The guide recommends direct harvesting below 14.5% moisture and describes that condition
      as suitable for storage.
    applicability:
      conditions: Irrigation Saskatchewan 2025, irrigated durum, Outlook-area context; commercial field
        operations, not small-plot validation.
    evidence:
    - source_id: sask-irrig2025
      relation: supports
      locator: Printed p. 4 (PDF p. 8), Durum — Harvest
    quantity:
      property: direct_harvest_moisture_threshold
      unit: '%'
      value: 14.5
      basis: Strictly below this threshold; moisture basis not explicit. Source storage wording is qualified
        below, not adopted as blanket approval.
  - id: cyprus-yield-basis
    kind: descriptive
    statement: The Cyprus study mechanically harvested plots and standardized reported grain yield to
      12% moisture.
    applicability:
      conditions: Cyprus 2022 study, both experiments; analytical yield adjustment, not harvest moisture
        or storage instruction.
    evidence:
    - source_id: cyprus-durum2022
      relation: supports
      locator: Section 2.3, first paragraph (PDF p. 5)
    quantity:
      property: yield_adjustment_moisture
      unit: '%'
      value: 12
      basis: Reported grain-yield normalization; not observed harvest moisture or an accepted storage
        threshold.
  relations:
  - predicate: applies_to
    target: /crops/durum-wheat.md
---

# Assess and harvest durum wheat

Use identified [durum wheat](../crops/durum-wheat.md), a regionally suited harvest plan and an operator familiar with the equipment. Arrange grain drying, cleaning and assessment before cutting. Obtain a durum-appropriate moisture method and representative sampling plan; the source does not supply their calibration details.

## Choose the harvest branch

<a id="swath-moisture"></a>
The guide places swathing at 30% kernel moisture.[^sask-irrig2025]

<a id="kernel-cue"></a>
At that stage kernels dent under pressure; straw can remain green, so assess grain firmness and color.[^sask-irrig2025]

<a id="direct-harvest"></a>
The guide recommends direct harvesting below 14.5% moisture and describes that condition as suitable for storage.[^sask-irrig2025]

Swathing means cutting the crop into windrows for subsequent drying and collection. Direct harvesting takes the standing crop through the harvester. These are different operations with different entry conditions; the source does not supply cutter height, reel speed, threshing clearances or a pickup-moisture criterion after swathing. Obtain those from the operator/equipment guidance before execution. Chemical desiccation in the source is not included in this procedure.

Editorial field check: sample heads across contrasting patches and compare kernel firmness, color and measured moisture. Do not use green straw alone to postpone or trigger the operation. If patches differ, record them separately and resolve harvest sequencing with the operator. Check collected grain and the material left behind for unthreshed heads, lost kernels and breakage; adjust using equipment guidance and reassess subsequent samples. A garden-scissors method remains an untested adaptation candidate, not this source's validated route.

## Cyprus research measurement boundary

<a id="cyprus-yield-basis"></a>
The Cyprus study mechanically harvested plots and standardized reported grain yield to 12% moisture.[^cyprus-durum2022]

The value above cannot resolve the Saskatchewan/NDSU storage difference. The methods do not give a complete operational harvest trigger or machine settings; obtain those before treating the plot method as a procedure to repeat.

## Separate harvest from storage decisions

The Saskatchewan storage wording differs from [NDSU’s wet-basis threshold](clean-and-assess-durum-grain.md#moisture). No average or universal value is selected. Confirm measurement basis, intended duration, temperature, aeration and grain condition with the processor before storage. The swathing threshold does not mean the cut grain is ready to store, and a dent test does not replace a moisture measurement.

Continue with [grain cleaning and assessment](clean-and-assess-durum-grain.md). Neither cutting nor meeting a moisture threshold establishes food suitability. [Source notes](../sources/durum-wheat-research.md) retain scope and unadopted material.


[^sask-irrig2025]: [Irrigation Economics and Agronomics 2025 — Irrigation Saskatchewan](https://irrigationsask.com/wp-content/uploads/2025/02/Economics-And-Agronomics-Guide-2025-1.pdf).

[^cyprus-durum2022]: [Investigating Stability Parameters for Agronomic and Quality Traits of Durum Wheat Grown under Mediterranean Conditions — Kyratzis, Pallides and Katsiotis, Agronomy 12, 1774, 2022](https://www.mdpi.com/2073-4395/12/8/1774).
