---
type: Procedure
title: Care for seed perilla and investigate absent seed
description: Separate establishment, flowering and shoot-damage checks.
status: draft
sources:
- id: rda-perilla-seed
  title: RDA / National Institute of Crop Science, Lee Myeong-hui — 우리 고유의 기름작물 들깨 재배기술
  resource: https://www.rda.go.kr/middlePopOpenPopNongsaroDBView.do?no=1402
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: night-light
    kind: descriptive
    statement: RDA warns that nighttime artificial light can prevent flowering in seed-purpose perilla.
    applicability:
      conditions: Korean RDA seed-purpose 들깨 route; local selection, season and lot required. Not leaf
        shiso or every perilla type. Qualitative site warning; no universal lamp-distance or photoperiod
        threshold adopted.
    evidence:
    - source_id: rda-perilla-seed
      relation: supports
      locator: 들깨 품종은 용도에 맞게 선택해야 한다, night-light paragraph
  - id: drainage
    kind: recommendation
    statement: Keep drainage channels functioning during the rainy season.
    applicability:
      conditions: Korean RDA seed-purpose 들깨 route; local selection, season and lot required. Not leaf
        shiso or every perilla type.
    evidence:
    - source_id: rda-perilla-seed
      relation: supports
      locator: 싹이 튼 후 본답 관리요령, rainy-season bullet
  - id: rolled-leaves
    kind: descriptive
    statement: RDA describes leaf-rolling caterpillars damaging shoots.
    applicability:
      conditions: Korean RDA seed-purpose 들깨 route; local selection, season and lot required. Not leaf
        shiso or every perilla type. Symptom association; local identification required.
    evidence:
    - source_id: rda-perilla-seed
      relation: supports
      locator: 초기 입모와 잡초만 잡아주면 농사 끝, final bullet
  relations:
  - predicate: applies_to
    target: /crops/perilla-seed.md
---

# Care for seed perilla and investigate absent seed

<a id="night-light"></a>
RDA warns that nighttime artificial light can prevent flowering in seed-purpose perilla.[^rda-perilla-seed]

<a id="drainage"></a>
Keep drainage channels functioning during the rainy season.[^rda-perilla-seed]

<a id="rolled-leaves"></a>
RDA describes leaf-rolling caterpillars damaging shoots.[^rda-perilla-seed]

Editorial observation route:

1. Map missing seedlings separately from plants that emerged then disappeared. Check burial, moisture and damaged seedlings before deciding to resow.
2. For healthy leafy plants without flowers, confirm that the lot is intended for seed and compare its expected local flowering season. Inspect the site after dark for streetlights or other illumination. Avoid assuming that vigorous foliage proves seed production will follow.
3. If flowers form but seed does not fill, record flowering dates, weather and visible damage. This is a different problem from failure to flower; seek local diagnosis rather than applying the nighttime-light explanation automatically.
4. Inspect rolled leaves and damaged shoots for larvae; record images and progression. Obtain current local crop-specific pest advice before treatment. Check drainage after rain and keep observations separate from a pathogen diagnosis.
5. Record changes to site or care and compare subsequent new growth and reproductive development. Complete local irrigation, nutrient and pest-management prescriptions remain research tasks.

The [harvest route](harvest-perilla-seed.md) owns maturity and collection; routine leaf-shiso picking is not asserted to preserve seed yield. Protected seed production needs cultivar-specific lighting and flowering evidence. [Crop hub](../crops/perilla-seed.md).


[^rda-perilla-seed]: [RDA / National Institute of Crop Science, Lee Myeong-hui — 우리 고유의 기름작물 들깨 재배기술](https://www.rda.go.kr/middlePopOpenPopNongsaroDBView.do?no=1402).
