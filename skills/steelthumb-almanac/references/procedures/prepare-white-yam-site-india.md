---
type: Procedure
title: Prepare a white-yam planting site in India
description: The ICAR-CTCRI pit-and-mound preparation task, with unresolved planting inputs retained.
status: draft
sources:
- id: ctcri-agrotechniques2023
  title: S. Sunitha, G. Suja and D. Jaganathan (editors) — Agrotechniques of Tropical Tuber Crops, Technical
    Bulletin 97, ICAR-CTCRI, November 2023
  resource: https://www.ctcri.org/public/publications/2025-01/7-agrotechniques.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soil
    kind: recommendation
    statement: Choose deep, fertile, well-drained soil rich in organic matter; avoid waterlogged ground.
    applicability:
      conditions: Indian field cultivation of white yam, D. rotundata; regional pit-and-mound method,
        not containers or a global optimum.
    evidence:
    - source_id: ctcri-agrotechniques2023
      relation: supports
      locator: Printed page 26, Soil
  - id: loosen
    kind: recommendation
    statement: Dig or plough the site to a depth of 15–20 cm.
    applicability:
      conditions: Indian field cultivation of white yam, D. rotundata; regional pit-and-mound method,
        not containers or a global optimum.
    evidence:
    - source_id: ctcri-agrotechniques2023
      relation: supports
      locator: Printed page 28, Land preparation and planting
    quantity:
      property: soil_preparation_depth
      unit: cm
      min: 15
      max: 20
      basis: Initial loosening depth, not tuber burial depth.
  - id: pits
    kind: recommendation
    statement: For white yam, prepare pits measuring 45 cm in length, width and depth.
    applicability:
      conditions: Indian field cultivation of white yam, D. rotundata; regional pit-and-mound method,
        not containers or a global optimum.
    evidence:
    - source_id: ctcri-agrotechniques2023
      relation: supports
      locator: Printed page 28, Land preparation and planting
    quantity:
      property: pit_side_length
      unit: cm
      value: 45
      basis: Each of three dimensions of the cubic pit.
  - id: spacing
    kind: recommendation
    statement: Space the pits 90 cm apart in both directions.
    applicability:
      conditions: Indian field cultivation of white yam, D. rotundata; regional pit-and-mound method,
        not containers or a global optimum.
    evidence:
    - source_id: ctcri-agrotechniques2023
      relation: supports
      locator: Printed page 28, Land preparation and planting
    quantity:
      property: pit_spacing
      unit: cm
      value: 90
      basis: 90 × 90 cm field layout.
  - id: mounds
    kind: recommendation
    statement: Fill three-quarters of each pit with topsoil and farmyard manure, then form a mound.
    applicability:
      conditions: Indian field cultivation of white yam, D. rotundata; regional pit-and-mound method,
        not containers or a global optimum.
    evidence:
    - source_id: ctcri-agrotechniques2023
      relation: supports
      locator: Printed page 28, Land preparation and planting
    quantity:
      property: pit_fill_fraction
      unit: fraction
      value: 0.75
      basis: Combined fill volume; not a manure-to-soil ratio.
  relations:
  - predicate: applies_to
    target: /crops/yam-dioscorea-rotundata.md
---

# Prepare a white-yam planting site in India

Use this task for a locally suitable [white-yam](../crops/yam-dioscorea-rotundata.md) field site. Have a digging tool, measuring tape, topsoil and an agreed local manure/nutrient plan. Check drainage before allocating planting stock. [Sree Subhra](../cultivars/white-yam-sree-subhra.md) is a documented Kerala selection, not proof of suitability elsewhere.

## Prepare the site

<a id="soil"></a>
Choose deep, fertile, well-drained soil rich in organic matter; avoid waterlogged ground.[^ctcri-agrotechniques2023]

<a id="loosen"></a>
Dig or plough the site to a depth of 15–20 cm.[^ctcri-agrotechniques2023]

<a id="pits"></a>
For white yam, prepare pits measuring 45 cm in length, width and depth.[^ctcri-agrotechniques2023]

<a id="spacing"></a>
Space the pits 90 cm apart in both directions.[^ctcri-agrotechniques2023]

<a id="mounds"></a>
Fill three-quarters of each pit with topsoil and farmyard manure, then form a mound.[^ctcri-agrotechniques2023]

## Check before planting

Editorial completion check: confirm the layout, usable drainage and stable mounds. If rain leaves the site ponded, resolve drainage or choose another site before planting. Record soil conditions and the amendments actually used.

The fill fraction does not specify the mixture's manure concentration. Obtain a local amendment plan before mixing; this page does not choose between the bulletin's blanket, site-specific and organic fertilizer programs. It does not supply a complete nutrient schedule.

The bulletin places planting material on the reformed mounds but does not give a numerical burial depth for this white-yam branch. Pit depth and initial digging depth are not planting depths. Confirm sett preparation, placement and soil coverage with the local crop adviser or planting-stock supplier before planting. Cutting, curing and planting the tuber are outside this site-preparation task. Do not substitute the bulletin's separate minisett nursery layout.

For an established climbing crop, see [vine care](train-white-yam-vines.md); its IITA support dimensions belong to a different regional source. [Harvest](harvest-white-yam-tubers.md) · [Source comparison](../sources/white-yam-research.md). No field performance is claimed.


[^ctcri-agrotechniques2023]: [S. Sunitha, G. Suja and D. Jaganathan (editors) — Agrotechniques of Tropical Tuber Crops, Technical Bulletin 97, ICAR-CTCRI, November 2023](https://www.ctcri.org/public/publications/2025-01/7-agrotechniques.pdf).
