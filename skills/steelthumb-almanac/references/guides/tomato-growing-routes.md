---
type: Guide
title: Choose a tomato growing route
description: Habit, container and protected-crop decisions with explicit unfinished production routes.
status: draft
sources:
- id: rhs-tomato
  title: How to grow tomatoes — RHS
  resource: https://www.rhs.org.uk/vegetables/tomatoes/grow-your-own
- id: umd-ber
  title: Blossom End Rot on Vegetables — Maryland Extension
  resource: https://extension.umd.edu/resource/blossom-end-rot-vegetables
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pot
    kind: recommendation
    statement: RHS uses one plant in a 30–45 cm pot with peat-free loam-based or multipurpose compost.
    applicability:
      conditions: RHS UK container branch; nominal pot size alone does not define volume or depth.
    evidence:
    - source_id: rhs-tomato
      relation: supports
      locator: Planting in containers
    quantity:
      property: nominal_pot_size
      unit: cm
      min: 30
      max: 45
      basis: RHS pot-size range; not a prescribed usable depth or fabric-bag volume.
  - id: pollination
    kind: recommendation
    statement: For greenhouse tomatoes, RHS recommends regular vent opening and gently tapping fully open
      flowers to assist pollination.
    applicability:
      conditions: RHS UK greenhouse gardening; not a controlled humidity or temperature protocol.
    evidence:
    - source_id: rhs-tomato
      relation: supports
      locator: Improving pollination
  - id: ber
    kind: descriptive
    statement: Blossom-end rot involves insufficient calcium reaching enlarging fruits; inconsistent moisture
      and excessive nitrogen can contribute.
    applicability:
      conditions: Tomato fruit disorder; a candidate diagnosis, not proof that soil lacks calcium.
    evidence:
    - source_id: umd-ber
      relation: supports
      locator: Key points
---

# Choose a tomato growing route

<a id="pot"></a>
RHS uses one plant in a 30–45 cm pot with peat-free loam-based or multipurpose compost.[^rhs-tomato]

<a id="pollination"></a>
For greenhouse tomatoes, RHS recommends regular vent opening and gently tapping fully open flowers to assist pollination.[^rhs-tomato]

<a id="ber"></a>
Blossom-end rot involves insufficient calcium reaching enlarging fruits; inconsistent moisture and excessive nitrogen can contribute.[^umd-ber]

Begin at the [tomato hub](../crops/tomato.md). For cherry cultivars, use the maintained [planting](../procedures/plant-cherry-tomato.md), [care](../procedures/care-for-cherry-tomato.md) and [harvest](../procedures/harvest-cherry-tomato.md) tasks. Their moisture and feeding claims retain general tomato source context, but the assembled route is cherry-specific. Do not silently transfer a bag size to every cultivar.

Pots need drainage, room for roots and stable support; the cited nominal size does not complete those decisions. Obtain the actual pot depth/volume and cultivar instructions. A standard UK compost growing bag is not synonymous with a fabric grow bag. Greenhouse pot guidance is not a hydroponic formulation: nutrient composition, EC, pH, irrigation scheduling, drainage handling and system hygiene remain unresearched here.

For fruit-end damage, distinguish lesion position, moisture history and nutrient inputs before intervening. The [existing investigation](../procedures/care-for-cherry-tomato.md#ber) supplies a starting observation sequence; cherry tomatoes' lower incidence does not transfer to paste types. Calcium additions, Epsom salts and nitrogen changes do not follow automatically from one symptom. Soil analysis and correct diagnosis guide any amendment decision.

If greenhouse flowers fail to set, record actual conditions, flower stage and ventilation, then seek local protected-crop guidance; tapping is not a remedy for every cause. Complete environmental thresholds, cultivar selection, graft depth, pest identification and regional calendars remain priorities. [Source differences](../sources/tomato-research.md).


[^rhs-tomato]: [How to grow tomatoes — RHS](https://www.rhs.org.uk/vegetables/tomatoes/grow-your-own).
[^umd-ber]: [Blossom End Rot on Vegetables — Maryland Extension](https://extension.umd.edu/resource/blossom-end-rot-vegetables).
