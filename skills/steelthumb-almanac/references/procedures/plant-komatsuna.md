---
type: Procedure
title: Sow and establish komatsuna
description: Named Wakami soil-bed route, with Osaka alternatives and partial planter inputs.
status: draft
sources:
- id: osaka-leafy-2025
  title: 軟弱野菜における有機栽培マニュアル — Osaka Prefecture (March 2025)
  resource: https://www.pref.osaka.lg.jp/documents/7685/nannzyakuyasai.pdf
- id: sakata-wakami
  title: 寒くても伸びる小松菜「わかみ」— Sakata Seed, product 922707
  resource: https://www.sakataseed.co.jp/product/item/?code=922707
- id: takii-komatsuna
  title: タキイのコマツナ栽培マニュアル — Takii Seed
  resource: https://www.takii.co.jp/tsk/manual/komatsuna.html
- id: earth-komatsuna
  title: コマツナ（種）— Earth Garden planter guide
  resource: https://www.earth.jp/earthgarden/howto/yasai/komatsuna.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Osaka’s manual advises checking local air temperatures and using shading or heat-retention
      materials as needed, noting that September can still be hot.
    applicability:
      conditions: Japanese komatsuna leaf-and-petiole crop; source-specific soil production, not a worldwide
        calendar.
    evidence:
    - source_id: osaka-leafy-2025
      relation: supports
      locator: p. 3, ほ場準備（片付け）
  - id: soil
    kind: recommendation
    statement: Before planting, remove previous crop residues, clean used equipment and use soil analysis
      to plan nutrients; account for existing fertility and use fully matured compost.
    applicability:
      conditions: Japanese komatsuna leaf-and-petiole crop; source-specific soil production, not a worldwide
        calendar.
    evidence:
    - source_id: osaka-leafy-2025
      relation: supports
      locator: pp. 3–4, ほ場準備; 土づくり
  - id: wakami-sow
    kind: recommendation
    statement: For Wakami, Sakata specifies a bed about 1 m wide, rows 15 cm apart, sowing grooves about
      1 cm deep and seed about 1 cm apart; cover and firm lightly.
    applicability:
      conditions: Wakami supplier soil-bed instructions in Japan.
    evidence:
    - source_id: sakata-wakami
      relation: supports
      locator: タネまき (Sowing)
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: Approximate seed-groove depth; separate seed, row and bed dimensions retained in the statement.
  - id: germination
    kind: recommendation
    statement: Takii reports germination in 2–3 days after sowing at 20–25 °C, with slower emergence in
      colder conditions.
    applicability:
      conditions: General Takii komatsuna guidance; temperature measurement medium and cultivar are unspecified.
    evidence:
    - source_id: takii-komatsuna
      relation: supports
      locator: 発芽と抽苔 — 発芽適温
    quantity:
      property: germination_interval
      unit: day
      min: 2
      max: 3
      basis: From sowing under stated 20–25 °C germination conditions; not universal or Wakami-specific.
  - id: moist-seedbed
    kind: recommendation
    statement: Keep the seedbed from drying before emergence; Takii uses protective covers in cold periods
      and shading/heat protection for summer sowing.
    applicability:
      conditions: Japanese komatsuna leaf-and-petiole crop; source-specific soil production, not a worldwide
        calendar.
    evidence:
    - source_id: takii-komatsuna
      relation: supports
      locator: 播種 — タネまきのポイント
  - id: wakami-thin
    kind: recommendation
    statement: For Wakami, remove crowded or poorly growing seedlings at two to three true leaves to leave
      plants 5 cm apart.
    applicability:
      conditions: Wakami supplier soil-bed instructions in Japan.
    evidence:
    - source_id: sakata-wakami
      relation: supports
      locator: 栽培管理 (Crop management)
    quantity:
      property: final_plant_spacing
      unit: cm
      value: 5
      basis: Within-row distance at two to three true leaves.
  - id: osaka-thin
    kind: recommendation
    statement: Osaka’s hand-sown alternative thins to 2–3 cm at about two to two-and-a-half true leaves,
      then to 5–10 cm at three to four true leaves.
    applicability:
      conditions: Osaka regional manual alternative; do not add it as extra Wakami thinning stages.
    evidence:
    - source_id: osaka-leafy-2025
      relation: supports
      locator: p. 9, 間引き
    quantity:
      property: final_plant_spacing
      unit: cm
      min: 5
      max: 10
      basis: Final within-row spacing after the source’s second thinning; distinct from initial 2–3 cm.
  - id: planter
    kind: recommendation
    statement: Earth Garden recommends a standard planter at least 20 cm deep and 65 cm long with commercial
      vegetable-growing medium.
    applicability:
      conditions: Earth Garden container example, not a field-bed depth or verified fabric-bag specification.
    evidence:
    - source_id: earth-komatsuna
      relation: supports
      locator: 準備 — プランター; 野菜用の培養土
    quantity:
      property: minimum_container_depth
      unit: cm
      value: 20
      basis: Container depth; the separate recommended length is at least 65 cm.
  relations:
  - predicate: applies_to
    target: /crops/komatsuna.md
  - predicate: applies_to
    target: /cultivars/komatsuna-wakami.md
