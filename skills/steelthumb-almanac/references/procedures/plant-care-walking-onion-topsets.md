---
type: Procedure
title: Plant and care for walking-onion top-sets
description: A partial northern ground route with explicit planting-depth uncertainty.
status: draft
sources:
- id: wisconsin-walking
  title: Susan Mahr — Egyptian Walking Onions, University of Wisconsin–Madison
  resource: https://hort.extension.wisc.edu/articles/egyptian-walking-onions/
- id: iowa-walking
  title: Cynthia Haynes — The Other Onions, Iowa State University, reviewed July 2024
  resource: https://yardandgarden.extension.iastate.edu/how-to/other-onions
- id: grower-walking-plant
  title: The Egyptian Walking Onion — Planting Guide
  resource: https://www.egyptianwalkingonion.com/planting.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose a sunny place where the walking-onion planting can remain long term.
    applicability:
      conditions: Wisconsin perennial-bed guidance.
    evidence:
    - source_id: wisconsin-walking
      relation: supports
      locator: Plant in full sun paragraph
  - id: season
    kind: recommendation
    statement: Iowa State recommends fall planting for bulbils and early-spring planting for underground
      bulbs.
    applicability:
      conditions: Iowa seasonal branches; starting materials are not interchangeable.
    evidence:
    - source_id: iowa-walking
      relation: supports
      locator: Egyptian Onions
  - id: layout
    kind: recommendation
    statement: Separate bulbils and plant no more than 1 inch deep, 4–5 inches apart.
    applicability:
      conditions: Wisconsin individual-bulbil branch; source does not define depth reference point.
    evidence:
    - source_id: wisconsin-walking
      relation: supports
      locator: Propagation paragraph
    quantity:
      property: maximum_planting_depth
      unit: in
      value: 1
      basis: Source upper limit; bulbils 4–5 inches apart, no specified row width.
  - id: water
    kind: recommendation
    statement: Use loose, drained soil and water during dry periods without keeping the planting waterlogged.
    applicability:
      conditions: Grower care guidance combined with the extension layout, not a controlled trial.
    evidence:
    - source_id: grower-walking-plant
      relation: supports
      locator: Planting Depth and Soil; Water
  - id: first-year
    kind: descriptive
    statement: The grower reports that most first-year plants establish roots and leaves without producing
      top-sets.
    applicability:
      conditions: Reported expectation, with occasional first-year top-setting; no universal maturity
        date.
    evidence:
    - source_id: grower-walking-plant
      relation: supports
      locator: Best Time to Plant — seasonal paragraphs
  - id: division
    kind: recommendation
    statement: Established clumps can be divided in spring.
    applicability:
      conditions: Wisconsin guidance; a complete division-size and replanting protocol is not supplied.
    evidence:
    - source_id: wisconsin-walking
      relation: supports
      locator: Propagation paragraph
  relations:
  - predicate: applies_to
    target: /crops/walking-onion.md
---

# Plant and care for walking-onion top-sets

Gather labeled [walking-onion](../crops/walking-onion.md) top-sets, measuring tools and water. Choose a permanent bed where spread can be observed. Confirm local season and stock-specific planting-depth interpretation with the supplier: Wisconsin gives a maximum depth but not its measurement reference. Nutrition should be resolved from local soil guidance; no fertilizer dose is established here.

<a id="site"></a>
Choose a sunny place where the walking-onion planting can remain long term.[^wisconsin-walking]

<a id="season"></a>
Iowa State recommends fall planting for bulbils and early-spring planting for underground bulbs.[^iowa-walking]

<a id="layout"></a>
Separate bulbils and plant no more than 1 inch deep, 4–5 inches apart.[^wisconsin-walking]

<a id="water"></a>
Use loose, drained soil and water during dry periods without keeping the planting waterlogged.[^grower-walking-plant]

<a id="first-year"></a>
The grower reports that most first-year plants establish roots and leaves without producing top-sets.[^grower-walking-plant]

<a id="division"></a>
Established clumps can be divided in spring.[^wisconsin-walking]

Editorial sequence: mark individual positions, place and cover bulbils using the confirmed depth interpretation, label date and stock, then inspect emergence and soil moisture. Allocate access around the patch as a garden-layout decision; a commercial row spacing is not inferred. Keep weeds small and track where new plants establish. Select in advance whether to retain top-sets for propagation or collect them at [harvest](harvest-walking-onions.md).

## Investigate and follow up

For absent top-sets, distinguish a recently established plant with living leaves from one declining or rotting. Record age before treating first-year nonproduction as a problem. For decline, inspect soil wetness and drainage and seek local diagnosis rather than assuming lack of fertilizer. For unwanted new plants, inspect fallen top-sets and use the collection step in the harvest procedure. Record retained clumps and later regrowth separately.

The grower's deeper, wider planting instructions remain an alternative in [source notes](../sources/walking-onion-research.md), not averaged with Wisconsin. Containers, long-term renewal, regional dormancy and complete diagnostic guidance remain open.


[^wisconsin-walking]: [Susan Mahr — Egyptian Walking Onions, University of Wisconsin–Madison](https://hort.extension.wisc.edu/articles/egyptian-walking-onions/).
[^iowa-walking]: [Cynthia Haynes — The Other Onions, Iowa State University, reviewed July 2024](https://yardandgarden.extension.iastate.edu/how-to/other-onions).
[^grower-walking-plant]: [The Egyptian Walking Onion — Planting Guide](https://www.egyptianwalkingonion.com/planting.html).
