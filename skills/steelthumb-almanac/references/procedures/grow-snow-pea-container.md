---
type: Procedure
title: Grow snow peas in a container
description: Dwarf mangetout container establishment with an explicit rooting-depth gap.
status: draft
sources:
- id: rhs-peas
  title: Royal Horticultural Society — How to grow peas, undated
  resource: https://www.rhs.org.uk/vegetables/peas/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: container
    kind: recommendation
    statement: For dwarf mangetouts, RHS specifies a container at least 45 cm wide and peat-free multipurpose
      compost.
    applicability:
      conditions: UK container route; minimum width is not depth or volume.
    evidence:
    - source_id: rhs-peas
      relation: supports
      locator: Sowing outdoors in containers
    quantity:
      property: container_width
      unit: cm
      value: 45
      basis: Minimum width; depth and internal geometry unspecified.
  - id: sow
    kind: recommendation
    statement: Sow container seeds 7.5 cm apart and 5 cm deep; provide supports.
    applicability:
      conditions: UK dwarf-variety container route.
    evidence:
    - source_id: rhs-peas
      relation: supports
      locator: Sowing outdoors in containers
    quantity:
      property: sowing_depth
      unit: cm
      value: 5
      basis: Depth in potting medium; spacing retained in statement.
  relations:
  - predicate: applies_to
    target: /crops/snow-pea.md
---

# Grow snow peas in a container

Select a dwarf flat-podded variety, an outdoor container with drainage, medium and supports. Before planting, confirm adequate pot depth and usable volume with the seed supplier or a directly comparable regional container trial; the source supplies width but no minimum depth. This remains a partial setup route until that input is resolved.

<a id="container"></a>
For dwarf mangetouts, RHS specifies a container at least 45 cm wide and peat-free multipurpose compost.[^rhs-peas]

<a id="sow"></a>
Sow container seeds 7.5 cm apart and 5 cm deep; provide supports.[^rhs-peas]

Use the [UK seasonal branch](plant-snow-pea-uk.md#season) where applicable. Lay out the actual interior using the sourced spacing; do not infer a universal plant count from nominal pot width. Label the container and monitor emergence. Follow [moisture and failure checks](care-for-snow-pea.md), adjusting observation frequency to the actual medium, exposure and drainage rather than borrowing a field irrigation volume.

A product-specific feeding plan remains unresolved. Obtain the medium's nutrient contents and local advice before adding fertilizer. Continue to [pod harvest](harvest-snow-peas.md). Fabric bags and greenhouse forcing are separate adaptations, not validated by this container guidance. [Crop](../crops/snow-pea.md).


[^rhs-peas]: [Royal Horticultural Society — How to grow peas, undated](https://www.rhs.org.uk/vegetables/peas/grow-your-own).
