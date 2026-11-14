---
type: Crop
title: Peanut (groundnut)
description: Food peanut with Utah and Japanese soil-grown routes and named boiled-peanut cultivar context.
status: draft
sources:
- id: nc-peanut
  title: NC State Extension Plant Toolbox — Arachis hypogaea, undated
  resource: https://plants.ces.ncsu.edu/plants/arachis-hypogaea/
- id: usu-peanut
  title: Taun Beddes and Dan Drost — Peanuts in the Garden, USU Extension, May 2020
  resource: https://extension.usu.edu/yardandgarden/research/peanuts-in-the-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Peanut is Arachis hypogaea, a legume grown for seeds in underground pods.
    applicability:
      conditions: Food peanut; distinct from Vigna subterranea.
    evidence:
    - source_id: nc-peanut
      relation: supports
      locator: Description
  - id: warmth
    kind: descriptive
    statement: Peanut requires a warm growing season and is frost-sensitive.
    applicability:
      conditions: Regional cultivar and season length still need confirmation.
    evidence:
    - source_id: nc-peanut
      relation: supports
      locator: Description, cultivation paragraph
  - id: pegging
    kind: descriptive
    statement: Peanut pods develop after the peg reaches the soil.
    applicability:
      conditions: Geocarpic development, not an aerial pod crop.
    evidence:
    - source_id: usu-peanut
      relation: supports
      locator: Introduction
---

# Peanut (groundnut)

<a id="identity"></a>
Peanut is Arachis hypogaea, a legume grown for seeds in underground pods.[^nc-peanut]

<a id="warmth"></a>
Peanut requires a warm growing season and is frost-sensitive.[^nc-peanut]

<a id="pegging"></a>
Peanut pods develop after the peg reaches the soil.[^usu-peanut]

This is distinct from [Bambara groundnut](bambara-groundnut.md). Retain the seed lot, cultivar and intended fresh-boiled or mature-dry use. The initial routes are soil-grown; a crop's presence here does not establish suitability for every requested system.

## Quick reference

| Decision | Owning guidance |
| --- | --- |
| Starting material | [Regional sowing branches](../procedures/plant-peanut.md) |
| Chiba boiled-peanut selection | [Oomasari Neo](../cultivars/peanut-oomasari-neo.md) |
| Short-season alternative | [Hokkaido seedling and tunnel guidance](../guides/peanut-hokkaido.md) |
| Soil and light | [Sun and draining soil](../procedures/care-for-peanut.md#site) |
| Peg access | [Remove plastic at flowering](../procedures/care-for-peanut.md#plastic) |
| Pod filling | [Moisture and empty-pod checks](../procedures/care-for-peanut.md#neo-moisture) |
| Harvest | [Inspect the selected crop purpose before lifting](../procedures/harvest-peanut.md) |
| Storage and food | Complete drying endpoints, storage and preparation remain research tasks |
| Other systems | Container geometry, greenhouse controls, hydroponics, aquaponics and aeroponics unassessed |

No global maturity number or yield promise is supplied. Regional sowing months and harvest cues remain scoped. [Sources and unresolved differences](../sources/peanut-research.md).


[^nc-peanut]: [NC State Extension Plant Toolbox — Arachis hypogaea, undated](https://plants.ces.ncsu.edu/plants/arachis-hypogaea/).
[^usu-peanut]: [Taun Beddes and Dan Drost — Peanuts in the Garden, USU Extension, May 2020](https://extension.usu.edu/yardandgarden/research/peanuts-in-the-garden).
