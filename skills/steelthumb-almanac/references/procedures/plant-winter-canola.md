---
type: Procedure
title: Plant winter canola in a prepared seedbed
description: Regional establishment settings with explicit local timing and garden-layout inputs.
status: draft
sources:
- id: osu-canola-manage
  title: Lofton, Arnall and Bushong — Managing Winter Canola in Oklahoma, PSS-2130, March 2017
  resource: https://extension.okstate.edu/fact-sheets/managing-winter-canola-in-oklahoma
- id: osu-canola-plant
  title: Boyles, Peeper and Medlin — Winter Canola Planting Guide for the Southern Great Plains, PSS-2131,
    March 2017
  resource: https://extension.okstate.edu/fact-sheets/winter-canola-planting-guide-for-the-southern-great-plains
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: recommendation
    statement: Choose winter canola with demonstrated winter survival in the intended region.
    applicability:
      conditions: Winter canola in Oklahoma and the Southern Great Plains; regional field guidance, not
        spring canola or all rapeseed.
    evidence:
    - source_id: osu-canola-manage
      relation: supports
      locator: Variety Selection
  - id: seedbed
    kind: recommendation
    statement: Use well-drained soil and a firm, level, moist seedbed; avoid sites with standing water.
    applicability:
      conditions: Winter canola in Oklahoma and the Southern Great Plains; regional field guidance, not
        spring canola or all rapeseed.
    evidence:
    - source_id: osu-canola-plant
      relation: supports
      locator: Field Selection and Rotation; Seedbed Preparation
  - id: depth
    kind: recommendation
    statement: Place seed 0.5–1 inch deep where soil moisture is adequate.
    applicability:
      conditions: Winter canola in Oklahoma and the Southern Great Plains; regional field guidance, not
        spring canola or all rapeseed. Prepared seedbed branch.
    evidence:
    - source_id: osu-canola-plant
      relation: supports
      locator: Seeding Depth and Row Spacing
    quantity:
      property: sowing_depth
      unit: in
      min: 0.5
      max: 1
      basis: Depth below soil surface; adequate moisture.
  - id: rows
    kind: recommendation
    statement: OSU accepts 6–10 inch grain-drill rows for winter canola.
    applicability:
      conditions: Winter canola in Oklahoma and the Southern Great Plains; regional field guidance, not
        spring canola or all rapeseed.
    evidence:
    - source_id: osu-canola-plant
      relation: supports
      locator: Seeding Depth and Row Spacing
    quantity:
      property: row_spacing
      unit: in
      min: 6
      max: 10
      basis: Field drill rows; not within-row distance.
  - id: rate
    kind: recommendation
    statement: OSU gives about 5 lb/acre for Oklahoma sowing with a good seedbed at the optimum date.
    applicability:
      conditions: Winter canola in Oklahoma and the Southern Great Plains; regional field guidance, not
        spring canola or all rapeseed.
    evidence:
    - source_id: osu-canola-plant
      relation: supports
      locator: Seeding Rate
    quantity:
      property: seed_mass_per_area
      unit: lb/acre
      value: 5
      basis: Approximate field rate under stated conditions; calibrate equipment.
  relations:
  - predicate: applies_to
    target: /crops/oilseed-rape.md
---

# Plant winter canola in a prepared seedbed

Prerequisites: a labeled food-oil winter-canola seed lot, a locally appropriate planting window, a draining site, soil-test recommendations and a way to place small seed uniformly. Confirm the lot's species and quality designation. Current regional variety advice is needed; historical named varieties and insurance dates are not current availability or planting permissions.

<a id="material"></a>
Choose winter canola with demonstrated winter survival in the intended region.[^osu-canola-manage]

<a id="seedbed"></a>
Use well-drained soil and a firm, level, moist seedbed; avoid sites with standing water.[^osu-canola-plant]

<a id="depth"></a>
Place seed 0.5–1 inch deep where soil moisture is adequate.[^osu-canola-plant]

<a id="rows"></a>
OSU accepts 6–10 inch grain-drill rows for winter canola.[^osu-canola-plant]

<a id="rate"></a>
OSU gives about 5 lb/acre for Oklahoma sowing with a good seedbed at the optimum date.[^osu-canola-plant]

Editorial hand-scale adaptation: mark rows, make shallow channels at the supported placement depth, distribute the labeled lot evenly, cover and gently firm. Obtain a lot-specific seed count or small-area rate and expected establishment before fixing a hand-sowing density. The field mass rate is retained for its source context; it is not converted into a claimed optimum plant spacing. Broadcasting and harrowing are not the supported route here.

Check placement and moisture at multiple points before sowing the whole area. Record date, lot, site, depth and actual quantity. After emergence, map missing sections and investigate with the [care procedure](care-for-winter-canola.md) before resowing.

Local calendar, irrigation amount and nutrient dose remain required inputs. The sources discuss autumn establishment before winter; this procedure does not apply their timing to spring canola. No-till placement and row-crop planter settings differ from the chosen branch and need a separate equipment-specific route. [Crop hub](../crops/oilseed-rape.md).


[^osu-canola-manage]: [Lofton, Arnall and Bushong — Managing Winter Canola in Oklahoma, PSS-2130, March 2017](https://extension.okstate.edu/fact-sheets/managing-winter-canola-in-oklahoma).
[^osu-canola-plant]: [Boyles, Peeper and Medlin — Winter Canola Planting Guide for the Southern Great Plains, PSS-2131, March 2017](https://extension.okstate.edu/fact-sheets/winter-canola-planting-guide-for-the-southern-great-plains).
