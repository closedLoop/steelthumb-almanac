---
type: Guide
title: Starting Millennium asparagus from seed
description: Supplier nursery timing, cell sowing and day/night settings with an unresolved field handoff.
status: draft
sources:
- id: johnnys-millennium
  title: Johnny’s Selected Seeds — Millennium F1 asparagus seed, product 3455
  resource: https://www.johnnyseeds.com/vegetables/asparagus/millennium-f1-asparagus-seed-3455.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: lead
    kind: recommendation
    statement: Start indoors 12–14 weeks before the intended transplant date.
    applicability:
      conditions: Johnny’s product 3455 Millennium asparagus seed page, Growing Information; supplier
        nursery settings, not a verified end-to-end local route.
    evidence:
    - source_id: johnnys-millennium
      relation: supports
      locator: Growing from seeds, first sentence
    quantity:
      property: nursery_lead
      unit: week
      min: 12
      max: 14
      basis: Before intended transplant date, not before last frost.
  - id: sowing
    kind: recommendation
    statement: Sow one seed per 2-inch cell, ½–¾ inch deep.
    applicability:
      conditions: Johnny’s product 3455 Millennium asparagus seed page, Growing Information; supplier
        nursery settings, not a verified end-to-end local route.
    evidence:
    - source_id: johnnys-millennium
      relation: supports
      locator: Growing from seeds, second sentence
    quantity:
      property: sowing_depth
      unit: in
      min: 0.5
      max: 0.75
      basis: One seed per 2-inch cell; source does not specify cell depth.
  - id: germination
    kind: recommendation
    statement: Use daytime germination temperatures of 75–80°F and nights of 65°F.
    applicability:
      conditions: Johnny’s product 3455 Millennium asparagus seed page, Growing Information; supplier
        nursery settings, not a verified end-to-end local route.
    evidence:
    - source_id: johnnys-millennium
      relation: supports
      locator: Growing from seeds, germination sentence
    quantity:
      property: day_germination_temperature
      unit: degF
      min: 75
      max: 80
      basis: Daytime; night target 65°F, not an all-day mean.
  - id: transplant-boundary
    kind: recommendation
    statement: The supplier transplants seedlings after the last frost into the middle of a W-shaped furrow
      and adds soil gradually without burying small ferns.
    applicability:
      conditions: Johnny’s product 3455 Millennium asparagus seed page, Growing Information; supplier
        nursery settings, not a verified end-to-end local route.
    evidence:
    - source_id: johnnys-millennium
      relation: supports
      locator: Growing from seeds, final sentences
---

# Starting Millennium asparagus from seed

Use with labeled [Guelph Millennium](../cultivars/asparagus-guelph-millennium.md) seed and the [asparagus hub](../crops/asparagus.md). These instructions describe one supplier branch. Seed-start date is calculated from an intended transplant date; do not substitute a crown-planting date without checking the seedling route.

<a id="lead"></a>
Start indoors 12–14 weeks before the intended transplant date.[^johnnys-millennium]

<a id="sowing"></a>
Sow one seed per 2-inch cell, ½–¾ inch deep.[^johnnys-millennium]

<a id="germination"></a>
Use daytime germination temperatures of 75–80°F and nights of 65°F.[^johnnys-millennium]

<a id="transplant-boundary"></a>
The supplier transplants seedlings after the last frost into the middle of a W-shaped furrow and adds soil gradually without burying small ferns.[^johnnys-millennium]

## Inputs still needed

This is a partial nursery reference. The inspected passage does not define the sowing medium, moisture-check method, fertilizer product/rate, hardening schedule, or transplant-readiness stage. Obtain those from a current packet or locally applicable nursery guidance before treating this as a complete procedure. Cell width is not cell depth or a permanent-container dimension.

The W-shaped furrow has no numerical cross-section in the inspected text. The existing [Minnesota crown procedure](../procedures/plant-asparagus-crowns.md) should not silently replace that seedling geometry. The supplier also presents a crown route, which is not copied here as a seedling recipe.

Editorial records: save seed lot, sowing date, intended transplant date, actual day/night conditions and emergence observations. If emergence is poor, check recorded depth, moisture and temperature before attributing the result to climate adaptation. No germination-time or success-rate guarantee is supplied. [Source differences](../sources/asparagus-research.md#millennium) include pH and harvest-age advice; resolve those within a chosen local route.


[^johnnys-millennium]: [Johnny’s Selected Seeds — Millennium F1 asparagus seed, product 3455](https://www.johnnyseeds.com/vegetables/asparagus/millennium-f1-asparagus-seed-3455.html).
