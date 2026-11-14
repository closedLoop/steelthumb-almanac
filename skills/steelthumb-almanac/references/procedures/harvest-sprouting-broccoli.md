---
type: Procedure
title: Harvest sprouting broccoli shoots
description: Repeated central and side-shoot cutting before bud opening.
status: draft
sources:
- id: rhs-sprouting
  title: RHS Advice Team — How to grow broccoli
  resource: https://www.rhs.org.uk/vegetables/broccoli/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cut
    kind: recommendation
    statement: Cut well-formed, unopened spears with about 10 cm of stem, taking the central spear first
      and side shoots later.
    applicability:
      conditions: RHS UK sprouting broccoli guidance; cultivar must determine summer versus overwintered
        route and exact spacing. Not calabrese, broccoli raab or microgreens.
    evidence:
    - source_id: rhs-sprouting
      relation: supports
      locator: Harvesting
    quantity:
      property: harvest_stem_length
      unit: cm
      value: 10
      basis: Approximate stem included with bud cluster, not whole plant height.
  - id: early
    kind: recommendation
    statement: Harvest prematurely forming bud clusters before their flowers open.
    applicability:
      conditions: RHS UK sprouting broccoli guidance; cultivar must determine summer versus overwintered
        route and exact spacing. Not calabrese, broccoli raab or microgreens.
    evidence:
    - source_id: rhs-sprouting
      relation: supports
      locator: Problem Solving
  relations:
  - predicate: applies_to
    target: /crops/sprouting-broccoli.md
---

# Harvest sprouting broccoli shoots

Use identified [sprouting broccoli](../crops/sprouting-broccoli.md) and a cutting tool. Examine bud closure, not just shoot colour. This task harvests shoots, not whole plants.

<a id="cut"></a>
Cut well-formed, unopened spears with about 10 cm of stem, taking the central spear first and side shoots later.[^rhs-sprouting]

<a id="early"></a>
Harvest prematurely forming bud clusters before their flowers open.[^rhs-sprouting]

Check regularly for further pickable shoots. Record the first cut, later cuts and any flowering; no fixed number of harvests or yield is guaranteed. The [establishment investigation](plant-sprouting-broccoli.md#investigate) separates normal shoot production from weather-related early flowering. Do not replace this sequence with a one-time large-head harvest. Food preparation, storage and seed saving require separate evidence.


[^rhs-sprouting]: [RHS Advice Team — How to grow broccoli](https://www.rhs.org.uk/vegetables/broccoli/grow-your-own).
