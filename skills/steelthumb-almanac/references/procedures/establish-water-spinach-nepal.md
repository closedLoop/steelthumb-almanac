---
type: Procedure
title: Establish water spinach in a moist Nepal-style bed
description: Initial climate, soil moisture and seed preparation guidance; sowing details remain partial.
status: draft
sources:
- id: nepal-veg2016
  title: Nepal District Agriculture Development Offices, Gorkha and Sindhupalchowk, with JICA/RRNE and
    Good Neighbors Nepal — Vegetable Farming Techniques Manual, March 2016 acknowledgment
  resource: https://www.jica.go.jp/english/overseas/nepal/others/__icsFiles/afieldfile/2025/02/07/tm_2.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: frost
    kind: descriptive
    statement: Kangkong does not tolerate frost.
    applicability:
      conditions: Nepal 2016 home-garden guidance for kangkong/water spinach in moist soil and a frost-free
        growing period. Not a hydroponic, aquaponic, aeroponic or open-water protocol.
    evidence:
    - source_id: nepal-veg2016
      relation: supports
      locator: Printed page 92 (PDF page 104), 9.2.2 Climate
  - id: moisture
    kind: recommendation
    statement: Maintain moist soil with regular irrigation.
    applicability:
      conditions: Nepal 2016 home-garden guidance for kangkong/water spinach in moist soil and a frost-free
        growing period. Not a hydroponic, aquaponic, aeroponic or open-water protocol.
    evidence:
    - source_id: nepal-veg2016
      relation: supports
      locator: Printed page 92, 9.2.2 Soil condition
  - id: bed
    kind: descriptive
    statement: The Nepal manual describes moist seed beds 60–100 cm wide.
    applicability:
      conditions: Nepal 2016 home-garden guidance for kangkong/water spinach in moist soil and a frost-free
        growing period. Not a hydroponic, aquaponic, aeroponic or open-water protocol.
    evidence:
    - source_id: nepal-veg2016
      relation: supports
      locator: Printed page 93 (PDF page 105), 9.2.4 Sowing
    quantity:
      property: seed_bed_width
      unit: cm
      min: 60
      max: 100
      basis: Moist-soil bed width; not row spacing or water depth.
  - id: soak
    kind: recommendation
    statement: Seed may be soaked for 24 hours before sowing.
    applicability:
      conditions: Nepal 2016 home-garden guidance for kangkong/water spinach in moist soil and a frost-free
        growing period. Not a hydroponic, aquaponic, aeroponic or open-water protocol.
    evidence:
    - source_id: nepal-veg2016
      relation: supports
      locator: Printed page 93, 9.2.4 Sowing
    quantity:
      property: optional_seed_presoak
      unit: hour
      value: 24
      basis: Nepal manual optional seed preparation, not a germination guarantee.
  relations:
  - predicate: applies_to
    target: ../crops/water-spinach.md
---

# Establish water spinach in a moist Nepal-style bed

Confirm [crop identity and local growing eligibility](../crops/water-spinach.md) first. Obtain suitable cultivated seed, a prepared moist-soil bed and irrigation access. Resolve a local planting window, seed-cover depth and nutrient inputs with the actual seed supplier or local extension service before sowing.

<a id="frost"></a>
Kangkong does not tolerate frost.[^nepal-veg2016]

<a id="moisture"></a>
Maintain moist soil with regular irrigation.[^nepal-veg2016]

<a id="bed"></a>
The Nepal manual describes moist seed beds 60–100 cm wide.[^nepal-veg2016]

<a id="soak"></a>
Seed may be soaked for 24 hours before sowing.[^nepal-veg2016]

The source describes both direct sowing and nursery transplants but does not supply a complete nursery/lifting/placement method here. Its land-preparation section gives an ambiguous distance “between each seed,” without a complete row/thinning layout; no finished layout is inferred. Its undosed container fertilizer suggestion is not adopted. Moist soil does not establish a reservoir depth, nutrient concentration or fish-system loading rate.

Editorial follow-up: record seed lot, sowing depth, date, bed moisture and temperatures. Separate failure to emerge from seedlings that emerged then collapsed. Check actual moisture and visible stem/root damage before choosing a response; seek local diagnosis for unexplained lesions or losses. A crop-specific disease differential remains missing. Continue [harvest planning](harvest-water-spinach-shoots.md) and research the unresolved inputs rather than claiming this is a full establishment protocol.


[^nepal-veg2016]: [Nepal District Agriculture Development Offices, Gorkha and Sindhupalchowk, with JICA/RRNE and Good Neighbors Nepal — Vegetable Farming Techniques Manual, March 2016 acknowledgment](https://www.jica.go.jp/english/overseas/nepal/others/__icsFiles/afieldfile/2025/02/07/tm_2.pdf).

A separate [McGregor’s direct-sown product route](sow-water-spinach-mcgregor.md) now provides depth and thinning. See [branch comparison](../guides/water-spinach-sowing-branches.md) before transferring those inputs to this regional reference.
