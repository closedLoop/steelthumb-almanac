---
type: Procedure
title: Plant and care for pre-sprouted ubi in Philippine conditions
description: Prepared-stock route with individual stakes and local nutrient inputs.
status: draft
sources:
- id: da-ubi
  title: Philippine Department of Agriculture RFO 02 — Ubi Production Guide, November 2012; writer/editor
    Prisca B. Baquiran
  resource: https://cagayanvalley.da.gov.ph/wp-content/uploads/2018/02/ube_production_guide.pdf
- id: ati-ubi
  title: Agricultural Training Institute RTC 7 — How to Grow UBI, Volume 1, Series 1
  resource: https://ati2.da.gov.ph/ati-7/content/sites/default/files/users/user16/ATI7%20UBI%20brochure_SERIES%201%20(1).pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: recommendation
    statement: Obtain setts from healthy tubers and plants.
    applicability:
      conditions: For this route, acquire prepared pre-sprouted culinary stock; cutting and treatment
        are separate tasks.
    evidence:
    - source_id: da-ubi
      relation: supports
      locator: Printed page 8, Preparing the Setts
  - id: site
    kind: recommendation
    statement: Use deep, loose, fertile, well-drained soil and maintain moisture throughout growth.
    applicability:
      conditions: Philippine soil-grown ubi; no waterlogging or soilless prescription.
    evidence:
    - source_id: ati-ubi
      relation: supports
      locator: PDF page 6, Soil and Climatic Requirement; Tillage
  - id: spacing
    kind: recommendation
    statement: Use the ATI option of rows 1 m apart and plants 50 cm apart.
    applicability:
      conditions: Selected rectangular layout; row-versus-plant assignment is an editorial interpretation.
    evidence:
    - source_id: ati-ubi
      relation: supports
      locator: PDF page 4, B. Pre-sprouted Setts
    quantity:
      property: plant_spacing
      unit: cm
      value: 50
      basis: Within rows 1 m apart; alternative square layout not combined.
  - id: plant
    kind: recommendation
    statement: At the start of rains, place pre-sprouted setts sprouts upward at the stated 10 cm planting
      depth.
    applicability:
      conditions: Especially where irrigation or mulch is unavailable; the source does not define the
        depth reference point.
    evidence:
    - source_id: ati-ubi
      relation: supports
      locator: PDF page 4, B. Pre-sprouted Setts
    quantity:
      property: planting_depth
      unit: cm
      value: 10
      basis: Source planting depth for pre-sprouted setts; confirm reference point for supplied material.
  - id: mulch
    kind: recommendation
    statement: After planting, mulch with plant residues free of weed seeds.
    applicability:
      conditions: No universal thickness inferred.
    evidence:
    - source_id: ati-ubi
      relation: supports
      locator: PDF page 4, Mulching
  - id: stake
    kind: recommendation
    statement: Provide each plant a 1–2 m stake before vines crawl on the ground.
    applicability:
      conditions: Stake length, not guaranteed above-ground height or a structural load rating.
    evidence:
    - source_id: ati-ubi
      relation: supports
      locator: PDF page 7, Staking
    quantity:
      property: stake_length
      unit: m
      min: 1
      max: 2
      basis: ATI individual-stake example.
  - id: train
    kind: recommendation
    statement: Guide elongating vines onto their stakes and redirect branches crossing the rows.
    applicability:
      conditions: Philippine individual-stake route.
    evidence:
    - source_id: ati-ubi
      relation: supports
      locator: PDF page 7, Training Vines
  - id: weed
    kind: recommendation
    statement: Use handtools for weeding where mulch or stakes prevent animal-drawn cultivation.
    applicability:
      conditions: Small-garden implementation follows this handtool branch.
    evidence:
    - source_id: ati-ubi
      relation: supports
      locator: PDF page 4, Weeding
  - id: nutrition
    kind: recommendation
    statement: Base fertilization on soil analysis.
    applicability:
      conditions: Determine the local nutrient prescription before applying products.
    evidence:
    - source_id: da-ubi
      relation: supports
      locator: Printed page 11, Fertilization
  - id: missing
    kind: recommendation
    statement: At failed planting positions, distinguish rotten setts from sound unsprouted ones; replace
      rotten material.
    applicability:
      conditions: Source says sound dormant setts may still sprout; no dormancy-breaking chemical adopted.
    evidence:
    - source_id: da-ubi
      relation: supports
      locator: Printed page 10, Replanting
  relations:
  - predicate: applies_to
    target: /crops/yam-dioscorea-alata.md
---

# Plant and care for pre-sprouted ubi in Philippine conditions

Use identified culinary [Dioscorea alata](../crops/yam-dioscorea-alata.md) pre-sprouted setts, a planting tool, measuring line, water, mulch and stakes suitable for local wind and soil. Confirm planting-stock treatment, cultivar and depth reference with the supplier; this procedure does not manufacture setts or treat dormant stock. Choose an open or partly shaded production site appropriate to local stock guidance.

<a id="stock"></a>
Obtain setts from healthy tubers and plants.[^da-ubi]

<a id="site"></a>
Use deep, loose, fertile, well-drained soil and maintain moisture throughout growth.[^ati-ubi]

<a id="spacing"></a>
Use the ATI option of rows 1 m apart and plants 50 cm apart.[^ati-ubi]

<a id="plant"></a>
At the start of rains, place pre-sprouted setts sprouts upward at the stated 10 cm planting depth.[^ati-ubi]

<a id="mulch"></a>
After planting, mulch with plant residues free of weed seeds.[^ati-ubi]

<a id="stake"></a>
Provide each plant a 1–2 m stake before vines crawl on the ground.[^ati-ubi]

<a id="train"></a>
Guide elongating vines onto their stakes and redirect branches crossing the rows.[^ati-ubi]

<a id="weed"></a>
Use handtools for weeding where mulch or stakes prevent animal-drawn cultivation.[^ati-ubi]

<a id="nutrition"></a>
Base fertilization on soil analysis.[^da-ubi]

<a id="missing"></a>
At failed planting positions, distinguish rotten setts from sound unsprouted ones; replace rotten material.[^da-ubi]

Editorial sequence: prepare the bed, mark the selected layout, plant, mulch and install secure support without injuring the sett. Inspect soil moisture and emerging growth; supplement rainfall when it does not sustain the stated condition. Keep vines on their supports and record damaged or missing plants. The exact irrigation volume and anchoring method require site decisions; the source's stake length alone is not an engineering design.

For failed emergence or arrested growth, inspect a representative position and record whether material is sound or rotting before replacing it. This check also matters if some delivered setts have not yet sprouted. For lesions, unusual tuber bumps or collapse, seek local plant-health diagnosis instead of selecting a historical pesticide recipe. Follow subsequent growth after a justified change. [Harvest cues](harvest-ubi-tubers.md) do not establish that premature decline is maturity.

This route combines ATI planting/support with RFO 02 soil-analysis and establishment checks. It is not a tested combined production trial. A complete greenhouse, container or hydroponic setup is still missing. [Evidence and alternatives](../sources/greater-yam-research.md).


[^da-ubi]: [Philippine Department of Agriculture RFO 02 — Ubi Production Guide, November 2012; writer/editor Prisca B. Baquiran](https://cagayanvalley.da.gov.ph/wp-content/uploads/2018/02/ube_production_guide.pdf).
[^ati-ubi]: [Agricultural Training Institute RTC 7 — How to Grow UBI, Volume 1, Series 1](https://ati2.da.gov.ph/ati-7/content/sites/default/files/users/user16/ATI7%20UBI%20brochure_SERIES%201%20(1).pdf).
