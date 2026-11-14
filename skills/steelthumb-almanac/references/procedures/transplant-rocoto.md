---
type: Procedure
title: Transplant rocoto into field soil
description: Physical transplanting from established stock in the INIA field context.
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
  - id: stock
    kind: recommendation
    statement: INIA uses transplants 15–20 cm tall with eight true leaves.
    applicability:
      conditions: INIA Arequipa manual; Santa Rita de Siguas field context, not a universal rocoto recipe.
    evidence:
    - source_id: inia-rocoto
      relation: supports
      locator: p. 36, §6.3
    quantity:
      property: transplant_height
      unit: cm
      min: 15
      max: 20
      basis: Nursery plants also have eight true leaves.
  - id: layout
    kind: recommendation
    statement: The field layout places plants 1 m apart, with furrows 1.5 m apart.
    applicability:
      conditions: INIA Arequipa manual; Santa Rita de Siguas field context, not a universal rocoto recipe.
    evidence:
    - source_id: inia-rocoto
      relation: supports
      locator: pp. 34 and 36, §§6.2–6.3
    quantity:
      property: plant_spacing
      unit: m
      value: 1
      basis: Between plants; furrow spacing 1.5 m.
  - id: place
    kind: recommendation
    statement: Pre-moisten soil; place roots without bending or crowding, cover to the collar and firm
      gently.
    applicability:
      conditions: INIA Arequipa manual; Santa Rita de Siguas field context, not a universal rocoto recipe.
    evidence:
    - source_id: inia-rocoto
      relation: supports
      locator: p. 36, §6.3
  relations:
  - predicate: applies_to
    target: /crops/capsicum-pubescens-peppers.md
---

# Transplant rocoto into field soil

Use healthy labeled [rocoto plants](../crops/capsicum-pubescens-peppers.md), a prepared drained bed, irrigation and suitable tools. Confirm the planting season and acclimation with local nursery guidance before proceeding; this task does not supply universal climate thresholds. Assess soil and arrange a local nutrient plan rather than copying commercial hectare rates.

<a id="stock"></a>
INIA uses transplants 15–20 cm tall with eight true leaves.[^inia-rocoto]

<a id="layout"></a>
The field layout places plants 1 m apart, with furrows 1.5 m apart.[^inia-rocoto]

<a id="place"></a>
Pre-moisten soil; place roots without bending or crowding, cover to the collar and firm gently.[^inia-rocoto]

Keep the nursery root system intact when removing its container. The root collar governs final placement; a planting-hole depth is not permission to bury the stem. Check moisture and upright placement after settling. The manual’s auxiliary rooting-product mixture is not part of this adaptation.

Record stock size, date, layout and watering. Follow [field care](../guides/rocoto-field-care.md), inspect establishment and new growth, and investigate persistent wilt before adding water or fertilizer. Exact drip discharge and irrigation duration require local design. Nursery sowing, climate gates and feeding details remain prerequisite research for a complete seed-to-harvest route. [Source scope](../sources/rocoto-research.md).


[^inia-rocoto]: [Fiorella M. Yapo-Cárdenas and Gonzalo A. Pacheco-Lizárraga — Manual de manejo agronómico de rocoto, INIA, February 2023](https://repositorio.inia.gob.pe/server/api/core/bitstreams/32215bd8-2ddf-4b84-ab5e-e26e39d65d19/content).
