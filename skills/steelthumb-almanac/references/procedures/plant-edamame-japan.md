---
type: Procedure
title: 'Plant edamame: Kyoto and Saga ground branches'
description: Regional maturity selection and distinct sowing/thinning instructions.
status: draft
sources:
- id: kyoto-eda
  title: JA Kyoto — Edamame cultivation, June 2024, Vol.266
  resource: https://jakyoto.com/garden/266-edamame/
- id: saga-eda
  title: JA Saga — Edamame home-garden guidance, undated
  resource: https://jasaga.or.jp/kateisaien/yasai/edamame
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: descriptive
    statement: JA Kyoto distinguishes early spring-sown, intermediate and late summer-sown edamame groups,
      with late types sensitive to day length.
    applicability:
      conditions: Kyoto regional classification; not a calendar for every country.
    evidence:
    - source_id: kyoto-eda
      relation: supports
      locator: 品種の大別
  - id: cover
    kind: recommendation
    statement: JA Kyoto gives a seed covering depth of about 1–2 cm.
    applicability:
      conditions: Kyoto seed-cover instruction.
    evidence:
    - source_id: kyoto-eda
      relation: supports
      locator: 播種, final note
    quantity:
      property: seed_cover_depth
      unit: cm
      min: 1
      max: 2
      basis: Soil over seed; not planting-hole or pot depth.
  - id: thin
    kind: recommendation
    statement: JA Kyoto sows 3–4 seeds per station, then cuts extras to retain 1–2 plants by about two
      true leaves.
    applicability:
      conditions: Ground station route; thinning with scissors.
    evidence:
    - source_id: kyoto-eda
      relation: supports
      locator: 播種
    quantity:
      property: retained_plants_per_station
      unit: plant
      min: 1
      max: 2
      basis: By about two true leaves; initial seed count in statement.
  - id: saga-layout
    kind: recommendation
    statement: JA Saga uses 60 cm beds with two rows 20 cm apart, stations 20 cm apart, 3–4 seeds per
      station and about 3 cm soil cover.
    applicability:
      conditions: Separate Saga bed route, not combined with Kyoto depth.
    evidence:
    - source_id: saga-eda
      relation: supports
      locator: 種まき・間引き
    quantity:
      property: bed_width
      unit: cm
      value: 60
      basis: Two-row bed; all spacing and cover settings retained in statement.
  - id: saga-thin
    kind: recommendation
    statement: JA Saga retains two strong plants per station when true leaves open.
    applicability:
      conditions: Saga route.
    evidence:
    - source_id: saga-eda
      relation: supports
      locator: 種まき・間引き
    quantity:
      property: retained_plants_per_station
      unit: plant
      value: 2
      basis: After emergence and opening of true leaves.
  relations:
  - predicate: applies_to
    target: /crops/edamame.md
---

# Plant edamame: Kyoto and Saga ground branches

Identify the cultivar group, local last-frost/rain conditions and selected regional route. Have labeled seed, a prepared bed, water and scissors. Soil-test and product-specific nutrient advice remain inputs; the source fertilizer names do not specify nutrient grades sufficiently for a universal dose.

<a id="season"></a>
JA Kyoto distinguishes early spring-sown, intermediate and late summer-sown edamame groups, with late types sensitive to day length.[^kyoto-eda]

<a id="cover"></a>
JA Kyoto gives a seed covering depth of about 1–2 cm.[^kyoto-eda]

<a id="thin"></a>
JA Kyoto sows 3–4 seeds per station, then cuts extras to retain 1–2 plants by about two true leaves.[^kyoto-eda]

<a id="saga-layout"></a>
JA Saga uses 60 cm beds with two rows 20 cm apart, stations 20 cm apart, 3–4 seeds per station and about 3 cm soil cover.[^saga-eda]

<a id="saga-thin"></a>
JA Saga retains two strong plants per station when true leaves open.[^saga-eda]

Do not mix Saga's station layout with Kyoto's depth without labeling that as an adaptation. Kyoto's nursery-pot alternative is not the mature container route. Saga explicitly advises overnight soaking; the other inspected pages' omission is not evidence of a prohibition. Confirm seed-lot pretreatment instructions rather than adding soaking to every branch.

Sow and cover according to the chosen branch. Observe emergence, retain the specified stand and cut rather than pull extras where using Kyoto. Check later stability and moisture through [care](care-for-edamame.md). Kyoto's row layout is not fully specified in the inspected text, so that branch still needs local spacing. [Planter alternative](grow-edamame-planter.md) · [Harvest](harvest-edamame.md) · [Crop](../crops/edamame.md).


[^kyoto-eda]: [JA Kyoto — Edamame cultivation, June 2024, Vol.266](https://jakyoto.com/garden/266-edamame/).
[^saga-eda]: [JA Saga — Edamame home-garden guidance, undated](https://jasaga.or.jp/kateisaien/yasai/edamame).
