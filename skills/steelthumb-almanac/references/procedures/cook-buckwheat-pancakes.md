---
type: Procedure
title: Cook buckwheat and whole-wheat pancakes
description: USU Food Sense flour recipe, with measured ingredients and a cooked-food handoff.
status: draft
sources:
- id: usu-buckwheat
  title: Utah State University Extension, Food Sense — Cooking Buckwheat / Begging for Buckwheat; undated
    three-page handout
  resource: https://extension.usu.edu/fscreate/files/handout_buckwheat.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: wheat
    kind: recommendation
    statement: The USU batch uses ½ cup of whole-wheat flour.
    applicability:
      conditions: USU Food Sense pancake formula; food-grade flour, wheat, oats, dairy and egg. Not a
        gluten-free recipe or a trial of home-milled flour.
    evidence:
    - source_id: usu-buckwheat
      relation: supports
      locator: PDF page 3, Buckwheat Pancakes, ingredients
    quantity:
      property: recipe_wheat_amount
      value: 0.5
      unit: cup
      basis: One source recipe batch; US volume measures where applicable, not gram weights.
  - id: buckwheat
    kind: recommendation
    statement: The USU batch uses ½ cup of buckwheat flour.
    applicability:
      conditions: USU Food Sense pancake formula; food-grade flour, wheat, oats, dairy and egg. Not a
        gluten-free recipe or a trial of home-milled flour.
    evidence:
    - source_id: usu-buckwheat
      relation: supports
      locator: PDF page 3, Buckwheat Pancakes, ingredients
    quantity:
      property: recipe_buckwheat_amount
      value: 0.5
      unit: cup
      basis: One source recipe batch; US volume measures where applicable, not gram weights.
  - id: oats
    kind: recommendation
    statement: The USU batch uses ¼ cup of quick-cooking oats.
    applicability:
      conditions: USU Food Sense pancake formula; food-grade flour, wheat, oats, dairy and egg. Not a
        gluten-free recipe or a trial of home-milled flour.
    evidence:
    - source_id: usu-buckwheat
      relation: supports
      locator: PDF page 3, Buckwheat Pancakes, ingredients
    quantity:
      property: recipe_oats_amount
      value: 0.25
      unit: cup
      basis: One source recipe batch; US volume measures where applicable, not gram weights.
  - id: leavening
    kind: recommendation
    statement: The USU batch uses 3 tsp of baking powder.
    applicability:
      conditions: USU Food Sense pancake formula; food-grade flour, wheat, oats, dairy and egg. Not a
        gluten-free recipe or a trial of home-milled flour.
    evidence:
    - source_id: usu-buckwheat
      relation: supports
      locator: PDF page 3, Buckwheat Pancakes, ingredients
    quantity:
      property: recipe_leavening_amount
      value: 3
      unit: tsp
      basis: One source recipe batch; US volume measures where applicable, not gram weights.
  - id: milk
    kind: recommendation
    statement: The USU batch uses 1 cup of skim milk.
    applicability:
      conditions: USU Food Sense pancake formula; food-grade flour, wheat, oats, dairy and egg. Not a
        gluten-free recipe or a trial of home-milled flour.
    evidence:
    - source_id: usu-buckwheat
      relation: supports
      locator: PDF page 3, Buckwheat Pancakes, ingredients
    quantity:
      property: recipe_milk_amount
      value: 1
      unit: cup
      basis: One source recipe batch; US volume measures where applicable, not gram weights.
  - id: oil
    kind: recommendation
    statement: The USU batch uses 3 tbsp of vegetable oil.
    applicability:
      conditions: USU Food Sense pancake formula; food-grade flour, wheat, oats, dairy and egg. Not a
        gluten-free recipe or a trial of home-milled flour.
    evidence:
    - source_id: usu-buckwheat
      relation: supports
      locator: PDF page 3, Buckwheat Pancakes, ingredients
    quantity:
      property: recipe_oil_amount
      value: 3
      unit: tbsp
      basis: One source recipe batch; US volume measures where applicable, not gram weights.
  - id: honey
    kind: recommendation
    statement: The USU batch uses 2 tbsp of honey.
    applicability:
      conditions: USU Food Sense pancake formula; food-grade flour, wheat, oats, dairy and egg. Not a
        gluten-free recipe or a trial of home-milled flour.
    evidence:
    - source_id: usu-buckwheat
      relation: supports
      locator: PDF page 3, Buckwheat Pancakes, ingredients
    quantity:
      property: recipe_honey_amount
      value: 2
      unit: tbsp
      basis: One source recipe batch; US volume measures where applicable, not gram weights.
  - id: egg
    kind: recommendation
    statement: The USU batch uses one lightly beaten egg.
    applicability:
      conditions: USU Food Sense pancake formula; food-grade flour, wheat, oats, dairy and egg. Not a
        gluten-free recipe or a trial of home-milled flour.
    evidence:
    - source_id: usu-buckwheat
      relation: supports
      locator: PDF page 3, Buckwheat Pancakes, ingredients
    quantity:
      property: recipe_egg_amount
      value: 1
      unit: egg
      basis: One source recipe batch; US volume measures where applicable, not gram weights.
  - id: mix
    kind: recommendation
    statement: Combine the flours, oats and baking powder, then stir in milk, oil, honey and egg.
    applicability:
      conditions: USU Food Sense pancake formula; food-grade flour, wheat, oats, dairy and egg. Not a
        gluten-free recipe or a trial of home-milled flour.
    evidence:
    - source_id: usu-buckwheat
      relation: supports
      locator: PDF page 3, Buckwheat Pancakes, method
  - id: portion
    kind: recommendation
    statement: Use ¼ cup of batter for each pancake.
    applicability:
      conditions: USU Food Sense pancake formula; food-grade flour, wheat, oats, dairy and egg. Not a
        gluten-free recipe or a trial of home-milled flour.
    evidence:
    - source_id: usu-buckwheat
      relation: supports
      locator: PDF page 3, Buckwheat Pancakes, method
    quantity:
      property: batter_volume_per_pancake
      value: 0.25
      unit: cup
      basis: USU recipe portion; not a yield count or mass.
  - id: cook
    kind: recommendation
    statement: Cook both sides over low to medium heat until lightly browned, and serve hot.
    applicability:
      conditions: USU Food Sense pancake formula; food-grade flour, wheat, oats, dairy and egg. Not a
        gluten-free recipe or a trial of home-milled flour.
    evidence:
    - source_id: usu-buckwheat
      relation: supports
      locator: PDF page 3, Buckwheat Pancakes, method
  relations:
  - predicate: applies_to
    target: /crops/buckwheat.md
