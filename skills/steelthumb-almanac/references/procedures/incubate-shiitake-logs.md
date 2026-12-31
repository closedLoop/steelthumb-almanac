---
type: Procedure
title: Incubate shiitake logs
description: Maintain shaded logs while shiitake colonizes the wood.
status: draft
sources:
- id: cornell-incubate
  title: Cornell/UVM shiitake BMP (2013), Spawn Run & Incubation
  resource: https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/4-spawn-run-incubation/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stack
    kind: recommendation
    statement: Build balanced crib stacks on a raised base, crossing successive layers and leaving 1–2
      inches between logs for air circulation.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-incubate
      relation: supports
      locator: Stacking the Logs during the Incubation Period
    quantity:
      property: within_layer_log_gap
      unit: in
      min: 1
      max: 2
      basis: Crib-stack aeration; not hole spacing.
  - id: duration
    kind: recommendation
    statement: Cornell describes an 8–18 month spawn run; colonization time varies and does not guarantee
      readiness on a calendar date.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-incubate
      relation: supports
      locator: Incubation Period
    quantity:
      property: incubation_duration
      unit: month
      min: 8
      max: 18
      basis: Regional guidance range, not maturity guarantee.
  - id: moisture
    kind: recommendation
    statement: Judge maintenance watering from weather, wood species, log age and yard exposure; forestry
      moisture meters are not reliable for this purpose.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-incubate
      relation: supports
      locator: Moisture Maintenance
  - id: maintenance
    kind: recommendation
    statement: For maintenance soaking, the guide reports expert advice to limit immersion to two hours;
      watch afterward because soaking can trigger fruiting.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-incubate
      relation: supports
      locator: Moisture Maintenance; Steve Sierigk maintenance-soaking opinion
    quantity:
      property: maintenance_soak_maximum
      unit: hour
      value: 2
      basis: Grower guidance; not a forcing soak or universal schedule.
  relations:
  - predicate: applies_to
    target: /crops/shiitake.md
---

# Incubate shiitake logs


## Starting point

Use [inoculated shiitake logs](inoculate-shiitake-logs.md), a prepared [laying yard](../systems/outdoor-mushroom-logs.md), water access and durable batch labels. The crop is [shiitake](../crops/shiitake.md).

## Steps and decisions

<a id="stack"></a>
Build balanced crib stacks on a raised base, crossing successive layers and leaving 1–2 inches between logs for air circulation.[^cornell-incubate]

<a id="duration"></a>
Cornell describes an 8–18 month spawn run; colonization time varies and does not guarantee readiness on a calendar date.[^cornell-incubate]

<a id="moisture"></a>
Judge maintenance watering from weather, wood species, log age and yard exposure; forestry moisture meters are not reliable for this purpose.[^cornell-incubate]

<a id="maintenance"></a>
For maintenance soaking, the guide reports expert advice to limit immersion to two hours; watch afterward because soaking can trigger fruiting.[^cornell-incubate]

For a measured trend, use [reference-log weighing](track-shiitake-log-weight.md), an Alabama alternative with a separate baseline-reset soak. It does not replace wet-basis moisture measurement or the attributed short-soak branch above.

Editorial monitoring loop: check exposure and recent dry weather, inspect bark/seals and fruiting bodies, record any watering, then compare the same logs on the next check. Maintain shade through winter leaf loss. A repeated whole-yard soaking calendar has not been established; short maintenance immersion and deliberate forcing are different tasks.

White growth alone is not a species identification. Unexpected growth needs qualified identification before a treatment decision; no peroxide or pesticide recipe is supplied. Keep observations of color/growth separate from a diagnosis. The source includes conflicting moisture-management practices, discussed in [source notes](../sources/shiitake-research.md).

Proceed to [fruiting](force-shiitake-logs.md) only after assessing colonization and strain; harvest any natural flush through the [identity and picking procedure](harvest-shiitake.md). Failed fruiting alone does not prove dead spawn. Review age, exposure, moisture history and supplier strain requirements before discarding logs.


[^cornell-incubate]: [Cornell/UVM shiitake BMP (2013), Spawn Run & Incubation](https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/4-spawn-run-incubation/).
