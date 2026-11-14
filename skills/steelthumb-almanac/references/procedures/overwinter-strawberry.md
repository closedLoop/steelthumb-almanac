---
type: Procedure
title: Plan strawberry winter protection
description: Separate Iowa ground protection, annual containers, and unresolved fabric-bag carryover.
status: draft
sources:
- id: isu-strawberry-container
  title: How to grow strawberries in containers — Iowa State University Extension
  resource: https://yardandgarden.extension.iastate.edu/how-to/how-grow-strawberries-containers
- id: isu-strawberry-winter
  title: How to overwinter strawberries — Iowa State University Extension
  resource: https://yardandgarden.extension.iastate.edu/how-to/how-overwinter-strawberries
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/strawberry.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: annual-container
    kind: recommendation
    statement: Iowa’s container guide recommends replacing plants annually rather than relying on overwinter
      survival.
    applicability:
      conditions: Iowa container strawberries, grown as annuals.
    evidence:
    - source_id: isu-strawberry-container
      relation: supports
      locator: Overwintering & End of Season Care
  - id: garage-option
    kind: recommendation
    statement: Iowa’s winter guide offers an attached unheated garage in November as one container option;
      leaving pots outdoors risks severe damage or death.
    applicability:
      conditions: Iowa winter-protection guidance; ground versus container branches.
    evidence:
    - source_id: isu-strawberry-winter
      relation: supports
      locator: Winter Protection for Strawberries Growing in Pyramids or Strawberry Jars
  - id: ground-mulch
    kind: recommendation
    statement: For Iowa ground beds, apply 3–5 inches of clean straw after acclimation and dormancy, before
      damaging winter cold; it settles to 2–4 inches.
    applicability:
      conditions: Iowa winter-protection guidance; ground versus container branches.
    evidence:
    - source_id: isu-strawberry-winter
      relation: supports
      locator: When to Mulch; Straw is the Best Mulching Material
  - id: spring
    kind: recommendation
    statement: In Iowa, remove the bed’s winter covering when about one quarter of plants show new growth;
      retain mulch nearby for later frost protection.
    applicability:
      conditions: Iowa winter-protection guidance; ground versus container branches.
    evidence:
    - source_id: isu-strawberry-winter
      relation: supports
      locator: Remove Mulch Carefully in the Spring
---

# Plan strawberry winter protection

Choose a winter strategy for [garden strawberries](../crops/strawberry.md) before cold weather. Identify bearing type, cultivar, whether roots are in soil or a container, and whether the container can actually be moved. A fabric bag uses the [outdoor grow-bag arrangement](../systems/outdoor-grow-bags.md).

## Choose the route

<a id="annual-container"></a>
Iowa’s container guide recommends replacing plants annually rather than relying on overwinter survival.[^isu-strawberry-container]

<a id="garage-option"></a>
Iowa’s winter guide offers an attached unheated garage in November as one container option; leaving pots outdoors risks severe damage or death.[^isu-strawberry-winter]

<a id="ground-mulch"></a>
For Iowa ground beds, apply 3–5 inches of clean straw after acclimation and dormancy, before damaging winter cold; it settles to 2–4 inches.[^isu-strawberry-winter]

<a id="spring"></a>
In Iowa, remove the bed’s winter covering when about one quarter of plants show new growth; retain mulch nearby for later frost protection.[^isu-strawberry-winter]

## Follow-up and unresolved decisions

The two Iowa pages differ in emphasis: the container guide discourages carryover, while the winter guide offers a garage option. They are not evidence that an arbitrary garage or fabric bag will work. The usable default for the Iowa container route is annual replacement; a carryover attempt needs local advice on winter moisture, temperatures, and cultivar suitability. No numerical garage setpoint is established here.

For ground beds, check dormancy and the local forecast rather than applying Iowa calendar dates elsewhere. In spring, record crown survival and new growth; survival does not establish next-season yield.

For frost during flowering return to [bloom protection](care-for-strawberry.md#frost-cover). [Shared source limits](../sources/next-crops-research.md).


[^isu-strawberry-container]: [How to grow strawberries in containers — Iowa State University Extension](https://yardandgarden.extension.iastate.edu/how-to/how-grow-strawberries-containers).
[^isu-strawberry-winter]: [How to overwinter strawberries — Iowa State University Extension](https://yardandgarden.extension.iastate.edu/how-to/how-overwinter-strawberries).
