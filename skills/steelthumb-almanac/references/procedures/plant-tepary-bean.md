---
type: Procedure
title: Plant tepary beans in a Southwest garden
description: Summer-rain establishment with a retained source-depth conflict.
status: draft
sources:
- id: ns-serawi
  title: Native Seeds/SEARCH ADAPTS — Serawi PT003, accession P01-009, undated record
  resource: https://adapts.nativeseeds.org/index.php/adapts?accession_number=P01-009&mode=view
- id: ns-tepary
  title: Melissa Kruse-Peeples — Celebration of Tepary Beans (Part 1), 11 June 2015
  resource: https://www.nativeseeds.org/blogs/blog-news/celebration-of-tepary-beans-part-1
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: The ADAPTS cultivation instructions place tepary planting with the summer rains.
    applicability:
      conditions: Native Seeds/SEARCH Southwest garden guidance; actual cultivar and local soil/moisture
        required.
    evidence:
    - source_id: ns-serawi
      relation: supports
      locator: Cultivation Instructions
  - id: depth
    kind: recommendation
    statement: ADAPTS gives tepary a sowing depth of ½ inch and spacing of 4 inches.
    applicability:
      conditions: Native Seeds/SEARCH Southwest garden guidance; actual cultivar and local soil/moisture
        required.
    evidence:
    - source_id: ns-serawi
      relation: supports
      locator: Cultivation Instructions
    quantity:
      property: sowing_depth
      unit: in
      value: 0.5
      basis: Database depth; 4-inch spacing retained in statement.
  - id: alternate-depth
    kind: descriptive
    statement: The 2015 growing article instead says at least 1 inch deep and 4–6 inches apart.
    applicability:
      conditions: Native Seeds/SEARCH Southwest garden guidance; actual cultivar and local soil/moisture
        required.
    evidence:
    - source_id: ns-tepary
      relation: supports
      locator: Planting and harvesting
    quantity:
      property: minimum_sowing_depth
      unit: in
      value: 1
      basis: At least this depth in article; conflicts with ADAPTS half-inch.
  - id: rows
    kind: recommendation
    statement: The growing article gives rows at least 12 inches apart.
    applicability:
      conditions: Native Seeds/SEARCH Southwest garden guidance; actual cultivar and local soil/moisture
        required.
    evidence:
    - source_id: ns-tepary
      relation: supports
      locator: Planting and harvesting
    quantity:
      property: minimum_row_spacing
      unit: in
      value: 12
      basis: Minimum row spacing; not a pot diameter.
  - id: presoak
    kind: recommendation
    statement: Do not presoak tepary seed before planting.
    applicability:
      conditions: Native Seeds/SEARCH Southwest garden guidance; actual cultivar and local soil/moisture
        required.
    evidence:
    - source_id: ns-tepary
      relation: supports
      locator: Planting and harvesting
  relations:
  - predicate: applies_to
    target: /crops/tepary-bean.md
---

# Plant tepary beans in a Southwest garden

Have authentic food-crop planting seed, a prepared bed, an establishment-water plan and local seasonal guidance. Determine the actual cultivar habit and whether support is needed; generic bean stakes do not establish tepary geometry.

<a id="season"></a>
The ADAPTS cultivation instructions place tepary planting with the summer rains.[^ns-serawi]

<a id="depth"></a>
ADAPTS gives tepary a sowing depth of ½ inch and spacing of 4 inches.[^ns-serawi]

<a id="alternate-depth"></a>
The 2015 growing article instead says at least 1 inch deep and 4–6 inches apart.[^ns-tepary]

<a id="rows"></a>
The growing article gives rows at least 12 inches apart.[^ns-tepary]

<a id="presoak"></a>
Do not presoak tepary seed before planting.[^ns-tepary]

Confirm the depth for the delivered seed and soil with the supplier before sowing. The two instructions share an institutional origin and cannot be counted as independent agreement. No averaged depth is supplied. If using the database branch, the article's row spacing is an explicit editorial addition; it is not a complete same-source packet.

Mark positions, sow at the confirmed depth and spacing, and cover. Inspect seed-zone moisture and emergence. Record whether failed positions were dry, crusted, persistently wet or disturbed; do not resow automatically without examining the cause. Nutrient requirements, exact support, fertility/inoculant inputs and local frost window remain decisions for the actual site and material.

This is a scoped establishment draft, partial where those inputs remain unresolved. [Care](care-for-tepary-bean.md) owns moisture and symptom checks; [harvest](harvest-tepary-beans.md) owns dry-pod collection. [Crop](../crops/tepary-bean.md) · [Serawi identity](../cultivars/tepary-bean-serawi.md).


[^ns-serawi]: [Native Seeds/SEARCH ADAPTS — Serawi PT003, accession P01-009, undated record](https://adapts.nativeseeds.org/index.php/adapts?accession_number=P01-009&mode=view).
[^ns-tepary]: [Melissa Kruse-Peeples — Celebration of Tepary Beans (Part 1), 11 June 2015](https://www.nativeseeds.org/blogs/blog-news/celebration-of-tepary-beans-part-1).
