---
type: Procedure
title: 'Plant white lupin: Lower Saxony field settings'
description: White-lupin establishment with viable-seed density and regional timing kept explicit.
status: draft
sources:
- id: white-practice
  title: Christine Arncken, Matthias Klaiss, Marina Wendling and Monika Messmer — Cultivation of white
    lupin, FiBL/Legumes Translated, 2020
  resource: https://legumehub.eu/is_article/cultivation-of-white-lupin/
- id: lower-saxony
  title: 'Landwirtschaftskammer Niedersachsen — Landessortenversuche 2025: Schmalblättrige/Blaue und Weiße
    Lupinen'
  resource: https://www.lwk-niedersachsen.de/lwk/news/43596_Landessortenversuche_2025_SchmalblaettrigeBlaue_und_Weisse_Lupinen
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: recommendation
    statement: Use healthy certified white-lupin seed to reduce seedborne anthracnose risk.
    applicability:
      conditions: White-lupin planting material; certification does not establish harvested food safety.
    evidence:
    - source_id: white-practice
      relation: supports
      locator: Decision-making aids, anthracnose
  - id: depth
    kind: recommendation
    statement: Lower Saxony advises lupin sowing 3–4 cm deep.
    applicability:
      conditions: Regional field advice, applied here to white lupin.
    evidence:
    - source_id: lower-saxony
      relation: supports
      locator: Anbau und Aussaat
    quantity:
      property: sowing_depth
      unit: cm
      min: 3
      max: 4
      basis: Seed placement below soil surface.
  - id: density
    kind: recommendation
    statement: For white lupin, Lower Saxony gives 50–60 germinable seeds/m², rising to 70 under less
      favourable conditions.
    applicability:
      conditions: Viable seed rate, not final plants/m² or raw seed count.
    evidence:
    - source_id: lower-saxony
      relation: supports
      locator: Anbau und Aussaat, white-lupin paragraph
    quantity:
      property: viable_seed_density
      unit: seed/m2
      min: 50
      max: 60
      basis: Baseline; conditional 70 remains in statement.
  - id: inoculation
    kind: recommendation
    statement: Use a lupin-compatible rhizobial inoculant, particularly on first-time lupin ground.
    applicability:
      conditions: Product strain, dose and handling require its current instructions.
    evidence:
    - source_id: lower-saxony
      relation: supports
      locator: Anbau und Aussaat, inoculation paragraph
  relations:
  - predicate: applies_to
    target: /crops/lupin-edible-cultivars.md
---

# Plant white lupin: Lower Saxony field settings

Obtain labeled white-lupin seed selected for the planned food chain, a germination result, local cultivar advice, soil analysis and a compatible inoculant. Arrange the [food-batch assessment](../guides/lupin-food-assessment.md) before assuming the crop will supply food.

<a id="material"></a>
Use healthy certified white-lupin seed to reduce seedborne anthracnose risk.[^white-practice]

<a id="depth"></a>
Lower Saxony advises lupin sowing 3–4 cm deep.[^lower-saxony]

<a id="density"></a>
For white lupin, Lower Saxony gives 50–60 germinable seeds/m², rising to 70 under less favourable conditions.[^lower-saxony]

<a id="inoculation"></a>
Use a lupin-compatible rhizobial inoculant, particularly on first-time lupin ground.[^lower-saxony]

The regional source's sowing window is mid-to-late March, extending into late April for white lupin; use local evidence outside that region. Confirm drainage, soil carbonate/pH suitability and nutrient needs before sowing. Row geometry and machinery or hand-weeding access remain site inputs; density alone does not specify them.

Editorial execution: measure the plot, determine the number of germinable seeds needed for the chosen density, and adjust the physical seed count using the seed lot's germination result. Do not confuse seed mass with seed count. Apply inoculant according to its label, sow at the adopted depth, cover, label and inspect emergence. Record sowing density and later stand separately.

The seed-health advice comes from the FiBL practice note; the numerical field settings come from Lower Saxony. This is a disclosed advisory combination, not a jointly tested package. Complete local watering, cultivar fit and equipment-specific layout still need resolution. Continue [care](care-for-white-lupin.md) and [harvest](harvest-white-lupin.md). [Crop hub](../crops/lupin-edible-cultivars.md).


[^white-practice]: [Christine Arncken, Matthias Klaiss, Marina Wendling and Monika Messmer — Cultivation of white lupin, FiBL/Legumes Translated, 2020](https://legumehub.eu/is_article/cultivation-of-white-lupin/).
[^lower-saxony]: [Landwirtschaftskammer Niedersachsen — Landessortenversuche 2025: Schmalblättrige/Blaue und Weiße Lupinen](https://www.lwk-niedersachsen.de/lwk/news/43596_Landessortenversuche_2025_SchmalblaettrigeBlaue_und_Weisse_Lupinen).
