---
type: Guide
title: Turnip in Japanese field and container guidance
description: Takii small-turnip branches with distinct spacing, moisture and harvest decisions.
status: draft
sources:
- id: takii-kabu-manual
  title: Takii — カブ栽培マニュアル (undated)
  resource: https://www.takii.co.jp/tsk/manual/kabu.html
- id: takii-kabu-bag
  title: 'Takii — カブ: 袋栽培 (undated)'
  resource: https://www.takii.co.jp/tsk/fukuro/yasai/kabu.html
- id: takii-swan-planter
  title: 'Takii — はじめてプランター菜園: カブ スワン (undated)'
  resource: https://shop.takii.co.jp/simages/shop/selection/planter1107_03.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: growth-temperature
    kind: descriptive
    statement: Takii gives 15–20 °C as suitable for turnip growth.
    applicability:
      conditions: Takii Japanese small-turnip field guidance; not a Japan-wide calendar or cultivar performance
        trial.
    evidence:
    - source_id: takii-kabu-manual
      relation: supports
      locator: 生育 — 生育適温
    quantity:
      property: growth_temperature
      unit: degC
      min: 15
      max: 20
      basis: Supplier growth range, distinct from germination temperature; sensor location unspecified.
  - id: field-thin
    kind: descriptive
    statement: Takii finishes small field turnips at 10–12 cm spacing when plants have 3–4 true leaves.
    applicability:
      conditions: Takii Japanese small-turnip field guidance; not a Japan-wide calendar or cultivar performance
        trial.
    evidence:
    - source_id: takii-kabu-manual
      relation: supports
      locator: 小～中カブの間引きと生育 — 間引き, third thinning
    quantity:
      property: final_plant_spacing
      unit: cm
      min: 10
      max: 12
      basis: Small field turnips at final thinning; not bag layout.
  - id: splitting
    kind: descriptive
    statement: Takii links splitting with delayed harvest and early moisture shortage followed by later
      rapid swelling.
    applicability:
      conditions: Takii Japanese small-turnip field guidance; not a Japan-wide calendar or cultivar performance
        trial.
    evidence:
    - source_id: takii-kabu-manual
      relation: supports
      locator: カブの裂根の原因
  - id: bag-thin
    kind: descriptive
    statement: Takii’s bag method thins to 5–6 cm at 4–5 true leaves.
    applicability:
      conditions: Takii small-turnip bag method, separate from field and planter routes.
    evidence:
    - source_id: takii-kabu-bag
      relation: supports
      locator: 間引き、追肥
    quantity:
      property: final_bag_plant_spacing
      unit: cm
      min: 5
      max: 6
      basis: Third thinning stage; harvest proceeds progressively.
  - id: bag-pick
    kind: descriptive
    statement: Takii harvests rounded bag-grown roots progressively rather than all at once.
    applicability:
      conditions: Small-turnip bag method; no universal harvest date.
    evidence:
    - source_id: takii-kabu-bag
      relation: supports
      locator: 収穫
  - id: planter-water
    kind: descriptive
    statement: For Swan planters, Takii waters thoroughly after the medium surface dries, then waits for
      drying again.
    applicability:
      conditions: Swan turnip planter guidance; not a fixed watering frequency.
    evidence:
    - source_id: takii-swan-planter
      relation: supports
      locator: 水やり
  - id: planter-harvest
    kind: descriptive
    statement: Takii uses about 5 cm root diameter as Swan’s small-turnip harvest cue.
    applicability:
      conditions: Swan planter crop harvested small; not all turnip purposes.
    evidence:
    - source_id: takii-swan-planter
      relation: supports
      locator: 収穫, prose after illustrations
    quantity:
      property: small_root_harvest_diameter
      unit: cm
      value: 5
      basis: Approximate diameter, not plant height.
---

# Turnip in Japanese field and container guidance

Use this regional guide from the [turnip hub](../crops/turnip.md) when choosing a Japanese small-root route. It preserves distinct supplier methods; it does not replace the UK calendar with an inferred Osaka calendar. Select a locally applicable cultivar packet before sowing.

## Field branch

<a id="growth-temperature"></a>
Takii gives 15–20 °C as suitable for turnip growth.[^takii-kabu-manual]

<a id="field-thin"></a>
Takii finishes small field turnips at 10–12 cm spacing when plants have 3–4 true leaves.[^takii-kabu-manual]

<a id="splitting"></a>
Takii links splitting with delayed harvest and early moisture shortage followed by later rapid swelling.[^takii-kabu-manual]

Do not interpret a suitable growth temperature as an automatic greenhouse controller program. For splitting, record root size, time since readiness and the sequence of dry and wet soil conditions. Compare future roots after improving moisture consistency and harvest timing; split tissue is not claimed to repair. Other causes require diagnosis.

## Bag branch

<a id="bag-thin"></a>
Takii’s bag method thins to 5–6 cm at 4–5 true leaves.[^takii-kabu-bag]

<a id="bag-pick"></a>
Takii harvests rounded bag-grown roots progressively rather than all at once.[^takii-kabu-bag]

The tighter bag spacing is tied to its staged picking method. Do not average it with field spacing or call it contradictory without matching crop size and system. Bag geometry, medium and the linked daikon care instructions remain follow-up work before this becomes a complete bag procedure.

## Swan planter branch

<a id="planter-water"></a>
For Swan planters, Takii waters thoroughly after the medium surface dries, then waits for drying again.[^takii-swan-planter]

<a id="planter-harvest"></a>
Takii uses about 5 cm root diameter as Swan’s small-turnip harvest cue.[^takii-swan-planter]

The supplier names スワン (Swan), but this guide does not establish a tested cultivar advantage or complete packet. Its thinning paragraph has ambiguous timing/leaf-stage text; those settings are withheld. Fertilizer formulation and container geometry are not established here, so its mass instruction is not a portable fertilizer recipe.

For a maintained physical lifting action, see [harvest turnips](../procedures/harvest-turnip.md#lift); applying it here is a disclosed transfer. [Source inspection](../sources/turnip-research.md) records limits. Protected, hydroponic, aquaponic and aeroponic routes remain open, as do climate-specific Japanese sowing windows.


[^takii-kabu-manual]: [Takii — カブ栽培マニュアル (undated)](https://www.takii.co.jp/tsk/manual/kabu.html).
[^takii-kabu-bag]: [Takii — カブ: 袋栽培 (undated)](https://www.takii.co.jp/tsk/fukuro/yasai/kabu.html).
[^takii-swan-planter]: [Takii — はじめてプランター菜園: カブ スワン (undated)](https://shop.takii.co.jp/simages/shop/selection/planter1107_03.html).
