---
type: Procedure
title: Grow and harvest French tarragon
description: Regional ground and pot branches with moisture investigation and fresh shoot-tip harvest.
status: draft
sources:
- id: usu-tarragon
  title: Benjamin Hudson and Dan Drost — French Tarragon in the Garden, USU, May 2020
  resource: https://extension.usu.edu/yardandgarden/research/french-tarragon-in-the-garden
- id: rhs-tarragon
  title: RHS Advice Team — How to Grow Tarragon
  resource: https://www.rhs.org.uk/herbs/tarragon/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: utah-layout
    kind: recommendation
    statement: In Utah guidance, transplant French tarragon after the last spring frost, spacing plants
      24 inches apart.
    applicability:
      conditions: French tarragon, Utah State University garden guidance.
    evidence:
    - source_id: usu-tarragon
      relation: supports
      locator: Planting and Spacing
    quantity:
      property: plant_spacing
      unit: in
      value: 24
      basis: Utah ground transplant route.
  - id: heat
    kind: recommendation
    statement: Provide full sun; where summer temperatures exceed 90°F, partial shade improves plant survival.
    applicability:
      conditions: French tarragon, Utah State University garden guidance.
    evidence:
    - source_id: usu-tarragon
      relation: supports
      locator: Planting and Spacing
    quantity:
      property: summer_heat_threshold
      unit: degF
      value: 90
      basis: Source summer temperature threshold; no measured canopy or root-zone basis supplied.
  - id: fertility
    kind: recommendation
    statement: Use a soil test to determine fertilizer needs before planting.
    applicability:
      conditions: French tarragon, Utah State University garden guidance.
    evidence:
    - source_id: usu-tarragon
      relation: supports
      locator: Soil Preparation
  - id: pot
    kind: recommendation
    statement: For one plant, use a pot at least 20 cm wide and deep, with drainage holes and peat-free
      soil-based compost plus up to 25% horticultural grit by volume.
    applicability:
      conditions: French tarragon, RHS UK garden/container guidance.
    evidence:
    - source_id: rhs-tarragon
      relation: supports
      locator: Planting in a container
    quantity:
      property: minimum_container_width_and_depth
      unit: cm
      value: 20
      basis: Both minimum dimensions; grit maximum 25% by volume retained in statement.
  - id: water
    kind: recommendation
    statement: Water new plants regularly until established; subsequently allow soil to dry between irrigations.
    applicability:
      conditions: French tarragon, Utah State University garden guidance.
    evidence:
    - source_id: usu-tarragon
      relation: supports
      locator: 'Water; FAQ: How often should I water French tarragon?'
  - id: rot-risk
    kind: descriptive
    statement: Excess watering or poor drainage encourages French-tarragon root rot.
    applicability:
      conditions: French tarragon, Utah State University garden guidance.
    evidence:
    - source_id: usu-tarragon
      relation: supports
      locator: Water; Insects/Diseases
  - id: pot-water
    kind: recommendation
    statement: Check pots regularly in summer and water as needed; avoid persistently damp conditions,
      particularly in cool weather.
    applicability:
      conditions: French tarragon, RHS UK garden/container guidance.
    evidence:
    - source_id: rhs-tarragon
      relation: supports
      locator: Watering
  - id: winter
    kind: recommendation
    statement: Move French-tarragon pots to dry winter shelter, such as a porch or greenhouse, to reduce
      cold-and-wet exposure.
    applicability:
      conditions: French tarragon, RHS UK garden/container guidance.
    evidence:
    - source_id: rhs-tarragon
      relation: supports
      locator: Winter protection
  - id: harvest
    kind: recommendation
    statement: Pick shoot tips regularly during active growth, then strip leaves from the stems for fresh
      use.
    applicability:
      conditions: French tarragon, RHS UK garden/container guidance.
    evidence:
    - source_id: rhs-tarragon
      relation: supports
      locator: Harvesting
  relations:
  - predicate: applies_to
    target: /crops/tarragon.md
---

# Grow and harvest French tarragon

Start with a labeled, rooted French-tarragon plant and retain its nursery instructions. Have water, a suitable site and, for the pot branch, the specified container/medium. Acclimatize indoor-raised material before planting. As an explicit editorial transplant step, set the existing root ball at its nursery growing level, firm the surrounding medium gently and water it in; neither cited crop passage supplies an insertion-depth experiment.

Choose a regional branch before combining settings. The Utah layout is a ground route; UK container geometry is an alternative arrangement.

<a id="utah-layout"></a>
In Utah guidance, transplant French tarragon after the last spring frost, spacing plants 24 inches apart.[^usu-tarragon]

<a id="heat"></a>
Provide full sun; where summer temperatures exceed 90°F, partial shade improves plant survival.[^usu-tarragon]

<a id="fertility"></a>
Use a soil test to determine fertilizer needs before planting.[^usu-tarragon]

<a id="pot"></a>
For one plant, use a pot at least 20 cm wide and deep, with drainage holes and peat-free soil-based compost plus up to 25% horticultural grit by volume.[^rhs-tarragon]

<a id="water"></a>
Water new plants regularly until established; subsequently allow soil to dry between irrigations.[^usu-tarragon]

<a id="rot-risk"></a>
Excess watering or poor drainage encourages French-tarragon root rot.[^usu-tarragon]

<a id="pot-water"></a>
Check pots regularly in summer and water as needed; avoid persistently damp conditions, particularly in cool weather.[^rhs-tarragon]

<a id="winter"></a>
Move French-tarragon pots to dry winter shelter, such as a porch or greenhouse, to reduce cold-and-wet exposure.[^rhs-tarragon]

<a id="harvest"></a>
Pick shoot tips regularly during active growth, then strip leaves from the stems for fresh use.[^rhs-tarragon]

## Observe and investigate

Editorial sequence: if growth weakens or plants wilt, first compare a dry root zone with wet medium and poor drainage. Check pot outlets, rainfall exposure and recent irrigation. Do not treat wilt alone as proof that more water is required or as confirmation of root rot. Apply the water branch appropriate to stage and system, and correct blocked drainage. If decline persists in wet conditions, request local plant-health diagnosis; no chemical or surgical root-rot rescue is supported here.

Compare later new shoots and moisture after changes. In hot conditions, consider the Utah shade branch while recognizing its regional basis. Flowering, rust, powdery mildew and pest feeding need further diagnostic coverage. Harvest only healthy, actively growing material; leave enough plant to continue growing rather than assuming a whole-plant cut from shoot-tip guidance.

## Regional limits and remaining inputs

RHS gives 20 cm French-tarragon ground spacing, much closer than Utah's 24 inches. This procedure selects the latter only for its stated branch and does not average them. USU's established-plant weekly watering example differs from the RHS expectation that established UK ground plants usually need no extra irrigation. Root-zone observation is retained; neither calendar is universal.

Pot fertilizer needs must be resolved from the chosen medium and product label; the soil-test claim is not a pot fertilizer dose. Winter shelter does not guarantee survival or supply temperature/light controls for continued harvest. [Crop](../crops/tarragon.md) · [Cuttings](root-french-tarragon-cuttings.md) · [Source comparison](../sources/tarragon-research.md).


[^usu-tarragon]: [Benjamin Hudson and Dan Drost — French Tarragon in the Garden, USU, May 2020](https://extension.usu.edu/yardandgarden/research/french-tarragon-in-the-garden).
[^rhs-tarragon]: [RHS Advice Team — How to Grow Tarragon](https://www.rhs.org.uk/herbs/tarragon/grow-your-own).