---

# Sow and establish komatsuna

Choose labeled seed and a season suited to the actual location. Have a prepared bed, water, a shallow groove-making tool and suitable crop protection available. The first route uses [Sakata Wakami](../cultivars/komatsuna-wakami.md); it does not assume all cultivars share that supplier’s disease or seasonal traits.

<a id="season"></a>
Osaka’s manual advises checking local air temperatures and using shading or heat-retention materials as needed, noting that September can still be hot.[^osaka-leafy-2025]

<a id="soil"></a>
Before planting, remove previous crop residues, clean used equipment and use soil analysis to plan nutrients; account for existing fertility and use fully matured compost.[^osaka-leafy-2025]

<a id="wakami-sow"></a>
For Wakami, Sakata specifies a bed about 1 m wide, rows 15 cm apart, sowing grooves about 1 cm deep and seed about 1 cm apart; cover and firm lightly.[^sakata-wakami]

<a id="germination"></a>
Takii reports germination in 2–3 days after sowing at 20–25 °C, with slower emergence in colder conditions.[^takii-komatsuna]

<a id="moist-seedbed"></a>
Keep the seedbed from drying before emergence; Takii uses protective covers in cold periods and shading/heat protection for summer sowing.[^takii-komatsuna]

<a id="wakami-thin"></a>
For Wakami, remove crowded or poorly growing seedlings at two to three true leaves to leave plants 5 cm apart.[^sakata-wakami]

Record the chosen route, seed lot, sowing conditions and emergence. If emergence is patchy, compare seedbed moisture and groove depth before resowing. The source’s germination interval is conditional, not a failure deadline in cold conditions. Use the [care procedure](care-for-komatsuna.md) for protection, nutrition and follow-up.

## Regional alternative

<a id="osaka-thin"></a>
Osaka’s hand-sown alternative thins to 2–3 cm at about two to two-and-a-half true leaves, then to 5–10 cm at three to four true leaves.[^osaka-leafy-2025]

This alternative belongs to Osaka’s general production manual. Choose it as a separate layout instead of averaging it with the named Wakami instructions. The manual’s row spacing and larger market harvest target do not prove a particular cultivar’s optimum density.

## Container research status

<a id="planter"></a>
Earth Garden recommends a standard planter at least 20 cm deep and 65 cm long with commercial vegetable-growing medium.[^earth-komatsuna]

The source also gives a two-row layout for a 60 cm planter, although its initial recommendation is at least 65 cm long. Its sowing directions combine a 3–5 mm groove with about 1 cm of covering soil; a single final seed depth cannot be inferred without an interpretation. Its fertilizer section combines an unspecified granular dose, a statement that only one top-dressing is needed, and later liquid feeding. This is not yet one calibrated pot protocol. Obtain the chosen seed packet’s sowing depth and the actual medium/fertilizer feeding schedule before adopting that branch. Ground irrigation cut-off rules are not transferred to pots.

Planter width, a complete layout, product-specific nutrition and moisture management need reconciliation. Fabric bags, greenhouses and nutrient-solution systems remain open. [Source comparison](../sources/komatsuna-japan-research.md) · [Crop hub](../crops/komatsuna.md).


[^osaka-leafy-2025]: [軟弱野菜における有機栽培マニュアル — Osaka Prefecture (March 2025)](https://www.pref.osaka.lg.jp/documents/7685/nannzyakuyasai.pdf).
[^sakata-wakami]: [寒くても伸びる小松菜「わかみ」— Sakata Seed, product 922707](https://www.sakataseed.co.jp/product/item/?code=922707).
[^takii-komatsuna]: [タキイのコマツナ栽培マニュアル — Takii Seed](https://www.takii.co.jp/tsk/manual/komatsuna.html).
[^earth-komatsuna]: [コマツナ（種）— Earth Garden planter guide](https://www.earth.jp/earthgarden/howto/yasai/komatsuna.html).
