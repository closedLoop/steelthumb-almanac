---
type: Procedure
title: Care for mâche and investigate poor emergence
description: Moisture and weed management with separate seed-temperature and flowering checks.
status: draft
sources:
- id: vital-mache
  title: Vital Seeds — How to Grow Corn Salad
  resource: https://vitalseeds.co.uk/growing-resources/growing-resources/how-to-grow-corn-salad/
- id: johnny-vit
  title: Johnny’s Selected Seeds — Vit, 419.11
  resource: https://www.johnnyseeds.com/vegetables/greens/specialty-greens/vit-green-seed-419.11.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water-weeds
    kind: recommendation
    statement: Keep the crop weed-free and consistently watered during hot spells to reduce bolting risk.
    applicability:
      conditions: Vital Seeds UK corn-salad guidance.
    evidence:
    - source_id: vital-mache
      relation: supports
      locator: Plant Care
  - id: dormancy
    kind: descriptive
    statement: Johnny’s states that seed enters dormancy above 70°F (21°C).
    applicability:
      conditions: Mâche seed germination, not a lethal temperature for established plants.
    evidence:
    - source_id: johnny-vit
      relation: supports
      locator: CULTURE
    quantity:
      property: heat_dormancy_threshold
      unit: degF
      value: 70
      basis: Above this threshold; source approximate conversion 21°C.
  - id: emergence
    kind: descriptive
    statement: Johnny’s gives 10–14 days for germination.
    applicability:
      conditions: Supplier expectation for cool/mild mâche sowing; not guaranteed emergence.
    evidence:
    - source_id: johnny-vit
      relation: supports
      locator: CULTURE
    quantity:
      property: germination_interval
      unit: day
      min: 10
      max: 14
      basis: After sowing in supplier culture conditions.
  relations:
  - predicate: applies_to
    target: /crops/mache.md
---

# Care for mâche and investigate poor emergence

Start from [sowing](sow-mache.md). Retain seed lot, dates, soil temperature and recent moisture observations. The supported care guidance is qualitative; numeric irrigation and fertilizer doses need site/product evidence.

<a id="water-weeds"></a>
Keep the crop weed-free and consistently watered during hot spells to reduce bolting risk.[^vital-mache]

<a id="dormancy"></a>
Johnny’s states that seed enters dormancy above 70°F (21°C).[^johnny-vit]

<a id="emergence"></a>
Johnny’s gives 10–14 days for germination.[^johnny-vit]

## Investigate and follow up

Editorial sequence: separate seed that has not emerged from established plants producing a flower stalk, wilting, or showing damage. Check elapsed time and measured soil temperature before declaring a seed lot dead. If temperature exceeds the chosen sowing window, choose a cooler sowing period and compare a recorded new sowing rather than applying an unresearched chemical treatment. Check moisture independently; heat-related dormancy is not a diagnosis for every missing seedling.

For established plants, correct identified dry conditions using the watering guidance, remove competing weeds, and record later leaf development. This does not claim existing flowering reverses. For unexplained lesions or collapse, seek local diagnosis. No mildew-resistance label is used as a substitute for symptom identification.

Containers, nutrient solutions and protected crops need their own moisture/feed/airflow decisions; source mentions of those systems do not supply a complete procedure. [Harvest](harvest-mache.md) · [Crop hub](../crops/mache.md).


[^vital-mache]: [Vital Seeds — How to Grow Corn Salad](https://vitalseeds.co.uk/growing-resources/growing-resources/how-to-grow-corn-salad/).
[^johnny-vit]: [Johnny’s Selected Seeds — Vit, 419.11](https://www.johnnyseeds.com/vegetables/greens/specialty-greens/vit-green-seed-419.11.html).
