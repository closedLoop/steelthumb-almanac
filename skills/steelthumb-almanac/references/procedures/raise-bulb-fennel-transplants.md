---
type: Procedure
title: Raise bulb fennel transplants
description: Supplier nursery settings and readiness checks for Florence fennel seedlings.
status: draft
sources:
- id: johnny-orazio-fennel
  title: Johnny’s Selected Seeds — Orazio F1 Fennel, product 3273.56
  resource: https://www.johnnyseeds.com/vegetables/fennel/orazio-f1-fennel-seed-3273.56.html
- id: johnny-fennel-production-2016
  title: Johnny’s Selected Seeds — Bulb Fennel Production (revised 2016-10-31)
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw43f08a9b/assets/information/fennel-bulb-production.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cells
    kind: recommendation
    statement: Use 1–2-inch cells, sowing three seeds per cell at ¼-inch depth.
    applicability:
      conditions: Johnny’s bulb-fennel nursery guidance, used here for its named Orazio F1 selection;
        field season requires local selection.
    evidence:
    - source_id: johnny-orazio-fennel
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: seed_depth
      unit: in
      value: 0.25
      basis: Three seeds per 1–2-inch cell; not field spacing.
  - id: thin
    kind: recommendation
    statement: Thin to one plant per cell after emergence.
    applicability:
      conditions: Johnny’s bulb-fennel nursery guidance, used here for its named Orazio F1 selection;
        field season requires local selection.
    evidence:
    - source_id: johnny-fennel-production-2016
      relation: supports
      locator: Printed p. 1, TRANSPLANTING
    quantity:
      property: seedlings_per_cell
      unit: plant/cell
      value: 1
      basis: Retained nursery stand.
  - id: age
    kind: recommendation
    statement: Grow for 4–6 weeks or until the plug can be removed without disturbing roots.
    applicability:
      conditions: Johnny’s bulb-fennel nursery guidance, used here for its named Orazio F1 selection;
        field season requires local selection.
    evidence:
    - source_id: johnny-orazio-fennel
      relation: supports
      locator: TRANSPLANTING
    quantity:
      property: nursery_duration
      unit: week
      min: 4
      max: 6
      basis: Supplier interval accompanied by intact-rootball readiness.
  - id: height
    kind: recommendation
    statement: The production sheet transplants seedlings at 3–4 inches tall.
    applicability:
      conditions: Johnny’s bulb-fennel nursery guidance, used here for its named Orazio F1 selection;
        field season requires local selection.
    evidence:
    - source_id: johnny-fennel-production-2016
      relation: supports
      locator: Printed p. 1, TRANSPLANTING
    quantity:
      property: transplant_height
      unit: in
      min: 3
      max: 4
      basis: Supplementary readiness cue from generic 2016 bulb-fennel sheet.
  - id: root-damage
    kind: recommendation
    statement: 'Handle roots carefully: disturbance may induce bolting.'
    applicability:
      conditions: Johnny’s bulb-fennel nursery guidance, used here for its named Orazio F1 selection;
        field season requires local selection.
    evidence:
    - source_id: johnny-orazio-fennel
      relation: supports
      locator: TRANSPLANTING
  - id: full-spacing
    kind: recommendation
    statement: The supplier spaces full-size bulb-fennel transplants 6 inches apart.
    applicability:
      conditions: Johnny’s bulb-fennel nursery guidance, used here for its named Orazio F1 selection;
        field season requires local selection.
    evidence:
    - source_id: johnny-fennel-production-2016
      relation: supports
      locator: Printed p. 1, TRANSPLANTING
    quantity:
      property: plant_spacing
      unit: in
      value: 6
      basis: Full-size endpoint; no transplant row spacing stated in this passage.
  relations:
  - predicate: applies_to
    target: /crops/bulb-fennel.md
---

# Raise bulb fennel transplants

Use labeled [bulb fennel](../crops/bulb-fennel.md), such as [Orazio F1](../cultivars/bulb-fennel-orazio.md), a cell tray, seed-starting medium, water and light. Choose the local transplant window before counting back the nursery interval. Product-page directions are supplemented by the same publisher’s dated production sheet; these are not independent trials.

## Sow and grow the plugs

<a id="cells"></a>
Use 1–2-inch cells, sowing three seeds per cell at ¼-inch depth.[^johnny-orazio-fennel]

<a id="thin"></a>
Thin to one plant per cell after emergence.[^johnny-fennel-production-2016]

<a id="age"></a>
Grow for 4–6 weeks or until the plug can be removed without disturbing roots.[^johnny-orazio-fennel]

Editorial nursery inputs: follow the chosen medium’s watering and nutrient directions and monitor emergence, moisture and seedling form. Exact germination temperature, light intensity and feed schedule are not supplied by the adopted passages. Obtain those inputs for a controlled-environment nursery; these instructions do not constitute an automated propagation recipe.

## Check readiness and plan planting

<a id="height"></a>
The production sheet transplants seedlings at 3–4 inches tall.[^johnny-fennel-production-2016]

<a id="root-damage"></a>
Handle roots carefully: disturbance may induce bolting.[^johnny-orazio-fennel]

<a id="full-spacing"></a>
The supplier spaces full-size bulb-fennel transplants 6 inches apart.[^johnny-fennel-production-2016]

Stop this nursery task with plants ready for a locally selected field window, not at a promised harvest date. Keep the rootball intact during removal. The [field-transplant procedure](transplant-bulb-fennel.md) offers an Italian layout with RHS depth/hardening guidance. Selecting it for Orazio is a disclosed cultivar/source transfer, replacing the supplier spacing below; detailed nursery acclimatisation still needs local instructions. The supplier’s 6-inch spacing differs from the [UK direct-sown layout](sow-bulb-fennel.md#thin); do not silently mix the two. No transplant-row dimension is inferred from the supplier’s separate direct-seeding paragraph.

Record sowing/emergence dates, plug size, height and root condition. For weak seedlings or damaged roots, obtain nursery diagnosis rather than promise recovery or rush planting. Review [bolting causes](care-for-bulb-fennel.md#stress) before the next attempt and retain actual outcomes separately. [Care](care-for-bulb-fennel.md) and [harvest](harvest-bulb-fennel.md) remain maintained tasks; using them with this supplier nursery method is a disclosed source combination, not a trial result.


[^johnny-orazio-fennel]: [Johnny’s Selected Seeds — Orazio F1 Fennel, product 3273.56](https://www.johnnyseeds.com/vegetables/fennel/orazio-f1-fennel-seed-3273.56.html).
[^johnny-fennel-production-2016]: [Johnny’s Selected Seeds — Bulb Fennel Production (revised 2016-10-31)](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw43f08a9b/assets/information/fennel-bulb-production.pdf).
