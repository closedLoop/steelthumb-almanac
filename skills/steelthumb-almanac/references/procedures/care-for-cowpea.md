---
type: Procedure
title: Care for and investigate cowpea
description: Moisture, crop purpose and observable pest checks for regional soil-bed routes.
status: draft
sources:
- id: worldveg-cowpea
  title: How to Grow Cowpea — AVRDC–The World Vegetable Center, Regional Center for Africa
  resource: https://avrdc.org/download/v4pp/training-farmers/1-6-other-gap/1-6-1-production-guides/Grow_Cowpea.pdf
- id: kalro-cowpea-2019
  title: KCEP-CRAL Cowpeas Extension Manual — Esilaba et al., KALRO, April 2019
  resource: https://kalroerepository.kalro.org/bitstreams/b2cca6e1-20a6-47a2-bd46-f594fc0ad97d/download
- id: umd-southern-peas
  title: Growing Southern Peas in a Home Garden — University of Maryland Extension, updated 25 March 2026
  resource: https://extension.umd.edu/resource/growing-southern-peas-home-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: WorldVeg emphasizes watering to establish cowpea and support leaf and seed production.
    applicability:
      conditions: WorldVeg Regional Center for Africa soil-bed cowpea guidance; leaf-production branch,
        cultivar unspecified.
    evidence:
    - source_id: worldveg-cowpea
      relation: supports
      locator: PDF p. 1, Crop management
  - id: flower-moisture
    kind: recommendation
    statement: KALRO identifies the period just before and during flowering as particularly sensitive
      to moisture shortage for pod set and filling.
    applicability:
      conditions: KALRO 2019 Kenyan soil-grown cowpea; select locally appropriate grain, leaf or dual-purpose
        planting material.
    evidence:
    - source_id: kalro-cowpea-2019
      relation: supports
      locator: §1.1.2, printed p. 1
  - id: maryland-water
    kind: recommendation
    statement: In very hot, dry weather during flowering and podding, Maryland advises irrigating at the
      plant base.
    applicability:
      conditions: University of Maryland 2026 home-garden southern-pea guidance; warm-season soil production
        for seeds.
    evidence:
    - source_id: umd-southern-peas
      relation: supports
      locator: Growing and care of southern peas, Watering
  - id: excess-nitrogen
    kind: descriptive
    statement: Excess nitrogen can delay cowpea flowering and favor foliage at the expense of pods.
    applicability:
      conditions: University of Maryland 2026 home-garden southern-pea guidance; warm-season soil production
        for seeds.
    evidence:
    - source_id: umd-southern-peas
      relation: supports
      locator: Planting Southern pea facts, Fertilizer needs
  - id: weeding
    kind: recommendation
    statement: Weed cowpea early, avoid damaging shallow roots and avoid cultivation during flowering
      or when the field is wet.
    applicability:
      conditions: KALRO 2019 Kenyan soil-grown cowpea; select locally appropriate grain, leaf or dual-purpose
        planting material.
    evidence:
    - source_id: kalro-cowpea-2019
      relation: supports
      locator: §2.2.5.1, printed p. 6
  - id: cutworm-check
    kind: recommendation
    statement: Seedlings cut near ground level warrant looking in the nearby soil for cutworm larvae;
      KALRO recommends finding and destroying the larvae.
    applicability:
      conditions: KALRO 2019 Kenyan soil-grown cowpea; select locally appropriate grain, leaf or dual-purpose
        planting material.
    evidence:
    - source_id: kalro-cowpea-2019
      relation: supports
      locator: §2.3.1, Cut worms, printed p. 9
  - id: pod-borer-check
    kind: recommendation
    statement: Inspect cowpea buds and pods frequently for caterpillars and feeding damage; handpick and
      destroy observed pod-borer caterpillars.
    applicability:
      conditions: KALRO 2019 Kenyan soil-grown cowpea; select locally appropriate grain, leaf or dual-purpose
        planting material.
    evidence:
    - source_id: kalro-cowpea-2019
      relation: supports
      locator: §2.3.1, Pod-borers, printed p. 9
  - id: rotation
    kind: recommendation
    statement: Rotate cowpea with non-leguminous crops to help reduce pest and disease buildup.
    applicability:
      conditions: KALRO 2019 Kenyan soil-grown cowpea; select locally appropriate grain, leaf or dual-purpose
        planting material.
    evidence:
    - source_id: kalro-cowpea-2019
      relation: supports
      locator: §2.2.4, printed p. 6
  relations:
  - predicate: applies_to
    target: /crops/cowpea.md
