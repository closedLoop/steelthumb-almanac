---
type: Procedure
title: 'Raise napa cabbage in nursery pots: Japanese alternatives'
description: Separate Sakata and JA Kyoto nursery branches with staged thinning and transplant handling.
status: draft
sources:
- id: sakata-hakusai-lesson-2025
  title: Sakata 園芸通信 — ハクサイの育て方・栽培方法 (updated 13 May 2025)
  resource: https://sakata-tsushin.com/lesson-vegetable/detail_15/
- id: ja-kyoto-hakusai-2024
  title: JA Kyoto — 「ハクサイ」の栽培について, 西原尚子, Vol. 267 (August 2024)
  resource: https://jakyoto.com/garden/267-hakusai/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: 'Use 7–9 cm nursery pots: sow 5–6 separated seeds with about 5 mm cover, lightly firmed.'
    applicability:
      conditions: Sakata Japanese general hakusai home-garden lesson; nursery pots for ground planting,
        not named Tiny Shushu directions or container finishing.
    evidence:
    - source_id: sakata-hakusai-lesson-2025
      relation: supports
      locator: 畑の準備・種まき
    quantity:
      property: seed_cover
      value: 5
      unit: mm
      basis: Approximate covering thickness, not the separately described sowing depression depth.
  - id: thin
    kind: recommendation
    statement: Thin to 3–4 seedlings at open cotyledons, then two at two true leaves.
    applicability:
      conditions: Sakata Japanese general hakusai home-garden lesson; nursery pots for ground planting,
        not named Tiny Shushu directions or container finishing.
    evidence:
    - source_id: sakata-hakusai-lesson-2025
      relation: supports
      locator: 発芽・間引き、定植までの栽培管理
  - id: plant
    kind: recommendation
    statement: Transplant both seedlings at 4–5 true leaves; retain one healthy plant at 6–7 true leaves.
    applicability:
      conditions: Sakata Japanese general hakusai home-garden lesson; nursery pots for ground planting,
        not named Tiny Shushu directions or container finishing.
    evidence:
    - source_id: sakata-hakusai-lesson-2025
      relation: supports
      locator: 発芽・間引き、定植までの栽培管理
    quantity:
      property: pot_transplant_true_leaves
      min: 4
      max: 5
      unit: leaf
      basis: General two-seedling pot branch; later thinning is a separate stage.
  - id: water
    kind: recommendation
    statement: Water pots thoroughly the previous day to preserve rootballs; water after transplanting
      if soil is dry.
    applicability:
      conditions: Sakata Japanese general hakusai home-garden lesson; nursery pots for ground planting,
        not named Tiny Shushu directions or container finishing.
    evidence:
    - source_id: sakata-hakusai-lesson-2025
      relation: supports
      locator: 間引きで残す株の根を傷めないように！
  - id: kyoto-sow
    kind: recommendation
    statement: Sow 3–4 seeds in a 9 cm pot of seed-sowing medium, with thin cover.
    applicability:
      conditions: JA Kyoto August 2024 general hakusai nursery and ground planting; single-seedling branch,
        not Tiny Shushu-specific guidance.
    evidence:
    - source_id: ja-kyoto-hakusai-2024
      relation: supports
      locator: １．苗作り
  - id: kyoto-thin
    kind: recommendation
    statement: Thin to two as true leaves emerge, then one at 2–3 true leaves.
    applicability:
      conditions: JA Kyoto August 2024 general hakusai nursery and ground planting; single-seedling branch,
        not Tiny Shushu-specific guidance.
    evidence:
    - source_id: ja-kyoto-hakusai-2024
      relation: supports
      locator: １．苗作り
  - id: kyoto-plant
    kind: recommendation
    statement: Transplant at 4–5 true leaves; space early types 40 cm apart and mid/late types 50 cm.
    applicability:
      conditions: JA Kyoto August 2024 general hakusai nursery and ground planting; single-seedling branch,
        not Tiny Shushu-specific guidance.
    evidence:
    - source_id: ja-kyoto-hakusai-2024
      relation: supports
      locator: ３．定植
    quantity:
      property: transplant_true_leaves
      min: 4
      max: 5
      unit: leaf
      basis: JA Kyoto single-seedling nursery branch.
  - id: kyoto-roots
    kind: recommendation
    statement: Keep the rootball intact, plant shallowly and water thoroughly after planting.
    applicability:
      conditions: JA Kyoto August 2024 general hakusai nursery and ground planting; single-seedling branch,
        not Tiny Shushu-specific guidance.
    evidence:
    - source_id: ja-kyoto-hakusai-2024
      relation: supports
      locator: ３．定植
  relations:
  - predicate: applies_to
    target: /crops/napa-cabbage.md
