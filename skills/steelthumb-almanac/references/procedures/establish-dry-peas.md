---
type: Procedure
title: Establish and monitor dry peas
description: Garden planting route, separate field density and a nodulation check.
status: draft
sources:
- id: usu-peas
  title: Dan Drost — How to Grow Peas in Your Garden, May 2020
  resource: https://extension.usu.edu/yardandgarden/research/peas-in-the-garden
- id: spg-seed
  title: Saskatchewan Pulse Growers — Peas Seeding, undated
  resource: https://saskpulse.com/growing-pulses/peas/peas-seeding/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: garden-layout
    kind: recommendation
    statement: USU uses ½–1 inch depth, 1–2 inches between seeds and 12–24 inches between rows for garden
      and dry peas.
    applicability:
      conditions: Utah spring garden route.
    evidence:
    - source_id: usu-peas
      relation: supports
      locator: Planting and Spacing
    quantity:
      property: sowing_depth
      unit: in
      min: 0.5
      max: 1
      basis: Garden route; remaining layout values retained in statement.
  - id: field-layout
    kind: recommendation
    statement: Saskatchewan guidance targets 75–85 plants/m² and a sowing depth of 3–8 cm.
    applicability:
      conditions: Western Canadian field production, not a container population.
    evidence:
    - source_id: spg-seed
      relation: supports
      locator: Seeding
    quantity:
      property: target_plant_density
      unit: plant/m2
      min: 75
      max: 85
      basis: Established plant target, not seed count.
  - id: nodules
    kind: recommendation
    statement: At about 3–4 weeks after germination, inspect gently excavated roots; pink/red nodule interiors
      indicate active fixation.
    applicability:
      conditions: Western Canadian pea guidance; destructive sample, not a fertilizer-dose calculation.
    evidence:
    - source_id: spg-seed
      relation: supports
      locator: Checking Nodulation
    quantity:
      property: nodulation_check_time
      unit: week
      min: 3
      max: 4
      basis: After germination.
  relations:
  - predicate: applies_to
    target: /crops/dry-pea.md
---

# Establish and monitor dry peas

Choose a labeled food-pea selection capable of completing mature-seed production in the local season. Have seed, drained ground, water, support appropriate to height, a soil test and a small digging tool. Plan a [drying space](harvest-dry-peas.md) before sowing.

For the Utah garden branch, use the already maintained [site, soil-test and spring-temperature inputs](plant-shelling-peas-utah.md). The same USU article explicitly includes dry peas in its planting guidance; only establishment is shared, not the fresh-seed harvest endpoint.

<a id="garden-layout"></a>
USU uses ½–1 inch depth, 1–2 inches between seeds and 12–24 inches between rows for garden and dry peas.[^usu-peas]

<a id="field-layout"></a>
Saskatchewan guidance targets 75–85 plants/m² and a sowing depth of 3–8 cm.[^spg-seed]

<a id="nodules"></a>
At about 3–4 weeks after germination, inspect gently excavated roots; pink/red nodule interiors indicate active fixation.[^spg-seed]

Mark and sow the chosen garden layout, cover evenly, label and inspect emergence. Do not combine the Canadian stand target with Utah spacing. The Canadian target requires seed-lot germination and expected establishment to calculate seed quantity; no universal seed-weight rate is inferred.

Use the shared [support, watering and flower-loss checks](care-for-shelling-peas.md) during growth, then switch to [dry-seed harvest](harvest-dry-peas.md). For weak growth, record soil moisture, soil-test information and actual nodulation observations before seeking local nutrient advice. A nodule check alone does not establish a rescue nitrogen rate. Inoculant strain, dose, compatibility and application require the chosen pea-labeled product's current instructions.

Containers and controlled systems need separate rooting, climate and nutrient evidence. [Crop](../crops/dry-pea.md).


[^usu-peas]: [Dan Drost — How to Grow Peas in Your Garden, May 2020](https://extension.usu.edu/yardandgarden/research/peas-in-the-garden).
[^spg-seed]: [Saskatchewan Pulse Growers — Peas Seeding, undated](https://saskpulse.com/growing-pulses/peas/peas-seeding/).
