---
type: Procedure
title: Raise Ethiopian kale for transplanting
description: African nursery and field-layout guidance with local sowing and transplant details still
  required.
status: draft
sources:
- id: aiv-mustard
  title: Ojiewo and colleagues — Ethiopian mustard chapter, Good Agricultural Practices for African Indigenous
    Vegetables, ISHS 2012
  resource: https://www.researchgate.net/publication/253342196_Good_Agricultural_Practices_for_Production_of_Ethiopian_Mustard_Brassica_carinata_A_Braun_in_Sub-Saharan_Africa
- id: infonet-ethiopian
  title: Infonet Biovision — Ethiopian Kale (Kanzira/Kansera)
  resource: https://infonet-biovision.org/crops-fruits-vegetables/ethiopian-kale-kanzirakansera-new
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: nursery
    kind: recommendation
    statement: Prepare a raised, fine seedbed with well-decomposed manure; drill nursery rows 15–20 cm
      apart and water with a fine rose.
    applicability:
      conditions: African leafy-vegetable route; ISHS 2012 Ethiopian mustard chapter, nursery and transplanted
        crop, not oilseed production.
    evidence:
    - source_id: aiv-mustard
      relation: supports
      locator: Printed p. 107, Nursery and land preparation
    quantity:
      property: nursery_row_spacing
      unit: cm
      min: 15
      max: 20
      basis: Nursery rows, not final field spacing.
  - id: mulch
    kind: recommendation
    statement: If grass covers the seedbed, remove it or move it beside seedlings once cotyledons spread.
    applicability:
      conditions: African leafy-vegetable route; ISHS 2012 Ethiopian mustard chapter, nursery and transplanted
        crop, not oilseed production.
    evidence:
    - source_id: aiv-mustard
      relation: supports
      locator: Printed p. 107, Nursery and land preparation
  - id: ready
    kind: recommendation
    statement: Transplant at the 4-leaf stage, around 7–8 cm plant height.
    applicability:
      conditions: African leafy-vegetable route; ISHS 2012 Ethiopian mustard chapter, nursery and transplanted
        crop, not oilseed production.
    evidence:
    - source_id: aiv-mustard
      relation: supports
      locator: Printed p. 107, Nursery and land preparation
    quantity:
      property: transplant_plant_height
      unit: cm
      min: 7
      max: 8
      basis: At source 4-leaf stage; source does not explicitly say true leaves.
  - id: spacing
    kind: recommendation
    statement: Infonet gives 35–40 cm between plants and 50–60 cm between rows, depending on variety.
    applicability:
      conditions: Infonet Biovision Ethiopian kale account; leafy crop and cultivar-dependent field layout.
    evidence:
    - source_id: infonet-ethiopian
      relation: supports
      locator: Agronomic aspects — Planting
    quantity:
      property: field_plant_spacing
      unit: cm
      min: 35
      max: 40
      basis: Within rows; row spacing 50–60 cm.
  relations:
  - predicate: applies_to
    target: /crops/ethiopian-kale.md
---

# Raise Ethiopian kale for transplanting

Use labeled leaf-purpose seed and a prepared nursery with water available. Before sowing, obtain the actual seed lot’s depth, local seasonal window and nutrient inputs. Numeric nursery depth is not established by the chapter’s separate field-sowing paragraph. This partial draft does not import the Swedish dense-greens depth into an African transplant route.

<a id="nursery"></a>
Prepare a raised, fine seedbed with well-decomposed manure; drill nursery rows 15–20 cm apart and water with a fine rose.[^aiv-mustard]

<a id="mulch"></a>
If grass covers the seedbed, remove it or move it beside seedlings once cotyledons spread.[^aiv-mustard]

<a id="ready"></a>
Transplant at the 4-leaf stage, around 7–8 cm plant height.[^aiv-mustard]

<a id="spacing"></a>
Infonet gives 35–40 cm between plants and 50–60 cm between rows, depending on variety.[^infonet-ethiopian]

Record seed lot, emergence, leaf stage and plant height. Overgrown or weak seedlings need assessment before transplanting. Exact hardening schedule, field insertion depth and watering-in method require local nursery instructions before executing that transfer. The field layout is an explicitly added Infonet recommendation; it is not a universal optimum for every named African selection.

Follow [care](care-for-ethiopian-kale.md) and [harvest](harvest-ethiopian-kale.md). [Crop](../crops/ethiopian-kale.md) · [Sources](../sources/ethiopian-kale-research.md).


[^aiv-mustard]: [Ojiewo and colleagues — Ethiopian mustard chapter, Good Agricultural Practices for African Indigenous Vegetables, ISHS 2012](https://www.researchgate.net/publication/253342196_Good_Agricultural_Practices_for_Production_of_Ethiopian_Mustard_Brassica_carinata_A_Braun_in_Sub-Saharan_Africa).
[^infonet-ethiopian]: [Infonet Biovision — Ethiopian Kale (Kanzira/Kansera)](https://infonet-biovision.org/crops-fruits-vegetables/ethiopian-kale-kanzirakansera-new).
