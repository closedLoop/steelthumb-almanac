---
type: Procedure
title: Tend and investigate African nightshade
description: Soil-led care and a scoped seedling-damage investigation for cultivated leaf crops.
status: draft
sources:
- id: afa-nightshade
  title: Kenya Agriculture and Food Authority, Horticultural Crops Directorate — African Nightshade (Solanum
    spp.) Growers Manual; publication date unspecified
  resource: https://www.afa.go.ke/wp-content/uploads/2025/05/African-Nigntshades-Growers-Manual.pdf
- id: shep-nightshade2019
  title: MOALF, AFA/HCD and JICA, SHEP PLUS — Black Nightshade Production, revised 2019, Version 6
  resource: https://www.jica.go.jp/project/english/kenya/015/materials/c8h0vm0000f7o8cj-att/materials_19.pdf
- id: worldveg-kenya2024
  title: 'Nancy Rapando, Lukas Pawera, Martin Barare, Carolyne Wangungu and Srinivasan Ramasamy — Agroecological
    vegetable production: A field manual for Kenya, June 2024, WorldVeg Publication 24-1077'
  resource: https://worldveg.org/wp-content/uploads/2024/06/24-1077_Agroecology-Kenya_compressed-82.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soil-test
    kind: recommendation
    statement: AFA recommends testing soil before choosing fertilizer and manure applications.
    applicability:
      conditions: Identified cultivated African-nightshade vegetable seed for leaves in East African open-ground
        guidance. Species and local selection must be recorded; no wild-plant identification, berry, microgreen
        or raw-leaf food-use claim.
    evidence:
    - source_id: afa-nightshade
      relation: supports
      locator: Printed page 2, Soil testing
  - id: water
    kind: recommendation
    statement: Irrigate when rainfall is absent to maintain regular water supply.
    applicability:
      conditions: Identified cultivated African-nightshade vegetable seed for leaves in East African open-ground
        guidance. Species and local selection must be recorded; no wild-plant identification, berry, microgreen
        or raw-leaf food-use claim.
    evidence:
    - source_id: afa-nightshade
      relation: supports
      locator: Printed page 3, Fertilizer application and Irrigation
  - id: weed
    kind: recommendation
    statement: Keep the crop weed-free using mechanical control.
    applicability:
      conditions: Identified cultivated African-nightshade vegetable seed for leaves in East African open-ground
        guidance. Species and local selection must be recorded; no wild-plant identification, berry, microgreen
        or raw-leaf food-use claim.
    evidence:
    - source_id: afa-nightshade
      relation: supports
      locator: Printed page 3, Weeding
  - id: cutworm
    kind: descriptive
    statement: Cutworms may sever seedlings at ground level and hide in nearby soil.
    applicability:
      conditions: Identified cultivated African-nightshade vegetable seed for leaves in East African open-ground
        guidance. Species and local selection must be recorded; no wild-plant identification, berry, microgreen
        or raw-leaf food-use claim.
    evidence:
    - source_id: shep-nightshade2019
      relation: supports
      locator: PDF page 34, slide 16/23, Cutworm
  - id: hand-remove
    kind: recommendation
    statement: For cutworms found near damaged seedlings, SHEP recommends hand removal, especially early
      in infestation.
    applicability:
      conditions: Identified cultivated African-nightshade vegetable seed for leaves in East African open-ground
        guidance. Species and local selection must be recorded; no wild-plant identification, berry, microgreen
        or raw-leaf food-use claim.
    evidence:
    - source_id: shep-nightshade2019
      relation: supports
      locator: PDF page 34, slide 16/23, Management/control
  - id: waterlogging
    kind: recommendation
    statement: WorldVeg advises regular watering during dry periods while avoiding waterlogging.
    applicability:
      conditions: 2024 Kenyan African-nightshade group guidance; soil-specific volume/frequency and drainage
        thresholds remain unspecified.
    evidence:
    - source_id: worldveg-kenya2024
      relation: supports
      locator: Printed page 17 (PDF page 21), African nightshade, Soil, nutrient, and water management
  relations:
  - predicate: applies_to
    target: ../crops/african-nightshade-vegetables.md
---

# Tend and investigate African nightshade

Use established, identified [leaf-vegetable plants](../crops/african-nightshade-vegetables.md). The combination below is an editorial synthesis of Kenyan extension guidance with the WorldVeg establishment branch, not a trial of the combined route.

<a id="soil-test"></a>
AFA recommends testing soil before choosing fertilizer and manure applications.[^afa-nightshade]

<a id="water"></a>
Irrigate when rainfall is absent to maintain regular water supply.[^afa-nightshade]

<a id="weed"></a>
Keep the crop weed-free using mechanical control.[^afa-nightshade]

<a id="cutworm"></a>
Cutworms may sever seedlings at ground level and hide in nearby soil.[^shep-nightshade2019]

<a id="hand-remove"></a>
For cutworms found near damaged seedlings, SHEP recommends hand removal, especially early in infestation.[^shep-nightshade2019]

<a id="waterlogging"></a>
WorldVeg advises regular watering during dry periods while avoiding waterlogging.[^worldveg-kenya2024]

## Check before responding

Editorial investigation: distinguish a bitten/severed stem from an intact but wilted seedling. Inspect the damaged plant and surrounding soil before attributing the loss to cutworms. Record visible damage, any caterpillar found, bed moisture and recent conditions. After supported removal, observe whether fresh damage continues. Unexplained collapse or lesions require local diagnosis; these signs alone do not establish a pest or disease identity.

Water volume and frequency remain local inputs; no universal schedule is inferred from annual rainfall. Use soil-test interpretation and actual product/compost information for nutrient decisions; no generic manure rate or historic pesticide instruction is imported. Record input and symptom changes, including failures. Continue to [leaf harvest](harvest-african-nightshade-leaves.md).


[^afa-nightshade]: [Kenya Agriculture and Food Authority, Horticultural Crops Directorate — African Nightshade (Solanum spp.) Growers Manual; publication date unspecified](https://www.afa.go.ke/wp-content/uploads/2025/05/African-Nigntshades-Growers-Manual.pdf).
[^shep-nightshade2019]: [MOALF, AFA/HCD and JICA, SHEP PLUS — Black Nightshade Production, revised 2019, Version 6](https://www.jica.go.jp/project/english/kenya/015/materials/c8h0vm0000f7o8cj-att/materials_19.pdf).

[^worldveg-kenya2024]: [Nancy Rapando, Lukas Pawera, Martin Barare, Carolyne Wangungu and Srinivasan Ramasamy — Agroecological vegetable production: A field manual for Kenya, June 2024, WorldVeg Publication 24-1077](https://worldveg.org/wp-content/uploads/2024/06/24-1077_Agroecology-Kenya_compressed-82.pdf).
