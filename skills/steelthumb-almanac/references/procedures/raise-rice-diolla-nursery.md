---
type: Procedure
title: 'Raise rice in a Diolla-inspired nursery: New York trial'
description: Partial historical raised-bed nursery protocol with method-versus-outcome limits.
status: draft
sources:
- id: sare-rice-fne19933
  title: Ever-Growing Family Farm — Evaluation of Nursery Methods on Plant Development and Grain Yield
    of Rice, SARE FNE19-933, 2019 experiment
  resource: https://projects.sare.org/project-reports/fne19-933/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: bed
    kind: descriptive
    statement: The protocol places a 6-inch-deep growing-medium bed over cardboard.
    applicability:
      conditions: Reported Diolla-style field-nursery protocol, Ever-Growing Family Farm, Ulster Park,
        New York, 2019. Describes a trial method; protocol and results differ in soaking duration. Not
        a general prescription for Senegambia or all rice varieties.
    evidence:
    - source_id: sare-rice-fne19933
      relation: supports
      locator: Materials and methods — Diolla field nursery method
    quantity:
      property: nursery_bed_depth
      unit: in
      value: 6
      basis: Depth of growing mixture, not seed-cover depth.
  - id: cover
    kind: descriptive
    statement: Rice-straw mulch and row cover protect the nursery until seedlings reach 3 inches.
    applicability:
      conditions: Reported Diolla-style field-nursery protocol, Ever-Growing Family Farm, Ulster Park,
        New York, 2019. Describes a trial method; protocol and results differ in soaking duration. Not
        a general prescription for Senegambia or all rice varieties.
    evidence:
    - source_id: sare-rice-fne19933
      relation: supports
      locator: Materials and methods — Diolla field nursery method
    quantity:
      property: cover_removal_height
      unit: in
      value: 3
      basis: Reported protocol seedling height; not a universal bird-safety threshold.
  - id: water
    kind: descriptive
    statement: The nursery is watered as needed to keep its soil moist.
    applicability:
      conditions: Reported Diolla-style field-nursery protocol, Ever-Growing Family Farm, Ulster Park,
        New York, 2019. Describes a trial method; protocol and results differ in soaking duration. Not
        a general prescription for Senegambia or all rice varieties.
    evidence:
    - source_id: sare-rice-fne19933
      relation: supports
      locator: Materials and methods — Diolla field nursery method
  - id: stage
    kind: descriptive
    statement: The protocol transplants at 15 days and the 2–3-leaf stage.
    applicability:
      conditions: Reported Diolla-style field-nursery protocol, Ever-Growing Family Farm, Ulster Park,
        New York, 2019. Describes a trial method; protocol and results differ in soaking duration. Not
        a general prescription for Senegambia or all rice varieties.
    evidence:
    - source_id: sare-rice-fne19933
      relation: supports
      locator: Materials and methods — Diolla field nursery method
    quantity:
      property: planned_transplant_age
      unit: day
      value: 15
      basis: Protocol age from sowing; actual reported ages differed, so this is not an observed universal
        readiness deadline.
  - id: layout
    kind: descriptive
    statement: Diolla treatments used one seedling per hill on a 10 × 10 inch grid.
    applicability:
      conditions: Reported Diolla-style field-nursery protocol, Ever-Growing Family Farm, Ulster Park,
        New York, 2019. Describes a trial method; protocol and results differ in soaking duration. Not
        a general prescription for Senegambia or all rice varieties.
    evidence:
    - source_id: sare-rice-fne19933
      relation: supports
      locator: Materials and methods — Transplanting
    quantity:
      property: hill_spacing
      unit: in
      value: 10
      basis: Square layout for the reported experiment, not an optimal spacing claim.
  relations:
  - predicate: applies_to
    target: ../crops/lowland-rice.md
---

# Raise rice in a Diolla-inspired nursery: New York trial

## Purpose and applicability

This page records the field-nursery branch of a New York rice experiment. It is a partial protocol for comparison and local planning. Read the [trial limitations](../guides/rice-nursery-trial-new-york.md) before selecting a route. Farmer knowledge and its adaptation deserve attribution; this experiment does not represent every Diolla/Jola community’s practice.

## Before an attempt

Obtain identified rice seed and local guidance for seed preparation, the growing-medium recipe, seed-cover depth, sowing density, nursery siting and handling roots during lifting. Those decisions are not filled by the reported bed depth or later field spacing. Have controllable nursery watering, the specified covers and a prepared paddy. The method does not supply a complete paddy construction or water-management plan.

## Reported nursery sequence

<a id="bed"></a>
The protocol places a 6-inch-deep growing-medium bed over cardboard.[^sare-rice-fne19933]

<a id="cover"></a>
Rice-straw mulch and row cover protect the nursery until seedlings reach 3 inches.[^sare-rice-fne19933]

<a id="water"></a>
The nursery is watered as needed to keep its soil moist.[^sare-rice-fne19933]

<a id="stage"></a>
The protocol transplants at 15 days and the 2–3-leaf stage.[^sare-rice-fne19933]

<a id="layout"></a>
Diolla treatments used one seedling per hill on a 10 × 10 inch grid.[^sare-rice-fne19933]

## Follow-up and open inputs

Editorial task record: distinguish planned dates from actual dates; record seed lot, emergence, leaf stage, cover removal, soil moisture, root handling, transplant placement, surviving plants and missing hills. Count failed plants as well as survivors. Compare new growth after transplanting without inventing an expected survival rate. Unexpected decline needs local diagnosis; this trial does not establish a cause or treatment.

Do not substitute plug-top depth from the [Vermont tray procedure](raise-and-transplant-vermont-rice.md) for placement of lifted field-nursery seedlings. Transplant depth and handling remain unresolved here. Field care, harvest and measured drying need separate evidence. [Lowland rice](../crops/lowland-rice.md) · [Source notes](../sources/lowland-rice-research.md).


[^sare-rice-fne19933]: [Ever-Growing Family Farm — Evaluation of Nursery Methods on Plant Development and Grain Yield of Rice, SARE FNE19-933, 2019 experiment](https://projects.sare.org/project-reports/fne19-933/).
