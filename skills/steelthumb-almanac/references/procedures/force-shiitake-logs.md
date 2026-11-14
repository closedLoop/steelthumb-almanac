---
type: Procedure
title: Force shiitake logs to fruit
description: Induce a flush from colonized, forcing-suitable shiitake logs.
status: draft
sources:
- id: cornell-inoculate
  title: Cornell/UVM shiitake BMP (2013), Inoculating Logs
  resource: https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/3-inoculating-logs/
- id: cornell-force
  title: Cornell/UVM shiitake BMP (2013), Forcing Bolts
  resource: https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/5-forcing-bolts/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: strain
    kind: recommendation
    statement: Cold-weather shiitake strains do not respond reliably to forcing; select a forcing-suitable
      strain before planning scheduled soaks.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-inoculate
      relation: supports
      locator: Cold Weather strains
  - id: ready
    kind: recommendation
    statement: Force well-colonized logs; in the northeastern guide, average night temperatures should
      exceed 50°F before shocking.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-force
      relation: supports
      locator: Forcing Bolts; When to Start Shocking
    quantity:
      property: night_temperature_lower_boundary
      unit: degF
      value: 50
      basis: Average nighttime temperature must exceed this; not incubation target.
  - id: soak
    kind: recommendation
    statement: Cornell’s basic forcing method submerges logs in cold water for 24 hours, then leans them
      against a supported horizontal beam in an accessible A-frame.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-force
      relation: supports
      locator: How to Shock; Where to Shock
    quantity:
      property: forcing_soak_duration
      unit: hour
      value: 24
      basis: Baseline method; source also discusses shorter and condition-dependent soaks.
  - id: protect
    kind: recommendation
    statement: Protect developing pins from drying wind, cold and heavy rain; monitor covers for overheating
      and remove plastic when no longer needed.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-force
      relation: supports
      locator: Protect Mushrooms during Growth Phase; Rain Protection
  - id: rest
    kind: recommendation
    statement: After fruiting, allow logs to rest for 6–8 weeks before forcing again.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-force
      relation: supports
      locator: How Often to Shock Bolts
    quantity:
      property: post_fruiting_rest
      unit: week
      min: 6
      max: 8
      basis: Rest after fruiting; not time between individual pickings.
  relations:
  - predicate: applies_to
    target: /crops/shiitake.md
---

# Force shiitake logs to fruit


## Prerequisites

[Shiitake](../crops/shiitake.md) logs have completed [incubation](incubate-shiitake-logs.md). Confirm supplier strain suitability; cold-weather strains can be managed for natural fruiting instead. Have a shaded immersion tank with clean cold water, a way to handle fully wet logs, stable fruiting supports and weather protection in the [log yard](../systems/outdoor-mushroom-logs.md).

## Steps

<a id="strain"></a>
Cold-weather shiitake strains do not respond reliably to forcing; select a forcing-suitable strain before planning scheduled soaks.[^cornell-inoculate]

<a id="ready"></a>
Force well-colonized logs; in the northeastern guide, average night temperatures should exceed 50°F before shocking.[^cornell-force]

<a id="soak"></a>
Cornell’s basic forcing method submerges logs in cold water for 24 hours, then leans them against a supported horizontal beam in an accessible A-frame.[^cornell-force]

<a id="protect"></a>
Protect developing pins from drying wind, cold and heavy rain; monitor covers for overheating and remove plastic when no longer needed.[^cornell-force]

<a id="rest"></a>
After fruiting, allow logs to rest for 6–8 weeks before forcing again.[^cornell-force]

Record immersion and removal times and subsequent pinning. Check developing mushrooms for harvest stage rather than assuming a promised delivery date; follow [harvest](harvest-shiitake.md). Return resting logs to incubation care and record the end of each flush separately from soak time.

## If no flush develops

Distinguish absent pins from pins that appeared then dried. For absent pins, review colonization duration, strain, night temperatures and moisture history; do not immediately repeat forcing. For dried pins, examine wind/cover exposure and adjust protection while monitoring heat. Seek supplier assessment if the same batch fails after a suitable rest and corrected conditions. This decision loop is an editorial application of the source's readiness and protection criteria, not a diagnostic trial.


[^cornell-inoculate]: [Cornell/UVM shiitake BMP (2013), Inoculating Logs](https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/3-inoculating-logs/).
[^cornell-force]: [Cornell/UVM shiitake BMP (2013), Forcing Bolts](https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/5-forcing-bolts/).
