---
type: Guide
title: Rocoto field care and wilt investigation
description: Separate commercial support and local watering from research-plot practices.
status: draft
sources:
- id: inia-rocoto
  title: Fiorella M. Yapo-Cárdenas and Gonzalo A. Pacheco-Lizárraga — Manual de manejo agronómico de rocoto,
    INIA, February 2023
  resource: https://repositorio.inia.gob.pe/server/api/core/bitstreams/32215bd8-2ddf-4b84-ab5e-e26e39d65d19/content
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Irrigation timing depends on soil, climate and growth stage; avoid waterlogging.
    applicability:
      conditions: INIA Arequipa manual; Santa Rita de Siguas field context, not a universal rocoto recipe.
    evidence:
    - source_id: inia-rocoto
      relation: supports
      locator: p. 41, §7.2; p. 44, §7.4.2.1
  - id: support
    kind: descriptive
    statement: INIA recommends support for commercial crops, but omits it when observing natural germplasm
      growth habit.
    applicability:
      conditions: INIA Arequipa manual; Santa Rita de Siguas field context, not a universal rocoto recipe.
    evidence:
    - source_id: inia-rocoto
      relation: supports
      locator: p. 42, §7.3
  - id: wilt
    kind: descriptive
    statement: Phytophthora-related rapid wilt may resemble water shortage.
    applicability:
      conditions: INIA Arequipa manual; Santa Rita de Siguas field context, not a universal rocoto recipe.
        Symptom resemblance is not a diagnosis.
    evidence:
    - source_id: inia-rocoto
      relation: supports
      locator: p. 44, §7.4.2.1
---

# Rocoto field care and wilt investigation

This guide accompanies [rocoto](../crops/capsicum-pubescens-peppers.md) [transplanting](../procedures/transplant-rocoto.md). It is an orientation for the next care decisions, not a complete fertigation or trellis specification.

<a id="water"></a>
Irrigation timing depends on soil, climate and growth stage; avoid waterlogging.[^inia-rocoto]

<a id="support"></a>
INIA recommends support for commercial crops, but omits it when observing natural germplasm growth habit.[^inia-rocoto]

<a id="wilt"></a>
Phytophthora-related rapid wilt may resemble water shortage.[^inia-rocoto]

Editorial practice: inspect root-zone moisture and drainage before choosing the next irrigation; observe how evenly the installed system wets the bed. Obtain water delivery and scheduling instructions for the actual site. A runtime copied from another irrigation system does not establish the volume delivered here. Match nutrition to soil assessment and current product directions.

Choose supports and ties appropriate to the accession’s habit and fruit load; the guide does not size posts or wire spans. Check for fruit touching soil and avoid restricting stems. Weed carefully without injuring roots or collars.

For wilt, separate dry soil from wet-soil decline, inspect the collar and roots when appropriate, and record spread among plants. Persistent wilt or lesions require local diagnostic help; appearance alone does not identify a pathogen. Track subsequent growth after a justified correction. Do not assume more water or fertilizer resolves every wilt.

Continue with [harvest](../procedures/harvest-rocoto.md). [Evidence boundaries](../sources/rocoto-research.md) explain why historical product treatments and fixed irrigation times were not transferred into this draft.


[^inia-rocoto]: [Fiorella M. Yapo-Cárdenas and Gonzalo A. Pacheco-Lizárraga — Manual de manejo agronómico de rocoto, INIA, February 2023](https://repositorio.inia.gob.pe/server/api/core/bitstreams/32215bd8-2ddf-4b84-ab5e-e26e39d65d19/content).
