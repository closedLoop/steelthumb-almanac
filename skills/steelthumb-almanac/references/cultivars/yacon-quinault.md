---
type: Cultivar
title: Yacon — Quinault
description: Breeder-origin yacon selection with scoped traits and explicit comparison limits.
status: draft
sources:
- id: cv-yacon-quinault
  title: Cultivariable — Yacon, Quinault
  resource: https://www.cultivariable.com/product/everything-else/yacon-quinault/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: origin
    kind: descriptive
    statement: Cultivariable bred Quinault from open-pollinated seed of Rojo.
    applicability:
      conditions: Cultivariable breeder description of its named Quinault clone; observations from its
        growing conditions, not replicated international trials.
    evidence:
    - source_id: cv-yacon-quinault
      relation: supports
      locator: Description, first paragraph
  - id: color
    kind: descriptive
    statement: The breeder describes freshly dug Quinault roots as light red-purple, sometimes partly
      tan, darkening after exposure.
    applicability:
      conditions: Cultivariable breeder description of its named Quinault clone; observations from its
        growing conditions, not replicated international trials.
    evidence:
    - source_id: cv-yacon-quinault
      relation: supports
      locator: Description, first paragraph
  - id: limits
    kind: descriptive
    statement: The breeder reports lower yield and lower sweetness at harvest than its later selections.
    applicability:
      conditions: Cultivariable breeder description of its named Quinault clone; observations from its
        growing conditions, not replicated international trials.
    evidence:
    - source_id: cv-yacon-quinault
      relation: supports
      locator: Description, second and third paragraphs
  relations:
  - predicate: cultivar_of
    target: /crops/yacon.md
---

# Yacon — Quinault

<a id="origin"></a>
Cultivariable bred Quinault from open-pollinated seed of Rojo.[^cv-yacon-quinault]

<a id="color"></a>
The breeder describes freshly dug Quinault roots as light red-purple, sometimes partly tan, darkening after exposure.[^cv-yacon-quinault]

<a id="limits"></a>
The breeder reports lower yield and lower sweetness at harvest than its later selections.[^cv-yacon-quinault]

## Identity and use

This profile refers to the named [yacon](../crops/yacon.md) clone. Open pollination identifies the seed parent in its origin story; it does not identify the pollen parent or guarantee that future seedlings duplicate Quinault. Retain the stock supplier, label and propagation method. Color is an observation aid, not sufficient authentication of planting material.

## Growing decisions

Use the [maritime growing reference](../procedures/grow-yacon-maritime.md) as regional context, with actual stock directions and local conditions. No cultivar-specific container geometry, fertilizer requirement or maturity interval is established here. The breeder's flowering observation is not imported as a root-harvest deadline; record flowering and harvest separately.

The description distinguishes sweetness at harvest from later changes. Neither its comparison with later selections nor a subjective flavor judgment proves nutritional composition or performance in another climate. No yield mass, ranking or guaranteed harvest is supplied.

[New Zealand comparison profile](yacon-new-zealand.md) · [Source notes](../sources/yacon-research.md). Independent trials and full breeding/seed-production protocols remain open.


[^cv-yacon-quinault]: [Cultivariable — Yacon, Quinault](https://www.cultivariable.com/product/everything-else/yacon-quinault/).
