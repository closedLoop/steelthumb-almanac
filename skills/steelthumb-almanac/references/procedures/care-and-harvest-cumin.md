---
type: Procedure
title: Care for cumin and collect seed heads
description: Historical Rajasthan field care, symptom investigation and a Canadian supplier seed-head
  harvest route.
status: draft
sources:
- id: icar-rabi
  title: ICAR Rabi Agro Advisory for Farmers — September 2021
  resource: https://icar.gov.in/sites/default/files/2022-09/Rabi-Agro-Advisory-2021-22_0.pdf
- id: tnau-wilt
  title: 'Cumin: Fusarium wilt — TNAU'
  resource: https://agritech.tnau.ac.in/crop_protection/cumin_diseases_1.html
- id: tnau-blight
  title: 'Cumin: Alternaria blight — TNAU'
  resource: https://agritech.tnau.ac.in/crop_protection/cumin_diseases_2.html
- id: wcs-cumin
  title: Cumin HR1180 — West Coast Seeds
  resource: https://www.westcoastseeds.com/products/cumin
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: irrigation
    kind: recommendation
    statement: For the Rajasthan field branch, irrigate lightly after sowing, again seven days later,
      then at 15–25-day intervals; stop at maturity after the final grain-formation irrigation.
    applicability:
      conditions: Historical ICAR September 2021 Rajasthan rabi field advisory, GC-4 and RZ-223; current
        local applicability requires confirmation.
    evidence:
    - source_id: icar-rabi
      relation: supports
      locator: Printed pp. 95–96, Irrigation management
    quantity:
      property: subsequent_irrigation_interval
      unit: day
      min: 15
      max: 25
      basis: Historical Rajasthan field schedule after second irrigation; no application volume specified.
  - id: weeds
    kind: recommendation
    statement: Hoe and weed at 30–35 and 55–60 days after sowing in the Rajasthan field branch.
    applicability:
      conditions: Historical ICAR September 2021 Rajasthan rabi field advisory, GC-4 and RZ-223; current
        local applicability requires confirmation.
    evidence:
    - source_id: icar-rabi
      relation: supports
      locator: Printed p. 95, Intercropping and interculture
    quantity:
      property: first_interculture_time
      unit: day
      min: 30
      max: 35
      basis: Days after sowing; second operation retained separately in statement.
  - id: wilt
    kind: descriptive
    statement: TNAU describes leaf dropping and whole-plant death with Fusarium wilt, especially in young
      cumin.
    applicability:
      conditions: TNAU cumin disease guidance; signs are not a definitive diagnosis.
    evidence:
    - source_id: tnau-wilt
      relation: supports
      locator: Symptoms
  - id: rotation
    kind: recommendation
    statement: For wilt management, TNAU advises crop rotation and seed from disease-free plots.
    applicability:
      conditions: TNAU cumin guidance; rotation interval and alternative crop not specified.
    evidence:
    - source_id: tnau-wilt
      relation: supports
      locator: Management
  - id: blight
    kind: descriptive
    statement: TNAU associates tiny brown spots becoming blackish, poor seed formation and shriveled dark
      seeds with Alternaria blight.
    applicability:
      conditions: TNAU cumin disease guidance; laboratory or local diagnosis may be needed.
    evidence:
    - source_id: tnau-blight
      relation: supports
      locator: Symptoms
  - id: interval
    kind: recommendation
    statement: Allow roughly 120 days from sowing to viable seed.
    applicability:
      conditions: West Coast Seeds HR1180 supplier route in Canada; cultivar unnamed, seed purpose.
    evidence:
    - source_id: wcs-cumin
      relation: supports
      locator: Growing
    quantity:
      property: seed_maturity_interval
      unit: day
      value: 120
      basis: Approximate supplier interval from sowing, not transplanting or a guarantee.
  - id: harvest
    kind: recommendation
    statement: Cut heads for indoor drying late in the season, or when seeds start falling.
    applicability:
      conditions: West Coast Seeds HR1180 supplier route in Canada; cultivar unnamed, seed purpose.
    evidence:
    - source_id: wcs-cumin
      relation: supports
      locator: Harvest
  relations:
  - predicate: applies_to
    target: /crops/cumin.md
---

# Care for cumin and collect seed heads

## Choose the applicable branch

Use correctly identified [cumin](../crops/cumin.md) established through a recorded [regional route](establish-cumin.md). Prepare a way to record moisture, plant stage and symptoms, and scissors for seed-head collection. The historical field intervals below are not a nursery, pot or hydroponic watering schedule. Home-growing watering amounts and feeding still need supplier/local guidance; this is a partial maintenance reference.

## Rajasthan field operations

<a id="irrigation"></a>
For the Rajasthan field branch, irrigate lightly after sowing, again seven days later, then at 15–25-day intervals; stop at maturity after the final grain-formation irrigation.[^icar-rabi]

<a id="weeds"></a>
Hoe and weed at 30–35 and 55–60 days after sowing in the Rajasthan field branch.[^icar-rabi]

The source calls for a full final irrigation but supplies no volume; establish the local soil/water amount before using that step. A calendar interval alone cannot determine the amount needed after rain or under different evaporative conditions. Current nutrient planning and site-specific irrigation are unresolved inputs, not zero requirements.

## Investigate decline

<a id="wilt"></a>
TNAU describes leaf dropping and whole-plant death with Fusarium wilt, especially in young cumin.[^tnau-wilt]

<a id="rotation"></a>
For wilt management, TNAU advises crop rotation and seed from disease-free plots.[^tnau-wilt]

<a id="blight"></a>
TNAU associates tiny brown spots becoming blackish, poor seed formation and shriveled dark seeds with Alternaria blight.[^tnau-blight]

Editorial diagnostic record: distinguish generalized dropping leaves from localized spots, note whether seed heads formed, inspect soil moisture/drainage, and record whether damage is isolated or spreading. These observations help a local extension diagnostician separate water stress from suspected disease; they do not confirm Fusarium or Alternaria. Seek diagnosis before choosing treatment. Record the response and whether new symptoms appear afterward. For confirmed wilt, obtain a locally suitable rotation crop and duration before replanting. No chemical treatment from the older pages is prescribed here.

## Collect seed heads: supplier route

<a id="interval"></a>
Allow roughly 120 days from sowing to viable seed.[^wcs-cumin]

<a id="harvest"></a>
Cut heads for indoor drying late in the season, or when seeds start falling.[^wcs-cumin]

Track sowing date and inspect actual seed heads rather than cutting on a fixed anniversary. Record harvest date and seed shedding. Continue with [manual seed separation and cleaning](clean-and-dry-cumin-seed.md). Drying duration, humidity, airflow and a measured storage endpoint still need further evidence before a complete shelf-stable spice process can be claimed. Do not equate visible dryness with validated storage life.

[Source scope and disagreements](../sources/cumin-research.md). No yield, successful seed viability test or field outcome has been observed for this collection.


[^icar-rabi]: [ICAR Rabi Agro Advisory for Farmers — September 2021](https://icar.gov.in/sites/default/files/2022-09/Rabi-Agro-Advisory-2021-22_0.pdf).
[^tnau-wilt]: [Cumin: Fusarium wilt — TNAU](https://agritech.tnau.ac.in/crop_protection/cumin_diseases_1.html).
[^tnau-blight]: [Cumin: Alternaria blight — TNAU](https://agritech.tnau.ac.in/crop_protection/cumin_diseases_2.html).
[^wcs-cumin]: [Cumin HR1180 — West Coast Seeds](https://www.westcoastseeds.com/products/cumin).
