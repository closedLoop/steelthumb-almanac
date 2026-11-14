---
type: Procedure
title: Establish seed-purpose perilla
description: Separate Korean direct-sowing and nursery-transplant branches.
status: draft
sources:
- id: rda-perilla-seed
  title: RDA / National Institute of Crop Science, Lee Myeong-hui — 우리 고유의 기름작물 들깨 재배기술
  resource: https://www.rda.go.kr/middlePopOpenPopNongsaroDBView.do?no=1402
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rows
    kind: recommendation
    statement: Use 60 cm between rows in RDA’s seed-perilla layout.
    applicability:
      conditions: Korean RDA seed-purpose 들깨 route; local selection, season and lot required. Not leaf
        shiso or every perilla type.
    evidence:
    - source_id: rda-perilla-seed
      relation: supports
      locator: 파종 및 심는 요령 — 직파재배; 이식재배
    quantity:
      property: row_spacing
      unit: cm
      value: 60
      basis: Row/ridge interval; not width of a single-plant pot.
  - id: stations
    kind: recommendation
    statement: Space planting stations 25 cm apart within rows.
    applicability:
      conditions: Korean RDA seed-purpose 들깨 route; local selection, season and lot required. Not leaf
        shiso or every perilla type.
    evidence:
    - source_id: rda-perilla-seed
      relation: supports
      locator: 파종 및 심는 요령 — 직파재배; 이식재배
    quantity:
      property: station_spacing
      unit: cm
      value: 25
      basis: Within-row station interval.
  - id: count
    kind: recommendation
    statement: RDA’s direct-sowing branch uses 5–6 seeds per hole, then retains one healthy seedling.
    applicability:
      conditions: Korean RDA seed-purpose 들깨 route; local selection, season and lot required. Not leaf
        shiso or every perilla type.
    evidence:
    - source_id: rda-perilla-seed
      relation: supports
      locator: 직파재배, first bullet
    quantity:
      property: seeds_per_station
      unit: seed
      min: 5
      max: 6
      basis: Initial count; source branch retains one seedling after emergence.
  - id: placement
    kind: recommendation
    statement: Sow shallowly, cover with soil and maintain moisture through establishment.
    applicability:
      conditions: Korean RDA seed-purpose 들깨 route; local selection, season and lot required. Not leaf
        shiso or every perilla type.
    evidence:
    - source_id: rda-perilla-seed
      relation: supports
      locator: 초기 입모와 잡초만 잡아주면 농사 끝, first bullet
  - id: transplants
    kind: recommendation
    statement: RDA raises transplants for 20–30 days and plants one per station.
    applicability:
      conditions: Korean RDA seed-purpose 들깨 route; local selection, season and lot required. Not leaf
        shiso or every perilla type.
    evidence:
    - source_id: rda-perilla-seed
      relation: supports
      locator: 이식재배
    quantity:
      property: nursery_age_at_transplant
      unit: day
      min: 20
      max: 30
      basis: Source nursery period; assess actual plant condition as well.
  relations:
  - predicate: applies_to
    target: /crops/perilla-seed.md
---

# Establish seed-purpose perilla

Choose a labeled seed-purpose lot and local planting window. Obtain soil-preparation and nutrient advice for the site. The Korean calendar is not exported to other latitudes or seasons. Have a way to keep the small-seed bed moist and to distinguish planted rows from emerging weeds.

<a id="rows"></a>
Use 60 cm between rows in RDA’s seed-perilla layout.[^rda-perilla-seed]

<a id="stations"></a>
Space planting stations 25 cm apart within rows.[^rda-perilla-seed]

## Direct-sowing branch

<a id="count"></a>
RDA’s direct-sowing branch uses 5–6 seeds per hole, then retains one healthy seedling.[^rda-perilla-seed]

<a id="placement"></a>
Sow shallowly, cover with soil and maintain moisture through establishment.[^rda-perilla-seed]

Editorial implementation: mark rows and stations, place the seed count, cover shallowly as instructed, label the date/lot and monitor moisture and emergence. No precise depth is supplied by this RDA text; request packet/local depth if equipment needs a numeric setting. Its direct-sowing paragraph retains one seedling, whereas its later general field-management paragraph gives one to two. Follow the explicitly selected branch and record actual count rather than averaging the two passages.

## Transplant branch

<a id="transplants"></a>
RDA raises transplants for 20–30 days and plants one per station.[^rda-perilla-seed]

Use the same row/station layout. Editorial hand method: set each raised seedling into prepared soil, settle soil around the root system, and check establishment moisture. Root-plug depth, hardening and nursery medium are not specified here and need the actual nursery's instructions. This hand method is an adaptation, not a separate trial.

Do not combine Ontario surface-sowing directions with RDA covered placement as if they were identical advice for the same lot and purpose. Obtain local irrigation amount and fertilizer/product choices; the RDA chemical prescriptions are not imported. [Care](care-for-seed-perilla.md) · [Harvest](harvest-perilla-seed.md) · [Crop hub](../crops/perilla-seed.md).


[^rda-perilla-seed]: [RDA / National Institute of Crop Science, Lee Myeong-hui — 우리 고유의 기름작물 들깨 재배기술](https://www.rda.go.kr/middlePopOpenPopNongsaroDBView.do?no=1402).