---

# Care for and investigate cowpea

Use this after the selected [planting branch](plant-cowpea.md). Retain the [cowpea identity](../crops/cowpea.md), growth habit and intended leaves versus seeds. Combine source advice only as scoped below; no general drought-tolerance description means irrigation is never needed.

## Maintain the crop

<a id="water"></a>
WorldVeg emphasizes watering to establish cowpea and support leaf and seed production.[^worldveg-cowpea]

<a id="flower-moisture"></a>
KALRO identifies the period just before and during flowering as particularly sensitive to moisture shortage for pod set and filling.[^kalro-cowpea-2019]

<a id="maryland-water"></a>
In very hot, dry weather during flowering and podding, Maryland advises irrigating at the plant base.[^umd-southern-peas]

<a id="excess-nitrogen"></a>
Excess nitrogen can delay cowpea flowering and favor foliage at the expense of pods.[^umd-southern-peas]

<a id="weeding"></a>
Weed cowpea early, avoid damaging shallow roots and avoid cultivation during flowering or when the field is wet.[^kalro-cowpea-2019]

Editorial moisture check: examine the root-zone soil and recent rain before irrigating; keep establishment and a leaf-harvest crop supplied without leaving standing water. Adjust to soil drainage and weather rather than imposing a fixed daily volume. A seed crop's low-nitrogen guidance is not a measured fertilizer program for repeated leaf removal. Use the soil report and actual product label; if the leaf crop declines after repeated cuts, reassess nutrition and harvest intensity before another cut.

## Investigate a failed stand or damaged pods

<a id="cutworm-check"></a>
Seedlings cut near ground level warrant looking in the nearby soil for cutworm larvae; KALRO recommends finding and destroying the larvae.[^kalro-cowpea-2019]

<a id="pod-borer-check"></a>
Inspect cowpea buds and pods frequently for caterpillars and feeding damage; handpick and destroy observed pod-borer caterpillars.[^kalro-cowpea-2019]

A severed stem with a larva nearby supports a chewing-pest explanation; wilt or collapse with an intact stem needs a different root/moisture/disease investigation. Mark affected stations, remove confirmed larvae and check for newly cut plants on subsequent inspections. Do not treat every collapsed seedling as a cutworm case.

For damaged buds or pods, look for entry holes and actual caterpillars. Remove observed caterpillars and compare new damage at the next crop checks. If flowers drop without feeding damage, review soil moisture, recent heat/rain, growth stage and fertilizer history before selecting an insect response. If the cause remains unclear or damage continues, obtain local identification rather than selecting a pesticide from a historical manual. No chemical schedule or treatment efficacy is claimed here.

<a id="rotation"></a>
Rotate cowpea with non-leguminous crops to help reduce pest and disease buildup.[^kalro-cowpea-2019]

Keep observations, actions and subsequent damage separate in the garden record. [Harvest according to purpose](harvest-cowpea.md), and stop repeated leaf picking if the aim changes to grain or the plant cannot sustain it. Exact leaf-removal intensity and cultivar-specific recovery need local evidence. [Source limits](../sources/cowpea-research.md).


[^worldveg-cowpea]: [How to Grow Cowpea — AVRDC–The World Vegetable Center, Regional Center for Africa](https://avrdc.org/download/v4pp/training-farmers/1-6-other-gap/1-6-1-production-guides/Grow_Cowpea.pdf).
[^kalro-cowpea-2019]: [KCEP-CRAL Cowpeas Extension Manual — Esilaba et al., KALRO, April 2019](https://kalroerepository.kalro.org/bitstreams/b2cca6e1-20a6-47a2-bd46-f594fc0ad97d/download).
[^umd-southern-peas]: [Growing Southern Peas in a Home Garden — University of Maryland Extension, updated 25 March 2026](https://extension.umd.edu/resource/growing-southern-peas-home-garden).
