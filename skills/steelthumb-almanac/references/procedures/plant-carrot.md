---
type: Procedure
title: Plant carrot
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
  - id: sowing
    kind: recommendation
    statement: Sow Short Stuff in full sun after hard-frost risk, ¼ inch deep, initially ½ inch apart
      in rows 8 inches apart.
    applicability:
      conditions: Renee’s Garden Short Stuff product, ground and container adaptation.
    evidence:
    - source_id: short-stuff-packet
      relation: supports
      locator: Start Seeds Outdoors
  - id: thinning
    kind: recommendation
    statement: Thin Short Stuff repeatedly to a final 2–3 inches between plants.
    applicability:
      conditions: Renee’s Garden Short Stuff product, ground and container adaptation.
    evidence:
    - source_id: short-stuff-packet
      relation: supports
      locator: Start Seeds Outdoors
    quantity:
      property: final_plant_spacing
      unit: in
      min: 2
      max: 3
  - id: container
    kind: recommendation
    statement: The Short Stuff supplier specifies pots at least 12–15 inches deep.
    applicability:
      conditions: Renee’s Garden Short Stuff product, ground and container adaptation.
    evidence:
    - source_id: short-stuff-packet
      relation: supports
      locator: Product description
  - id: emergence
    kind: recommendation
    statement: Keep the seedbed evenly moist during the supplier’s 10–21 day emergence period.
    applicability:
      conditions: Renee’s Garden Short Stuff product, ground and container adaptation.
    evidence:
    - source_id: short-stuff-packet
      relation: supports
      locator: Start Seeds Outdoors
    quantity:
      property: emergence_time
      unit: d
      min: 10
      max: 21
      basis: From sowing Short Stuff; temperature not specified.
  - id: general-alternative
    kind: recommendation
    statement: For other carrots, RHS direct-sows 1 cm deep, rows 15–30 cm apart, thinning to 5–7.5 cm.
    applicability:
      conditions: UK carrot guidance.
    evidence:
    - source_id: rhs-carrot
      relation: supports
      locator: Sowing
  - id: root-shape
    kind: recommendation
    statement: Use short or round types for shallow or stony conditions; long roots need deep soil or
      containers.
    applicability:
      conditions: UK carrot guidance.
    evidence:
    - source_id: rhs-carrot
      relation: supports
      locator: Choosing What To Grow; Sowing in a container
---

# Plant carrot

Establish the selected crop in the stated ground or container route.

Scope: Root carrots in outdoor soil; Short Stuff is the named container example, with provisional fabric-bag transfer.

## Before starting

Obtain a labeled carrot packet. For the container example use Short Stuff, a container with measured depth, potting medium, and water. Follow one sowing route; do not merge UK and packet spacings. Use the [outdoor grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and recording dimensions. Pot-to-fabric transfer is an editorial adaptation, not a tested bag result.

## Steps and supported decisions

<a id="sowing"></a>
Sow Short Stuff in full sun after hard-frost risk, ¼ inch deep, initially ½ inch apart in rows 8 inches apart.[^short-stuff-packet]

<a id="thinning"></a>
Thin Short Stuff repeatedly to a final 2–3 inches between plants.[^short-stuff-packet]

<a id="container"></a>
The Short Stuff supplier specifies pots at least 12–15 inches deep.[^short-stuff-packet]

<a id="emergence"></a>
Keep the seedbed evenly moist during the supplier’s 10–21 day emergence period.[^short-stuff-packet]

<a id="general-alternative"></a>
For other carrots, RHS direct-sows 1 cm deep, rows 15–30 cm apart, thinning to 5–7.5 cm.[^rhs-carrot]

<a id="root-shape"></a>
Use short or round types for shallow or stony conditions; long roots need deep soil or containers.[^rhs-carrot]

## Follow-up and limits

The checking sequence below is an editorial application of the cited guidance; proposed observations are not field results.

After emergence or transplant establishment, check spacing and moisture and continue with [care](care-for-carrot.md).

[Crop card and unresolved decisions](../crops/carrot.md) · [Growing system](../systems/outdoor-grow-bags.md). [Shared evidence limits and source notes](../sources/next-crops-research.md).

[^short-stuff-packet]: [Short Stuff Organic Chantenay carrots — Renee’s Garden](https://www.reneesgarden.com/products/short-stuff).
[^rhs-carrot]: [How to grow carrots — RHS Advice Team](https://www.rhs.org.uk/vegetables/carrots/grow-your-own).
