---
type: Procedure
title: Care for and investigate strawberry
description: Garden strawberries from nursery plants/runners; bearing-type branches, UK ground route,
  and Iowa annual containers.
status: draft
sources:
- id: umn-strawberry
  title: Growing strawberries in the home garden — Minnesota Extension
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-strawberries-in-the-home-garden
- id: isu-strawberry-container
  title: How to grow strawberries in containers — Iowa State University Extension
  resource: https://yardandgarden.extension.iastate.edu/how-to/how-grow-strawberries-containers
- id: rhs-strawberry
  title: How to grow strawberries — RHS Advice Team
  resource: https://www.rhs.org.uk/fruit/strawberries/grow-your-own
- id: rhs-strawberry-black-eye
  title: Strawberry black eye — RHS Advice Team
  resource: https://www.rhs.org.uk/problems/strawberry-black-eye
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/strawberry.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: ground-water
    kind: recommendation
    statement: For Minnesota ground beds, aim for the equivalent of 1 inch of rainwater per week; monitor
      rainfall and supplement with drip or a soaker hose when needed.
    applicability:
      conditions: Minnesota garden-strawberry context.
    evidence:
    - source_id: umn-strawberry
      relation: supports
      locator: Watering
    quantity:
      property: weekly_water_depth
      unit: in
      value: 1
      basis: Rain plus supplemental irrigation per week in Minnesota ground beds; not a bag dose.
  - id: moisture-feed
    kind: recommendation
    statement: Check containers regularly and water when the surface dries; use a labeled all-purpose
      soluble feed two or three times during the season, preferably after a fruit flush.
    applicability:
      conditions: Iowa container strawberries, grown as annuals.
    evidence:
    - source_id: isu-strawberry-container
      relation: supports
      locator: Care
  - id: annual-care
    kind: recommendation
    statement: In the annual container route, remove the first bloom flush on day-neutral/everbearing
      plants and remove excess runners; allow annual-container June-bearers to fruit in year one.
    applicability:
      conditions: Iowa container strawberries, grown as annuals.
    evidence:
    - source_id: isu-strawberry-container
      relation: supports
      locator: Care
  - id: ground-flowers
    kind: recommendation
    statement: In the UK ground route, remove first flowers from spring-planted perpetual strawberries;
      for summer-fruiting plants do so only if growth is weak.
    applicability:
      conditions: UK garden strawberries, not alpine strawberries.
    evidence:
    - source_id: rhs-strawberry
      relation: supports
      locator: Removing flowers
  - id: black-eye
    kind: recommendation
    statement: Black flower centers with white petals after frost fit strawberry black eye; affected flowers
      do not set fruit.
    applicability:
      conditions: Strawberry flowers exposed to frost.
    evidence:
    - source_id: rhs-strawberry-black-eye
      relation: supports
      locator: Symptoms
  - id: frost-cover
    kind: recommendation
    statement: Cover flowering plants when frost is forecast and uncover during the day for pollinator
      access.
    applicability:
      conditions: Strawberry flowers exposed to frost.
    evidence:
    - source_id: rhs-strawberry-black-eye
      relation: supports
      locator: Control
---

# Care for and investigate strawberry

Maintain the crop and investigate the named symptom.

Scope: Garden strawberries from nursery plants/runners; bearing-type branches, UK ground route, and Iowa annual containers.

## Steps and supported decisions

<a id="ground-water"></a>
For Minnesota ground beds, aim for the equivalent of 1 inch of rainwater per week; monitor rainfall and supplement with drip or a soaker hose when needed.[^umn-strawberry]

<a id="moisture-feed"></a>
Check containers regularly and water when the surface dries; use a labeled all-purpose soluble feed two or three times during the season, preferably after a fruit flush.[^isu-strawberry-container]

<a id="annual-care"></a>
In the annual container route, remove the first bloom flush on day-neutral/everbearing plants and remove excess runners; allow annual-container June-bearers to fruit in year one.[^isu-strawberry-container]

<a id="ground-flowers"></a>
In the UK ground route, remove first flowers from spring-planted perpetual strawberries; for summer-fruiting plants do so only if growth is weak.[^rhs-strawberry]

<a id="black-eye"></a>
Black flower centers with white petals after frost fit strawberry black eye; affected flowers do not set fruit.[^rhs-strawberry-black-eye]

<a id="frost-cover"></a>
Cover flowering plants when frost is forecast and uncover during the day for pollinator access.[^rhs-strawberry-black-eye]

## Follow-up and limits

The checking sequence below is an editorial application of the cited guidance; proposed observations are not field results.

If bloom fails after a cold night, inspect flower centers rather than concluding that bees were absent. Black centers with still-white petals fit the sourced frost sign. Protect remaining/new blooms on forecast frost nights and restore daytime pollinator access; observe later flowers and fruit set separately. See [winter planning](overwinter-strawberry.md) for dormant plants; bloom protection is a different task.

[Crop card and unresolved decisions](../crops/strawberry.md) · [Growing system](../systems/outdoor-grow-bags.md). [Shared evidence limits and source notes](../sources/next-crops-research.md).

[^umn-strawberry]: [Growing strawberries in the home garden — Minnesota Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-strawberries-in-the-home-garden).
[^isu-strawberry-container]: [How to grow strawberries in containers — Iowa State University Extension](https://yardandgarden.extension.iastate.edu/how-to/how-grow-strawberries-containers).
[^rhs-strawberry]: [How to grow strawberries — RHS Advice Team](https://www.rhs.org.uk/fruit/strawberries/grow-your-own).
[^rhs-strawberry-black-eye]: [Strawberry black eye — RHS Advice Team](https://www.rhs.org.uk/problems/strawberry-black-eye).
