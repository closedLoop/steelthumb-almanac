---
type: Procedure
title: 'Cook leaf amaranth: Pacific leaflet method'
description: A simple covered-pot preparation with an observable texture endpoint
  and explicit identity limits.
status: draft
sources:
- id: spc-green-leaves-1995
  title: South Pacific Commission — Green leaves, leaflet 6, revised 1995; FAO-hosted
    edition
  resource: https://www.fao.org/4/x5425e/x5425e06.htm
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: prepare
    kind: recommendation
    statement: Wash vegetable-amaranth leaves, discard tough stems, and add to a little
      boiling water in a covered pot.
    applicability:
      conditions: Pacific educational method for identified cultivated leaf-purpose
        amaranth; not wild identification, raw microgreens or a validated detoxification
        process.
    evidence:
    - source_id: spc-green-leaves-1995
      relation: supports
      locator: Some green leaves of the Pacific, amaranth row; Easy method, steps
        1–3
  - id: endpoint
    kind: recommendation
    statement: Cook until tender with some crispness; the leaflet gives 3–10 minutes,
      then recommends eating promptly.
    applicability:
      conditions: Pacific educational method for identified cultivated leaf-purpose
        amaranth; not wild identification, raw microgreens or a validated detoxification
        process.
    evidence:
    - source_id: spc-green-leaves-1995
      relation: supports
      locator: Easy method, step 3; paragraph immediately preceding Easy method
    quantity:
      property: reported_cooking_interval
      unit: minute
      min: 3
      max: 10
      basis: Covered-pot stage after leaves are added; texture endpoint, not a species-independent
        safety minimum.
  relations:
  - predicate: applies_to
    target: /crops/leaf-amaranth.md
---

# Cook leaf amaranth: Pacific leaflet method

Use identified, cultivated [leaf amaranth](../crops/leaf-amaranth.md) intended for vegetable use. This is a scoped adaptation of a Pacific educational leaflet, not a Kenyan cultivar trial. Keep the supplier's identity; an unknown wild plant is outside this task.

Have leaves, clean water, a pot with lid and a heat source ready. Choose a batch that you can inspect during cooking; the source supplies no standardized leaf mass, water volume or pot size.

<a id="prepare"></a>
1. Wash vegetable-amaranth leaves, discard tough stems, and add to a little boiling water in a covered pot.[^spc-green-leaves-1995]

<a id="endpoint"></a>
2. Cook until tender with some crispness; the leaflet gives 3–10 minutes, then recommends eating promptly.[^spc-green-leaves-1995]

Editorial follow-up: inspect texture rather than treating the clock alone as completion. If leaves remain tough, review stem removal and batch size; no maximum correction time is established here. Record the material, batch and actual time if comparing preparations. No trial outcome is claimed.

This is a plain preparation branch; optional additions and reuse of cooking liquid are not included. The interval is not a universal detoxification or microbial-kill validation. Storage, reheating, raw use and medical nutrition advice require separate evidence. Do not transfer this method to another leafy crop.

[Source scope and unresolved decisions](../sources/leaf-amaranth-cooking-research.md).

[^spc-green-leaves-1995]: [South Pacific Commission — Green leaves, revised 1995](https://www.fao.org/4/x5425e/x5425e06.htm).
