---
type: Procedure
title: Harvest Aji Rico peppers
description: Choose mature-green or ripe-red fruit and cut without tearing branches.
status: draft
sources:
- id: aas-aji-rico
  title: All-America Selections — Pepper Aji Rico F1, 2017 winner
  resource: https://all-americaselections.org/product/pepper-aji-rico/
- id: osu-peppers
  title: Brooke Edmunds, James Myers and Ed Peachey — Grow your own peppers, OSU Extension
  resource: https://extension.oregonstate.edu/catalog/ec-1227-grow-your-own-peppers
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: Aji Rico can be picked at mature green or ripe red stages; AAS estimates 50–55 and 70–75
      days after transplanting, respectively.
    applicability:
      conditions: Named cultivar estimates, not a fixed harvest date.
    evidence:
    - source_id: aas-aji-rico
      relation: supports
      locator: Plant Description — Fruit Flavor; Days To Harvest (Transplant)
    quantity:
      property: days_to_red_ripe
      unit: day
      min: 70
      max: 75
      basis: After transplant; mature-green interval 50–55 days.
  - id: cut
    kind: recommendation
    statement: Cut peppers from the plant with their stems retained, avoiding damage to branches.
    applicability:
      conditions: General pepper cutting alternative applied to Aji Rico; not a cultivar trial.
    evidence:
    - source_id: osu-peppers
      relation: supports
      locator: Harvesting
  relations:
  - predicate: applies_to
    target: /crops/capsicum-baccatum-peppers.md
---

# Harvest Aji Rico peppers

Use correctly labeled fruiting Aji Rico plants from the [Capsicum baccatum collection](../crops/capsicum-baccatum-peppers.md), clean cutting tools and a clean harvest container. Choose the intended maturity stage before picking.

<a id="stage"></a>
Aji Rico can be picked at mature green or ripe red stages; AAS estimates 50–55 and 70–75 days after transplanting, respectively.[^aas-aji-rico]

<a id="cut"></a>
Cut peppers from the plant with their stems retained, avoiding damage to branches.[^osu-peppers]

Assess actual fruit development and condition alongside elapsed time. Support the branch while cutting; leave immature fruit for later inspection. Editorial handling precaution: keep hot-pepper residue away from eyes and use gloves when handling damaged fruit. This task does not supply a drying, sauce, storage or preservation recipe.

Record maturity stage, date and usable harvest; revisit remaining fruit. For slow development or flower loss, use the [care investigation](plant-and-care-for-aji-rico.md#investigate-and-follow-up). Do not infer a yield forecast from the supplier’s maturity range. [Evidence](../sources/capsicum-baccatum-research.md).


[^aas-aji-rico]: [All-America Selections — Pepper Aji Rico F1, 2017 winner](https://all-americaselections.org/product/pepper-aji-rico/).
[^osu-peppers]: [Brooke Edmunds, James Myers and Ed Peachey — Grow your own peppers, OSU Extension](https://extension.oregonstate.edu/catalog/ec-1227-grow-your-own-peppers).