---

# Cook buckwheat and whole-wheat pancakes

Use food-grade buckwheat flour and the ingredients below, a mixing bowl, measuring cups/spoons, a griddle or frying pan and a turning utensil. This is USU Food Sense’s mixed-flour preparation. It includes wheat, oats, milk and egg; it is not a pure-buckwheat or gluten-free formula. No ingredient substitution has been evaluated here.

The [home milling task](mill-buckwheat-flour.md) offers a way to obtain flour, but USU did not test that particular milling method or its particle sizes. Confirm usable flour quality before making a batch; spoiled grain is not repaired by cooking.

## Measure one batch

<a id="wheat"></a>The USU batch uses ½ cup of whole-wheat flour.[^usu-buckwheat]

<a id="buckwheat"></a>The USU batch uses ½ cup of buckwheat flour.[^usu-buckwheat]

<a id="oats"></a>The USU batch uses ¼ cup of quick-cooking oats.[^usu-buckwheat]

<a id="leavening"></a>The USU batch uses 3 tsp of baking powder.[^usu-buckwheat]

<a id="milk"></a>The USU batch uses 1 cup of skim milk.[^usu-buckwheat]

<a id="oil"></a>The USU batch uses 3 tbsp of vegetable oil.[^usu-buckwheat]

<a id="honey"></a>The USU batch uses 2 tbsp of honey.[^usu-buckwheat]

<a id="egg"></a>The USU batch uses one lightly beaten egg.[^usu-buckwheat]

Use volume measures as listed. The source supplies no flour weights or total pancake count; do not infer a harvest-to-servings conversion from this formula.

## Mix and cook

<a id="mix"></a>Combine the flours, oats and baking powder, then stir in milk, oil, honey and egg.[^usu-buckwheat]

Warm a lightly oiled pan over medium heat before adding batter.[^usu-buckwheat]

<a id="portion"></a>Use ¼ cup of batter for each pancake.[^usu-buckwheat]

<a id="cook"></a>Cook both sides over low to medium heat until lightly browned, and serve hot.[^usu-buckwheat]

Editorial follow-up: inspect the first cooked pancake before portioning the rest. If the outside darkens while the centre remains visibly wet, check the measured portion, pan heat and ingredient measurements; continue cooking rather than serving a wet centre. Keep adjustments within the source’s low-to-medium cooking range and check the next portion. The recipe provides no fixed cooking minutes or measured core-temperature endpoint; browning is its culinary cue, not a pathogen-test result. If results remain inconsistent, seek food-preparation guidance before expanding the batch.

Follow the [raw-flour handling boundary](mill-buckwheat-flour.md#raw); do not taste uncooked batter. For food not served immediately, use the separate [cooked-food cooling task](cool-cooked-food-leftovers.md) and [refrigerated-leftover guidance](use-refrigerated-cooked-leftovers.md). These are editorial links to general handling guidance, not storage tests of this recipe. Record flour source, measurements and outcome if contributing a real kitchen report.

[Crop](../crops/buckwheat.md) · [Sources](../sources/buckwheat-research.md).

[^usu-buckwheat]: [Utah State University Extension, Food Sense — Cooking Buckwheat / Begging for Buckwheat; undated three-page handout](https://extension.usu.edu/fscreate/files/handout_buckwheat.pdf).
