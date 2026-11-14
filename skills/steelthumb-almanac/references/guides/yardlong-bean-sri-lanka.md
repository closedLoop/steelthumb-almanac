---
type: Guide
title: 'Yardlong bean in Sri Lanka: regional production decisions'
description: Local seasons and growth habits with unresolved multilingual irrigation and fertilizer timing.
status: draft
sources:
- id: np-yardlong
  title: NParks — Vigna unguiculata Sesquipedalis Group, updated 3 August 2024
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/5/8/5825
- id: sg-long
  title: GardeningSG — Long Bean, 19 July 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/long-bean/
- id: np-red
  title: NParks — Red Noodle Bean, updated 12 February 2022
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/6/5/6518
- id: uf-long
  title: Liu, Wang, Li, Dinkins, Wells and Khatri — Long Bean—an Asian Vegetable Emerging in Florida,
    HS1268
  resource: https://ask.ifas.ufl.edu/publication/HS1268
- id: uf-lester
  title: 'William Lester — Growing Summer Vegetables in Hernando County: Yard Long Beans, 31 July 2023'
  resource: https://blogs.ifas.ufl.edu/hernandoco/2023/07/31/growing-summer-vegetables-in-hernando-county-yard-long-beans/
- id: lk-long
  title: Sri Lanka Department of Agriculture, HORDI — Yard Long Bean, English
  resource: https://doa.gov.lk/hordi-crop-yard-long-bean/
- id: lk-si
  title: Sri Lanka Department of Agriculture, HORDI — Yard Long Bean, Sinhala
  resource: https://doa.gov.lk/sinhala-hordi-crop-yard-long-bean/
- id: lk-ta
  title: Sri Lanka Department of Agriculture, HORDI — Yard Long Bean, Tamil
  resource: https://doa.gov.lk/tamil-hordi-crop-yard-long-bean/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: regions
    kind: descriptive
    statement: HORDI identifies Sri Lanka’s low-country wet, intermediate and dry zones for yardlong-bean
      cultivation.
    applicability:
      conditions: HORDI Sri Lanka yardlong-bean soil production; local wet/intermediate/dry zones, not
        global climate equivalence.
    evidence:
    - source_id: lk-long
      relation: supports
      locator: Climatic requirements/Areas suitable for cultivation
  - id: season
    kind: descriptive
    statement: HORDI distinguishes wet-zone planting after monsoon rains from dry-zone Yala rainfed March/April
      and irrigated April/May planting.
    applicability:
      conditions: HORDI Sri Lanka yardlong-bean soil production; local wet/intermediate/dry zones, not
        global climate equivalence.
    evidence:
    - source_id: lk-long
      relation: supports
      locator: Nursery Management
  - id: vine-layout
    kind: recommendation
    statement: HORDI gives vine types 30 cm between plants and 90 cm between rows.
    applicability:
      conditions: HORDI Sri Lanka yardlong-bean soil production; local wet/intermediate/dry zones, not
        global climate equivalence.
    evidence:
    - source_id: lk-long
      relation: supports
      locator: Spacing
    quantity:
      property: vine_within_row_spacing
      unit: cm
      value: 30
      basis: HORDI wording is between plants; not an inferred pit spacing with two plants per pit.
  - id: bush-layout
    kind: recommendation
    statement: HORDI gives bush types 20 cm between plants and 60–75 cm between rows.
    applicability:
      conditions: HORDI Sri Lanka yardlong-bean soil production; local wet/intermediate/dry zones, not
        global climate equivalence.
    evidence:
    - source_id: lk-long
      relation: supports
      locator: Spacing
    quantity:
      property: bush_within_row_spacing
      unit: cm
      value: 20
      basis: Bush branch; row range kept separately in statement.
  - id: thin
    kind: recommendation
    statement: HORDI directs retaining two healthy seedlings per pit two weeks after emergence.
    applicability:
      conditions: HORDI Sri Lanka yardlong-bean soil production; local wet/intermediate/dry zones, not
        global climate equivalence.
    evidence:
    - source_id: lk-long
      relation: supports
      locator: Planting
    quantity:
      property: thinning_delay
      unit: week
      value: 2
      basis: After emergence, not after sowing; two seedlings per pit.
  - id: support
    kind: recommendation
    statement: HORDI specifies approximately 7 ft poles for vine support, with vines trained to poles
      or vertical ropes.
    applicability:
      conditions: HORDI Sri Lanka yardlong-bean soil production; local wet/intermediate/dry zones, not
        global climate equivalence.
    evidence:
    - source_id: lk-long
      relation: supports
      locator: Training
    quantity:
      property: support_pole_length
      unit: ft
      value: 7
      basis: Sri Lankan vine branch.
