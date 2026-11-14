---
type: Procedure
title: Collect and thresh perilla seed
description: Maturity, shedding reduction and a disclosed hand-scale collection sequence.
status: draft
sources:
- id: rda-perilla-seed
  title: RDA / National Institute of Crop Science, Lee Myeong-hui — 우리 고유의 기름작물 들깨 재배기술
  resource: https://www.rda.go.kr/middlePopOpenPopNongsaroDBView.do?no=1402
- id: fao-perilla
  title: FAO — Minor oil crops, Perilla monograph
  resource: https://www.fao.org/4/x5043e/x5043e0a.htm
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: recommendation
    statement: RDA’s harvest cue is yellowing stems/leaves with seeds starting to fall when stems are
      shaken.
    applicability:
      conditions: Korean RDA seed-purpose 들깨 route; local selection, season and lot required. Not leaf
        shiso or every perilla type.
    evidence:
    - source_id: rda-perilla-seed
      relation: supports
      locator: 흐린 날 아침이나 저녁에 수확하는 것이 좋아
  - id: cool-collection
    kind: recommendation
    statement: Harvest in cloudy conditions, in the morning or evening, to limit seed shedding.
    applicability:
      conditions: Korean RDA seed-purpose 들깨 route; local selection, season and lot required. Not leaf
        shiso or every perilla type.
    evidence:
    - source_id: rda-perilla-seed
      relation: supports
      locator: 흐린 날 아침이나 저녁에 수확하는 것이 좋아
  - id: cut
    kind: descriptive
    statement: FAO describes cutting perilla plants when most fruits are mature because ripening is uneven
      and early seed sheds.
    applicability:
      conditions: Historical oilseed-perilla description; not a quantified maturity percentage.
    evidence:
    - source_id: fao-perilla
      relation: supports
      locator: Perilla — Harvesting method
  - id: dry-thresh
    kind: descriptive
    statement: FAO describes drying cut plants in bundles or spread out, then threshing them.
    applicability:
      conditions: Historical seed collection sequence; no final storage-moisture specification.
    evidence:
    - source_id: fao-perilla
      relation: supports
      locator: Perilla — Post harvest treatment, Pre-treatment
  relations:
  - predicate: applies_to
    target: /crops/perilla-seed.md
---

# Collect and thresh perilla seed

<a id="ready"></a>
RDA’s harvest cue is yellowing stems/leaves with seeds starting to fall when stems are shaken.[^rda-perilla-seed]

<a id="cool-collection"></a>
Harvest in cloudy conditions, in the morning or evening, to limit seed shedding.[^rda-perilla-seed]

<a id="cut"></a>
FAO describes cutting perilla plants when most fruits are mature because ripening is uneven and early seed sheds.[^fao-perilla]

<a id="dry-thresh"></a>
FAO describes drying cut plants in bundles or spread out, then threshing them.[^fao-perilla]

Editorial hand-scale adaptation: check a small sample over a clean catching sheet, cut ready stems with sharp shears and lay them on a clean lined surface. Keep lot labels. Dry with ventilation while retaining loose seed; when plants are dry, gently thresh over the catching surface and separate chaff. The RDA guide describes upright ventilated drying and mechanical threshing; the hand adaptation is not a tested household processing protocol.

Inspect several parts of the planting instead of judging the entire lot from one early head. Record maturity cue, cutting date, shed seed and actual drying conditions. Yellowing from premature decline requires the [care assessment](care-for-seed-perilla.md), not immediate assumption of maturity.

No fixed drying duration, sieve size, final moisture, storage temperature or shelf life is established here. Arrange measured drying/storage requirements before sealing a food batch. Roasting, grinding for seasoning and food-grade oil extraction need separate processing evidence; collection alone does not establish readiness to eat. [Crop hub](../crops/perilla-seed.md).


[^rda-perilla-seed]: [RDA / National Institute of Crop Science, Lee Myeong-hui — 우리 고유의 기름작물 들깨 재배기술](https://www.rda.go.kr/middlePopOpenPopNongsaroDBView.do?no=1402).
[^fao-perilla]: [FAO — Minor oil crops, Perilla monograph](https://www.fao.org/4/x5043e/x5043e0a.htm).
