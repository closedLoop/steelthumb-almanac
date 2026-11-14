---
type: Procedure
title: Establish snake gourd in a pit-grown field route
description: A partial Tamil Nadu ground route with separate local care decisions.
status: draft
sources:
- id: tnau-snake
  title: Tamil Nadu Agricultural University — Snake gourd, November 2022
  resource: https://agritech.tnau.ac.in/horticulture/horti_vegetables_snake%20gourd.html
- id: nparks-snake
  title: NParks GardeningSG — Snake Gourd, August 18, 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/snake-gourd/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soil
    kind: recommendation
    statement: Use well-drained sandy loam rich in organic matter for the TNAU field branch.
    applicability:
      conditions: Tamil Nadu guidance; malformed source pH text not adopted.
    evidence:
    - source_id: tnau-snake
      relation: supports
      locator: Soil
  - id: pits
    kind: recommendation
    statement: TNAU specifies 30 × 30 × 30 cm pits at a 2.5 × 2 m layout.
    applicability:
      conditions: Conventional basin branch, not the separate drip-bed route.
    evidence:
    - source_id: tnau-snake
      relation: supports
      locator: Preparation of field
    quantity:
      property: pit_side
      unit: cm
      value: 30
      basis: Each pit dimension; layout preserved in statement.
  - id: thin
    kind: recommendation
    statement: Sow five seeds per pit and thin to two seedlings per pit after 15 days.
    applicability:
      conditions: TNAU conventional pit branch; sowing depth requires seed instructions.
    evidence:
    - source_id: tnau-snake
      relation: supports
      locator: Sowing
    quantity:
      property: retained_seedlings
      unit: plant/pit
      value: 2
      basis: After thinning at 15 days; five seeds initially.
  - id: support
    kind: recommendation
    statement: Train vines on stakes to the overhead support; TNAU exempts CO 2 from requiring that support.
    applicability:
      conditions: Cultivar exception, not a claim that every short-fruited cultivar needs no support.
    evidence:
    - source_id: tnau-snake
      relation: supports
      locator: After cultivation
  - id: flowers
    kind: recommendation
    statement: For flowers without fruit, check whether male and female flowers are available together
      for pollen transfer.
    applicability:
      conditions: Preliminary fruit-set investigation, not a complete pollination protocol.
    evidence:
    - source_id: nparks-snake
      relation: supports
      locator: Common problems & solutions
  relations:
  - predicate: applies_to
    target: /crops/snake-gourd.md
---

# Establish snake gourd in a pit-grown field route

Use labeled [culinary snake-gourd](../crops/snake-gourd.md) seed, a site-appropriate season, water, a nutrient plan and support design. Obtain packet sowing depth before executing this route.

<a id="soil"></a>
Use well-drained sandy loam rich in organic matter for the TNAU field branch.[^tnau-snake]

<a id="pits"></a>
TNAU specifies 30 × 30 × 30 cm pits at a 2.5 × 2 m layout.[^tnau-snake]

<a id="thin"></a>
Sow five seeds per pit and thin to two seedlings per pit after 15 days.[^tnau-snake]

<a id="support"></a>
Train vines on stakes to the overhead support; TNAU exempts CO 2 from requiring that support.[^tnau-snake]

<a id="flowers"></a>
For flowers without fruit, check whether male and female flowers are available together for pollen transfer.[^nparks-snake]

Editorial sequence: mark the pit layout, prepare basins, sow at the confirmed packet depth, label positions and inspect emergence before thinning. Do not combine these pit counts with TNAU's separate nursery/drip-bed geometry.

<a id="care"></a>
## Care and investigation

TNAU irrigates basins before sowing.[^tnau-snake] Editorial follow-up: inspect soil moisture, drainage and weather when deciding subsequent watering. No pot volume or universal watering interval is inferred.

Use local soil-test and labeled-product advice for nutrients. The source's field doses are not converted to container doses. Train growing vines to the chosen support; its load capacity and anchoring require a local design. Distinguish missing flowers from flowers without developing fruit before changing fertilizer. Inspect seedlings for missing tissue and nearby feeding pests if emergence appears to fail; record the observed damage before choosing protection. NParks identifies seedling feeding damage as a potential problem.[^nparks-snake]

[Harvest](harvest-snake-gourd.md) is a separate task. Local seed instructions, nursery alternatives, validated pollination interventions and complete container nutrition remain open. [Evidence limits](../sources/snake-gourd-research.md).


[^tnau-snake]: [Tamil Nadu Agricultural University — Snake gourd, November 2022](https://agritech.tnau.ac.in/horticulture/horti_vegetables_snake%20gourd.html).
[^nparks-snake]: [NParks GardeningSG — Snake Gourd, August 18, 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/snake-gourd/).
