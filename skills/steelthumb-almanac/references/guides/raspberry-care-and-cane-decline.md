---
type: Guide
title: Raspberry care and cane-decline checks
description: Container moisture/feed decisions and a first distinction for dying canes.
status: draft
sources:
- id: rhs-raspberry
  title: RHS — How to grow raspberries
  resource: https://www.rhs.org.uk/fruit/raspberries/grow-your-own
- id: umn-raspberry
  title: UMN Extension — Growing raspberries in the home garden (reviewed 2026)
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-raspberries-in-the-home-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pot-moisture
    kind: recommendation
    statement: Keep container compost consistently moist during the growing season.
    applicability:
      conditions: UK outdoor compact-container route, with drainage maintained.
    evidence:
    - source_id: rhs-raspberry
      relation: supports
      locator: Watering
  - id: pot-feed
    kind: recommendation
    statement: Feed container raspberries monthly during active growth with an organic general-purpose
      liquid fertilizer.
    applicability:
      conditions: Use the chosen product label for dose; no formulation rate supplied.
    evidence:
    - source_id: rhs-raspberry
      relation: supports
      locator: Feeding
    quantity:
      property: feeding_frequency
      unit: application/month
      value: 1
      basis: RHS active-growing-season container cadence.
  - id: cane-check
    kind: recommendation
    statement: Check whether declining leaves are on spent floricanes or current primocanes before interpreting
      cane death as disease.
    applicability:
      conditions: Post-fruiting floricane decline can be normal; replacement-cane decline needs investigation.
    evidence:
    - source_id: umn-raspberry
      relation: supports
      locator: Diseases and other challenges
---

# Raspberry care and cane-decline checks

<a id="pot-moisture"></a>
Keep container compost consistently moist during the growing season.[^rhs-raspberry]

<a id="pot-feed"></a>
Feed container raspberries monthly during active growth with an organic general-purpose liquid fertilizer.[^rhs-raspberry]

<a id="cane-check"></a>
Check whether declining leaves are on spent floricanes or current primocanes before interpreting cane death as disease.[^umn-raspberry]

Use with [raspberry](../crops/raspberry.md) and [container planting](../procedures/plant-compact-raspberry-container.md). Editorial care loop: inspect compost below the surface and drainage before watering; check more often when heat or wind increases drying. Record watering and the actual fertilizer/product rate, rather than inventing a universal dose. Persistently wet medium or wilt in wet soil requires investigation rather than automatic extra water.

For cane decline, label the cane's age and previous crop first. Normal spent-cane removal follows the [pruning task](../procedures/prune-red-yellow-raspberries.md). New-cane decline, lesions, distortion or root/crown discoloration needs diagnosis. Record whether the problem affects only fruited canes, whole plants or scattered tips, and compare soil moisture and recent cold before selecting a response. Inspect subsequent replacement growth after any correction. This is a triage path, not a complete disease key.

Ground watering and feeding differ across regional sources and are not converted into this pot recipe. Winter protection, repotting and cultivar-specific thinning remain unresolved; nursery/local container guidance is the next evidence needed. [Source notes](../sources/raspberry-research.md). No efficacy or garden outcome is claimed.


[^rhs-raspberry]: [RHS — How to grow raspberries](https://www.rhs.org.uk/fruit/raspberries/grow-your-own).
[^umn-raspberry]: [UMN Extension — Growing raspberries in the home garden (reviewed 2026)](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-raspberries-in-the-home-garden).

For soil-grown rows, use the separate [ground water/nutrient decisions](raspberry-ground-water-and-nutrients.md); the pot cadence above does not apply automatically.
