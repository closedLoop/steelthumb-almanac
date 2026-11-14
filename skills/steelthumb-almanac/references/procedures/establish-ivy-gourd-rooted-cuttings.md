---
type: Procedure
title: Establish ivy gourd from rooted cuttings
description: Partial regional field route requiring local suitability and planting-stock details.
status: draft
sources:
- id: tnau-2020
  title: 'Tamil Nadu Agricultural University — Crop Production Guide: Horticulture, 2020'
  resource: https://agritech.tnau.ac.in/pdf/HORTICULTURE.pdf
- id: nparks-ivy
  title: NParks Flora & Fauna Web — Coccinia grandis, February 9, 2022
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/1/3/1377
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: recommendation
    statement: TNAU specifies rooted cuttings as planting material for Coccinia CO 1.
    applicability:
      conditions: Regional field route; does not specify how to root fresh cuttings.
    evidence:
    - source_id: tnau-2020
      relation: supports
      locator: Printed page 160, Coccinia row — Method of propagation
  - id: layout
    kind: recommendation
    statement: TNAU gives a 2 × 2 m field layout for Coccinia CO 1.
    applicability:
      conditions: Regional layout; ambiguous pit notation is withheld.
    evidence:
    - source_id: tnau-2020
      relation: supports
      locator: Printed page 160, Coccinia row — Spacing
    quantity:
      property: plant_layout
      unit: m
      value: 2
      basis: Each direction in source layout, not container spacing.
  - id: care
    kind: recommendation
    statement: Grow ivy gourd in moist, well-drained soil and provide a trellis.
    applicability:
      conditions: NParks general care applied to the regional rooted-cutting route.
    evidence:
    - source_id: nparks-ivy
      relation: supports
      locator: Cultivation
  relations:
  - predicate: applies_to
    target: /crops/ivy-gourd.md
  - predicate: applies_to
    target: /cultivars/tnau-coccinia-co1.md
---

# Establish ivy gourd from rooted cuttings

First read [ivy-gourd suitability](../crops/ivy-gourd.md#hawaii). Use locally permitted [TNAU Coccinia CO 1](../cultivars/tnau-coccinia-co1.md) rooted stock, water access and a support plan. Confirm transplant depth, soil preparation and nutrient instructions with the producer before planting.

<a id="material"></a>
TNAU specifies rooted cuttings as planting material for Coccinia CO 1.[^tnau-2020]

<a id="layout"></a>
TNAU gives a 2 × 2 m field layout for Coccinia CO 1.[^tnau-2020]

<a id="care"></a>
Grow ivy gourd in moist, well-drained soil and provide a trellis.[^nparks-ivy]

Editorial sequence: inspect stock identity and root condition, mark the supported layout, plant according to confirmed nursery directions, label plants and monitor establishment. The source's pit notation is ambiguous; it has not been silently interpreted as a cubic pit of an assumed side length. This is not yet a complete transplant recipe.

## Care and fruit-set investigation

Check root-zone moisture and drainage, train growth to its support, and obtain local soil-test/product nutrient directions. NParks' categorical low-water label is not a watering schedule and should not override its moist-soil cultivation description.

Editorial diagnostic sequence: distinguish no flowers from flowers without fruit; confirm plant sex and the cultivar's pollinizer requirements with the supplier before adding plants. Do not assume that one plant, every female clone, or a seedling of unknown sex will fruit. The inspected sources do not establish a universal male:female ratio or a complete hand-pollination protocol.

Keep cut material within a locally approved disposal process; do not treat unrestricted distribution of propagules as routine garden waste handling. Follow regional invasive-plant advice. [Harvest](harvest-ivy-gourd.md) · [Evidence gaps](../sources/ivy-gourd-research.md).


[^tnau-2020]: [Tamil Nadu Agricultural University — Crop Production Guide: Horticulture, 2020](https://agritech.tnau.ac.in/pdf/HORTICULTURE.pdf).
[^nparks-ivy]: [NParks Flora & Fauna Web — Coccinia grandis, February 9, 2022](https://www.nparks.gov.sg/florafaunaweb/flora/1/3/1377).
