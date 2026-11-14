---
type: Procedure
title: Plan winter canola seed harvest
description: Direct-harvest readiness and collection planning with unresolved household processing.
status: draft
sources:
- id: osu-canola-harvest
  title: Josh Lofton — Determining Winter Canola Maturity for Harvest, PSS-2180, October 2017
  resource: https://extension.okstate.edu/fact-sheets/determining-winter-canola-maturity-for-harvest
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: moisture
    kind: recommendation
    statement: For direct harvest, OSU advises allowing winter canola seed to reach 8–10% moisture.
    applicability:
      conditions: Winter canola in Oklahoma and the Southern Great Plains; regional field guidance, not
        spring canola or all rapeseed. Direct combining, not swathing or final storage.
    evidence:
    - source_id: osu-canola-harvest
      relation: supports
      locator: Managing Harvest Activities — Direct harvest
    quantity:
      property: seed_moisture_at_direct_harvest
      unit: '%'
      min: 8
      max: 10
      basis: Source seed-moisture percentage; measurement basis and instrument calibration must be confirmed.
  - id: shatter
    kind: recommendation
    statement: Use a sharp sickle and inspect behind a test cut for seed losses.
    applicability:
      conditions: Winter canola in Oklahoma and the Southern Great Plains; regional field guidance, not
        spring canola or all rapeseed. Machinery guidance; hand-scale adaptation is separately labeled.
    evidence:
    - source_id: osu-canola-harvest
      relation: supports
      locator: Direct harvest
  - id: swath-check
    kind: descriptive
    statement: Swathing assessment examines seed colour on the main stem and checks side branches for
      translucent immature seeds.
    applicability:
      conditions: Winter canola in Oklahoma and the Southern Great Plains; regional field guidance, not
        spring canola or all rapeseed. Observation only; no numeric swathing threshold adopted.
    evidence:
    - source_id: osu-canola-harvest
      relation: supports
      locator: Swathing
  relations:
  - predicate: applies_to
    target: /crops/oilseed-rape.md
---

# Plan winter canola seed harvest

Decide the harvest method before maturity. The numerical setting below belongs to direct combining; it must not be used as a swathing trigger. Obtain a seed-moisture instrument and sampling/calibration instructions applicable to canola. Visual plant colour alone does not supply a moisture reading.

<a id="moisture"></a>
For direct harvest, OSU advises allowing winter canola seed to reach 8–10% moisture.[^osu-canola-harvest]

<a id="shatter"></a>
Use a sharp sickle and inspect behind a test cut for seed losses.[^osu-canola-harvest]

<a id="swath-check"></a>
Swathing assessment examines seed colour on the main stem and checks side branches for translucent immature seeds.[^osu-canola-harvest]

Editorial hand-scale collection proposal after maturity is established: use sharp shears to cut seed-bearing stems over a clean, closely woven or solid collection surface, retaining loose seeds and labeling the lot. Inspect a small test collection for losses before cutting the rest. This adapts cutting and loss inspection from field machinery; it has not been validated as a complete household harvest method.

Arrange threshing, seed/chaff separation, measured drying and storage before collecting a large lot. No drying duration, screen aperture, final storage moisture or oil shelf life is established here. The direct-harvest moisture setting is not a claim that the seed can be sealed for storage or pressed into ready-to-eat oil.

Swathing needs its own maturity decision and drying arrangement. The source's figure caption describes pod colour, whereas its main instructions assess seed colour; those denominators must not be silently interchanged. This page therefore retains the observation but withholds a numerical swathing trigger pending clarification.

If maturity is patchy, record main-stem and branch seed condition separately. Investigate prematurely declining plants using the [care checks](care-for-winter-canola.md). Household food-grade pressing, filtration, finished-oil quality and meal use require separate research. [Crop hub](../crops/oilseed-rape.md).


[^osu-canola-harvest]: [Josh Lofton — Determining Winter Canola Maturity for Harvest, PSS-2180, October 2017](https://extension.okstate.edu/fact-sheets/determining-winter-canola-maturity-for-harvest).
