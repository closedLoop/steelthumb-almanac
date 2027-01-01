---
type: Procedure
title: Transplant heading cabbage using JA Kyoto guidance
description: Stage-based bed planting and early watering with regional limits.
status: draft
sources:
- id: ja-kyoto-cabbage-256
  title: JA Kyoto — 「キャベツ」の栽培について, July 2023, Vol. 256
  resource: https://jakyoto.com/garden/256-kyabetsu/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: readiness
    kind: recommendation
    statement: Transplant seedlings with five or six true leaves.
    applicability:
      conditions: JA Kyoto July 2023 heading-cabbage advice; use locally suitable cultivar, season and
        prepared growing inputs.
    evidence:
    - source_id: ja-kyoto-cabbage-256
      relation: supports
      locator: 3 定植
  - id: spacing
    kind: recommendation
    statement: Space plants 40 cm apart with 50 cm between rows.
    applicability:
      conditions: JA Kyoto July 2023 heading-cabbage advice; use locally suitable cultivar, season and
        prepared growing inputs.
    evidence:
    - source_id: ja-kyoto-cabbage-256
      relation: supports
      locator: 3 定植
  - id: placement
    kind: recommendation
    statement: Set the root-ball surface level with the bed soil and water thoroughly after planting.
    applicability:
      conditions: JA Kyoto July 2023 heading-cabbage advice; use locally suitable cultivar, season and
        prepared growing inputs.
    evidence:
    - source_id: ja-kyoto-cabbage-256
      relation: supports
      locator: 3 定植
  - id: early-water
    kind: recommendation
    statement: Until heads are about softball-sized, irrigate according to field dryness, paying particular
      attention to establishment, after feeding and outer-leaf formation.
    applicability:
      conditions: JA Kyoto July 2023 heading-cabbage advice; use locally suitable cultivar, season and
        prepared growing inputs.
    evidence:
    - source_id: ja-kyoto-cabbage-256
      relation: supports
      locator: 4 定植後の管理作業 — かん水
  relations:
  - predicate: applies_to
    target: /crops/cabbage.md
---

# Transplant heading cabbage using JA Kyoto guidance

Establish [heading cabbage](../crops/cabbage.md) transplants in a prepared bed using the JA Kyoto layout.

## Before starting

Have healthy, locally hardened seedlings, a prepared bed, water, measuring tape and planting tool. Select a cultivar and planting season appropriate to the site. Resolve soil fertility and nutrient inputs locally; the article’s unspecified compound fertilizer is not adopted as a complete recipe. See the [nursery task](raise-cabbage-kyoto-nursery.md) if raising seedlings.

## Establish the plants

<a id="readiness"></a>
Transplant seedlings with five or six true leaves.[^ja-kyoto-cabbage-256]

<a id="spacing"></a>
Space plants 40 cm apart with 50 cm between rows.[^ja-kyoto-cabbage-256]

<a id="placement"></a>
Set the root-ball surface level with the bed soil and water thoroughly after planting.[^ja-kyoto-cabbage-256]

<a id="early-water"></a>
Until heads are about softball-sized, irrigate according to field dryness, paying particular attention to establishment, after feeding and outer-leaf formation.[^ja-kyoto-cabbage-256]

## Follow-up and limits

Check establishment and root-ball placement, then watch soil moisture and leaf condition. Softball size is a qualitative stage cue, not a measured head diameter or permission to stop watering afterward. Later irrigation, feeding and pest management need a local plan. Investigate poor establishment by checking root contact and moisture before assuming a nutrient deficiency.

Continue with [Japanese head harvest](harvest-cabbage-japan.md), an editorial combination of Kyoto readiness and Takii cutting guidance; the combined lifecycle has not been field-validated. This bed layout does not establish fabric-container, protected, hydroponic, aquaponic or aeroponic suitability. [Source scope](../sources/cabbage-kyoto-research.md).

[^ja-kyoto-cabbage-256]: [JA Kyoto — 「キャベツ」の栽培について, July 2023, Vol. 256](https://jakyoto.com/garden/256-kyabetsu/).
