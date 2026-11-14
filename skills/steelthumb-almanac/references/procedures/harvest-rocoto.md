---
type: Procedure
title: Harvest rocoto fruit
description: Use accession-specific color development, careful cutting and shaded handling.
status: draft
sources:
- id: inia-rocoto
  title: Fiorella M. Yapo-Cárdenas and Gonzalo A. Pacheco-Lizárraga — Manual de manejo agronómico de rocoto,
    INIA, February 2023
  resource: https://repositorio.inia.gob.pe/server/api/core/bitstreams/32215bd8-2ddf-4b84-ab5e-e26e39d65d19/content
- id: osu-peppers
  title: Brooke Edmunds, James Myers and Ed Peachey — Grow your own peppers, OSU Extension
  resource: https://extension.oregonstate.edu/catalog/ec-1227-grow-your-own-peppers
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: INIA’s harvest guidance includes fruit showing 50–60% color development.
    applicability:
      conditions: INIA Arequipa manual; Santa Rita de Siguas field context, not a universal rocoto recipe.
        Commercial harvest cue, not a universal eating-quality optimum.
    evidence:
    - source_id: inia-rocoto
      relation: supports
      locator: p. 49, §8
    quantity:
      property: fruit_color_development
      unit: '%'
      min: 50
      max: 60
      basis: Color development of fruit; not percentage of ripe fruit on the plant.
  - id: cut
    kind: recommendation
    statement: Cut peppers with the stem retained to avoid tearing branches.
    applicability:
      conditions: General pepper method used as an explicit adaptation for rocoto.
    evidence:
    - source_id: osu-peppers
      relation: supports
      locator: Harvesting
  - id: shade
    kind: recommendation
    statement: Keep harvested rocoto in shade and separate damaged fruit.
    applicability:
      conditions: INIA Arequipa manual; Santa Rita de Siguas field context, not a universal rocoto recipe.
    evidence:
    - source_id: inia-rocoto
      relation: supports
      locator: p. 51, §9
  relations:
  - predicate: applies_to
    target: /crops/capsicum-pubescens-peppers.md
---

# Harvest rocoto fruit

Begin with labeled [rocoto](../crops/capsicum-pubescens-peppers.md) plants, their expected ripe color, gloves, clean cutting tools and a harvest container. Choose the required market or household maturity stage; the initial cue below comes from the Peruvian commercial manual.

<a id="stage"></a>
INIA’s harvest guidance includes fruit showing 50–60% color development.[^inia-rocoto]

<a id="cut"></a>
Cut peppers with the stem retained to avoid tearing branches.[^osu-peppers]

<a id="shade"></a>
Keep harvested rocoto in shade and separate damaged fruit.[^inia-rocoto]

Inspect individual fruit, support the branch, cut and place gently in the container. Retain developing fruit for later visits. Record stage, date and condition; compare subsequent ripening rather than treating an elapsed-time estimate as a deadline. Damaged fruit needs separate assessment, not an assumed storage life.

The manual’s different first-harvest and phenology timings are not combined into one maturity promise. [Source notes](../sources/rocoto-research.md) record that unresolved distinction. This task does not prescribe storage duration, packing grades, sauce, drying or preservation. For stalled plants, use [field care](../guides/rocoto-field-care.md).


[^inia-rocoto]: [Fiorella M. Yapo-Cárdenas and Gonzalo A. Pacheco-Lizárraga — Manual de manejo agronómico de rocoto, INIA, February 2023](https://repositorio.inia.gob.pe/server/api/core/bitstreams/32215bd8-2ddf-4b84-ab5e-e26e39d65d19/content).
[^osu-peppers]: [Brooke Edmunds, James Myers and Ed Peachey — Grow your own peppers, OSU Extension](https://extension.oregonstate.edu/catalog/ec-1227-grow-your-own-peppers).
