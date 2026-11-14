---
type: Guide
title: 'Sesame in Sudan: regional establishment'
description: Irrigated and rainfed branches with explicit limits on transferring field settings.
status: draft
sources:
- id: sudan-sesame-extension
  title: Sudan Ministry of Agriculture and Forests, Agricultural Extension and Technology Transfer — الحزم
    التقنيه لمحصول السمسم (مروي - مطري), revision unspecified
  resource: https://ttea.gov.sd/sesame.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: irrigated-calendar
    kind: descriptive
    statement: The Sudan guide places irrigated sesame sowing between June 20 and July 15.
    applicability:
      conditions: Undated Sudan ministry extension guidance; confirm current local cultivar and season
        before use.
    evidence:
    - source_id: sudan-sesame-extension
      relation: supports
      locator: مواعيد الزراعة — السمسم المروي
  - id: rainfed-clay
    kind: descriptive
    statement: For mechanized rainfed clay land, the guide links sowing to roughly 100 mm of rain or enough
      rain to close soil cracks.
    applicability:
      conditions: Sudan mechanized clay-soil rainfed belt; not a universal irrigation dose or western
        sandy-soil threshold.
    evidence:
    - source_id: sudan-sesame-extension
      relation: supports
      locator: مواعيد الزراعة — السمسم المطري, first paragraph
    quantity:
      property: rainfall_before_sowing
      unit: mm
      value: 100
      basis: Approximate seasonal establishment cue; source also permits enough rain to close cracks.
  - id: western-layout
    kind: recommendation
    statement: For western Sudan rainfed sesame, the guide gives rows 50 cm apart and planting stations
      30 cm apart.
    applicability:
      conditions: Western Sudan rainfed branch; population section qualifies sandy and gardud soils and
        improved selections such as برومو.
    evidence:
    - source_id: sudan-sesame-extension
      relation: supports
      locator: طريقة الزراعة — السمسم المطري; الكثافة النباتية — western-soil qualification
    quantity:
      property: row_spacing
      unit: cm
      value: 50
      basis: Between rows; 30 cm between stations is retained in the statement.
---

# Sesame in Sudan: regional establishment

Choose the production branch before assigning calendar or density. This is an English summary of the ministry's Arabic guidance; its revision date is not supplied. The page footer is not a publication date.

<a id="irrigated-calendar"></a>
The Sudan guide places irrigated sesame sowing between June 20 and July 15.[^sudan-sesame-extension]

<a id="rainfed-clay"></a>
For mechanized rainfed clay land, the guide links sowing to roughly 100 mm of rain or enough rain to close soil cracks.[^sudan-sesame-extension]

<a id="western-layout"></a>
For western Sudan rainfed sesame, the guide gives rows 50 cm apart and planting stations 30 cm apart.[^sudan-sesame-extension]

The western layout is not the generic row-planter layout elsewhere on the source page. A station is not automatically one retained plant; see [western thinning](../procedures/care-for-sesame.md#sudan-thinning). No feddan-to-hectare conversion or seed-rate calculation is introduced here. Confirm the named selection, soil and production context with a local supplier or extension service.

## Execution boundaries

Sowing depth, current seed-lot performance, nutrient product inputs and site water management still need local evidence. Do not borrow the Indian depth merely to fill this gap. Calendar dates and rainfall cues do not prove suitability across all Sudanese environments or in another country. Record actual rains and soil condition before deciding whether a rainfed cue has been met.

The [Sudanese hand-harvest branch](../procedures/harvest-sesame.md#sudan-cut) owns cutting and seed recovery. It is distinct from TNAU's curing method. Disease diagnosis, measured storage safety, household scaling and protected/soilless methods remain open.

[Crop hub](../crops/sesame.md) · [Sowing alternatives](../procedures/sow-sesame.md) · [Sources](../sources/sesame-research.md).


[^sudan-sesame-extension]: [Sudan Ministry of Agriculture and Forests, Agricultural Extension and Technology Transfer — الحزم التقنيه لمحصول السمسم (مروي - مطري), revision unspecified](https://ttea.gov.sd/sesame.html).
