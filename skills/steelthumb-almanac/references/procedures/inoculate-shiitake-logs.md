---
type: Procedure
title: Inoculate shiitake logs
description: Select fresh logs and introduce purchased shiitake sawdust spawn.
status: draft
sources:
- id: cornell-logs
  title: Cornell/UVM shiitake BMP (2013), Acquiring Logs & Bolts
  resource: https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/2-acquiring-logs-bolts/
- id: cornell-inoculate
  title: Cornell/UVM shiitake BMP (2013), Inoculating Logs
  resource: https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/3-inoculating-logs/
- id: pnw-inoculate
  title: Pacific Northwest Forest-Cultivated Mushroom Growers Network — Inoculation
  resource: https://www.pnwforestmushroomgrowers.net/inoculation
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: wood
    kind: recommendation
    statement: Use recently cut wood from healthy living trees with intact bark; old firewood is unsuitable.
      Oak is an established northeastern substrate.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-logs
      relation: supports
      locator: Tree Section within a Forest; Importance of Intact Bark; species discussion
  - id: size
    kind: recommendation
    statement: Typical bolts are 4–6 inches in diameter and 3–4 feet long; choose dimensions you can safely
      handle.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-logs
      relation: supports
      locator: Ideal Bolt Size
    quantity:
      property: bolt_diameter
      unit: in
      min: 4
      max: 6
      basis: Typical logs; length 3–4 ft retained in statement.
  - id: timing
    kind: recommendation
    statement: Inoculate promptly after felling; Cornell allows immediate inoculation and advises no more
      than three weeks, with a separate winter-storage exception.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-inoculate
      relation: supports
      locator: When to Inoculate
    quantity:
      property: maximum_delay
      unit: week
      value: 3
      basis: Non-winter-storage route; not a required curing period.
  - id: holes
    kind: recommendation
    statement: 'For the Cornell sawdust tool, drill holes 7/16 inch wide and 1.25 inches deep: start 1
      inch from the end, space holes 3 inches along rows and rows 3–4 inches apart, staggering adjacent
      rows.'
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-inoculate
      relation: supports
      locator: 'Step 1: Drill Holes in Bolt'
    quantity:
      property: hole_diameter
      unit: in
      value: 0.4375
      basis: Sawdust inoculator compatibility required; remaining geometry in statement.
  - id: pack
    kind: recommendation
    statement: Use a sawdust inoculator to pack spawn firmly into each hole, about 1/8 inch below the
      surface; minimize direct handling.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-inoculate
      relation: supports
      locator: 'Step 2: Inoculate Holes with Spawn'
    quantity:
      property: spawn_recess
      unit: in
      value: 0.125
      basis: Below log surface, sawdust method.
  - id: wax
    kind: recommendation
    statement: Seal every inoculation hole with food-grade wax.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-inoculate
      relation: supports
      locator: 'Step 3: Waxing the Bolt'
  - id: wax-heat
    kind: recommendation
    statement: The PNW network suggests about 200°F for food-grade cheese wax, with controlled electric
      heat and a secured vessel; wax near 250°F may smoke.
    applicability:
      conditions: PNW cheese-wax handling guidance; wax product instructions remain necessary.
    evidence:
    - source_id: pnw-inoculate
      relation: supports
      locator: Waxing
    quantity:
      property: suggested_wax_temperature
      unit: degF
      value: 200
      basis: Approximate PNW default; not a universal melting point.
  - id: seal-check
    kind: recommendation
    statement: Wax dry bark with the hole facing upward; inspect for missed holes or gaps in the seal.
    applicability:
      conditions: Sawdust-spawn wax sealing.
    evidence:
    - source_id: pnw-inoculate
      relation: supports
      locator: Plugging spawn; Waxing
  relations:
  - predicate: applies_to
    target: /crops/shiitake.md
---

# Inoculate shiitake logs


## Purpose and prerequisites

Establish [shiitake](../crops/shiitake.md) in an [outdoor log yard](../systems/outdoor-mushroom-logs.md). Obtain labeled, viable sawdust spawn appropriate to your wood and season; retain supplier storage/use instructions. This procedure starts with obtained logs, not tree felling. Have a stable log support, ordinary drill with depth stop, matching sawdust inoculator, food-grade cheese wax, controlled electric heater, thermometer and suitable applicator. Follow tool and wax-product instructions; if they conflict with the generic setup, resolve compatibility before starting.

## Steps

<a id="wood"></a>
Use recently cut wood from healthy living trees with intact bark; old firewood is unsuitable. Oak is an established northeastern substrate.[^cornell-logs]

<a id="size"></a>
Typical bolts are 4–6 inches in diameter and 3–4 feet long; choose dimensions you can safely handle.[^cornell-logs]

<a id="timing"></a>
Inoculate promptly after felling; Cornell allows immediate inoculation and advises no more than three weeks, with a separate winter-storage exception.[^cornell-inoculate]

<a id="holes"></a>
For the Cornell sawdust tool, drill holes 7/16 inch wide and 1.25 inches deep: start 1 inch from the end, space holes 3 inches along rows and rows 3–4 inches apart, staggering adjacent rows.[^cornell-inoculate]

<a id="pack"></a>
Use a sawdust inoculator to pack spawn firmly into each hole, about 1/8 inch below the surface; minimize direct handling.[^cornell-inoculate]

<a id="wax"></a>
Seal every inoculation hole with food-grade wax.[^cornell-inoculate]

<a id="wax-heat"></a>
The PNW network suggests about 200°F for food-grade cheese wax, with controlled electric heat and a secured vessel; wax near 250°F may smoke.[^pnw-inoculate]

<a id="seal-check"></a>
Wax dry bark with the hole facing upward; inspect for missed holes or gaps in the seal.[^pnw-inoculate]

Apply the claims above in order: select/label logs, drill, pack, seal and inspect. The PNW wax method is an explicit adaptation to Cornell's establishment pattern, not a tested combined protocol. Cornell's instruction to heat until lightly smoking is not adopted; see the [temperature disagreement](../sources/shiitake-research.md). Do not substitute plug-hole dimensions or PNW spacing partway through a log.

## Follow-up and failure check

Record wood, strain, dates, geometry and wax product; move sealed logs into [incubation](incubate-shiitake-logs.md). If seals detach, distinguish wet bark, missed holes and wax/tool temperature before repeating application under the product's directions. Reinspect adhesion after cooling. No fixed yield or faster-colonization claim is made for this adaptation.


[^cornell-logs]: [Cornell/UVM shiitake BMP (2013), Acquiring Logs & Bolts](https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/2-acquiring-logs-bolts/).
[^cornell-inoculate]: [Cornell/UVM shiitake BMP (2013), Inoculating Logs](https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/3-inoculating-logs/).
[^pnw-inoculate]: [Pacific Northwest Forest-Cultivated Mushroom Growers Network — Inoculation](https://www.pnwforestmushroomgrowers.net/inoculation).
