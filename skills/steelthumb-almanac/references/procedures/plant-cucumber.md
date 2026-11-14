---
type: Procedure
title: Plant cucumber
description: Outdoor cucumbers for fresh fruit; Bush Slicer provides the compact pot route, with optional
  vertical support.
status: draft
sources:
- id: bush-slicer-packet
  title: Bush Slicer container cucumber — Renee’s Garden
  resource: https://www.reneesgarden.com/products/cucumber-bush-slicer
- id: rhs-cucumber
  title: How to grow cucumbers — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/cucumbers/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/cucumber.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: material-season
    kind: recommendation
    statement: Bush Slicer is a compact monoecious cucumber; sow in full sun when nights consistently
      exceed 55°F.
    applicability:
      conditions: Renee’s Garden Bush Slicer instructions.
    evidence:
    - source_id: bush-slicer-packet
      relation: supports
      locator: Product description; Quick Info; Start Seeds Outdoors
  - id: ground-sowing
    kind: recommendation
    statement: Sow Bush Slicer 1 inch deep and 4 inches apart in hills 3 feet apart; thin to three plants
      per hill.
    applicability:
      conditions: Renee’s Garden Bush Slicer instructions.
    evidence:
    - source_id: bush-slicer-packet
      relation: supports
      locator: Start Seeds Outdoors
  - id: container
    kind: recommendation
    statement: For one Bush Slicer, use a pot 12 inches deep and across; direct sow 4 inches from edges,
      then thin when seedlings reach 3–4 inches tall.
    applicability:
      conditions: Renee’s Garden Bush Slicer instructions.
    evidence:
    - source_id: bush-slicer-packet
      relation: supports
      locator: For Containers
  - id: emergence
    kind: recommendation
    statement: Bush Slicer instructions give 5–10 days to germinate, without soil-temperature conditions.
    applicability:
      conditions: Renee’s Garden Bush Slicer instructions.
    evidence:
    - source_id: bush-slicer-packet
      relation: supports
      locator: Quick Info
    quantity:
      property: germination_time
      unit: d
      min: 5
      max: 10
      basis: After sowing; supplier soil temperature unspecified.
  - id: support
    kind: recommendation
    statement: Install supports at planting if growing vertically; outdoor options include trellis or
      stout netting on stakes.
    applicability:
      conditions: UK outdoor cucumber guidance; optional support route.
    evidence:
    - source_id: rhs-cucumber
      relation: supports
      locator: Putting up supports
---

# Plant cucumber

Establish the selected crop in the stated ground or container route.

Scope: Outdoor cucumbers for fresh fruit; Bush Slicer provides the compact pot route, with optional vertical support.

## Before starting

Use a named outdoor selection and determine its pollination type. The measured pot route is Bush Slicer. Have potting medium and water; install independent supports if using vertical growth. Use the [outdoor grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and recording dimensions. Pot-to-fabric transfer is an editorial adaptation, not a tested bag result.

## Steps and supported decisions

<a id="material-season"></a>
Bush Slicer is a compact monoecious cucumber; sow in full sun when nights consistently exceed 55°F.[^bush-slicer-packet]

<a id="ground-sowing"></a>
Sow Bush Slicer 1 inch deep and 4 inches apart in hills 3 feet apart; thin to three plants per hill.[^bush-slicer-packet]

<a id="container"></a>
For one Bush Slicer, use a pot 12 inches deep and across; direct sow 4 inches from edges, then thin when seedlings reach 3–4 inches tall.[^bush-slicer-packet]

<a id="emergence"></a>
Bush Slicer instructions give 5–10 days to germinate, without soil-temperature conditions.[^bush-slicer-packet]

<a id="support"></a>
Install supports at planting if growing vertically; outdoor options include trellis or stout netting on stakes.[^rhs-cucumber]

## Follow-up and limits

The checking sequence below is an editorial application of the cited guidance; proposed observations are not field results.

After emergence or transplant establishment, check spacing and moisture and continue with [care](care-for-cucumber.md).

[Crop card and unresolved decisions](../crops/cucumber.md) · [Growing system](../systems/outdoor-grow-bags.md). [Shared evidence limits and source notes](../sources/next-crops-research.md).

[^bush-slicer-packet]: [Bush Slicer container cucumber — Renee’s Garden](https://www.reneesgarden.com/products/cucumber-bush-slicer).
[^rhs-cucumber]: [How to grow cucumbers — RHS Advice Team](https://www.rhs.org.uk/vegetables/cucumbers/grow-your-own).
