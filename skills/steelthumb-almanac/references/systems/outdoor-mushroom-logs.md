---
type: GrowingSystem
title: Outdoor mushroom logs
description: A shaded laying yard for incubating and fruiting inoculated hardwood logs.
status: draft
sources:
- id: cornell-incubate
  title: Cornell/UVM shiitake BMP (2013), Spawn Run & Incubation
  resource: https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/4-spawn-run-incubation/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: shade
    kind: recommendation
    statement: Provide 75–100% shade throughout the year, including the leafless season.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-incubate
      relation: supports
      locator: Creating a Laying Yard — Year-round shade
    quantity:
      property: year_round_shade
      unit: '%'
      min: 75
      max: 100
      basis: Laying-yard shade; not relative humidity.
  - id: water
    kind: recommendation
    statement: Choose a sheltered laying yard with convenient access to clean, cold water and room to
      move logs.
    applicability:
      conditions: Outdoor shiitake hardwood-log cultivation; Cornell/UVM northeastern United States guidance,
        not every strain or climate.
    evidence:
    - source_id: cornell-incubate
      relation: supports
      locator: Access and Relative Location; Proximity to Water and Water Source
---

# Outdoor mushroom logs

<a id="shade"></a>
Provide 75–100% shade throughout the year, including the leafless season.[^cornell-incubate]

<a id="water"></a>
Choose a sheltered laying yard with convenient access to clean, cold water and room to move logs.[^cornell-incubate]

## Initial supported crop

[Shiitake](../crops/shiitake.md) owns the present route: [inoculate](../procedures/inoculate-shiitake-logs.md), [incubate](../procedures/incubate-shiitake-logs.md), [force](../procedures/force-shiitake-logs.md), [harvest](../procedures/harvest-shiitake.md). Other mushroom species do not inherit these wood or timing settings.

Plan separate stable spaces for drilling/waxing, raised incubation stacks, immersion and accessible fruiting supports. Size them to the logs actually handled; no structural load rating or universal log density is established here. Wood is the colonized substrate; this arrangement has no inherited hydroponic fertilizer recipe.

Editorial setup record: tree identity, felling date and storage, spawn supplier/strain/batch, inoculation date, shade through the seasons, water source, stack and tank capacity, weather, soaking history and observed fruiting. Site-specific water quality and scale-up engineering need their own assessment. [Evidence scope](../sources/shiitake-research.md).


[^cornell-incubate]: [Cornell/UVM shiitake BMP (2013), Spawn Run & Incubation](https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/4-spawn-run-incubation/).
