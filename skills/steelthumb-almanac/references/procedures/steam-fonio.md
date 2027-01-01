---
type: Procedure
title: Steam food-ready fonio
description: Pierre Thiam’s two-stage steaming method, separated from field processing and instant-product
  instructions.
status: draft
sources:
- id: thiam-basic-fonio
  title: 'Pierre Thiam — Basic Fonio, James Beard Foundation; excerpt credited to Senegal: Modern Senegalese
    Recipes from the Source to the Bowl, with Jennifer Sit'
  resource: https://www.jamesbeard.org/recipes/basic-fonio
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: amount
    kind: recommendation
    statement: Begin with one cup of uncooked, food-ready fonio.
    applicability:
      conditions: Pierre Thiam’s published steaming method for cleaned food-ready fonio; not unprocessed
        paddy, treated planting seed, or a demonstrated black-fonio method.
    evidence:
    - source_id: thiam-basic-fonio
      relation: supports
      locator: Ingredients
    quantity:
      property: uncooked_fonio_volume
      unit: cup
      basis: Recipe batch volume or approximate cooking stage; tenderness remains the completion cue.
      value: 1
  - id: wash
    kind: recommendation
    statement: Wash in repeated changes of warm water until clear, then drain thoroughly.
    applicability:
      conditions: Pierre Thiam’s published steaming method for cleaned food-ready fonio; not unprocessed
        paddy, treated planting seed, or a demonstrated black-fonio method.
    evidence:
    - source_id: thiam-basic-fonio
      relation: supports
      locator: Method, washing paragraph
  - id: basket
    kind: recommendation
    statement: Place the grain in a steamer basket lined with damp cheesecloth.
    applicability:
      conditions: Pierre Thiam’s published steaming method for cleaned food-ready fonio; not unprocessed
        paddy, treated planting seed, or a demonstrated black-fonio method.
    evidence:
    - source_id: thiam-basic-fonio
      relation: supports
      locator: Method, steamer paragraph
  - id: first-steam
    kind: recommendation
    statement: Cover over simmering salted water and steam for about fifteen minutes.
    applicability:
      conditions: Pierre Thiam’s published steaming method for cleaned food-ready fonio; not unprocessed
        paddy, treated planting seed, or a demonstrated black-fonio method.
    evidence:
    - source_id: thiam-basic-fonio
      relation: supports
      locator: Method, steamer paragraph
    quantity:
      property: first_steaming_duration
      unit: minute
      basis: Recipe batch volume or approximate cooking stage; tenderness remains the completion cue.
      value: 15
  - id: moisten
    kind: recommendation
    statement: Remove from heat, fluff, and sprinkle with a few tablespoons of salted water.
    applicability:
      conditions: Pierre Thiam’s published steaming method for cleaned food-ready fonio; not unprocessed
        paddy, treated planting seed, or a demonstrated black-fonio method.
    evidence:
    - source_id: thiam-basic-fonio
      relation: supports
      locator: Method, steamer paragraph
  - id: finish
    kind: recommendation
    statement: Steam again until completely tender, approximately five to ten minutes.
    applicability:
      conditions: Pierre Thiam’s published steaming method for cleaned food-ready fonio; not unprocessed
        paddy, treated planting seed, or a demonstrated black-fonio method.
    evidence:
    - source_id: thiam-basic-fonio
      relation: supports
      locator: Method, steamer paragraph
    quantity:
      property: second_steaming_duration
      unit: minute
      basis: Recipe batch volume or approximate cooking stage; tenderness remains the completion cue.
      min: 5
      max: 10
  - id: fluff
    kind: recommendation
    statement: Fluff the cooked grain with a fork.
    applicability:
      conditions: Pierre Thiam’s published steaming method for cleaned food-ready fonio; not unprocessed
        paddy, treated planting seed, or a demonstrated black-fonio method.
    evidence:
    - source_id: thiam-basic-fonio
      relation: supports
      locator: Method, end of steamer paragraph
  relations:
  - predicate: applies_to
    target: /crops/fonio.md
---

# Steam food-ready fonio

Use cleaned culinary grain with an identified food supply chain. This task is linked from [white fonio](../crops/fonio.md); the recipe itself says fonio without a botanical identification. It is not evidence for using wild grasses, treated sowing seed or black fonio interchangeably. For a home harvest, complete the separate [processing and food-lot assessment](harvest-and-process-fonio.md) first; washing here does not replace dehulling or certify a questionable lot.

For physical debris remaining in already whitened grain, see [washing and grit separation](wash-and-degrit-fonio.md). This is separate from accepting the lot as food.

Have a covered steamer, damp cheesecloth suitable for cooking, a bowl, measuring cup, fork, water and salt ready. Follow the steamer’s instructions for water clearance and replenishment. Keep the cloth clear of heat sources and use heat protection when lifting the lid or basket. Salt concentration and exact sprinkle volume are not standardized by the source; do not invent a mass-based formula.

## Wash and steam

<a id="amount"></a>Begin with one cup of uncooked, food-ready fonio.[^thiam-basic-fonio]

<a id="wash"></a>Wash in repeated changes of warm water until clear, then drain thoroughly.[^thiam-basic-fonio]

<a id="basket"></a>Place the grain in a steamer basket lined with damp cheesecloth.[^thiam-basic-fonio]

<a id="first-steam"></a>Cover over simmering salted water and steam for about fifteen minutes.[^thiam-basic-fonio]

<a id="moisten"></a>Remove from heat, fluff, and sprinkle with a few tablespoons of salted water.[^thiam-basic-fonio]

<a id="finish"></a>Steam again until completely tender, approximately five to ten minutes.[^thiam-basic-fonio]

<a id="fluff"></a>Fluff the cooked grain with a fork.[^thiam-basic-fonio]

## Check the result and serve

Use tenderness, not the clock alone, to decide whether the second steaming stage is finished. If grain remains firm, check that water is simmering and steam reaches the basket, then continue the stated second stage to its tenderness endpoint. Record elapsed time and texture; no validated extra-minute schedule or equipment-independent result is established.

Serve as a cooked grain. For leftovers, follow the separately sourced [cooling task](cool-cooked-food-leftovers.md) and [refrigerated-leftover use task](use-refrigerated-cooked-leftovers.md). Those are general food-handling routes, not a fonio-specific shelf-life study. This page does not supply fermentation, room-temperature holding or drying for storage.

The method is attributed to Pierre Thiam through the James Beard Foundation’s excerpt credit to *Senegal: Modern Senegalese Recipes from the Source to the Bowl*, written with Jennifer Sit. It is one documented culinary method, not a claim that all Senegalese or West African communities prepare fonio identically. The rice-cooker and pot alternatives are not incorporated into this task. See [source scope and product differences](../sources/fonio-cooking-research.md).

[^thiam-basic-fonio]: [Pierre Thiam — Basic Fonio, James Beard Foundation; excerpt credited to Senegal: Modern Senegalese Recipes from the Source to the Bowl, with Jennifer Sit](https://www.jamesbeard.org/recipes/basic-fonio).
