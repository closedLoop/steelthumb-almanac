---
type: Procedure
title: Care for redcurrants and investigate leaf loss
description: Separate ground/container water decisions, labeled feeding and an initial sawfly investigation.
status: draft
sources:
- id: ontario-currant
  title: OMAFRA (November 2022), factsheet 22-033 — Growing Currants and Gooseberries for Home Gardens
  resource: https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf
- id: rhs-red
  title: RHS Advice Team — How to grow redcurrants
  resource: https://www.rhs.org.uk/fruit/redcurrants/grow-your-own
- id: rhs-sawfly
  title: RHS Advice Team — Gooseberry sawfly
  resource: https://www.rhs.org.uk/biodiversity/gooseberry-sawfly
- id: rhs-white
  title: RHS Advice Team — How to grow whitecurrants
  resource: https://www.rhs.org.uk/fruit/whitecurrants/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ground-water
    kind: recommendation
    statement: Ontario guidance calls for about 25 mm weekly rain plus irrigation from bloom through harvest;
      water prolonged postharvest drought without stimulating late-fall growth.
    applicability:
      conditions: OMAFRA Ontario home-garden redcurrant guidance; ground-grown nursery plants.
    evidence:
    - source_id: ontario-currant
      relation: supports
      locator: Irrigation, PDF page 3
    quantity:
      property: weekly_total_water
      unit: mm/week
      value: 25
      basis: Approximate combined rain and irrigation during bloom-to-harvest; not a container dose.
  - id: pot-care
    kind: recommendation
    statement: Keep container compost evenly moist; during active growth, RHS offers fortnightly organic
      high-potassium liquid feeding. Use the actual product dilution.
    applicability:
      conditions: RHS UK redcurrant and whitecurrant guidance; pot-care applies only to containers.
    evidence:
    - source_id: rhs-red
      relation: supports
      locator: Watering; Feeding
    - source_id: rhs-white
      relation: supports
      locator: Watering; Feeding
    quantity:
      property: liquid_feed_interval
      unit: week
      value: 2
      basis: Active-growing-season option; concentration requires the product label.
  - id: sawfly
    kind: descriptive
    statement: Leaf loss with pale-green, black-spotted, black-headed larvae can indicate common gooseberry
      sawfly; other sawflies and moth larvae also feed on currants.
    applicability:
      conditions: RHS UK redcurrant and whitecurrant guidance; pot-care applies only to containers.
    evidence:
    - source_id: rhs-sawfly
      relation: supports
      locator: Symptoms
  - id: inspect-larvae
    kind: recommendation
    statement: Inspect leaves regularly, including the lower bush interior; tolerate sawflies where possible
      or remove larvae by hand when needed and practical.
    applicability:
      conditions: RHS UK redcurrant and whitecurrant guidance; pot-care applies only to containers.
    evidence:
    - source_id: rhs-sawfly
      relation: supports
      locator: Management; Biology
  relations:
  - predicate: applies_to
    target: /crops/redcurrant.md
  - predicate: applies_to
    target: /crops/whitecurrant.md
---

# Care for redcurrants and investigate leaf loss

Use this after [planting](plant-redcurrant.md). Have access to water, a rainfall record for the ground branch, and the exact feed label for the pot branch. Cultivar, soil and local growing season remain part of the care record.

[Whitecurrants](../crops/whitecurrant.md) share only the pot-care and sawfly sections here; use their [own ground-care page](care-for-whitecurrant.md). Ontario ground water guidance remains redcurrant-only.

## Moisture and nutrients

<a id="ground-water"></a>
Ontario guidance calls for about 25 mm weekly rain plus irrigation from bloom through harvest; water prolonged postharvest drought without stimulating late-fall growth.[^ontario-currant]

<a id="pot-care"></a>
Keep container compost evenly moist; during active growth, RHS offers fortnightly organic high-potassium liquid feeding. Use the actual product dilution.[^rhs-red][^rhs-white]

The Ontario water figure is not a universal indoor irrigation schedule. Editorial practice: compare rainfall and soil moisture before irrigation, and investigate poor drainage rather than interpreting every wilted leaf as a need for more water. For ground nutrition, obtain a soil-based recommendation and product instructions; for pots, the stated interval does not determine concentration. Container repotting, topdressing and winter protection still need a complete route.

## Distinguish feeding damage from unexplained decline

<a id="sawfly"></a>
Leaf loss with pale-green, black-spotted, black-headed larvae can indicate common gooseberry sawfly; other sawflies and moth larvae also feed on currants.[^rhs-sawfly]

<a id="inspect-larvae"></a>
Inspect leaves regularly, including the lower bush interior; tolerate sawflies where possible or remove larvae by hand when needed and practical.[^rhs-sawfly]

Editorial follow-up: photograph or describe larvae and the location of fresh damage, then recheck for new feeding and additional larvae after any removal. Leaf spots, scorch or wilting without visible feeding need another diagnosis. This preliminary check cannot identify every larva or justify a pesticide selection. No chemical or purchased biological treatment is prescribed.

For poor cropping, record whether flowers formed, whether fruit set, and whether fruit later disappeared; obtain a region-appropriate diagnosis before changing pruning or nutrition. [Pruning](prune-redcurrant.md) owns that separate task; [harvest](harvest-redcurrant.md) owns picking. [Crop](../crops/redcurrant.md).


[^ontario-currant]: [OMAFRA (November 2022), factsheet 22-033 — Growing Currants and Gooseberries for Home Gardens](https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf).
[^rhs-red]: [RHS Advice Team — How to grow redcurrants](https://www.rhs.org.uk/fruit/redcurrants/grow-your-own).
[^rhs-sawfly]: [RHS Advice Team — Gooseberry sawfly](https://www.rhs.org.uk/biodiversity/gooseberry-sawfly).

[^rhs-white]: [RHS Advice Team — How to grow whitecurrants](https://www.rhs.org.uk/fruit/whitecurrants/grow-your-own).
