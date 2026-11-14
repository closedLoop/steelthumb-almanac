---
type: Procedure
title: Cut a field crop of sweet marjoram
description: Polish first and subsequent cutting heights, with a retained-leaf constraint.
status: draft
sources:
- id: iwnirz-herbs2022
  title: Wojciech A. Kucharski, Romuald Mordalski, Marcin Praczyk — Rozwój gospodarstw w oparciu o rodzime
    surowce zielarskie; IWNiRZ–PIB, 2022
  resource: https://www.gov.pl/attachment/5ca66556-66c9-41b9-84a4-1d94631a787e
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: first
    kind: recommendation
    statement: For the first field harvest during flowering, cut marjoram in dry weather 5–10 cm above
      ground.
    applicability:
      conditions: Polish field herb harvest, first cut.
    evidence:
    - source_id: iwnirz-herbs2022
      relation: supports
      locator: PDF page 22, harvest paragraph
    quantity:
      property: first_cut_height
      unit: cm
      min: 5
      max: 10
      basis: Retained height above soil, not removed length.
  - id: later
    kind: recommendation
    statement: For subsequent cuts, the report specifies 15 cm above ground and usually well-grown, nonflowering
      material.
    applicability:
      conditions: Polish field herb harvest, later cuts.
    evidence:
    - source_id: iwnirz-herbs2022
      relation: supports
      locator: PDF page 22, harvest paragraph
    quantity:
      property: later_cut_height
      unit: cm
      value: 15
      basis: Retained height above soil for subsequent cuts.
  - id: retention
    kind: descriptive
    statement: Cutting below the third leaf pair inhibits side-shoot regrowth and branching.
    applicability:
      conditions: Polish marjoram cutting guidance; retain this constraint alongside height.
    evidence:
    - source_id: iwnirz-herbs2022
      relation: supports
      locator: PDF page 22, harvest paragraph
  relations:
  - predicate: applies_to
    target: /crops/marjoram.md
---

# Cut a field crop of sweet marjoram

Use for an established [sweet marjoram crop](../crops/marjoram.md) intended for a substantial herb harvest. Identify whether this is the first or a later cut and inspect flowering stage and retained leaf positions. A clean cutting tool used at the stated height is an editorial home/market-garden implementation of the report's field-harvest guidance.

<a id="first"></a>
For the first field harvest during flowering, cut marjoram in dry weather 5–10 cm above ground.[^iwnirz-herbs2022]

<a id="later"></a>
For subsequent cuts, the report specifies 15 cm above ground and usually well-grown, nonflowering material.[^iwnirz-herbs2022]

<a id="retention"></a>
Cutting below the third leaf pair inhibits side-shoot regrowth and branching.[^iwnirz-herbs2022]

Editorial decision: if a height setting would violate the leaf-retention constraint on the actual plant, do not blindly cut to the ruler. Preserve the leaf pairs and seek crop-specific guidance before lowering the cut. Record actual height, stage and remaining growth. Distinguish subsequent regrowth from a promise of another harvest; inspect recovery before scheduling a later cut.

This is a field-herb harvest context, distinct from [snipping fresh shoots](harvest-sweet-marjoram.md). The Illinois close-to-ground wording in that task's source notes is not substituted for the Polish retained-height limits. No claim is made that either method is universally superior.

Arrange prompt postharvest handling before cutting. This page does not establish drying endpoints, food safety, storage life, or processing specifications. Investigate weak recovery through plant condition and the local nutrition/water plan rather than assuming another cut is due. [Polish establishment](start-marjoram-poland.md) · [Sources](../sources/marjoram-research.md).


[^iwnirz-herbs2022]: [Wojciech A. Kucharski, Romuald Mordalski, Marcin Praczyk — Rozwój gospodarstw w oparciu o rodzime surowce zielarskie; IWNiRZ–PIB, 2022](https://www.gov.pl/attachment/5ca66556-66c9-41b9-84a4-1d94631a787e).
