---
type: Procedure
title: Boil plain grain amaranth
description: Volume-based water ratio, covered cooking and resting, with a separate
  leftovers cooling task.
status: draft
sources:
- id: arizona-amaranth-cooking2017
  title: 'Sheila Cortazar Moya, Michael Ottman, Amanda McDaniels, Andrea Cereceres
    Aragón and Nobuko Hongu — Ancient Rediscovering Food: Grain Amaranth, AZ1735,
    April 2017'
  resource: https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1735-2017.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rinse
    kind: recommendation
    statement: Rinse the raw grain with clean cold water.
    applicability:
      conditions: Plain edible raw grain amaranth prepared in a household pot; Arizona
        Extension general grain directions, no named cultivar or high-altitude calibration.
    evidence:
    - source_id: arizona-amaranth-cooking2017
      relation: supports
      locator: PDF p. 3, Boiled, step 1
  - id: water-ratio
    kind: recommendation
    statement: Use three volumes of water per volume of raw grain.
    applicability:
      conditions: Plain edible raw grain amaranth prepared in a household pot; Arizona
        Extension general grain directions, no named cultivar or high-altitude calibration.
    evidence:
    - source_id: arizona-amaranth-cooking2017
      relation: supports
      locator: 'PDF p. 3, Boiled, step 2: 1.5 cups water to 0.5 cup grain'
    quantity:
      property: water_to_raw_grain_volume_ratio
      unit: ratio
      value: 3
      basis: Arithmetic reduction of the source cup volumes; not a mass ratio.
  - id: boil-cover
    kind: recommendation
    statement: Bring to a boil, then lower the heat and keep the pot covered.
    applicability:
      conditions: Plain edible raw grain amaranth prepared in a household pot; Arizona
        Extension general grain directions, no named cultivar or high-altitude calibration.
    evidence:
    - source_id: arizona-amaranth-cooking2017
      relation: supports
      locator: PDF p. 3, Boiled, step 3
  - id: low-heat
    kind: recommendation
    statement: Cook on low heat for about 20 minutes.
    applicability:
      conditions: Plain edible raw grain amaranth prepared in a household pot; Arizona
        Extension general grain directions, no named cultivar or high-altitude calibration.
    evidence:
    - source_id: arizona-amaranth-cooking2017
      relation: supports
      locator: PDF p. 3, Boiled, step 4
    quantity:
      property: low_heat_cooking_duration
      unit: min
      value: 20
      basis: Approximate duration after boiling and reducing heat.
  - id: rest
    kind: recommendation
    statement: Switch off the heat; rest covered for 5 minutes, then fluff with a
      fork.
    applicability:
      conditions: Plain edible raw grain amaranth prepared in a household pot; Arizona
        Extension general grain directions, no named cultivar or high-altitude calibration.
    evidence:
    - source_id: arizona-amaranth-cooking2017
      relation: supports
      locator: PDF p. 3, Boiled, step 4
    quantity:
      property: covered_off_heat_rest
      unit: min
      value: 5
      basis: After low-heat cooking, before opening and fluffing.
  relations:
  - predicate: applies_to
    target: /crops/grain-amaranth.md
---

# Boil plain grain amaranth

Start with clean, edible raw [grain amaranth](../crops/grain-amaranth.md), a lidded pot with room for expansion, matching volume measures, a timer and a fork. A fine strainer that retains the small seeds is an editorial equipment choice. These directions are for food grain; they do not identify wild plants, make treated planting seed edible or complete drying/storage of a home harvest.

## Measure and cook

<a id="rinse"></a>
Rinse the raw grain with clean cold water.[^arizona-amaranth-cooking2017]

<a id="water-ratio"></a>
Use three volumes of water per volume of raw grain.[^arizona-amaranth-cooking2017]

For the source’s small batch, measure half a cup of grain and one and a half cups of water using the same cup. No gram conversion is inferred. Follow a package’s material-specific directions if they differ; record the difference rather than combining incompatible recipes.

<a id="boil-cover"></a>
Bring to a boil, then lower the heat and keep the pot covered.[^arizona-amaranth-cooking2017]

<a id="low-heat"></a>
Cook on low heat for about 20 minutes.[^arizona-amaranth-cooking2017]

<a id="rest"></a>
Switch off the heat; rest covered for 5 minutes, then fluff with a fork.[^arizona-amaranth-cooking2017]

Let excess surface moisture dissipate while fluffing, then serve promptly.[^arizona-amaranth-cooking2017] This is a cooking method, not a demonstrated universal time-to-safe-temperature endpoint or a quantified finished yield.

Editorial checks: keep the pot attended. If it boils over or scorches, adjust or stop the heating safely rather than following the clock regardless of conditions. At the end, inspect texture; an unexpectedly hard or otherwise abnormal batch calls for checking the measured ratio, heat history and grain/package directions. The source does not specify corrective water increments or high-altitude timing, so none is invented. Record changes for a later attempt rather than claiming the printed time fits every pot.

## Serve or cool

Serve now, or follow [prompt cooling of cooked leftovers](cool-cooked-food-leftovers.md). This supplies cooling boundaries, not a raw-grain storage method or a shelf-life extension by reheating. See [source notes](../sources/grain-amaranth-cooking-research.md) for scope and the distinct [popping method](pop-grain-amaranth.md).


[^arizona-amaranth-cooking2017]: [Sheila Cortazar Moya, Michael Ottman, Amanda McDaniels, Andrea Cereceres Aragón and Nobuko Hongu — Ancient Rediscovering Food: Grain Amaranth, AZ1735, April 2017](https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1735-2017.pdf).
