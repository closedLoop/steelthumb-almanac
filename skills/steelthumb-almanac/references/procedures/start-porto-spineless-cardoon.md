---
type: Procedure
title: Start Porto Spineless cardoon
description: Named sowing and transplant settings with an explicit field-care handoff.
status: draft
sources:
- id: johnnys-porto-cardoon
  title: Johnny’s Selected Seeds — Porto Spineless cardoon, product 1749.11
  resource: https://www.johnnyseeds.com/vegetables/cardoon/porto-spineless-cardoon-seed-1749.11.html
- id: wisconsin-cardoon2026
  title: Susan Mahr, UW–Madison Extension — Cardoon, Cynara cardunculus (revised July 2026)
  resource: https://hort.extension.wisc.edu/articles/cardoon-cynara-cardunculus/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Start 6–8 weeks before transplanting; sow 2–3 seeds per cell in a 50-cell tray, ¼ inch
      deep, and keep soil moist until emergence.
    applicability:
      conditions: Johnny’s Porto Spineless cardoon growing instructions; seed nursery and field transplant
        branch.
    evidence:
    - source_id: johnnys-porto-cardoon
      relation: supports
      locator: Culture
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: 2–3 seeds per cell; lead 6–8 weeks before transplant, not automatically before last frost.
  - id: temperature
    kind: recommendation
    statement: Germinate at 70–80°F; grow seedlings at 60–70°F by day and 50–60°F at night.
    applicability:
      conditions: Johnny’s Porto Spineless cardoon growing instructions; seed nursery and field transplant
        branch.
    evidence:
    - source_id: johnnys-porto-cardoon
      relation: supports
      locator: Culture
    quantity:
      property: germination_temperature
      unit: degF
      min: 70
      max: 80
      basis: Germination; subsequent day and night growth settings differ.
  - id: transplant
    kind: recommendation
    statement: Thin to one plant at the first true leaves; harden off and transplant 2–3 feet apart in
      rows 3–6 feet apart, protecting from frost.
    applicability:
      conditions: Johnny’s Porto Spineless cardoon growing instructions; seed nursery and field transplant
        branch.
    evidence:
    - source_id: johnnys-porto-cardoon
      relation: supports
      locator: Culture
    quantity:
      property: plant_spacing
      unit: ft
      min: 2
      max: 3
      basis: Within-row spacing; between rows 3–6 feet.
  - id: site
    kind: recommendation
    statement: Use full sun, well-drained soil and shelter from strong winds.
    applicability:
      conditions: Johnny’s Porto Spineless cardoon growing instructions; seed nursery and field transplant
        branch.
    evidence:
    - source_id: wisconsin-cardoon2026
      relation: supports
      locator: Landscape Use of Cardoon
  relations:
  - predicate: applies_to
    target: /crops/cardoon.md
---

# Start Porto Spineless cardoon

## Purpose and prerequisites

Start [Porto Spineless](../cultivars/cardoon-porto-spineless.md) for [cardoon](../crops/cardoon.md) stalk harvest. Obtain labeled seed, tray, depth measure and temperature monitoring. Choose a local transplant date and frost-protection plan. Resolve nursery medium, feeding and hardening instructions before sowing; the inspected paragraph does not provide a complete nursery protocol.

## Sow and establish

<a id="sow"></a>
Start 6–8 weeks before transplanting; sow 2–3 seeds per cell in a 50-cell tray, ¼ inch deep, and keep soil moist until emergence.[^johnnys-porto-cardoon]

<a id="temperature"></a>
Germinate at 70–80°F; grow seedlings at 60–70°F by day and 50–60°F at night.[^johnnys-porto-cardoon]

<a id="transplant"></a>
Thin to one plant at the first true leaves; harden off and transplant 2–3 feet apart in rows 3–6 feet apart, protecting from frost.[^johnnys-porto-cardoon]

<a id="site"></a>
Use full sun, well-drained soil and shelter from strong winds.[^wisconsin-cardoon2026]

The site statement is a disclosed UW extension addition to the supplier branch. Field watering frequency/volume and nutrient product/rate remain required local inputs; do not infer them from germination moisture instructions. Pot size is not inferred from row spacing.

## Follow-up

Record seed lot, emergence, actual temperatures, thinning stage, transplant date and spacing. Editorial investigation: distinguish failure to emerge from post-emergence collapse or transplant wilt. Check recorded moisture, temperature and root condition; seek local diagnosis for unexplained losses instead of applying treatment from symptoms alone.

Once the plants have grown sufficiently, use [light exclusion and harvest](blanch-and-harvest-cardoon.md). Its start-age wording is unresolved, so do not automatically count a fixed interval from this sowing date. [Source boundaries](../sources/cardoon-research.md).


[^johnnys-porto-cardoon]: [Johnny’s Selected Seeds — Porto Spineless cardoon, product 1749.11](https://www.johnnyseeds.com/vegetables/cardoon/porto-spineless-cardoon-seed-1749.11.html).
[^wisconsin-cardoon2026]: [Susan Mahr, UW–Madison Extension — Cardoon, Cynara cardunculus (revised July 2026)](https://hort.extension.wisc.edu/articles/cardoon-cynara-cardunculus/).
