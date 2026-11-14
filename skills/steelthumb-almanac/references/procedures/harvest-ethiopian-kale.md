---
type: Procedure
title: Harvest Ethiopian kale leaves or whole plants
description: Separate repeated leaf picking and one-time dense-crop uprooting.
status: draft
sources:
- id: aiv-mustard
  title: Ojiewo and colleagues — Ethiopian mustard chapter, Good Agricultural Practices for African Indigenous
    Vegetables, ISHS 2012
  resource: https://www.researchgate.net/publication/253342196_Good_Agricultural_Practices_for_Production_of_Ethiopian_Mustard_Brassica_carinata_A_Braun_in_Sub-Saharan_Africa
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: leaves
    kind: recommendation
    statement: For transplanted leaf crops, the chapter starts picking about five weeks after transplanting,
      then removes half the leaves every two weeks.
    applicability:
      conditions: African leafy-vegetable route; ISHS 2012 Ethiopian mustard chapter, nursery and transplanted
        crop, not oilseed production.
    evidence:
    - source_id: aiv-mustard
      relation: supports
      locator: Printed pp. 109–110, Harvesting
    quantity:
      property: initial_leaf_harvest_interval
      unit: week
      value: 5
      basis: Approximate interval from transplanting; subsequent fortnightly 50% defoliation is source
        guidance, not guaranteed recovery.
  - id: whole
    kind: recommendation
    statement: For densely broadcast crops, the chapter describes uprooting whole plants 5–6 weeks after
      sowing.
    applicability:
      conditions: Separate one-time whole-plant African leafy crop, not the transplanted repeated-picking
        route.
    evidence:
    - source_id: aiv-mustard
      relation: supports
      locator: Printed p. 109, Harvesting
    quantity:
      property: whole_plant_harvest_interval
      unit: week
      min: 5
      max: 6
      basis: From sowing; source interval, not a cultivar-independent maturity promise.
  relations:
  - predicate: applies_to
    target: /crops/ethiopian-kale.md
---

# Harvest Ethiopian kale leaves or whole plants

Identify the planted crop and intended product before harvesting. The two methods below are alternatives with different starting events.

<a id="leaves"></a>
For transplanted leaf crops, the chapter starts picking about five weeks after transplanting, then removes half the leaves every two weeks.[^aiv-mustard]

<a id="whole"></a>
For densely broadcast crops, the chapter describes uprooting whole plants 5–6 weeks after sowing.[^aiv-mustard]

For repeated picking, retain the remaining foliage and inspect regrowth and tenderness before the next removal. Record actual leaf recovery; source frequency does not justify taking half from a visibly failing plant. For uprooting, this ends that plant’s production. Do not apply the dense-crop timing to large transplanted plants or treat a Swedish supplier’s height cue as a tested African schedule.

Continue [care](care-for-ethiopian-kale.md). Washing, cooking, cold-chain storage and preservation need separately sourced methods. [Crop](../crops/ethiopian-kale.md) · [Sources](../sources/ethiopian-kale-research.md).


[^aiv-mustard]: [Ojiewo and colleagues — Ethiopian mustard chapter, Good Agricultural Practices for African Indigenous Vegetables, ISHS 2012](https://www.researchgate.net/publication/253342196_Good_Agricultural_Practices_for_Production_of_Ethiopian_Mustard_Brassica_carinata_A_Braun_in_Sub-Saharan_Africa).