---

# Raise napa cabbage in nursery pots: Japanese alternatives

Choose one of these general Japanese pot-raised [napa](../crops/napa-cabbage.md) branches. Before sowing, obtain labeled heading seed, a locally suitable sowing window, nursery medium and a prepared planting site with a documented spacing, fertility and irrigation plan. Those inputs are not established by the pot method alone. Keep the seed packet and chosen protocol with the growing record.

## Sakata: transplant two, then select one

<a id="sow"></a>
Use 7–9 cm nursery pots: sow 5–6 separated seeds with about 5 mm cover, lightly firmed.[^sakata-hakusai-lesson-2025]

<a id="thin"></a>
Thin to 3–4 seedlings at open cotyledons, then two at two true leaves.[^sakata-hakusai-lesson-2025]

<a id="plant"></a>
Transplant both seedlings at 4–5 true leaves; retain one healthy plant at 6–7 true leaves.[^sakata-hakusai-lesson-2025]

<a id="water"></a>
Water pots thoroughly the previous day to preserve rootballs; water after transplanting if soil is dry.[^sakata-hakusai-lesson-2025]

The pot diameter is a nursery input, not a finishing-container recommendation. Count true leaves separately from cotyledons. Cover thickness is not a transplant burial depth. Do not replace the [Tiny Shushu nursery stages](../cultivars/napa-tiny-shushu.md) with this general method merely because the supplier is the same. The [Japanese establishment guide](../guides/napa-japanese-establishment.md) explains other nursery and seasonal branches; it is not a list of interchangeable settings.

## JA Kyoto: select one before transplanting

<a id="kyoto-sow"></a>
Sow 3–4 seeds in a 9 cm pot of seed-sowing medium, with thin cover.[^ja-kyoto-hakusai-2024]

<a id="kyoto-thin"></a>
Thin to two as true leaves emerge, then one at 2–3 true leaves.[^ja-kyoto-hakusai-2024]

<a id="kyoto-plant"></a>
Transplant at 4–5 true leaves; space early types 40 cm apart and mid/late types 50 cm.[^ja-kyoto-hakusai-2024]

<a id="kyoto-roots"></a>
Keep the rootball intact, plant shallowly and water thoroughly after planting.[^ja-kyoto-hakusai-2024]

Keep the Kyoto sequence together: it does not instruct transplanting the pair retained in Sakata’s branch. The maturity-class spacing is a within-row interval, not a row-spacing or density specification. “Shallowly” is qualitative; do not turn it into an invented number of centimetres above or below the nursery surface. Select a documented local field arrangement before planting.

## Follow-up and unresolved inputs

Record actual emergence and leaf stages. After planting, check survival, rootball stability and continued leaf growth before the final thinning decision. If seedlings stall, check the recorded nursery moisture and planting conditions before changing nutrition. For stalk formation versus poor heading, use the [existing investigation](sow-napa-cabbage-uk.md#investigate), retaining regional applicability; persistent collapse or lesions need local diagnosis. These observations are editorial follow-up, not a demonstrated outcome.

This task supplies two distinct nursery sequences. Kyoto identifies seed-sowing medium as a category, not a formulation or feeding schedule. Environmental controls, hardening, exact planting depth, row geometry and local nutrient inputs still require an applicable plan. Do not infer that two transplanted seedlings mean two marketable heads per station. Continue toward [head harvest](harvest-napa-cabbage.md) only within the separately documented field route. No fertilizer-handful prescription, pesticide recommendation, maturity guarantee or storage procedure is adopted. [Inspection notes](../sources/napa-research.md#sakata-pot-lesson).

[^sakata-hakusai-lesson-2025]: [Sakata 園芸通信 — ハクサイの育て方・栽培方法 (updated 13 May 2025)](https://sakata-tsushin.com/lesson-vegetable/detail_15/).

[^ja-kyoto-hakusai-2024]: [JA Kyoto — 「ハクサイ」の栽培について, 西原尚子, Vol. 267 (August 2024)](https://jakyoto.com/garden/267-hakusai/).
