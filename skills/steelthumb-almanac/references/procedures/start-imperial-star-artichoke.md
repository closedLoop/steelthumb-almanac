---
type: Procedure
title: Start Imperial Star artichoke
description: Named supplier sowing, cold exposure and transplant settings with required local nursery
  inputs.
status: draft
sources:
- id: johnnys-imperial-star
  title: Johnny’s Selected Seeds — Imperial Star artichoke, product 2120.51
  resource: https://www.johnnyseeds.com/vegetables/artichokes/imperial-star-artichoke-seed-2120.51.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Sow indoors 8–12 weeks before transplanting, placing 2–3 seeds per cell in a 50-cell tray
      at ¼ inch depth; thin to one plant.
    applicability:
      conditions: Johnny’s Imperial Star seed page, Growing Information; indoor nursery and outdoor transplant
        branch, not a universal vernalization threshold.
    evidence:
    - source_id: johnnys-imperial-star
      relation: supports
      locator: Culture
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: 2–3 seeds per cell; 50-cell tray, then one plant per cell.
  - id: temperatures
    kind: recommendation
    statement: Germinate at 70–80°F; grow seedlings at 60–70°F by day and 50–60°F at night.
    applicability:
      conditions: Johnny’s Imperial Star seed page, Growing Information; indoor nursery and outdoor transplant
        branch, not a universal vernalization threshold.
    evidence:
    - source_id: johnnys-imperial-star
      relation: supports
      locator: Culture
    quantity:
      property: germination_temperature
      unit: degF
      min: 70
      max: 80
      basis: Germination only; subsequent growth day 60–70°F, night 50–60°F.
  - id: cold
    kind: recommendation
    statement: The supplier specifies 10 days at 45–50°F to induce budding and warns that relying on outdoor
      transplant timing for this exposure may be unreliable.
    applicability:
      conditions: Johnny’s Imperial Star seed page, Growing Information; indoor nursery and outdoor transplant
        branch, not a universal vernalization threshold.
    evidence:
    - source_id: johnnys-imperial-star
      relation: supports
      locator: Important Cold Treatment (Vernalization)
    quantity:
      property: cold_treatment_duration
      unit: day
      value: 10
      basis: Supplier instruction paired with 45–50°F; no tested minimum seedling stage specified.
  - id: transplant
    kind: recommendation
    statement: Transplant at 6–12 weeks old, spacing plants 2–3 feet apart in rows 3–6 feet apart; protect
      from frost.
    applicability:
      conditions: Johnny’s Imperial Star seed page, Growing Information; indoor nursery and outdoor transplant
        branch, not a universal vernalization threshold.
    evidence:
    - source_id: johnnys-imperial-star
      relation: supports
      locator: Culture
    quantity:
      property: plant_spacing
      unit: ft
      min: 2
      max: 3
      basis: Within-row spacing; rows 3–6 feet apart, transplant age 6–12 weeks.
  relations:
  - predicate: applies_to
    target: /crops/globe-artichoke.md
---

# Start Imperial Star artichoke

## Purpose and prerequisites

Start [Imperial Star](../cultivars/artichoke-imperial-star.md) for the first-year branch of [globe artichoke](../crops/globe-artichoke.md). Obtain labeled seed, tray, temperature monitoring and a frost-protection plan. Select an intended transplant date for the local growing season and plan the cold treatment before sowing.

The inspected supplier text leaves nursery medium, moisture-check method, fertilizer product/rate and hardening schedule unspecified. Resolve those inputs using an applicable nursery protocol and product labels. This draft is not an independently complete nursery recipe.

## Source-supported sequence

<a id="sow"></a>
Sow indoors 8–12 weeks before transplanting, placing 2–3 seeds per cell in a 50-cell tray at ¼ inch depth; thin to one plant.[^johnnys-imperial-star]

<a id="temperatures"></a>
Germinate at 70–80°F; grow seedlings at 60–70°F by day and 50–60°F at night.[^johnnys-imperial-star]

<a id="cold"></a>
The supplier specifies 10 days at 45–50°F to induce budding and warns that relying on outdoor transplant timing for this exposure may be unreliable.[^johnnys-imperial-star]

<a id="transplant"></a>
Transplant at 6–12 weeks old, spacing plants 2–3 feet apart in rows 3–6 feet apart; protect from frost.[^johnnys-imperial-star]

Record temperature exposure separately from ordinary seedling growth conditions. Do not equate cool treatment with frost tolerance. The source does not specify the minimum developmental stage for treatment; obtain clarification for a proposed controlled-chilling schedule rather than assuming newly germinated seedlings are equivalent to transplant-sized plants.

## Establishment and follow-up

Use the site and moisture branch in [care](care-for-globe-artichoke.md); its Utah evidence is an explicit adaptation alongside this supplier layout. Inspect transplant moisture and establishment, then track whether flower stalks form. If none form, use the care page's differential before adding fertilizer by assumption. [Harvest](harvest-globe-artichoke.md) uses actual bud condition.

This task does not prescribe perennial overwintering, outdoor seed sowing or pot geometry. The [source catalog](../sources/globe-artichoke-research.md) preserves alternate regional guidance.


[^johnnys-imperial-star]: [Johnny’s Selected Seeds — Imperial Star artichoke, product 2120.51](https://www.johnnyseeds.com/vegetables/artichokes/imperial-star-artichoke-seed-2120.51.html).
