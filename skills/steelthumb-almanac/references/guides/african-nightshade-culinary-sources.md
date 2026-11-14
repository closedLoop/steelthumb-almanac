---
type: Guide
title: Choose an African-nightshade culinary source
description: Tanzanian recipe context and an educational leaflet, with species and recipe ambiguities
  retained.
status: draft
sources:
- id: resewo-tanzania-cooking
  title: 'RESEWO, Regent Estate Senior Women Group — Cooking with Traditional Leafy Vegetables: Indigenous
    Plants in Tanzania’s Kitchen; editors Pendael Esther, Chale Freda, Mwasha Israel and Shao Sylvia;
    date unspecified'
  resource: https://www.b4fn.org/fileadmin/templates/b4fn.org/upload/documents/Reports/Cooking_with_ALVs_Tanzania.pdf
- id: aiv-cooking-leaflet
  title: 'African Indigenous Vegetables: A Guide to Cooking AIVs — educational leaflet hosted by UC Davis
    Horticulture Innovation Lab; author/date unspecified in inspected text'
  resource: https://www.horticulture.ucdavis.edu/sites/g/files/dgvnsk1816/files/extension_material_files/AIV_guide_2019.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: tanzanian-identity
    kind: descriptive
    statement: RESEWO’s Tanzanian cookbook identifies its mnavu/black-nightshade entry as Solanum villosum.
    applicability:
      conditions: Identity used in this cookbook; not an identification key or a rule for every plant
        called mnavu.
    evidence:
    - source_id: resewo-tanzania-cooking
      relation: supports
      locator: Printed page 22 (PDF page 22), 7.0 Black Nightshade, scientific-name line
  - id: groundnut-dish
    kind: descriptive
    statement: Its associated dish cooks nightshade leaves with onion, tomato and groundnut milk, and
      suggests serving with stiff porridge or rice.
    applicability:
      conditions: One RESEWO recipe from Tanzania; no claim of universality or transfer to another species.
    evidence:
    - source_id: resewo-tanzania-cooking
      relation: supports
      locator: Printed page 23 (PDF page 23), Black nightshade with groundnut milk
  - id: leaflet-dish
    kind: descriptive
    statement: The UC Davis-hosted leaflet’s sautéed-nightshade dish combines leaves with onion and an
      orange-fleshed vegetable.
    applicability:
      conditions: Educational recipe uses a common name without a scientific species in the inspected
        recipe.
    evidence:
    - source_id: aiv-cooking-leaflet
      relation: supports
      locator: Page 15, Sautéed Nightshade, ingredients and preparation
  - id: leaflet-simmer
    kind: descriptive
    statement: That recipe specifies a 10-minute simmer after adding chopped leaves, water and salt to
      the fried vegetables.
    applicability:
      conditions: Reported recipe stage, not a species-independent minimum safe cooking time.
    evidence:
    - source_id: aiv-cooking-leaflet
      relation: supports
      locator: Page 15, Preparation, steps 4–6
    quantity:
      property: reported_recipe_simmer
      unit: minute
      value: 10
      basis: After adding leaves and water; not total preparation time, preservation processing or a detoxification
        validation.
---

# Choose an African-nightshade culinary source

Start from the identity and edible purpose recorded in the [cultivated leaf-crop hub](../crops/african-nightshade-vegetables.md). The sources below document culinary uses; this comparison does not identify an unknown plant. Keep the supplied seed/plant label when selecting food-preparation guidance.

## Tanzanian source and its scope

<a id="tanzanian-identity"></a>
RESEWO’s Tanzanian cookbook identifies its mnavu/black-nightshade entry as Solanum villosum.[^resewo-tanzania-cooking]

<a id="groundnut-dish"></a>
Its associated dish cooks nightshade leaves with onion, tomato and groundnut milk, and suggests serving with stiff porridge or rice.[^resewo-tanzania-cooking]

The cookbook credits the Regent Estate Senior Women Group (RESEWO) and its named editors. Consult the original recipe for its full ingredient list and method. The recipe’s carrot is prepared but its addition is not explicitly placed in the cooking sequence; the groundnut-milk preparation is in a separate section (printed page 39). Leaf quantity is expressed in bunches without a mass. These details need clarification before converting it into a precisely scaled procedure. No complete recipe text or illustrations are reproduced here.

## Educational sautéed-leaf example

<a id="leaflet-dish"></a>
The UC Davis-hosted leaflet’s sautéed-nightshade dish combines leaves with onion and an orange-fleshed vegetable.[^aiv-cooking-leaflet]

<a id="leaflet-simmer"></a>
That recipe specifies a 10-minute simmer after adding chopped leaves, water and salt to the fried vegetables.[^aiv-cooking-leaflet]

The leaflet does not resolve species identity for this recipe. It expresses leaf quantity as a handful and describes a teaspoon of salt as a pinch; those are not treated as standardized or equivalent measures. Its total cooking-time label is separate from the simmer step. The source’s generic drying/rehydration pages have not been adopted as a preservation method.

## Select before adapting

The [Truelove Managu branch](../procedures/start-managu-truelove.md#material) names S. scabrum. The explicitly named Tanzanian recipe therefore does not automatically close that branch’s species-specific cooking gap. Obtain a culinary source or supplied practice that identifies the actual vegetable material, intended edible parts and complete preparation. Record adaptations to ingredients, amounts and cooking steps separately from the published recipe. Flavor preferences do not establish plant identity or a food-safety endpoint.

These examples add documented culinary context without claiming to represent every Tanzanian or Kenyan household. They do not establish raw consumption, berry use, medicinal effects, leftover storage or a shelf-stable process. [Harvest and sorting](../procedures/harvest-african-nightshade-leaves.md) · [Source inspection notes](../sources/african-nightshade-research.md).


[^resewo-tanzania-cooking]: [RESEWO, Regent Estate Senior Women Group — Cooking with Traditional Leafy Vegetables: Indigenous Plants in Tanzania’s Kitchen; editors Pendael Esther, Chale Freda, Mwasha Israel and Shao Sylvia; date unspecified](https://www.b4fn.org/fileadmin/templates/b4fn.org/upload/documents/Reports/Cooking_with_ALVs_Tanzania.pdf).
[^aiv-cooking-leaflet]: [African Indigenous Vegetables: A Guide to Cooking AIVs — educational leaflet hosted by UC Davis Horticulture Innovation Lab; author/date unspecified in inspected text](https://www.horticulture.ucdavis.edu/sites/g/files/dgvnsk1816/files/extension_material_files/AIV_guide_2019.pdf).
