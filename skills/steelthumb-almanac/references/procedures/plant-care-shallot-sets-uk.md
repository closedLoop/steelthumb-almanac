---
type: Procedure
title: Plant and care for spring shallot sets in the UK
description: Set-specific layout and separate ground and container care.
status: draft
sources:
- id: rhs-shallot
  title: RHS Advice Team — How to Grow Shallots
  resource: https://www.rhs.org.uk/vegetables/shallots/grow-your-own
- id: usu-shallot
  title: Emmalee Rolfe and Dan Drost — Shallots in the Garden, USU, September 2022
  resource: https://extension.usu.edu/yardandgarden/research/shallots-in-the-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Plant spring-suited sets in early to mid-spring in the UK.
    applicability:
      conditions: Autumn/winter cultivars and climates are separate routes.
    evidence:
    - source_id: rhs-shallot
      relation: supports
      locator: Planting sets
  - id: site
    kind: recommendation
    statement: Use sunny, fertile, well-drained soil.
    applicability:
      conditions: UK ground route; avoid a waterlogged site.
    evidence:
    - source_id: rhs-shallot
      relation: supports
      locator: Preparing The Ground
  - id: layout
    kind: recommendation
    statement: Plant with tips visible, 15–20 cm apart in rows 25–30 cm apart; firm and water in.
    applicability:
      conditions: Spring-set route; not seed depth.
    evidence:
    - source_id: rhs-shallot
      relation: supports
      locator: Planting sets
    quantity:
      property: set_spacing
      unit: cm
      min: 15
      max: 20
      basis: Between sets within rows; rows 25–30 cm apart.
  - id: container
    kind: recommendation
    statement: Use peat-free soil-based compost in pots at least 30 cm wide and deep, retaining set spacing
      and depth.
    applicability:
      conditions: RHS pot branch; count depends on measured layout.
    evidence:
    - source_id: rhs-shallot
      relation: supports
      locator: Planting in containers
    quantity:
      property: minimum_container_dimension
      unit: cm
      value: 30
      basis: Minimum width and depth.
  - id: water
    kind: recommendation
    statement: Water established ground crops in prolonged early-summer drought and pots more frequently;
      stop after bulbs swell in midsummer.
    applicability:
      conditions: UK spring crop; calendar alone is not a global irrigation rule.
    evidence:
    - source_id: rhs-shallot
      relation: supports
      locator: Watering; Planting in containers
  - id: feed
    kind: recommendation
    statement: Give potted shallots occasional organic-based general liquid feed from spring to midsummer.
    applicability:
      conditions: Use the selected product label for concentration and interval.
    evidence:
    - source_id: rhs-shallot
      relation: supports
      locator: Feeding
  - id: weeds
    kind: recommendation
    statement: Weed shallowly without injuring roots.
    applicability:
      conditions: USU soil-grown crop guidance; qualitative care adopted without its fertilizer calendar.
    evidence:
    - source_id: usu-shallot
      relation: supports
      locator: Problems — Weeds
  - id: flowers
    kind: recommendation
    statement: Remove emerging flower stems and prioritize those bulbs for early use at harvest.
    applicability:
      conditions: Bulb-purpose crop; no guarantee that removal restores storage quality.
    evidence:
    - source_id: rhs-shallot
      relation: supports
      locator: Removing flowers
  - id: soil-test
    kind: recommendation
    statement: Determine ground fertilizer needs from a soil test and its recommendations.
    applicability:
      conditions: Soil-grown branch; not a potting-medium fertilizer dose.
    evidence:
    - source_id: usu-shallot
      relation: supports
      locator: Soil Preparation
  relations:
  - predicate: applies_to
    target: /crops/shallot.md
---

# Plant and care for spring shallot sets in the UK

Gather labeled [shallot](../crops/shallot.md) sets suited to spring planting, measuring tools, water and a prepared bed or drained pot with specified medium. Resolve soil-test recommendations for ground or the fertilizer label for pots. Use the source's set route throughout.

<a id="season"></a>
Plant spring-suited sets in early to mid-spring in the UK.[^rhs-shallot]

<a id="site"></a>
Use sunny, fertile, well-drained soil.[^rhs-shallot]

<a id="layout"></a>
Plant with tips visible, 15–20 cm apart in rows 25–30 cm apart; firm and water in.[^rhs-shallot]

<a id="container"></a>
Use peat-free soil-based compost in pots at least 30 cm wide and deep, retaining set spacing and depth.[^rhs-shallot]

<a id="water"></a>
Water established ground crops in prolonged early-summer drought and pots more frequently; stop after bulbs swell in midsummer.[^rhs-shallot]

<a id="feed"></a>
Give potted shallots occasional organic-based general liquid feed from spring to midsummer.[^rhs-shallot]

<a id="weeds"></a>
Weed shallowly without injuring roots.[^usu-shallot]

<a id="flowers"></a>
Remove emerging flower stems and prioritize those bulbs for early use at harvest.[^rhs-shallot]

<a id="soil-test"></a>
Determine ground fertilizer needs from a soil test and its recommendations.[^usu-shallot]

Editorial sequence: mark positions, place sets as directed, label material and date, then inspect establishment and moisture through growth. In pots choose a count that fits the supported spacing; the count is an editorial layout, not an experimentally established optimum. Check bulb development before applying the midsummer watering transition. Keep feed quantities in a garden record rather than inventing a universal dose.

## Investigate and follow up

Distinguish an emerging flower stalk from normal leaves yellowing and falling near [harvest](harvest-shallot-bulbs.md). Apply the flower-removal instruction to affected plants, mark them and compare their bulbs separately. If plants decline before bulb development, inspect moisture and roots and seek local diagnosis; normal harvest cues alone do not identify disease. For small bulbs, review starting material, crowding and competition without assuming all causes are nutritional.

[Source limitations](../sources/shallot-research.md) retain a growing-bag warning. Fabric containers, named-cultivar local timing and the full disease differential remain unresolved. This route is not a seed-starting protocol.


[^rhs-shallot]: [RHS Advice Team — How to Grow Shallots](https://www.rhs.org.uk/vegetables/shallots/grow-your-own).
[^usu-shallot]: [Emmalee Rolfe and Dan Drost — Shallots in the Garden, USU, September 2022](https://extension.usu.edu/yardandgarden/research/shallots-in-the-garden).
