---
type: Guide
title: Japanese mustard harvest-size choices
description: Staged thinning and whole-plant harvest distinct from repeated outer-leaf picking.
status: draft
sources:
- id: ja-karashina2022
  title: 'Jiro Narimatsu, JA Atsugi — Karashina: enjoy the pungency (June 2022)'
  resource: https://www.ja-atsugi.or.jp/learn/garden/kateisaien/2022/06.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: first-thin
    kind: recommendation
    statement: For direct sowing, thin at 2–3 true leaves to 5–6 cm between plants.
    applicability:
      conditions: JA Atsugi Japanese home-garden karashina guidance, June 2022; harvest-size branches,
        not a universal mustard layout.
    evidence:
    - source_id: ja-karashina2022
      relation: supports
      locator: 間引き (Thinning), first step
    quantity:
      property: first_thinning_spacing
      unit: cm
      min: 5
      max: 6
      basis: At 2–3 true leaves.
  - id: second-thin
    kind: recommendation
    statement: At 5–6 true leaves, thin to about 10 cm; later harvest alternate plants young, or start
      with about 20 cm spacing for large plants.
    applicability:
      conditions: JA Atsugi Japanese home-garden karashina guidance, June 2022; harvest-size branches,
        not a universal mustard layout.
    evidence:
    - source_id: ja-karashina2022
      relation: supports
      locator: 間引き (Thinning), remaining steps
    quantity:
      property: second_thinning_spacing
      unit: cm
      value: 10
      basis: Approximate spacing at 5–6 true leaves; large-plant branch about 20 cm.
  - id: harvest
    kind: recommendation
    statement: Begin young-plant harvest around 20 cm tall; for large plants, cut at the base at 30–40
      cm tall.
    applicability:
      conditions: JA Atsugi Japanese home-garden karashina guidance, June 2022; harvest-size branches,
        not a universal mustard layout.
    evidence:
    - source_id: ja-karashina2022
      relation: supports
      locator: 収穫 (Harvest)
    quantity:
      property: large_plant_harvest_height
      unit: cm
      min: 30
      max: 40
      basis: Whole-plant height before base cut; young-plant branch around 20 cm.
  - id: protect
    kind: recommendation
    statement: Cover after sowing with insect netting or nonwoven fabric; winter fabric cover reduces
      frost injury to leaves.
    applicability:
      conditions: JA Atsugi Japanese home-garden karashina guidance, June 2022; harvest-size branches,
        not a universal mustard layout.
    evidence:
    - source_id: ja-karashina2022
      relation: supports
      locator: 病害虫防除 (Pests); 管理 (Management)
---

# Japanese mustard harvest-size choices

Use this reference when choosing a harvest purpose for [mustard greens](../crops/mustard-greens.md). The Japanese article discusses nonheading karashina with several named examples. It does not assign one identical response to all cultivars.

<a id="first-thin"></a>
For direct sowing, thin at 2–3 true leaves to 5–6 cm between plants.[^ja-karashina2022]

<a id="second-thin"></a>
At 5–6 true leaves, thin to about 10 cm; later harvest alternate plants young, or start with about 20 cm spacing for large plants.[^ja-karashina2022]

<a id="harvest"></a>
Begin young-plant harvest around 20 cm tall; for large plants, cut at the base at 30–40 cm tall.[^ja-karashina2022]

<a id="protect"></a>
Cover after sowing with insect netting or nonwoven fabric; winter fabric cover reduces frost injury to leaves.[^ja-karashina2022]

## Keep branches distinct

This large-plant base cut differs from the [Utah outer-leaf task](../procedures/harvest-mustard-greens.md). Record whether you remove a whole plant or retain it for more leaves; no repeat harvest is guaranteed by the base-cut instruction. The [Aka Ōba Takana layout](../cultivars/mustard-aka-oba-takana.md) is a separate named supplier branch.

These are harvest-size decisions, not a complete sowing procedure. Obtain actual seed depth, an applicable regional sowing window, row/bed geometry, irrigation and soil/product nutrient plan before execution. Do not convert the article’s linear-bed fertilizer basis to an area rate without resolving geometry. The [source notes](../sources/mustard-greens-research.md#japan) identify the inspected text and uninspected diagrams.

Editorial follow-up: record leaf stage at thinning, remaining plant spacing and height at harvest. If plants flower before the chosen size, compare cultivar and local season rather than assuming wider spacing alone resolves the problem. Containers and controlled systems remain separate research tasks.


[^ja-karashina2022]: [Jiro Narimatsu, JA Atsugi — Karashina: enjoy the pungency (June 2022)](https://www.ja-atsugi.or.jp/learn/garden/kateisaien/2022/06.html).
