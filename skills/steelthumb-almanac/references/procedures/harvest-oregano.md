---
type: Procedure
title: Pick oregano shoots
description: Fresh picking with a distinct Greek oregano leaf-retention branch.
status: draft
sources:
- id: rhs-oregano-grow
  title: RHS Advice Team — How to Grow Oregano; date unspecified
  resource: https://www.rhs.org.uk/herbs/oregano/grow-your-own
- id: illinois-oregano
  title: Illinois Extension — Oregano, Greek Oregano; date unspecified
  resource: https://extension.illinois.edu/herbs/oregano
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pick
    kind: recommendation
    statement: Snip a few oregano shoots and strip off their leaves for use.
    applicability:
      conditions: RHS UK oregano guidance, applied to labeled culinary Origanum vulgare; purchased outdoor-ready
        young plants.
    evidence:
    - source_id: rhs-oregano-grow
      relation: supports
      locator: Harvesting, first paragraph
  - id: greek-retention
    kind: recommendation
    statement: For Greek oregano, Illinois Extension advises harvesting before flowering and retaining
      4–6 pairs of leaves when removing stem tips.
    applicability:
      conditions: Illinois Greek oregano guidance, not every Origanum cultivar.
    evidence:
    - source_id: illinois-oregano
      relation: supports
      locator: Harvesting, first paragraph
    quantity:
      property: retained_leaf_pairs
      unit: pair
      min: 4
      max: 6
      basis: Leaves retained after removing tips in the Illinois Greek oregano route.
  relations:
  - predicate: applies_to
    target: /crops/oregano.md
---

# Pick oregano shoots

Use a labeled [culinary oregano plant](../crops/oregano.md) with established leafy growth and a clean cutting tool.

<a id="pick"></a>
Snip a few oregano shoots and strip off their leaves for use.[^rhs-oregano-grow]

<a id="greek-retention"></a>
For Greek oregano, Illinois Extension advises harvesting before flowering and retaining 4–6 pairs of leaves when removing stem tips.[^illinois-oregano]

The Greek branch is a crop-specific recommendation from Illinois, not a universal maximum harvest fraction or first-harvest date. Editorial follow-up: record how much was taken and inspect recovery before repeating a substantial cut. If growth fails to resume, review moisture and plant condition with the [care task](tend-oregano.md) rather than repeatedly cutting a declining plant.

Drying, storage, essential oils and preservation are not covered. This task does not guarantee year-round harvest or supply yield estimates. [Sources](../sources/oregano-research.md).


[^rhs-oregano-grow]: [RHS Advice Team — How to Grow Oregano; date unspecified](https://www.rhs.org.uk/herbs/oregano/grow-your-own).
[^illinois-oregano]: [Illinois Extension — Oregano, Greek Oregano; date unspecified](https://extension.illinois.edu/herbs/oregano).
