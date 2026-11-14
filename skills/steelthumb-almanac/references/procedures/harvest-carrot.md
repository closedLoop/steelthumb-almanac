---
type: Procedure
title: Harvest carrot
description: Root carrots in outdoor soil; Short Stuff is the named container example, with provisional
  fabric-bag transfer.
status: draft
sources:
- id: short-stuff-packet
  title: Short Stuff Organic Chantenay carrots — Renee’s Garden
  resource: https://www.reneesgarden.com/products/short-stuff
- id: rhs-carrot
  title: How to grow carrots — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/carrots/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/carrot.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: readiness
    kind: recommendation
    statement: For Short Stuff, the harvest instructions say to pull roots at 4–5 inches long.
    applicability:
      conditions: Renee’s Garden Short Stuff product, ground and container adaptation.
    evidence:
    - source_id: short-stuff-packet
      relation: supports
      locator: Harvest and Use
    quantity:
      property: root_length_at_harvest
      unit: in
      min: 4
      max: 5
  - id: lifting
    kind: recommendation
    statement: Lift usable-sized carrots carefully with a fork, especially in heavy soil, to avoid snapping
      roots.
    applicability:
      conditions: UK carrot guidance.
    evidence:
    - source_id: rhs-carrot
      relation: supports
      locator: Harvesting
---

# Harvest carrot

Recognize readiness and collect the intended edible part.

Scope: Root carrots in outdoor soil; Short Stuff is the named container example, with provisional fabric-bag transfer.

## Steps and supported decisions

<a id="readiness"></a>
For Short Stuff, the harvest instructions say to pull roots at 4–5 inches long.[^short-stuff-packet]

<a id="lifting"></a>
Lift usable-sized carrots carefully with a fork, especially in heavy soil, to avoid snapping roots.[^rhs-carrot]

## Follow-up and limits

The checking sequence below is an editorial application of the cited guidance; proposed observations are not field results.

At lifting, record usable root size and breakage. Use the outcome to identify whether the next sowing needs a different root form or deeper container.

[Crop card and unresolved decisions](../crops/carrot.md) · [Growing system](../systems/outdoor-grow-bags.md). [Shared evidence limits and source notes](../sources/next-crops-research.md).

[^short-stuff-packet]: [Short Stuff Organic Chantenay carrots — Renee’s Garden](https://www.reneesgarden.com/products/short-stuff).
[^rhs-carrot]: [How to grow carrots — RHS Advice Team](https://www.rhs.org.uk/vegetables/carrots/grow-your-own).
