---
type: Procedure
title: Start common sage from seed for transplanting
description: Supplier sowing, thinning and outdoor-spacing route with explicit nursery inputs.
status: draft
sources:
- id: johnnys-common-sage
  title: 'Johnny''s Selected Seeds — Common Sage (Salvia officinalis) from Seed: Key Growing Information;
    date unspecified'
  resource: https://www.johnnyseeds.com/growers-library/herbs/sage/sage-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: schedule
    kind: recommendation
    statement: Start common sage indoors 6–8 weeks before the last spring frost.
    applicability:
      conditions: Johnny's common sage seed guidance; transplant branch tied to local last spring frost,
        not a named cultivar trial.
    evidence:
    - source_id: johnnys-common-sage
      relation: supports
      locator: Sowing — Transplant
    quantity:
      property: sowing_lead_time
      unit: week
      min: 6
      max: 8
      basis: Before local last spring frost, not before a universal calendar date.
  - id: sow
    kind: recommendation
    statement: Sow 2–3 seeds per individual container, ¼ inch deep; after germination thin to one plant.
    applicability:
      conditions: Johnny's common sage seed guidance; transplant branch tied to local last spring frost,
        not a named cultivar trial.
    evidence:
    - source_id: johnnys-common-sage
      relation: supports
      locator: Sowing — Transplant
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: Container seed depth; seed count and thinning endpoint retained in statement.
  - id: germinate
    kind: recommendation
    statement: The supplier gives 7–21 days to germination at 65–70°F (18–21°C).
    applicability:
      conditions: Johnny's common sage seed guidance; transplant branch tied to local last spring frost,
        not a named cultivar trial.
    evidence:
    - source_id: johnnys-common-sage
      relation: supports
      locator: Days to Germination
    quantity:
      property: germination_temperature
      unit: degF
      min: 65
      max: 70
      basis: Supplier range; Celsius is rounded source conversion, duration is conditional.
  - id: plant
    kind: recommendation
    statement: Transplant after the last frost, 12 inches between plants and 18 inches between rows.
    applicability:
      conditions: Johnny's common sage seed guidance; transplant branch tied to local last spring frost,
        not a named cultivar trial.
    evidence:
    - source_id: johnnys-common-sage
      relation: supports
      locator: Sowing — Transplant
    quantity:
      property: transplant_plant_spacing
      unit: in
      value: 12
      basis: Plants within rows; separate row interval 18 inches.
  relations:
  - predicate: applies_to
    target: /crops/sage.md
---

# Start common sage from seed for transplanting

Use labeled [Salvia officinalis seed](../crops/sage.md), individual draining containers and a nursery setup. Choose a seed-starting medium and its moisture/feed instructions before sowing; this crop-specific supplier page does not specify a mix. Record seed lot, intended local frost reference and sowing date.

<a id="schedule"></a>
Start common sage indoors 6–8 weeks before the last spring frost.[^johnnys-common-sage]

<a id="sow"></a>
Sow 2–3 seeds per individual container, ¼ inch deep; after germination thin to one plant.[^johnnys-common-sage]

<a id="germinate"></a>
The supplier gives 7–21 days to germination at 65–70°F (18–21°C).[^johnnys-common-sage]

Editorial handling: fill the containers, place the seeds, cover to the stated depth, label and monitor actual medium moisture and temperature. Retain one seedling per container after emergence. Check seed-lot details, depth, moisture and measured temperature if emergence is poor; a delayed seedling is not by itself evidence of disease. Seek local identification for collapsing seedlings rather than automatically adding a chemical treatment.

<a id="plant"></a>
Transplant after the last frost, 12 inches between plants and 18 inches between rows.[^johnnys-common-sage]

Before moving outdoors, obtain a suitable hardening plan and check current weather and root development. This page supplies no numerical transplant age/height or acclimation duration. The [UK planting task](plant-culinary-sage.md) can supply disclosed physical planting guidance, but combining its readiness and care details with this supplier route is an editorial adaptation, not a validated joint protocol.

The source's nursery light intensity, irrigation dose, final container size and fertilizer dose remain unknown. Its outdoor soil fertility wording does not establish the [UK care task's](tend-culinary-sage.md) no-feed recommendation for every seed-grown crop. Select a local soil/product plan rather than infer one from this guide. Continue to [age-sensitive harvest guidance](harvest-culinary-sage.md#first-year). [Source notes](../sources/sage-research.md).


[^johnnys-common-sage]: [Johnny's Selected Seeds — Common Sage (Salvia officinalis) from Seed: Key Growing Information; date unspecified](https://www.johnnyseeds.com/growers-library/herbs/sage/sage-key-growing-information.html).
