---
type: Procedure
title: Care for yardlong beans and investigate wilting
description: Separate dry-root stress from wet-root or stem-base problems before changing irrigation.
status: draft
sources:
- id: sg-long
  title: GardeningSG — Long Bean, 19 July 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/long-bean/
- id: np-yardlong
  title: NParks — Vigna unguiculata Sesquipedalis Group, updated 3 August 2024
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/5/8/5825
- id: lk-long
  title: Sri Lanka Department of Agriculture, HORDI — Yard Long Bean, English
  resource: https://doa.gov.lk/hordi-crop-yard-long-bean/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: heat
    kind: descriptive
    statement: GardeningSG describes dry-season heat stress and recommends regular water and mulch.
    applicability:
      conditions: Singapore long-bean care.
    evidence:
    - source_id: sg-long
      relation: supports
      locator: Growing; Common problems & solutions
  - id: waterlogging
    kind: descriptive
    statement: Yardlong bean does not tolerate waterlogging.
    applicability:
      conditions: Yardlong-bean observation sequence; Singapore and Sri Lankan source contexts kept separate.
    evidence:
    - source_id: np-yardlong
      relation: supports
      locator: Description and Ethnobotany, Cultivation
  - id: rot
    kind: descriptive
    statement: HORDI lists a brown, rotting stem base and wilted field patches among collar/root-rot symptoms.
    applicability:
      conditions: Sri Lankan yardlong production; symptoms do not identify a pathogen alone.
    evidence:
    - source_id: lk-long
      relation: supports
      locator: Disease Management, Collar rot/Root rot, Symptoms
  - id: drain
    kind: recommendation
    statement: Improve drainage when investigating collar/root rot.
    applicability:
      conditions: Sri Lankan yardlong guidance; not a cure guarantee.
    evidence:
    - source_id: lk-long
      relation: supports
      locator: Disease Management, Collar rot/Root rot, Management
  - id: aphids
    kind: descriptive
    statement: NParks describes aphids on leaf undersides with curling growth, distorted pods and sooty
      mould as possible associated signs.
    applicability:
      conditions: Yardlong-bean observation sequence; Singapore and Sri Lankan source contexts kept separate.
    evidence:
    - source_id: np-yardlong
      relation: supports
      locator: Plant Care and Propagation, Potential Problems
  relations:
  - predicate: applies_to
    target: /crops/yardlong-bean.md
---

# Care for yardlong beans and investigate wilting

Start with the actual regional establishment route and its nutrition plan. Keep irrigation and drainage accessible, maintain the trellis, and inspect root-zone moisture, leaves and stem bases. This sequence is an editorial synthesis of regional guidance, not a tested diagnostic algorithm.

<a id="heat"></a>
GardeningSG describes dry-season heat stress and recommends regular water and mulch.[^sg-long]

<a id="waterlogging"></a>
Yardlong bean does not tolerate waterlogging.[^np-yardlong]

<a id="rot"></a>
HORDI lists a brown, rotting stem base and wilted field patches among collar/root-rot symptoms.[^lk-long]

<a id="drain"></a>
Improve drainage when investigating collar/root rot.[^lk-long]

<a id="aphids"></a>
NParks describes aphids on leaf undersides with curling growth, distorted pods and sooty mould as possible associated signs.[^np-yardlong]

For wilt, record whether the soil is dry or persistently wet, when symptoms appear, and whether stems have basal lesions. If dry during heat, use the source-supported water/mulch response and check subsequent turgor. If wet, do not assume more water is the remedy: inspect drainage and seek a local diagnosis for rotting bases or persistent patches. White growth or brown tissue alone does not identify Fusarium, Pythium or Sclerotium. Refer persistent decline rather than choosing a fungicide from a generic species list.

For curled growth, inspect leaf undersides for actual insects and note sticky deposits or sooty growth. Distortion alone does not prove aphids or virus. Record affected and new growth for a local plant-health adviser; no pesticide rate or unverified virus removal diagnosis is supplied. Fertilizing a wilting plant is not a substitute for determining root conditions.

Use [Singapore feeding](grow-yardlong-bean-singapore.md#feed) only within that soil/container branch; obtain local advice for the [Florida fertility gap](plant-yardlong-bean-florida.md#fertility-gap). [Sri Lankan watering differences](../guides/yardlong-bean-sri-lanka.md) remain unresolved. Continue [harvesting](harvest-yardlong-bean-pods.md) and assess later pods rather than assuming damaged tissue recovers. [Crop hub](../crops/yardlong-bean.md).


[^sg-long]: [GardeningSG — Long Bean, 19 July 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/long-bean/).
[^np-yardlong]: [NParks — Vigna unguiculata Sesquipedalis Group, updated 3 August 2024](https://www.nparks.gov.sg/florafaunaweb/flora/5/8/5825).
[^lk-long]: [Sri Lanka Department of Agriculture, HORDI — Yard Long Bean, English](https://doa.gov.lk/hordi-crop-yard-long-bean/).
