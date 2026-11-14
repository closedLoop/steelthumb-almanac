---
type: Guide
title: Borage food-use evidence
description: Distinguish reported flower use, intrinsic alkaloids and unresolved serving evidence.
status: draft
sources:
- id: go-borage
  title: Garden Organic — Borage
  resource: https://www.gardenorganic.org.uk/how-to-grow-borage
- id: rhs-borage
  title: RHS — How to grow borage
  resource: https://www.rhs.org.uk/plants/borage/growing-guide
- id: bfr-pa
  title: BfR — Questions and Answers on Pyrrolizidine Alkaloids in Food, 16 December 2022
  resource: https://www.bfr.bund.de/en/service/frequently-asked-questions/topic/questions-and-answers-on-pyrrolizidine-alkaloids-in-food/
- id: fsa-toxins
  title: Food Standards Agency — Plant toxins, 25 June 2026
  resource: https://www.gov.uk/government/publications/plant-toxins/plant-toxins
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: flower-stage
    kind: descriptive
    statement: Garden Organic advises picking flowers just after full opening.
    applicability:
      conditions: Garden Organic UK outdoor borage guidance.
    evidence:
    - source_id: go-borage
      relation: supports
      locator: Harvesting and using borage
  - id: pick
    kind: descriptive
    statement: RHS describes plucking the flowers from the plant for drinks.
    applicability:
      conditions: RHS UK garden guidance for annual Borago officinalis; perennial borage excluded.
    evidence:
    - source_id: rhs-borage
      relation: supports
      locator: What is borage?
  - id: intrinsic-pa
    kind: descriptive
    statement: BfR identifies borage itself as a producer of 1,2-unsaturated pyrrolizidine alkaloids.
    applicability:
      conditions: BfR 2022 food-risk FAQ; not a measured concentration in this garden or flower batch.
    evidence:
    - source_id: bfr-pa
      relation: supports
      locator: How can 1,2-unsaturated PA enter food? item 4
  - id: moe
    kind: descriptive
    statement: BfR states that its margin-of-exposure assessment does not establish a harmless intake.
    applicability:
      conditions: Risk-assessment interpretation; no serving quantity derived.
    evidence:
    - source_id: bfr-pa
      relation: supports
      locator: What meaning do the margin of exposure (MOE) concept and the MOE value have?
  - id: leaf-infusion
    kind: descriptive
    statement: The UK Food Standards Agency advises against consuming borage-leaf infusions because of
      high pyrrolizidine alkaloid levels.
    applicability:
      conditions: Published June 25, 2026; leaf infusions, not a flower-specific exposure estimate.
    evidence:
    - source_id: fsa-toxins
      relation: supports
      locator: 2.4 Pyrrolizidine alkaloids
---

# Borage food-use evidence

Gardening sources document culinary flowers, but those descriptions do not measure food exposure. This guide preserves the reported collection practice while keeping the consumption decision unresolved.

<a id="flower-stage"></a>
Garden Organic advises picking flowers just after full opening.[^go-borage]

<a id="pick"></a>
RHS describes plucking the flowers from the plant for drinks.[^rhs-borage]

<a id="intrinsic-pa"></a>
BfR identifies borage itself as a producer of 1,2-unsaturated pyrrolizidine alkaloids.[^bfr-pa]

<a id="moe"></a>
BfR states that its margin-of-exposure assessment does not establish a harmless intake.[^bfr-pa]

<a id="leaf-infusion"></a>
The UK Food Standards Agency advises against consuming borage-leaf infusions because of high pyrrolizidine alkaloid levels.[^fsa-toxins]

## What follows from these sources

There is evidence of use and of an intrinsic chemical hazard, with different levels of specificity. The leaf-infusion warning cannot supply a flower concentration; the flower-garnish description cannot establish absence of alkaloids. No safe flower count, daily dose, microgreen serving, detoxification by washing/cooking, or medicinal use is established here. Known species and treatment history resolve identity and cultivation questions, not intrinsic alkaloid exposure.

The collection therefore offers a growing task and records picking practice descriptively, but does not publish an eat-from-the-garden procedure. Resolve flower-specific composition and exposure evidence, including plant part, stage, analytical coverage and serving assumptions, before adding consumption instructions. Follow applicable food-safety guidance rather than inferring a safe serving from the small size of a garnish. Seed oil and leaf vegetables need separate assessments.

[Crop](../crops/borage-flowers.md) · [Source inspection and limitations](../sources/borage-research.md).


[^go-borage]: [Garden Organic — Borage](https://www.gardenorganic.org.uk/how-to-grow-borage).
[^rhs-borage]: [RHS — How to grow borage](https://www.rhs.org.uk/plants/borage/growing-guide).
[^bfr-pa]: [BfR — Questions and Answers on Pyrrolizidine Alkaloids in Food, 16 December 2022](https://www.bfr.bund.de/en/service/frequently-asked-questions/topic/questions-and-answers-on-pyrrolizidine-alkaloids-in-food/).
[^fsa-toxins]: [Food Standards Agency — Plant toxins, 25 June 2026](https://www.gov.uk/government/publications/plant-toxins/plant-toxins).
