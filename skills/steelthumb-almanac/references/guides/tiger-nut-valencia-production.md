---
type: Guide
title: 'Tiger nut: Valencian production context'
description: Regional soil, ridge and season settings, with commercial operations kept distinct from home
  practice.
status: draft
sources:
- id: do-chufa
  title: Consejo Regulador D.O. Chufa de Valencia — La Chufa
  resource: https://chufadevalencia.org/la-chufa/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soil
    kind: descriptive
    statement: The Valencian account calls for loose, level, well-drained soil free of stones and plant
      debris.
    applicability:
      conditions: Consejo Regulador description of commercial production in L’Horta Nord, Valencia; not
        a global planting calendar.
    evidence:
    - source_id: do-chufa
      relation: supports
      locator: El cultivo, preparatory work and Exigencias edáficas
  - id: ridges
    kind: descriptive
    statement: April–May planting is described on ridges 20 cm high and 60 cm apart, with planting depth
      6–8 cm in workable soil.
    applicability:
      conditions: Consejo Regulador description of commercial production in L’Horta Nord, Valencia; not
        a global planting calendar.
    evidence:
    - source_id: do-chufa
      relation: supports
      locator: El cultivo, planting paragraph beginning La chufa se planta
    quantity:
      property: planting_depth
      unit: cm
      min: 6
      max: 8
      basis: Commercial ridge planting; source does not specify a tuber top/base datum.
  - id: frost-free
    kind: descriptive
    statement: The account describes a warm, humid climate with 4–5 frost-free months for completing the
      vegetative cycle.
    applicability:
      conditions: Consejo Regulador description of commercial production in L’Horta Nord, Valencia; not
        a global planting calendar.
    evidence:
    - source_id: do-chufa
      relation: supports
      locator: Exigencias climáticas
    quantity:
      property: frost_free_period
      unit: month
      min: 4
      max: 5
      basis: Regional climatic description; not a guaranteed sowing-to-harvest interval.
---

# Tiger nut: Valencian production context

<a id="soil"></a>
The Valencian account calls for loose, level, well-drained soil free of stones and plant debris.[^do-chufa]

<a id="ridges"></a>
April–May planting is described on ridges 20 cm high and 60 cm apart, with planting depth 6–8 cm in workable soil.[^do-chufa]

<a id="frost-free"></a>
The account describes a warm, humid climate with 4–5 frost-free months for completing the vegetative cycle.[^do-chufa]

## Choosing a method

These settings differ from the [Quebec supplier route](../procedures/start-and-lift-tiger-nut-quebec.md). Do not average their depths or translate April into an equivalent month without checking soil, stock and season. This overview lacks a complete irrigation schedule, fertility prescription, within-row layout and home harvest method. Obtain local production guidance for those decisions before using it operationally.

The source describes commercial harvesting, washing and drying operations. It does not establish a safe home burning procedure or a household drying endpoint; neither is adopted here. The [New Jersey field method](../procedures/grow-tiger-nut-new-jersey.md) offers a separate manual-harvest context, not a validation of a combined Spanish-American protocol. For poor growth, first check actual soil condition and stock with a regional adviser; this source alone supplies no disease diagnosis. [Crop hub](../crops/tiger-nut.md) · [Source limits](../sources/tiger-nut-research.md).


[^do-chufa]: [Consejo Regulador D.O. Chufa de Valencia — La Chufa](https://chufadevalencia.org/la-chufa/).
