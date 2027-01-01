---
type: Procedure
title: Harvest and renew container horseradish
description: UK partial-root harvest with a separate Minnesota quality warning.
status: draft
sources:
- id: rhs-horseradish
  title: RHS Advice Team — How to Grow Horseradish
  resource: https://www.rhs.org.uk/herbs/horseradish/grow-your-own
- id: umn-horseradish
  title: University of Minnesota Extension — Growing horseradish in home gardens, reviewed 2024
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-horseradish
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: In the RHS route, begin with a light harvest in the second autumn.
    applicability:
      conditions: Young container plants; not a universal maturity interval.
    evidence:
    - source_id: rhs-horseradish
      relation: supports
      locator: Harvesting
    quantity:
      property: first_light_harvest_year
      unit: year
      value: 2
      basis: Second autumn in the RHS young-plant route.
  - id: lift
    kind: recommendation
    statement: Tip out the container, take at most half the taproots, and replant the remainder in fresh
      peat-free potting compost.
    applicability:
      conditions: Repeat-harvest container clump; preserve living planting material.
    evidence:
    - source_id: rhs-horseradish
      relation: supports
      locator: Harvesting
    quantity:
      property: maximum_harvest_fraction
      unit: fraction
      value: 0.5
      basis: Upper limit of roots removed from the container clump; not measured biomass yield.
  - id: annual-ground
    kind: descriptive
    statement: Minnesota Extension describes fall harvest before soil freezes, or spring lifting as new
      growth begins when suitable winter storage is unavailable.
    applicability:
      conditions: Minnesota ground-grown route; not imported as the first-harvest rule for RHS pots.
    evidence:
    - source_id: umn-horseradish
      relation: supports
      locator: Harvesting
  - id: woody
    kind: descriptive
    statement: Minnesota Extension warns that roots retained for two growing seasons become stringy and
      woody.
    applicability:
      conditions: Ground-grown root-quality warning; differing management from the RHS perennial pot route.
    evidence:
    - source_id: umn-horseradish
      relation: supports
      locator: Harvesting, final paragraph
    quantity:
      property: retained_root_duration
      unit: growing season
      value: 2
      basis: Two seasons in the Minnesota warning, not a pot harvest schedule.
  relations:
  - predicate: applies_to
    target: /crops/horseradish.md
---

# Harvest and renew container horseradish

For labeled [horseradish](../crops/horseradish.md), retain planting dates and previous harvest records. Prepare a collection surface, a clean cutting tool and fresh compost. The primary procedure is the RHS UK container route.

<a id="season"></a>
In the RHS route, begin with a light harvest in the second autumn.[^rhs-horseradish]

<a id="lift"></a>
Tip out the container, take at most half the taproots, and replant the remainder in fresh peat-free potting compost.[^rhs-horseradish]

<a id="annual-ground"></a>
Minnesota Extension describes fall harvest before soil freezes, or spring lifting as new growth begins when suitable winter storage is unavailable.[^umn-horseradish]

<a id="woody"></a>
Minnesota Extension warns that roots retained for two growing seasons become stringy and woody.[^umn-horseradish]

Editorial sequence: support the clump as it leaves the pot, expose enough roots to inspect them, separate the harvest portion and retain a living clump for replanting. Refill with fresh medium and resume [container care](grow-horseradish-containers-uk.md). Record the amount removed, texture and subsequent regrowth separately. Do not infer that an arbitrary root fragment is adequate to renew the clump.

The Minnesota observations are retained to make an evidence tension visible: its annually managed ground crop is not identical to the RHS repeat-harvest pot. Neither source demonstrates that every second-autumn pot root has acceptable texture. Inspect samples and seek cultivar/system-specific evidence if repeated harvests are woody. Source comparison does not settle the optimal renewal interval.

This procedure ends at root harvest and replanting. A [refrigerated sauce recipe](prepare-refrigerated-horseradish-sauce.md) is now linked separately. Food-use shelf life and saved-cutting winter storage remain unresolved; the recipe is not a canning process. [Evidence scope](../sources/horseradish-research.md).


[^rhs-horseradish]: [RHS Advice Team — How to Grow Horseradish](https://www.rhs.org.uk/herbs/horseradish/grow-your-own).
[^umn-horseradish]: [University of Minnesota Extension — Growing horseradish in home gardens, reviewed 2024](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-horseradish).
