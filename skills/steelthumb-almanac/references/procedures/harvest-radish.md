---
type: Procedure
title: Harvest radish
description: Short-rooted salad radishes for fresh roots; UK ground/container route with Minnesota alternatives.
  Long daikon and winter types need separate settings.
status: draft
sources:
- id: rhs-radish
  title: How to grow radishes — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/radishes/grow-your-own
- id: umn-radish
  title: Growing radishes in home gardens — University of Minnesota Extension
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-radishes
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/radish.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: readiness
    kind: recommendation
    statement: Pull salad radishes young, around 2.5 cm root diameter; delay can produce pithy roots.
    applicability:
      conditions: RHS UK guidance for short-rooted salad radishes.
    evidence:
    - source_id: rhs-radish
      relation: supports
      locator: Harvesting
    quantity:
      property: root_diameter_at_harvest
      unit: cm
      value: 2.5
      basis: Approximate salad-radish readiness, not long daikon.
  - id: timing
    kind: recommendation
    statement: Minnesota estimates garden-radish harvest 3–5 weeks after planting; usable size governs
      picking.
    applicability:
      conditions: Minnesota garden-radish guidance.
    evidence:
    - source_id: umn-radish
      relation: supports
      locator: Harvest and storage
    quantity:
      property: time_to_harvest
      unit: week
      min: 3
      max: 5
      basis: After planting; Minnesota garden radishes.
---

# Harvest radish

Recognize readiness and collect the intended edible part.

Scope: Short-rooted salad radishes for fresh roots; UK ground/container route with Minnesota alternatives. Long daikon and winter types need separate settings.

## Steps and supported decisions

<a id="readiness"></a>
Pull salad radishes young, around 2.5 cm root diameter; delay can produce pithy roots.[^rhs-radish]

<a id="timing"></a>
Minnesota estimates garden-radish harvest 3–5 weeks after planting; usable size governs picking.[^umn-radish]

## Follow-up and limits

The checking sequence below is an editorial application of the cited guidance; proposed observations are not field results.

Record usable and split roots separately. Next sowing, compare harvest size and timing; do not count this suggested observation as a field result.

[Crop card and unresolved decisions](../crops/radish.md) · [Growing system](../systems/outdoor-grow-bags.md). [Shared evidence limits and source notes](../sources/next-crops-research.md).

[^rhs-radish]: [How to grow radishes — RHS Advice Team](https://www.rhs.org.uk/vegetables/radishes/grow-your-own).
[^umn-radish]: [Growing radishes in home gardens — University of Minnesota Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-radishes).
