---
type: Procedure
title: Harvest Hot Paper Lantern peppers
description: Choose named maturity stage and remove fruit without tearing branches.
status: draft
sources:
- id: johnny-paper-lantern
  title: Johnny’s Selected Seeds — Hot Paper Lantern, product 2343G
  resource: https://www.johnnyseeds.com/vegetables/peppers/hot-peppers/hot-paper-lantern-organic-habanero-pepper-seed-2343G.html
- id: osu-peppers
  title: Brooke Edmunds, James Myers and Ed Peachey — Grow your own peppers, OSU Extension
  resource: https://extension.oregonstate.edu/catalog/ec-1227-grow-your-own-peppers
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: maturity
    kind: recommendation
    statement: The supplier lists Hot Paper Lantern at about 70 days to lime-green fruit and 90 days to
      red-ripe fruit after outdoor transplanting.
    applicability:
      conditions: Supplier estimates to first full-sized pickings, not guaranteed dates.
    evidence:
    - source_id: johnny-paper-lantern
      relation: supports
      locator: Quick Facts — Days To Maturity; Growing Information — Days To Maturity
    quantity:
      property: red_ripe_days_from_transplant
      unit: day
      value: 90
      basis: Approximate outdoor transplant to red-ripe first picking; lime-green estimate 70 days.
  - id: cut
    kind: recommendation
    statement: Cut fruit from the plant while retaining its stem to reduce branch damage.
    applicability:
      conditions: General pepper harvest method; applied to the named habanero crop.
    evidence:
    - source_id: osu-peppers
      relation: supports
      locator: Harvesting
  relations:
  - predicate: applies_to
    target: /crops/capsicum-chinense-peppers.md
---

# Harvest Hot Paper Lantern peppers

Use correctly labeled fruiting Hot Paper Lantern plants from the [Capsicum chinense collection](../crops/capsicum-chinense-peppers.md), clean cutting tools and a collection container. Choose the intended lime-green or red-ripe stage before picking.

<a id="maturity"></a>
The supplier lists Hot Paper Lantern at about 70 days to lime-green fruit and 90 days to red-ripe fruit after outdoor transplanting.[^johnny-paper-lantern]

<a id="cut"></a>
Cut fruit from the plant while retaining its stem to reduce branch damage.[^osu-peppers]

Use actual fruit development and color alongside the estimate; inspect fruit quality before collecting. Support the branch during cutting and avoid squeezing or breaking fruit. Editorial handling precaution for this hot selection: use gloves and keep fruit residue away from eyes. This is not a food-preservation or processing recipe.

Record stage, date and retained harvest. Leave developing fruit and recheck the plant; if ripening stalls, use the [season and temperature investigation](../guides/capsicum-chinense-growing.md#investigate). Discolored or damaged fruit needs separate assessment rather than an assumed safe storage period. [Source scope](../sources/capsicum-chinense-research.md).


[^johnny-paper-lantern]: [Johnny’s Selected Seeds — Hot Paper Lantern, product 2343G](https://www.johnnyseeds.com/vegetables/peppers/hot-peppers/hot-paper-lantern-organic-habanero-pepper-seed-2343G.html).
[^osu-peppers]: [Brooke Edmunds, James Myers and Ed Peachey — Grow your own peppers, OSU Extension](https://extension.oregonstate.edu/catalog/ec-1227-grow-your-own-peppers).
