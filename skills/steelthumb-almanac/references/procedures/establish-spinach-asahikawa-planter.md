---
type: Procedure
title: Establish spinach in an Asahikawa-style planter
description: Municipal Japanese sowing, watering and thinning guidance with unresolved container and seasonal
  inputs.
status: draft
sources:
- id: asahikawa-spinach
  title: Asahikawa City Agricultural Center — ホウレンソウ; updated 24 June 2021
  resource: https://www.city.asahikawa.hokkaido.jp/kurashi/364/374/385/d073344.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Make an approximately 1 cm deep groove along the planter centre; place one seed about every
      1 cm, cover with soil and water thoroughly.
    applicability:
      conditions: Asahikawa municipal planter guidance for annual spinach; cultivar and sowing season
        unspecified.
    evidence:
    - source_id: asahikawa-spinach
      relation: supports
      locator: 種まき
  - id: emergence-water
    kind: recommendation
    statement: Keep the soil from drying before emergence; use a level planter and gentle shower watering
      to avoid burying or washing out seeds.
    applicability:
      conditions: Asahikawa municipal planter guidance for annual spinach; cultivar and sowing season
        unspecified.
    evidence:
    - source_id: asahikawa-spinach
      relation: supports
      locator: 水やり
  - id: later-water
    kind: recommendation
    statement: After emergence, water thoroughly when the soil surface dries.
    applicability:
      conditions: Asahikawa municipal planter guidance for annual spinach; cultivar and sowing season
        unspecified.
    evidence:
    - source_id: asahikawa-spinach
      relation: supports
      locator: 水やり
  - id: light
    kind: recommendation
    statement: For balcony cultivation, choose as sunny a position as possible.
    applicability:
      conditions: Asahikawa municipal planter guidance for annual spinach; cultivar and sowing season
        unspecified.
    evidence:
    - source_id: asahikawa-spinach
      relation: supports
      locator: 日当たり
  - id: thin
    kind: recommendation
    statement: Thin crowded, poorly growing seedlings in stages, reaching 10 cm between plants at four
      to five true leaves without injuring retained plants.
    applicability:
      conditions: Asahikawa municipal planter guidance for annual spinach; cultivar and sowing season
        unspecified.
    evidence:
    - source_id: asahikawa-spinach
      relation: supports
      locator: 栽培管理（間引き）
  relations:
  - predicate: applies_to
    target: /crops/spinach.md
---

# Establish spinach in an Asahikawa-style planter

Use this Japanese municipal branch for [annual spinach](../crops/spinach.md) in a prepared planter. The task begins with suitable seed and prepared growing medium and ends with an established, thinned stand. It is not a complete Hokkaido seasonal growing plan.

## Before starting

Confirm the seed packet's local sowing window, container dimensions and drainage, growing-medium suitability and nutrient program. Those are prerequisites: this source does not supply an executable container specification or feeding schedule. Record the actual container, seed lot and sowing date. Do not assume the UK container dimensions are a locally validated replacement.

<a id="light"></a>
For balcony cultivation, choose as sunny a position as possible.[^asahikawa-spinach]

## Sow and establish

<a id="sow"></a>
Make an approximately 1 cm deep groove along the planter centre; place one seed about every 1 cm, cover with soil and water thoroughly.[^asahikawa-spinach]

<a id="emergence-water"></a>
Keep the soil from drying before emergence; use a level planter and gentle shower watering to avoid burying or washing out seeds.[^asahikawa-spinach]

<a id="later-water"></a>
After emergence, water thoroughly when the soil surface dries.[^asahikawa-spinach]

The sowing interval is an initial seed spacing, not the retained-plant spacing. Label the row and record emergence; the source's approximate emergence time is not adopted because temperature and cultivar are unspecified.

## Thin and follow up

<a id="thin"></a>
Thin crowded, poorly growing seedlings in stages, reaching 10 cm between plants at four to five true leaves without injuring retained plants.[^asahikawa-spinach]

Record the retained stand after thinning. For uneven emergence, first inspect for displaced seed, crusting or dry areas and compare with the placement and watering record; these are editorial checks, not a diagnosis or a sourced treatment. Avoid repeatedly adding water without checking the medium. Persistent failure needs packet-specific germination information and local assessment before resowing.

Continue the agreed nutrient and water plan. The [existing harvest reference](harvest-spinach.md) is a disclosed UK/Utah transfer, not an Asahikawa harvest schedule. A [Japanese whole-plant cutting alternative](harvest-spinach-japan-whole.md) is also available, with a disclosed warm-temperate garden-to-planter transfer. This route does not establish winter survival, bolting resistance, nutrient dosage or hydroponic suitability. Keep its settings separate from the [UK and Utah establishment alternatives](plant-spinach.md).

[Source inspection and missing inputs](../sources/spinach-asahikawa-research.md).


[^asahikawa-spinach]: [Asahikawa City Agricultural Center — ホウレンソウ; updated 24 June 2021](https://www.city.asahikawa.hokkaido.jp/kurashi/364/374/385/d073344.html).
