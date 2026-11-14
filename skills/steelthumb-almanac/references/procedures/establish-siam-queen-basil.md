---
type: Procedure
title: Establish Siam Queen basil and begin leaf production
description: Named seed route, ground care and a disclosed general-basil container adaptation.
status: draft
sources:
- id: baker-siam-queen
  title: Baker Creek — Siam Queen Thai basil, HB102
  resource: https://www.rareseeds.com/basil-siam-queen-thai
- id: clemson-basil
  title: Clemson HGIC — Basil
  resource: https://hgic.clemson.edu/factsheet/basil/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: depth
    kind: recommendation
    statement: Sow Siam Queen seed ¼ inch deep.
    applicability:
      conditions: Baker Creek Siam Queen Thai basil HB102 instructions; not every Thai basil selection.
    evidence:
    - source_id: baker-siam-queen
      relation: supports
      locator: How to Sow and Plant
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: Seed placement in tray or prepared soil.
  - id: germination-temperature
    kind: recommendation
    statement: Use a soil temperature of 70–85°F for Siam Queen germination.
    applicability:
      conditions: Baker Creek Siam Queen Thai basil HB102 instructions; not every Thai basil selection.
    evidence:
    - source_id: baker-siam-queen
      relation: supports
      locator: How to Sow and Plant
    quantity:
      property: germination_soil_temperature
      unit: degF
      min: 70
      max: 85
      basis: Soil temperature during germination, not room or mature-crop setpoint.
  - id: night-temperature
    kind: recommendation
    statement: Move Siam Queen seedlings outdoors when nighttime temperatures consistently exceed 50°F.
    applicability:
      conditions: Baker Creek Siam Queen Thai basil HB102 instructions; not every Thai basil selection.
    evidence:
    - source_id: baker-siam-queen
      relation: supports
      locator: When to Grow
    quantity:
      property: outdoor_night_temperature_threshold
      unit: degF
      value: 50
      basis: Nighttime air temperature must be above this value; frost danger also resolved.
  - id: spacing
    kind: recommendation
    statement: Space Siam Queen plants 8–12 inches apart.
    applicability:
      conditions: Baker Creek Siam Queen Thai basil HB102 instructions; not every Thai basil selection.
    evidence:
    - source_id: baker-siam-queen
      relation: supports
      locator: How to Sow and Plant
    quantity:
      property: plant_spacing
      unit: in
      min: 8
      max: 12
      basis: Between plants; no separate row width given.
  - id: harden
    kind: recommendation
    statement: Harden indoor-grown Siam Queen seedlings over 7–10 days before outdoor transplanting.
    applicability:
      conditions: Baker Creek Siam Queen Thai basil HB102 instructions; not every Thai basil selection.
    evidence:
    - source_id: baker-siam-queen
      relation: supports
      locator: How to Sow and Plant
    quantity:
      property: hardening_duration
      unit: day
      min: 7
      max: 10
      basis: Before outdoor transplant; exposure progression adjusted to weather.
  - id: care
    kind: recommendation
    statement: Keep Siam Queen soil moist without waterlogging and pinch growing tips to encourage branching.
    applicability:
      conditions: Baker Creek Siam Queen Thai basil HB102 instructions; not every Thai basil selection.
    evidence:
    - source_id: baker-siam-queen
      relation: supports
      locator: How to Grow
  - id: base-water
    kind: recommendation
    statement: Clemson recommends watering basil at its base rather than wetting foliage.
    applicability:
      conditions: General basil guidance used with the named supplier route; editorial combination.
    evidence:
    - source_id: clemson-basil
      relation: supports
      locator: Culture, moisture and irrigation paragraph
  relations:
  - predicate: applies_to
    target: /crops/thai-basil.md
  - predicate: applies_to
    target: /cultivars/siam-queen-thai-basil.md
---

# Establish Siam Queen basil and begin leaf production

Have labeled [Siam Queen seed](../cultivars/siam-queen-thai-basil.md), drained seed trays and seed-starting medium, a soil thermometer, water and a warm bright growing location. The supplier allows indoor starting or direct sowing after frost; choose one branch. Nursery-medium selection and transplant handling below are editorial implementation, not a separate trial.

## Sow and establish

<a id="depth"></a>
Sow Siam Queen seed ¼ inch deep.[^baker-siam-queen]

<a id="germination-temperature"></a>
Use a soil temperature of 70–85°F for Siam Queen germination.[^baker-siam-queen]

<a id="night-temperature"></a>
Move Siam Queen seedlings outdoors when nighttime temperatures consistently exceed 50°F.[^baker-siam-queen]

<a id="spacing"></a>
Space Siam Queen plants 8–12 inches apart.[^baker-siam-queen]

<a id="harden"></a>
Harden indoor-grown Siam Queen seedlings over 7–10 days before outdoor transplanting.[^baker-siam-queen]

Fill and moisten the tray medium, place seeds at the stated depth and cover. Label the lot and date, check moisture and soil temperature, and record actual emergence. Grow seedlings in a bright position; a lamp's required intensity is not defined here. Pot up rooted seedlings as needed without burying their stems deeper. Before planting outside, acclimate them gradually, confirm the temperature/frost conditions, mark the chosen spacing and transplant at the previous root-ball level. Water to settle the planting and check subsequent growth. For direct sowing, use the same depth in a warm prepared bed after frost danger; the supplier does not define a thinning stage.

## Ground and container choices

Use well-draining soil in full sun, following the supplier. Select soil amendments and any fertilizer from a local soil assessment and the actual product label. Do not convert the supplier's unspecified feeding schedule into a nutrient dose.

For pots, use the maintained [general basil transplant procedure](transplant-basil.md) for dimensions, peat-free medium and planting level. One plant per pot is an editorial starting layout, not an optimized Siam Queen density. Follow [container moisture and feeding](care-for-container-basil.md), checking existing medium nutrients and selecting its indoor or outdoor branch. A fabric bag is a transfer from pot guidance, not a bag trial. The cited minimum pot size is generic basil guidance; evaluate root fill and growth rather than treating it as a proven full-season optimum for this cultivar.

## Care, picking and follow-up

<a id="care"></a>
Keep Siam Queen soil moist without waterlogging and pinch growing tips to encourage branching.[^baker-siam-queen]

<a id="base-water"></a>
Clemson recommends watering basil at its base rather than wetting foliage.[^clemson-basil]

Inspect moisture before watering; distinguish wet soil with wilting from a dry root zone. Record changes and observe new growth. For yellow patches, use the [shared downy-mildew investigation](investigate-basil-symptoms.md): inspect corresponding undersides, seek diagnosis when uncertain, and use the supported removal response for confirmed disease. This route does not prescribe feeding as a default response to yellowing.

Use [pruning and physical leaf harvest](harvest-basil.md); record remaining foliage and later regrowth. The supplier sowing steps, general basil container tasks and extension harvest advice form an explicitly combined route, not one tested production protocol. Do not substitute the RHS surface-sowing method halfway through this covered-sowing branch. [Thai-basil hub](../crops/thai-basil.md) · [Source differences](../sources/thai-basil-research.md).


[^baker-siam-queen]: [Baker Creek — Siam Queen Thai basil, HB102](https://www.rareseeds.com/basil-siam-queen-thai).
[^clemson-basil]: [Clemson HGIC — Basil](https://hgic.clemson.edu/factsheet/basil/).
