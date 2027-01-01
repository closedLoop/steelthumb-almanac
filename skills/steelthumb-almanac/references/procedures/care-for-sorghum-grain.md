---
type: Procedure
title: Care for grain sorghum and investigate damaged shoots
description: Scope fertilizer products, mechanical weeding and flowering-stage water needs.
status: draft
sources:
- id: nigeria-sorghum
  title: Ajeigbe et al. 2020 — Sorghum production in North East Nigeria
  resource: https://www.researchgate.net/publication/349733998_Handbook_on_Sorghum_production
- id: fibl-sorghum-weed
  title: FiBL Organic Africa — Proper weed management
  resource: https://www.organic-africa.net/organic-agriculture/organic-agriculture/crop-management/sorghum/proper-weed-management.html
- id: fibl-sorghum-water
  title: FiBL Organic Africa — Proper water management
  resource: https://www.organic-africa.net/organic-agriculture/organic-agriculture/crop-management/sorghum/proper-water-management.html
- id: uganda-sorghum
  title: Lubadde et al. 2019 — Sorghum Production Handbook for Uganda
  resource: https://nru.uncst.go.ug/server/api/core/bitstreams/88a89fa4-1f85-4e85-841c-f7a34c3d2721/content
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: basal
    kind: recommendation
    statement: The Nigerian guide gives 200 kg/ha of 15:15:15 fertilizer at planting.
    applicability:
      conditions: Northeastern Nigeria 2020 handbook; sole grain crop with sufficient soil moisture.
    evidence:
    - source_id: nigeria-sorghum
      relation: supports
      locator: 2.10 Fertilization
    quantity:
      property: basal_fertilizer_product_rate
      unit: kg/ha
      value: 200
      basis: Mass of 15:15:15 product, not elemental N.
  - id: topdress
    kind: recommendation
    statement: It adds 100 kg/ha urea before flowering with good soil moisture.
    applicability:
      conditions: Northeastern Nigeria 2020 handbook; sole grain crop with sufficient soil moisture.
    evidence:
    - source_id: nigeria-sorghum
      relation: supports
      locator: 2.10 Fertilization
    quantity:
      property: urea_product_rate
      unit: kg/ha
      value: 100
      basis: Urea product mass; not 100 kg elemental nitrogen.
  - id: weed-stage
    kind: recommendation
    statement: FiBL advises waiting until three leaves before mechanical weeding after crop emergence.
    applicability:
      conditions: Post-emergence mechanical operation; not permission to ignore pre-sowing weeds.
    evidence:
    - source_id: fibl-sorghum-weed
      relation: supports
      locator: b) Mechanical control
    quantity:
      property: mechanical_weeding_leaf_stage
      unit: leaf
      value: 3
      basis: Crop leaf stage; hand identification and observation can occur earlier.
  - id: water
    kind: recommendation
    statement: When irrigation water is limited, prioritize avoiding water deficit during flowering.
    applicability:
      conditions: African field sorghum; not a volume or frequency recipe.
    evidence:
    - source_id: fibl-sorghum-water
      relation: supports
      locator: Use of irrigation, final paragraph
  - id: shoot-fly
    kind: descriptive
    statement: Shoot-fly larvae damage the shoot base, producing a wilted or dead central shoot.
    applicability:
      conditions: Ugandan diagnostic orientation; symptom alone does not confirm the insect.
    evidence:
    - source_id: uganda-sorghum
      relation: supports
      locator: 4.2.2 Sorghum shoot fly, printed page 27 (PDF page 36)
  relations:
  - predicate: applies_to
    target: /crops/sorghum-grain.md
---

# Care for grain sorghum and investigate damaged shoots

Entry: established grain sorghum with sowing date, cultivar and selected route recorded. Before applying the source's blanket fertilizer program, confirm its suitability with local soil advice and the actual product labels. Measure plot area and product mass; do not apply hectare quantities directly to a garden bed. A different analysis is not an equal-mass substitute.

<a id="basal"></a>
The Nigerian guide gives 200 kg/ha of 15:15:15 fertilizer at planting.[^nigeria-sorghum]

<a id="topdress"></a>
It adds 100 kg/ha urea before flowering with good soil moisture.[^nigeria-sorghum]

<a id="weed-stage"></a>
FiBL advises waiting until three leaves before mechanical weeding after crop emergence.[^fibl-sorghum-weed]

<a id="water"></a>
When irrigation water is limited, prioritize avoiding water deficit during flowering.[^fibl-sorghum-water]

<a id="shoot-fly"></a>
Shoot-fly larvae damage the shoot base, producing a wilted or dead central shoot.[^uganda-sorghum]

The Nigerian program is one regional option, not an organic microdosing recipe. Do not add cork-based microdoses from another chapter on top of it. Exact fertilizer placement distance, local nutrient adjustment and irrigation amounts remain product/site inputs. The Ugandan handbook's ambiguous compound labels and incomplete microdose denominator are not used to fill those gaps.

Editorial care sequence: inspect weeds and crop stage, identify grass seedlings before removing them, and use the selected mechanical method only at its supported stage. Recheck weed growth and stand damage afterwards. Monitor crop stage and soil moisture as flowering approaches; obtain a local water-delivery plan if rainfall fails rather than converting a whole-season water requirement into one irrigation.

For Sudan, see the separately scoped [Wad Meskin hand-weeding account](../guides/sorghum-wad-meskin-context.md#hand-weeding); it does not replace the mechanical-stage guidance above.

## Investigate a failed growing point

Compare a dead central shoot with whole-plant wilt and with simple missing emergence. Inspect affected and neighboring plants for shoot-base damage or insects, record stage and distribution and seek local diagnosis before choosing a treatment. The symptom above is a candidate explanation, not proof from appearance. Record the response recommended after diagnosis and compare later growth without claiming the dead shoot recovered.

No historical pesticide program, complete pest differential or bird-exclusion method is authored here. Escalate unexplained head damage before combining it with the food harvest. [Harvest](harvest-sorghum-grain.md) · [Crop](../crops/sorghum-grain.md).


[^nigeria-sorghum]: [Ajeigbe et al. 2020 — Sorghum production in North East Nigeria](https://www.researchgate.net/publication/349733998_Handbook_on_Sorghum_production).
[^fibl-sorghum-weed]: [FiBL Organic Africa — Proper weed management](https://www.organic-africa.net/organic-agriculture/organic-agriculture/crop-management/sorghum/proper-weed-management.html).
[^fibl-sorghum-water]: [FiBL Organic Africa — Proper water management](https://www.organic-africa.net/organic-agriculture/organic-agriculture/crop-management/sorghum/proper-water-management.html).
[^uganda-sorghum]: [Lubadde et al. 2019 — Sorghum Production Handbook for Uganda](https://nru.uncst.go.ug/server/api/core/bitstreams/88a89fa4-1f85-4e85-841c-f7a34c3d2721/content).
