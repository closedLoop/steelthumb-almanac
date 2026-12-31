---
type: Procedure
title: 'Raise napa cabbage in nursery pots: Sakata home-garden branch'
description: Sowing, staged thinning and transplant handling for a Japanese general nursery method.
status: draft
sources:
- id: sakata-hakusai-lesson-2025
  title: Sakata 園芸通信 — ハクサイの育て方・栽培方法 (updated 13 May 2025)
  resource: https://sakata-tsushin.com/lesson-vegetable/detail_15/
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
  relations:
  - predicate: applies_to
    target: /crops/napa-cabbage.md
---

# Raise napa cabbage in nursery pots: Sakata home-garden branch

Use this task for the general Japanese pot-raised [napa](../crops/napa-cabbage.md) branch. Before sowing, obtain labeled heading seed, a locally suitable sowing window, nursery medium and a prepared planting site with a documented spacing, fertility and irrigation plan. Those inputs are not established by the pot method alone. Keep the seed packet and chosen protocol with the growing record.

## Sow, thin and plant

<a id="sow"></a>
Use 7–9 cm nursery pots: sow 5–6 separated seeds with about 5 mm cover, lightly firmed.[^sakata-hakusai-lesson-2025]

<a id="thin"></a>
Thin to 3–4 seedlings at open cotyledons, then two at two true leaves.[^sakata-hakusai-lesson-2025]

<a id="plant"></a>
Transplant both seedlings at 4–5 true leaves; retain one healthy plant at 6–7 true leaves.[^sakata-hakusai-lesson-2025]

<a id="water"></a>
Water pots thoroughly the previous day to preserve rootballs; water after transplanting if soil is dry.[^sakata-hakusai-lesson-2025]

The pot diameter is a nursery input, not a finishing-container recommendation. Count true leaves separately from cotyledons. Cover thickness is not a transplant burial depth. Do not replace the [Tiny Shushu nursery stages](../cultivars/napa-tiny-shushu.md) with this general method merely because the supplier is the same. The [Japanese establishment guide](../guides/napa-japanese-establishment.md) explains other nursery and seasonal branches; it is not a list of interchangeable settings.

## Follow-up and unresolved inputs

Record actual emergence and leaf stages. After planting, check survival, rootball stability and continued leaf growth before the final thinning decision. If seedlings stall, check the recorded nursery moisture and planting conditions before changing nutrition. For stalk formation versus poor heading, use the [existing investigation](sow-napa-cabbage-uk.md#investigate), retaining regional applicability; persistent collapse or lesions need local diagnosis. These observations are editorial follow-up, not a demonstrated outcome.

This task resolves sowing cover and staged pot handling for one general branch. Nursery medium, environmental controls, hardening, exact planting depth, bed geometry and local nutrient inputs still require an applicable plan. Do not infer that two transplanted seedlings mean two marketable heads per station. Continue toward [head harvest](harvest-napa-cabbage.md) only within the separately documented field route. No fertilizer-handful prescription, pesticide recommendation, maturity guarantee or storage procedure is adopted. [Inspection notes](../sources/napa-research.md#sakata-pot-lesson).

[^sakata-hakusai-lesson-2025]: [Sakata 園芸通信 — ハクサイの育て方・栽培方法 (updated 13 May 2025)](https://sakata-tsushin.com/lesson-vegetable/detail_15/).
