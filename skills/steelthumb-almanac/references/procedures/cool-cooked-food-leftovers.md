---
type: Procedure
title: Cool household cooked leftovers promptly
description: Shallow containers, monitored refrigeration and ordinary versus hot-exposure
  time boundaries.
status: draft
sources:
- id: foodsafety-four-steps
  title: FoodSafety.gov — 4 Steps to Food Safety; last reviewed 18 September 2023,
    accessed 31 December 2026
  resource: https://www.foodsafety.gov/keep-food-safe/4-steps-to-food-safety
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: shallow-prompt
    kind: recommendation
    statement: Put leftovers into shallow containers and refrigerate promptly.
    applicability:
      conditions: Household perishable cooked food, including boiled amaranth; general
        U.S. public food-handling guidance, not a commercial cooling validation or
        food-specific shelf-life trial.
    evidence:
    - source_id: foodsafety-four-steps
      relation: supports
      locator: 'Chill: Refrigerate and Freeze Food Properly'
  - id: cold-limit
    kind: recommendation
    statement: Keep the refrigerator at 40°F or below and check it with an appliance
      thermometer.
    applicability:
      conditions: Household perishable cooked food, including boiled amaranth; general
        U.S. public food-handling guidance, not a commercial cooling validation or
        food-specific shelf-life trial.
    evidence:
    - source_id: foodsafety-four-steps
      relation: supports
      locator: Chill, refrigerator/freezer bullet
    quantity:
      property: refrigerator_upper_temperature
      unit: degF
      value: 40
      basis: Upper refrigeration limit, not a food-core cooling-time measurement.
  - id: two-hours
    kind: recommendation
    statement: Do not leave perishable food unrefrigerated for more than 2 hours.
    applicability:
      conditions: Household perishable cooked food, including boiled amaranth; general
        U.S. public food-handling guidance, not a commercial cooling validation or
        food-specific shelf-life trial.
    evidence:
    - source_id: foodsafety-four-steps
      relation: supports
      locator: Chill, time limit bullet
    quantity:
      property: maximum_unrefrigerated_time
      unit: h
      value: 2
      basis: General boundary; hot exposure has a shorter limit.
  - id: hot-hour
    kind: recommendation
    statement: If exposed to temperatures above 90°F, refrigerate within 1 hour.
    applicability:
      conditions: Household perishable cooked food, including boiled amaranth; general
        U.S. public food-handling guidance, not a commercial cooling validation or
        food-specific shelf-life trial.
    evidence:
    - source_id: foodsafety-four-steps
      relation: supports
      locator: Chill, time limit bullet
    quantity:
      property: hot_exposure_refrigeration_deadline
      unit: h
      value: 1
      basis: Applies when exposure temperature exceeds 90°F; not the cooked food’s
        initial core temperature.
---

# Cool household cooked leftovers promptly

Use this task when perishable cooked food will not be eaten promptly, including [boiled grain amaranth](boil-grain-amaranth.md). Have clean shallow containers, an operating refrigerator and an appliance thermometer. Track when cooking/serving ended and any time out of refrigeration. It is not a canning, drying, raw-produce or long-term storage procedure.

<a id="shallow-prompt"></a>
Put leftovers into shallow containers and refrigerate promptly.[^foodsafety-four-steps]

<a id="cold-limit"></a>
Keep the refrigerator at 40°F or below and check it with an appliance thermometer.[^foodsafety-four-steps]

<a id="two-hours"></a>
Do not leave perishable food unrefrigerated for more than 2 hours.[^foodsafety-four-steps]

<a id="hot-hour"></a>
If exposed to temperatures above 90°F, refrigerate within 1 hour.[^foodsafety-four-steps]

Do not use the time limit as a planned wait on the counter. Portion large amounts into the prepared shallow containers, put them in the refrigerator promptly, and label contents and preparation date. These are implementation steps for the source’s rapid-cooling guidance; the source does not define one maximum container depth for every food.

Editorial failure handling: if time or refrigerator conditions are unknown or limits were exceeded, withhold the food and obtain applicable food-safety guidance. Do not certify a batch by smell, appearance or reheating. Check the thermometer and elapsed time when investigating a failure, correct the refrigeration problem before another batch, and record what happened.

This task ends at promptly refrigerated leftovers. Continue with [storage and measured reheating](use-refrigerated-cooked-leftovers.md), which preserves regional general duration guidance and its limits. Obtain applicable food-specific guidance before claiming a shelf life for a particular dish. [Evidence scope](../sources/grain-amaranth-cooking-research.md).


[^foodsafety-four-steps]: [FoodSafety.gov — 4 Steps to Food Safety; last reviewed 18 September 2023, accessed 31 December 2026](https://www.foodsafety.gov/keep-food-safe/4-steps-to-food-safety).
