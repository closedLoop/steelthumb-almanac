---
type: Procedure
title: Sow or plant leaf parsley
description: Distinct supplier ground, RHS pot and nursery-plant routes.
status: draft
sources:
- id: johnny-parsley
  title: Johnny’s Selected Seeds — Parsley Key Growing Information
  resource: https://www.johnnyseeds.com/growers-library/herbs/parsley/parsley-key-growing-information.html
- id: rhs-parsley
  title: RHS Advice Team — How to Grow Parsley
  resource: https://www.rhs.org.uk/herbs/parsley/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: field
    kind: recommendation
    statement: Johnny’s directs spring sowing after frost danger, ¼–½ inch deep at 3 seeds per inch in
      rows 12–18 inches apart, thinning to 8–12 inches.
    applicability:
      conditions: Supplier single-row leaf-parsley route; band option not used here.
    evidence:
    - source_id: johnny-parsley
      relation: supports
      locator: SOWING — Direct seed
    quantity:
      property: sowing_depth
      unit: in
      min: 0.25
      max: 0.5
      basis: Seed depth; linear seeding density and final spacing retained in statement.
  - id: pot
    kind: recommendation
    statement: For UK outdoor sowing from mid-spring to late summer, RHS specifies a pot at least 25 cm
      wide and deep, peat-free multipurpose compost and 1 cm seed cover.
    applicability:
      conditions: RHS final-container route; width and depth are both minimum dimensions.
    evidence:
    - source_id: rhs-parsley
      relation: supports
      locator: Sowing outdoors — container bullet
    quantity:
      property: minimum_pot_width_and_depth
      unit: cm
      value: 25
      basis: Each dimension; not volume or plant count.
  - id: thin
    kind: recommendation
    statement: Keep the seedbed moist; RHS thins parsley to 15–30 cm between plants according to variety.
    applicability:
      conditions: RHS sowing route, including containers; actual count depends on pot geometry and selection.
    evidence:
    - source_id: rhs-parsley
      relation: supports
      locator: Sowing outdoors — paragraph following bullets
    quantity:
      property: final_plant_spacing
      unit: cm
      min: 15
      max: 30
      basis: Between retained seedlings, variety-dependent.
  - id: transplant
    kind: recommendation
    statement: Harden indoor-raised parsley before outdoor planting; RHS sets plants at their previous
      level, 15–30 cm apart, then firms and waters them.
    applicability:
      conditions: UK planting mid-spring to early summer; purchased or raised nursery plants.
    evidence:
    - source_id: rhs-parsley
      relation: supports
      locator: Planting
    quantity:
      property: transplant_spacing
      unit: cm
      min: 15
      max: 30
      basis: Final spacing; planting depth follows previous soil level.
  relations:
  - predicate: applies_to
    target: /crops/parsley.md
---

# Sow or plant leaf parsley

## Choose starting material

Use labeled culinary parsley seed or nursery plants. Have water, a prepared bed or final pot, and the actual seed/plant label. The [care procedure](care-for-parsley.md) owns site and moisture decisions. Choose a route below; the supplier ground density and RHS container spacing are alternatives rather than a combined optimum.

<a id="field"></a>
Johnny’s directs spring sowing after frost danger, ¼–½ inch deep at 3 seeds per inch in rows 12–18 inches apart, thinning to 8–12 inches.[^johnny-parsley]

<a id="pot"></a>
For UK outdoor sowing from mid-spring to late summer, RHS specifies a pot at least 25 cm wide and deep, peat-free multipurpose compost and 1 cm seed cover.[^rhs-parsley]

<a id="thin"></a>
Keep the seedbed moist; RHS thins parsley to 15–30 cm between plants according to variety.[^rhs-parsley]

<a id="transplant"></a>
Harden indoor-raised parsley before outdoor planting; RHS sets plants at their previous level, 15–30 cm apart, then firms and waters them.[^rhs-parsley]

## Establish and follow up

For the field route, sow in a fine prepared seedbed and label the row. For the pot route, distribute seed thinly and thin using the selected variety’s spacing; a minimum pot dimension is not a fixed plant count. For purchased plants, maintain the existing rootball level rather than burying the crown deeper. Record sowing/planting dates and observed emergence.

If emergence is slow, inspect seed freshness, actual packet conditions and seedbed moisture before resowing. Do not treat a different source’s quickest germination time as a failure deadline. Indoor seed-starting temperature, light and transplant-readiness details require a fuller nursery route. Ground fertility preparation needs the actual soil context; final-container feeding requires the compost and product instructions in [care](care-for-parsley.md).

Continue with [leaf harvest](harvest-parsley.md). [Crop card](../crops/parsley.md).


[^johnny-parsley]: [Johnny’s Selected Seeds — Parsley Key Growing Information](https://www.johnnyseeds.com/growers-library/herbs/parsley/parsley-key-growing-information.html).
[^rhs-parsley]: [RHS Advice Team — How to Grow Parsley](https://www.rhs.org.uk/herbs/parsley/grow-your-own).
