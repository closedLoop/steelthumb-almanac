---
type: Procedure
title: Pick UK land-cress baby leaves
description: Selective leaf harvest for the named UK supplier branch.
status: draft
sources:
- id: fothergills-land
  title: Fothergill’s — Salad Leaves Cress American Land, SKU 13697
  resource: https://mr-fothergills.co.uk/products/salad-leaves-cress-american-land
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: picking-height
    kind: recommendation
    statement: Begin selective picking at approximately 10 cm plant height.
    applicability:
      conditions: Fothergill’s UK American Land SKU 13697, Barbarea verna; outdoor soil baby-leaf branch,
        not mature rosettes or microgreens.
    evidence:
    - source_id: fothergills-land
      relation: supports
      locator: Sow & Grow — Pick a few from each plant
    quantity:
      property: plant_height_at_picking
      value: 10
      unit: cm
      basis: Approximate plant height; not leaf length or height of the cut.
  - id: few-leaves
    kind: recommendation
    statement: Take a few leaves from each plant.
    applicability:
      conditions: Fothergill’s UK American Land SKU 13697, Barbarea verna; outdoor soil baby-leaf branch,
        not mature rosettes or microgreens.
    evidence:
    - source_id: fothergills-land
      relation: supports
      locator: Sow & Grow — Pick a few from each plant
  relations:
  - predicate: applies_to
    target: /crops/land-cress.md
---

# Pick UK land-cress baby leaves

Start with identified [land cress](../crops/land-cress.md) plants from the [UK baby-leaf sowing route](sow-land-cress-uk-baby-leaves.md). Have clean scissors and a collection container; those tool choices are editorial implementation.

<a id="picking-height"></a>
Wait until plants are approximately **10 cm high**.[^fothergills-land] This measures the plant, not a cutting position.

<a id="few-leaves"></a>
Take only a few leaves from each plant.[^fothergills-land] Editorial implementation: snip individual sound leaves, retaining the central growing region and remaining foliage. Do not substitute the terminal whole-rosette cut from a different branch.

Inspect retained plants for replacement foliage before repeating. Pause on declining plants and use the [moisture/damage checks](care-and-harvest-land-cress.md#inspect-and-follow-up); record whether fresh growth resumes. These observation steps are editorial, not a tested recovery schedule. A repeat-harvest count is not guaranteed, and no yield, repeat interval or storage endpoint is established here. The [source boundaries](../sources/land-cress-uk-research.md) distinguish baby leaves from mature-plant harvest.

[^fothergills-land]: [Fothergill’s — American Land, SKU 13697, Sow & Grow](https://mr-fothergills.co.uk/products/salad-leaves-cress-american-land).
