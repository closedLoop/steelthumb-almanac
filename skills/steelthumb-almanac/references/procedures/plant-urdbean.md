---
type: Procedure
title: 'Plant urdbean: separate Indian field routes'
description: Season-specific line sowing with TNAU alternatives kept distinct.
status: draft
sources:
- id: echoupal-urd
  title: 'eChoupal Advisory — Black Gram Crop, Step 2: Sowing, undated'
  resource: https://echoupaladvisory.in/pop/black-gram/sowing-en
- id: tnau-urd
  title: Tamil Nadu Agricultural University — Blackgram crop production, undated
  resource: https://agritech.tnau.ac.in/CropProduction/Pulses/pulses_blackgram.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rows
    kind: recommendation
    statement: eChoupal uses 45 cm rows in kharif and 30 cm rows in spring, with plants 8–10 cm apart.
    applicability:
      conditions: Indian seasonal advisory route; retain season.
    evidence:
    - source_id: echoupal-urd
      relation: supports
      locator: Sowing Method
    quantity:
      property: plant_spacing
      unit: cm
      min: 8
      max: 10
      basis: Between plants; seasonal row distances retained in statement.
  - id: depth
    kind: recommendation
    statement: Sow eChoupal’s line-sown route 4–5 cm deep.
    applicability:
      conditions: Same advisory branch as seasonal row spacing.
    evidence:
    - source_id: echoupal-urd
      relation: supports
      locator: Sowing Method
    quantity:
      property: sowing_depth
      unit: cm
      min: 4
      max: 5
      basis: Depth of seed in soil.
  - id: tnau-layout
    kind: descriptive
    statement: TNAU gives 30 × 10 cm for irrigated and 25 × 10 cm for rainfed dibbling.
    applicability:
      conditions: Alternative Tamil Nadu layouts; source does not explicitly label axes.
    evidence:
    - source_id: tnau-urd
      relation: supports
      locator: Sowing of Seeds
  relations:
  - predicate: applies_to
    target: /crops/urdbean.md
---

# Plant urdbean: separate Indian field routes

Obtain labeled seed, local cultivar/season advice, prepared draining ground, water and a nutrient plan based on site evidence. Identify whether the intended system is spring, kharif, irrigated, rainfed or rice-fallow before choosing a branch. Calendar months from one region are not a global planting window.

<a id="rows"></a>
eChoupal uses 45 cm rows in kharif and 30 cm rows in spring, with plants 8–10 cm apart.[^echoupal-urd]

<a id="depth"></a>
Sow eChoupal’s line-sown route 4–5 cm deep.[^echoupal-urd]

<a id="tnau-layout"></a>
TNAU gives 30 × 10 cm for irrigated and 25 × 10 cm for rainfed dibbling.[^tnau-urd]

For the eChoupal route, mark the appropriate rows, sow at its depth, cover and label the actual layout. Record initial seeds and later surviving plants separately; the page gives plant distance but no explicit thinning schedule or seeds-per-hole instruction. Obtain those inputs from the actual seed supplier if needed for the selected sowing method.

TNAU's alternative lacks depth in the inspected passage. Do not silently supply it from eChoupal while calling the result a TNAU protocol. Its rice-fallow relay route is a distinct production system and is not represented by this line-sowing procedure.

Inspect emergence, seed-zone moisture and crusting. Investigate repeated gaps before resowing under identical conditions. Pretreatment, inoculant strain/product, nutrient amounts and lime application are not inferred from generic pulse advice. Continue [care](care-for-urdbean.md) and [harvest](harvest-urdbean.md). [Crop](../crops/urdbean.md).


[^echoupal-urd]: [eChoupal Advisory — Black Gram Crop, Step 2: Sowing, undated](https://echoupaladvisory.in/pop/black-gram/sowing-en).
[^tnau-urd]: [Tamil Nadu Agricultural University — Blackgram crop production, undated](https://agritech.tnau.ac.in/CropProduction/Pulses/pulses_blackgram.html).
