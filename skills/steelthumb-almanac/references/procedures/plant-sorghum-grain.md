---
type: Procedure
title: Plant grain sorghum
description: Select a regional field route and retain depth and density differences.
status: draft
sources:
- id: fibl-sorghum-plant
  title: FiBL Organic Africa — Proper establishment of the crop
  resource: https://www.organic-africa.net/organic-agriculture/organic-agriculture/crop-management/sorghum/proper-establishment-of-the-crop.html
- id: nigeria-sorghum
  title: Ajeigbe et al. 2020 — Sorghum production in North East Nigeria
  resource: https://www.researchgate.net/publication/349733998_Handbook_on_Sorghum_production
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seedbed
    kind: recommendation
    statement: Prepare a fine seedbed and cultivate/plant before or at the onset of rains.
    applicability:
      conditions: FiBL African field guidance; local season must be identified.
    evidence:
    - source_id: fibl-sorghum-plant
      relation: supports
      locator: Opening establishment paragraphs
  - id: layout
    kind: recommendation
    statement: Use 75 cm rows and 25–30 cm between hills.
    applicability:
      conditions: Northeastern Nigeria 2020 handbook; sole grain crop with sufficient soil moisture.
    evidence:
    - source_id: nigeria-sorghum
      relation: supports
      locator: 2.8 Planting
    quantity:
      property: hill_spacing
      unit: cm
      min: 25
      max: 30
      basis: Within-row hills, not individual plants; row distance remains in statement.
  - id: seeds
    kind: recommendation
    statement: Sow 3–5 seeds per hole.
    applicability:
      conditions: Northeastern Nigeria 2020 handbook; sole grain crop with sufficient soil moisture.
    evidence:
    - source_id: nigeria-sorghum
      relation: supports
      locator: 2.7 Seed Rate and Dressing
    quantity:
      property: seeds_per_hole
      unit: seed
      min: 3
      max: 5
      basis: Initial sowing, before thinning.
  - id: depth
    kind: recommendation
    statement: The Nigerian moist-soil direction specifies 5 cm depth.
    applicability:
      conditions: Northeastern Nigeria 2020 handbook; sole grain crop with sufficient soil moisture.
    evidence:
    - source_id: nigeria-sorghum
      relation: supports
      locator: 2.8 Planting
    quantity:
      property: sowing_depth
      unit: cm
      value: 5
      basis: Sufficient-moisture branch; contradictory drier-soil sentence is not adopted.
  - id: thin
    kind: recommendation
    statement: Thin to two plants per hill two weeks after sowing.
    applicability:
      conditions: Northeastern Nigeria 2020 handbook; sole grain crop with sufficient soil moisture.
    evidence:
    - source_id: nigeria-sorghum
      relation: supports
      locator: 2.9 Thinning
    quantity:
      property: plants_per_hill
      unit: plant
      value: 2
      basis: After thinning at two weeks from sowing.
  - id: fibl-depth
    kind: recommendation
    statement: FiBL gives 2.5–4 cm depth in moist soil and 5 cm in dry soil.
    applicability:
      conditions: Separate African extension guidance, not a correction inferred for the Nigerian text.
    evidence:
    - source_id: fibl-sorghum-plant
      relation: supports
      locator: Second establishment paragraph
    quantity:
      property: moist_soil_sowing_depth
      unit: cm
      min: 2.5
      max: 4
      basis: Moist-soil branch; dry-soil depth remains in statement.
  relations:
  - predicate: applies_to
    target: /crops/sorghum-grain.md
---

# Plant grain sorghum

Prerequisites: identified locally suitable grain seed, a selected field route and season, prepared ground, a nutrient plan, and access to drying/threshing. Use the [crop selection guidance](../crops/sorghum-grain.md#selection) before scaling. Local cultivar suitability is an input, not inferred from a generic botanical name.

<a id="seedbed"></a>
Prepare a fine seedbed and cultivate/plant before or at the onset of rains.[^fibl-sorghum-plant]

<a id="layout"></a>
Use 75 cm rows and 25–30 cm between hills.[^nigeria-sorghum]

<a id="seeds"></a>
Sow 3–5 seeds per hole.[^nigeria-sorghum]

<a id="depth"></a>
The Nigerian moist-soil direction specifies 5 cm depth.[^nigeria-sorghum]

<a id="thin"></a>
Thin to two plants per hill two weeks after sowing.[^nigeria-sorghum]

<a id="fibl-depth"></a>
FiBL gives 2.5–4 cm depth in moist soil and 5 cm in dry soil.[^fibl-sorghum-plant]

## Choose one depth branch

The Nigerian handbook follows its moist-soil statement with advice to plant deeper under drier conditions, yet caps that depth at the same value. That dry-soil branch is internally unclear and is withheld. FiBL's alternative is preserved separately; it does not prove which wording the Nigerian author intended. Do not average these recommendations. Obtain local guidance before substituting a depth within the Nigerian layout.

Editorial field sequence: mark the chosen rows and hills, check actual soil moisture, place the selected seed count at the chosen depth, cover and retain cultivar/lot and sowing date. FiBL's seedbed orientation added to Nigerian settings is a disclosed cross-source synthesis, not a tested package. The Nigerian guide directs firming soil around plants.[^nigeria-sorghum] Observe emergence and thin according to the selected route; do not treat a hill containing two plants as one plant.

For patchy emergence, compare failed and successful hills for seed depth, crusting, moisture and seed condition before assigning a cause. Record final stand and seek local advice on gaps; a complete transplant rescue or new sowing window is not established here. [Care](care-for-sorghum-grain.md) owns subsequent nutrition and weed checks. No container geometry is inferred from field spacing.


[^fibl-sorghum-plant]: [FiBL Organic Africa — Proper establishment of the crop](https://www.organic-africa.net/organic-agriculture/organic-agriculture/crop-management/sorghum/proper-establishment-of-the-crop.html).
[^nigeria-sorghum]: [Ajeigbe et al. 2020 — Sorghum production in North East Nigeria](https://www.researchgate.net/publication/349733998_Handbook_on_Sorghum_production).
