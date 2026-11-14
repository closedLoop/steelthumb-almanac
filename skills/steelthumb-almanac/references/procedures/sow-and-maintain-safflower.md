---
type: Procedure
title: Sow and maintain safflower
description: Separate Tamil Nadu and Utah field settings with an emergence investigation.
status: draft
sources:
- id: usu-safflower
  title: Growing Safflower in Utah — M. G. Pace, C. E. Israelsen, E. Creech and N. Allen, USU Extension,
    April 2015
  resource: https://extension.usu.edu/crops/research/safflower-in-utah
- id: tnau-safflower
  title: 'Crop Production: Oil Seeds — Safflower, Tamil Nadu Agricultural University, undated'
  resource: https://agritech.tnau.ac.in/agriculture/oilseeds_safflower.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: drainage
    kind: recommendation
    statement: Choose well-drained ground; safflower does not tolerate standing water.
    applicability:
      conditions: USU April 2015 Utah field guidance; cultivar and dryland/irrigated context matter. Not
        a container protocol.
    evidence:
    - source_id: usu-safflower
      relation: supports
      locator: Growth and Development
  - id: seed-rate
    kind: recommendation
    statement: TNAU specifies 10 kg seed per hectare.
    applicability:
      conditions: TNAU Tamil Nadu field guidance; rainfed safflower seed production. Local cultivar, season
        and inputs require confirmation.
    evidence:
    - source_id: tnau-safflower
      relation: supports
      locator: 4. Seed rate
    quantity:
      property: seed_rate
      unit: kg/ha
      value: 10
      basis: TNAU field sowing.
  - id: spacing
    kind: recommendation
    statement: Use rows 45 cm apart and plants 15 cm apart.
    applicability:
      conditions: TNAU Tamil Nadu field guidance; rainfed safflower seed production. Local cultivar, season
        and inputs require confirmation.
    evidence:
    - source_id: tnau-safflower
      relation: supports
      locator: 5. Spacing
    quantity:
      property: row_spacing
      unit: cm
      value: 45
      basis: TNAU; plant spacing separately 15 cm.
  - id: depth
    kind: recommendation
    statement: Cover line-sown seed 2–3 cm deep.
    applicability:
      conditions: TNAU Tamil Nadu field guidance; rainfed safflower seed production. Local cultivar, season
        and inputs require confirmation.
    evidence:
    - source_id: tnau-safflower
      relation: supports
      locator: 8. Sowing
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 3
      basis: TNAU line sowing.
  - id: thin
    kind: recommendation
    statement: Thin to 15 cm between plants on day 15 from sowing.
    applicability:
      conditions: TNAU Tamil Nadu field guidance; rainfed safflower seed production. Local cultivar, season
        and inputs require confirmation.
    evidence:
    - source_id: tnau-safflower
      relation: supports
      locator: 9. Thinning out seedlings
    quantity:
      property: thinning_interval
      unit: day
      value: 15
      basis: Elapsed from sowing; final plant interval 15 cm.
  - id: weed
    kind: recommendation
    statement: Hoe and remove weeds on days 25 and 40 from sowing.
    applicability:
      conditions: TNAU Tamil Nadu field guidance; rainfed safflower seed production. Local cultivar, season
        and inputs require confirmation.
    evidence:
    - source_id: tnau-safflower
      relation: supports
      locator: 10. Weed management
    quantity:
      property: first_weeding
      unit: day
      value: 25
      basis: Elapsed from sowing; second weeding day 40.
  - id: utah-sowing
    kind: recommendation
    statement: Utah guidance uses ½-inch depth, 6–12-inch rows, and 12–15 lb/acre seed dryland or 20–25
      lb/acre irrigated.
    applicability:
      conditions: USU April 2015 Utah field guidance; cultivar and dryland/irrigated context matter. Not
        a container protocol.
    evidence:
    - source_id: usu-safflower
      relation: supports
      locator: Growth and Development
    quantity:
      property: sowing_depth
      unit: in
      value: 0.5
      basis: Utah firm seedbed; row widths and distinct dryland/irrigated mass rates retained in statement.
  - id: crust
    kind: descriptive
    statement: Rain-and-wind surface crusting can hinder emergence; light harrowing may help break it.
    applicability:
      conditions: USU April 2015 Utah field guidance; cultivar and dryland/irrigated context matter. Not
        a container protocol.
    evidence:
    - source_id: usu-safflower
      relation: supports
      locator: Site Preparation
  relations:
  - predicate: applies_to
    target: /crops/safflower.md
---

# Sow and maintain safflower

## Before sowing

Choose identified [safflower](../crops/safflower.md) seed, a region-suited cultivar and a locally confirmed sowing season. Obtain soil-test-based nutrient advice and a water plan before sowing; this page does not prescribe a universal fertilizer rate or irrigation interval. Prepare a seedbed, row markers and tools suited to the intended area.

<a id="drainage"></a>
Choose well-drained ground; safflower does not tolerate standing water.[^usu-safflower]

## Tamil Nadu field branch

<a id="seed-rate"></a>
TNAU specifies 10 kg seed per hectare.[^tnau-safflower]

<a id="spacing"></a>
Use rows 45 cm apart and plants 15 cm apart.[^tnau-safflower]

<a id="depth"></a>
Cover line-sown seed 2–3 cm deep.[^tnau-safflower]

<a id="thin"></a>
Thin to 15 cm between plants on day 15 from sowing.[^tnau-safflower]

<a id="weed"></a>
Hoe and remove weeds on days 25 and 40 from sowing.[^tnau-safflower]

Retain these settings as one source branch. Record actual sowing date, seed lot, depth and stand. The dates schedule work rather than justify leaving damaging weeds until a calendar deadline. Tool choice for a small plot is an editorial adaptation; the source describes field equipment. Its historical pesticide instructions are not included in this route.

## Utah alternative

<a id="utah-sowing"></a>
Utah guidance uses ½-inch depth, 6–12-inch rows, and 12–15 lb/acre seed dryland or 20–25 lb/acre irrigated.[^usu-safflower]

Use the rate matching the water regime and a locally supported season/cultivar. These are separate recommendations, not a correction factor for the Tamil Nadu route. No within-row distance is invented from the mass rate. Calibrate the sowing tool to the chosen source branch rather than combining incompatible settings.

## Investigate an uneven stand

<a id="crust"></a>
Rain-and-wind surface crusting can hinder emergence; light harrowing may help break it.[^usu-safflower]

Editorial investigation: inspect the soil surface over missing rows, compare crusted and non-crusted patches, and record moisture, visible seedlings and recent rain/wind. Crusting is a candidate cause, not a diagnosis from missing seedlings alone. Confirm with a local adviser whether the source's light-harrow response fits the crop stage and equipment; inspect subsequent emergence and any damage. If crusting is absent or the response fails, check seed condition, actual depth and disturbance before changing inputs.

Continue stand and moisture observations and obtain local help for unexplained injury or wilting. [Harvest readiness and cutting](harvest-safflower-seed.md) are separate decisions. Container geometry and controlled-system recipes remain unresolved; [source notes](../sources/safflower-research.md) describe the inspected scope.


[^usu-safflower]: [Growing Safflower in Utah — M. G. Pace, C. E. Israelsen, E. Creech and N. Allen, USU Extension, April 2015](https://extension.usu.edu/crops/research/safflower-in-utah).
[^tnau-safflower]: [Crop Production: Oil Seeds — Safflower, Tamil Nadu Agricultural University, undated](https://agritech.tnau.ac.in/agriculture/oilseeds_safflower.html).
