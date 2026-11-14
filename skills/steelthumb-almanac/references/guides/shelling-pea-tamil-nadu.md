---
type: Guide
title: 'Vegetable peas in Tamil Nadu: regional evidence'
description: Named selections and site/layout context with unresolved executable inputs.
status: draft
sources:
- id: tnau-peas
  title: Tamil Nadu Agricultural University — Peas, updated December 2022
  resource: https://agritech.tnau.ac.in/horticulture/horti_vegetables_peas.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selections
    kind: descriptive
    statement: TNAU lists Ooty 1, Bonneville, Arkel and Azad for vegetable peas.
    applicability:
      conditions: Tamil Nadu regional source; not a comparative trial or universal recommendation.
    evidence:
    - source_id: tnau-peas
      relation: supports
      locator: Varieties
  - id: soil
    kind: descriptive
    statement: TNAU describes well-drained loam and pH 6–7.5.
    applicability:
      conditions: Regional vegetable-pea guidance.
    evidence:
    - source_id: tnau-peas
      relation: supports
      locator: Soil
    quantity:
      property: soil_pH
      unit: pH
      min: 6
      max: 7.5
      basis: Soil, not nutrient-solution pH.
  - id: layout
    kind: descriptive
    statement: TNAU specifies a 45 × 10 cm line-sowing layout.
    applicability:
      conditions: Dimension order not explicitly labeled in the source; depth absent.
    evidence:
    - source_id: tnau-peas
      relation: supports
      locator: Spacing and Sowing
    quantity:
      property: layout_dimension
      unit: cm
      value: 45
      basis: First dimension of source 45 × 10 cm layout; orientation not inferred.
---

# Vegetable peas in Tamil Nadu: regional evidence

<a id="selections"></a>
TNAU lists Ooty 1, Bonneville, Arkel and Azad for vegetable peas.[^tnau-peas]

<a id="soil"></a>
TNAU describes well-drained loam and pH 6–7.5.[^tnau-peas]

<a id="layout"></a>
TNAU specifies a 45 × 10 cm line-sowing layout.[^tnau-peas]

This source supports regional orientation. Before using it as a shelling-pea production plan, confirm the actual cultivar's fresh-seed purpose, local season, sowing depth and interpretation of the layout with the seed supplier or extension service. Its market-grade wording about edible pods does not establish that the pods of every listed cultivar should be eaten.

The source's fertilizer program is a regional field recommendation, not evidence for a universal home-container recipe. This guide does not import chemical treatments, microbial-product amounts or irrigation frequency without resolving current product instructions and site applicability. The cited page is updated December 2022; current local advice remains necessary for those operational choices.

For a fully specified initial sowing layout, see the separate [Utah route](../procedures/plant-shelling-peas-utah.md), whose applicability must be retained rather than silently substituted into Tamil Nadu guidance. [Fresh-seed harvest](../procedures/harvest-shelling-peas.md) · [Crop](../crops/shelling-pea.md).


[^tnau-peas]: [Tamil Nadu Agricultural University — Peas, updated December 2022](https://agritech.tnau.ac.in/horticulture/horti_vegetables_peas.html).
