---
type: Procedure
title: Establish Ethiopian kale for leaf production
description: African nursery and separate Florida supplier direct-sowing guidance; local inputs and transfer
  details remain explicit.
status: draft
sources:
- id: aiv-mustard
  title: Ojiewo and colleagues — Ethiopian mustard chapter, Good Agricultural Practices for African Indigenous
    Vegetables, ISHS 2012
  resource: https://www.researchgate.net/publication/253342196_Good_Agricultural_Practices_for_Production_of_Ethiopian_Mustard_Brassica_carinata_A_Braun_in_Sub-Saharan_Africa
- id: infonet-ethiopian
  title: Infonet Biovision — Ethiopian Kale (Kanzira/Kansera)
  resource: https://infonet-biovision.org/crops-fruits-vegetables/ethiopian-kale-kanzirakansera-new
- id: workingfood-ethiopian
  title: Working Food — Ethiopian Kale, Brassica carinata; supplier growing notes and Gainesville seed-production
    context
  resource: https://workingfoodseeds.org/products/ethiopian-kale?variant=46304244727997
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
  - id: florida-season
    kind: recommendation
    statement: Working Food favors cooler-month planting over spring planting for its Florida stock.
    applicability:
      conditions: Working Food leaf-purpose Brassica carinata stock in its Gainesville, Florida context;
        not industrial oilseed or a universal African nursery recipe.
    evidence:
    - source_id: workingfood-ethiopian
      relation: supports
      locator: Description, cooler-month comparison
  - id: florida-depth
    kind: recommendation
    statement: For direct sowing, the supplier specifies ¼ inch deep or less.
    applicability:
      conditions: Working Food leaf-purpose Brassica carinata stock in its Gainesville, Florida context;
        not industrial oilseed or a universal African nursery recipe.
    evidence:
    - source_id: workingfood-ethiopian
      relation: supports
      locator: How to grow
    quantity:
      property: maximum_sowing_depth
      value: 0.25
      unit: in
      basis: Direct seed only; not root-ball insertion depth. Equivalent maximum 6.35 mm.
  - id: florida-spacing
    kind: recommendation
    statement: The supplier gives 10–18 inches between plants.
    applicability:
      conditions: Working Food leaf-purpose Brassica carinata stock in its Gainesville, Florida context;
        not industrial oilseed or a universal African nursery recipe.
    evidence:
    - source_id: workingfood-ethiopian
      relation: supports
      locator: How to grow
    quantity:
      property: plant_spacing
      min: 10
      max: 18
      unit: in
      basis: Plant interval; row spacing is not separately specified.
  - id: florida-water
    kind: recommendation
    statement: Use fertile soil and water regularly when conditions become very dry.
    applicability:
      conditions: Working Food leaf-purpose Brassica carinata stock in its Gainesville, Florida context;
        not industrial oilseed or a universal African nursery recipe.
    evidence:
    - source_id: workingfood-ethiopian
      relation: supports
      locator: How to grow
  relations:
  - predicate: applies_to
    target: /crops/ethiopian-kale.md
---

# Establish Ethiopian kale for leaf production

For the African transplant branch, use labeled leaf-purpose seed and a prepared nursery with water available. Before sowing, obtain the actual seed lot’s depth, local seasonal window and nutrient inputs. Numeric nursery depth is not established by the chapter’s separate field-sowing paragraph. This partial draft does not import the Swedish dense-greens depth into an African transplant route.

<a id="nursery"></a>
Prepare a raised, fine seedbed with well-decomposed manure; drill nursery rows 15–20 cm apart and water with a fine rose.[^aiv-mustard]

<a id="mulch"></a>
If grass covers the seedbed, remove it or move it beside seedlings once cotyledons spread.[^aiv-mustard]

<a id="ready"></a>
Transplant at the 4-leaf stage, around 7–8 cm plant height.[^aiv-mustard]

<a id="spacing"></a>
Infonet gives 35–40 cm between plants and 50–60 cm between rows, depending on variety.[^infonet-ethiopian]

Record seed lot, emergence, leaf stage and plant height. Overgrown or weak seedlings need assessment before transplanting. The [Kenyan transfer branch](transplant-african-leafy-vegetables.md#kenya-afternoon) now supplies lifting, watering-in and conditional shade guidance. Exact hardening schedule and field insertion depth still require local nursery instructions before transfer. The field layout is an explicitly added Infonet recommendation; it is not a universal optimum for every named African selection.

## Florida supplier direct-sown branch

Choose identified leaf-purpose seed matching Working Food's stock and record the actual lot. Its production context is Gainesville; the supplier credits seed production at GROW HUB and the University of Florida Field and Fork Farm. This does not establish equivalence to every seed lot sold as Ethiopian kale or to oilseed selections.[^workingfood-ethiopian]

<a id="florida-season"></a>
Working Food favors cooler-month planting over spring planting for its Florida stock.[^workingfood-ethiopian]

<a id="florida-depth"></a>
For direct sowing, the supplier specifies ¼ inch deep or less.[^workingfood-ethiopian]

<a id="florida-spacing"></a>
The supplier gives 10–18 inches between plants.[^workingfood-ethiopian]

<a id="florida-water"></a>
Use fertile soil and water regularly when conditions become very dry.[^workingfood-ethiopian]

Editorial sequence: obtain local season and soil/nutrient inputs, prepare the final seedbed, choose the source plant interval, sow with light cover within the stated depth, and monitor moisture and emergence. Record the resulting stand before arranging later thinning. The page gives no thinning stage, seeds per station, row-distance rule or germination-temperature target; obtain these for the actual seed lot and bed before relying on a complete layout. Do not interpret its combined sow/transplant sentence as a root-ball planting depth.

The supplier's cooler-month comparison is not a month-by-month climate calendar or an independent cultivar trial. Its linked trial report could not be retrieved here; superiority, yield and pest-resistance claims were not adopted. Numeric nutrient doses and irrigation amounts remain local inputs. Use the linked care and harvest references with their existing regional limits, and record results separately from recommendations. The African transplant instructions above remain a different branch, with their original unresolved nursery details.

Follow [care](care-for-ethiopian-kale.md) and [harvest](harvest-ethiopian-kale.md). [Crop](../crops/ethiopian-kale.md) · [Sources](../sources/ethiopian-kale-research.md).


[^aiv-mustard]: [Ojiewo and colleagues — Ethiopian mustard chapter, Good Agricultural Practices for African Indigenous Vegetables, ISHS 2012](https://www.researchgate.net/publication/253342196_Good_Agricultural_Practices_for_Production_of_Ethiopian_Mustard_Brassica_carinata_A_Braun_in_Sub-Saharan_Africa).
[^infonet-ethiopian]: [Infonet Biovision — Ethiopian Kale (Kanzira/Kansera)](https://infonet-biovision.org/crops-fruits-vegetables/ethiopian-kale-kanzirakansera-new).

[^workingfood-ethiopian]: [Working Food — Ethiopian Kale, Brassica carinata; supplier growing notes and Gainesville seed-production context](https://workingfoodseeds.org/products/ethiopian-kale?variant=46304244727997).