---

# Yardlong bean in Sri Lanka: regional production decisions

<a id="regions"></a>
HORDI identifies Sri Lanka’s low-country wet, intermediate and dry zones for yardlong-bean cultivation.[^lk-long]

<a id="season"></a>
HORDI distinguishes wet-zone planting after monsoon rains from dry-zone Yala rainfed March/April and irrigated April/May planting.[^lk-long]

<a id="vine-layout"></a>
HORDI gives vine types 30 cm between plants and 90 cm between rows.[^lk-long]

<a id="bush-layout"></a>
HORDI gives bush types 20 cm between plants and 60–75 cm between rows.[^lk-long]

<a id="thin"></a>
HORDI directs retaining two healthy seedlings per pit two weeks after emergence.[^lk-long]

<a id="support"></a>
HORDI specifies approximately 7 ft poles for vine support, with vines trained to poles or vertical ropes.[^lk-long]

The released-variety list includes Gannoruwa Hawari, Gannoruwa A9 mae, Hawari Mae, Sena, Polon Mae, Bushita (Local), BS1 and Bush Polon Mae.[^lk-long] Select actual locally labeled stock and habit before choosing a layout; the list alone does not establish current availability or comparative performance. Follow [care](../procedures/care-for-yardlong-bean.md) and [physical harvest](../procedures/harvest-yardlong-bean-pods.md) only with their disclosed regional synthesis.

## Decisions that still block a complete local prescription

The page does not supply sowing depth. Its two-plants-per-pit instruction and separate “between plants” spacing need clarification before calculating final field population. Obtain a current cultivar leaflet or HORDI advice rather than interpreting spacing silently as pit centers. English/Tamil include seed soaking, while the inspected Sinhala planting paragraph does not; no soak is prescribed by this guide.

The initial watering wording differs: English says “every 4 days per week”; Sinhala reads as once every four days; Tamil reads as four days in a week. The English and Sinhala fertilizer tables put top dressing after a month, while the Tamil table says two months after planting. These are editorial translations of the inspected passages, not a publisher-issued correction.[^lk-long][^lk-si][^lk-ta] Confirm with HORDI before choosing either schedule. The agreement on later weekly water does not resolve initial frequency or irrigation volume.

Numeric fertilizer products, yields and fungicides are not adopted here. Field nutrition needs current soil-based advice; pesticide concentration in a source is not an application dose. This page remains a partial regional guide, not an executable fertilizer/irrigation protocol. [Crop hub](../crops/yardlong-bean.md) · [Source catalog](../sources/yardlong-bean-research.md).


[^np-yardlong]: [NParks — Vigna unguiculata Sesquipedalis Group, updated 3 August 2024](https://www.nparks.gov.sg/florafaunaweb/flora/5/8/5825).
[^sg-long]: [GardeningSG — Long Bean, 19 July 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/long-bean/).
[^np-red]: [NParks — Red Noodle Bean, updated 12 February 2022](https://www.nparks.gov.sg/florafaunaweb/flora/6/5/6518).
[^uf-long]: [Liu, Wang, Li, Dinkins, Wells and Khatri — Long Bean—an Asian Vegetable Emerging in Florida, HS1268](https://ask.ifas.ufl.edu/publication/HS1268).
[^uf-lester]: [William Lester — Growing Summer Vegetables in Hernando County: Yard Long Beans, 31 July 2023](https://blogs.ifas.ufl.edu/hernandoco/2023/07/31/growing-summer-vegetables-in-hernando-county-yard-long-beans/).
[^lk-long]: [Sri Lanka Department of Agriculture, HORDI — Yard Long Bean, English](https://doa.gov.lk/hordi-crop-yard-long-bean/).
[^lk-si]: [Sri Lanka Department of Agriculture, HORDI — Yard Long Bean, Sinhala](https://doa.gov.lk/sinhala-hordi-crop-yard-long-bean/).
[^lk-ta]: [Sri Lanka Department of Agriculture, HORDI — Yard Long Bean, Tamil](https://doa.gov.lk/tamil-hordi-crop-yard-long-bean/).
