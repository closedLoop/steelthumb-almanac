---
type: Procedure
title: Prepare refrigerated horseradish sauce
description: NCHFP small-batch formulation with sterile jars, specified vinegar and refrigeration.
status: draft
sources:
- id: nchfp-horseradish
  title: NCHFP — Pickled Horseradish Sauce, adapted from USDA Complete Guide to Home Canning, revised
    2015
  resource: https://nchfp.uga.edu/how/pickle/vegetable-pickles/pickled-horseradish-sauce/
- id: kstate-horseradish2023
  title: Karen Blakeslee, Kansas State University — Preserving Horseradish, 15 November 2023
  resource: https://www.k-state.edu/news/you-asked-it/articles/2023/11/preserving-horseradish-2.html
- id: foodsafety-four-steps
  title: FoodSafety.gov — 4 Steps to Food Safety, last reviewed 18 September 2023; inspected 31 December
    2026
  resource: https://www.foodsafety.gov/keep-food-safe/4-steps-to-food-safety
- id: missouri-horseradish2011
  title: 'David Trinklein, University of Missouri — Horseradish: America’s Favorite Root?, 1 July
    2011, revised 2 December 2011'
  resource: https://ipm.missouri.edu/meg/2011/7/Horseradish-Americas-Favorite-Root/index.cfm
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: root-amount
    kind: recommendation
    statement: Measure 2 cups of freshly grated horseradish.
    applicability:
      conditions: NCHFP refrigerated pickled horseradish sauce, USDA 2015 recipe; fixed small batch
        using edible freshly grated root. Not a shelf-stable canning process or a traditional Polish
        recipe.
    evidence:
    - source_id: nchfp-horseradish
      relation: supports
      locator: Ingredients
    quantity:
      property: grated_horseradish_volume
      unit: cup
      value: 2
      basis: Freshly grated root for the unscaled recipe.
  - id: vinegar
    kind: recommendation
    statement: Use 1 cup of white vinegar labeled 5% acidity.
    applicability:
      conditions: NCHFP refrigerated pickled horseradish sauce, USDA 2015 recipe; fixed small batch
        using edible freshly grated root. Not a shelf-stable canning process or a traditional Polish
        recipe.
    evidence:
    - source_id: nchfp-horseradish
      relation: supports
      locator: Ingredients
    quantity:
      property: white_vinegar_volume
      unit: cup
      value: 1
      basis: Vinegar strength must be 5%; do not dilute.
  - id: salt
    kind: recommendation
    statement: Use ½ teaspoon of canning or pickling salt.
    applicability:
      conditions: NCHFP refrigerated pickled horseradish sauce, USDA 2015 recipe; fixed small batch
        using edible freshly grated root. Not a shelf-stable canning process or a traditional Polish
        recipe.
    evidence:
    - source_id: nchfp-horseradish
      relation: supports
      locator: Ingredients
    quantity:
      property: canning_salt_amount
      unit: tsp
      value: 0.5
      basis: Unscaled recipe.
  - id: ascorbic
    kind: recommendation
    statement: Use ¼ teaspoon of powdered ascorbic acid.
    applicability:
      conditions: NCHFP refrigerated pickled horseradish sauce, USDA 2015 recipe; fixed small batch
        using edible freshly grated root. Not a shelf-stable canning process or a traditional Polish
        recipe.
    evidence:
    - source_id: nchfp-horseradish
      relation: supports
      locator: Ingredients
    quantity:
      property: powdered_ascorbic_acid_amount
      unit: tsp
      value: 0.25
      basis: Unscaled recipe; not an unspecified vitamin tablet or citric acid.
  - id: wash-peel
    kind: recommendation
    statement: Wash the roots thoroughly and remove the brown outer skin.
    applicability:
      conditions: NCHFP refrigerated pickled horseradish sauce, USDA 2015 recipe; fixed small batch
        using edible freshly grated root. Not a shelf-stable canning process or a traditional Polish
        recipe.
    evidence:
    - source_id: nchfp-horseradish
      relation: supports
      locator: Procedure
  - id: grate
    kind: recommendation
    statement: Grate peeled roots in a food processor, or dice them for a food grinder.
    applicability:
      conditions: NCHFP refrigerated pickled horseradish sauce, USDA 2015 recipe; fixed small batch
        using edible freshly grated root. Not a shelf-stable canning process or a traditional Polish
        recipe.
    evidence:
    - source_id: nchfp-horseradish
      relation: supports
      locator: Procedure
  - id: fill
    kind: recommendation
    statement: Mix the ingredients and fill sterile jars with ¼ inch of headspace.
    applicability:
      conditions: NCHFP refrigerated pickled horseradish sauce, USDA 2015 recipe; fixed small batch
        using edible freshly grated root. Not a shelf-stable canning process or a traditional Polish
        recipe.
    evidence:
    - source_id: nchfp-horseradish
      relation: supports
      locator: Procedure
    quantity:
      property: sauce_jar_headspace
      unit: in
      value: 0.25
      basis: Space above sauce before closing; not water depth.
  - id: refrigerate
    kind: recommendation
    statement: Close jars tightly and store the sauce in the refrigerator.
    applicability:
      conditions: NCHFP refrigerated pickled horseradish sauce, USDA 2015 recipe; fixed small batch
        using edible freshly grated root. Not a shelf-stable canning process or a traditional Polish
        recipe.
    evidence:
    - source_id: nchfp-horseradish
      relation: supports
      locator: Procedure
  - id: cold-monitor
    kind: recommendation
    statement: Keep the refrigerator at 40°F or below and verify it with an appliance thermometer.
    applicability:
      conditions: General household refrigerator guidance applied to this refrigerated sauce; not
        a sauce-specific shelf-life trial.
    evidence:
    - source_id: foodsafety-four-steps
      relation: supports
      locator: Chill, refrigerator/freezer bullet
    quantity:
      property: refrigerator_upper_temperature
      unit: degF
      value: 40
      basis: Upper refrigerator limit, not a core-food measurement.
  relations:
  - predicate: applies_to
    target: /crops/horseradish.md
---

# Prepare refrigerated horseradish sauce

Make this small NCHFP batch from sound, identified edible [horseradish](../crops/horseradish.md) roots; [ground harvest](lift-horseradish-roots.md) is a separate task. Arrange clean equipment, accurate kitchen volume measures, a processor or grinder, [sterile jars](prepare-sterile-empty-jars.md) and monitored refrigeration before grating. Prepare the sauce in a well-ventilated area because grinding produces strong fumes.[^missouri-horseradish2011] Follow appliance handling instructions; editorial stop: pause if fumes cause irritation rather than leaning over the processor.

## Prepare ingredients

<a id="wash-peel"></a>
Wash the roots thoroughly and remove the brown outer skin.[^nchfp-horseradish]

<a id="grate"></a>
Grate peeled roots in a food processor, or dice them for a food grinder.[^nchfp-horseradish]

Then measure the prepared root and the other ingredients:

<a id="root-amount"></a>
Measure 2 cups of freshly grated horseradish.[^nchfp-horseradish]

<a id="vinegar"></a>
Use 1 cup of white vinegar labeled 5% acidity.[^nchfp-horseradish]

<a id="salt"></a>
Use ½ teaspoon of canning or pickling salt.[^nchfp-horseradish]

<a id="ascorbic"></a>
Use ¼ teaspoon of powdered ascorbic acid.[^nchfp-horseradish]

Keep the source’s ingredients and proportions. Minnesota’s general table-use discussion allows vinegar dilution, but that is a different method; do not transfer it to this recipe. No ingredient substitutions or scale-up have been evaluated here. Have the jars ready so the mixture can be packed promptly.

## Mix, pack and refrigerate

<a id="fill"></a>
Mix the ingredients and fill sterile jars with ¼ inch of headspace.[^nchfp-horseradish]

<a id="refrigerate"></a>
Close jars tightly and store the sauce in the refrigerator.[^nchfp-horseradish]

<a id="cold-monitor"></a>
Keep the refrigerator at 40°F or below and verify it with an appliance thermometer.[^foodsafety-four-steps]

Label contents and preparation date. A tight lid does not make this sauce shelf-stable: Kansas State explicitly identifies the NCHFP sauce as refrigerator-only and provides no canning instructions.[^kstate-horseradish2023] Do not add a water-bath time borrowed from a neighboring pickle recipe.

## Keep quality and safety distinct

NCHFP notes loss of pungency even under refrigeration and favors small batches.[^nchfp-horseradish] Its flavor discussion is not an independently demonstrated microbiological shelf life. This page does not turn that quality interval into a guaranteed use-by date. Obtain food-preservation guidance for a keeping plan before preparing more than a small batch for prompt use.

Editorial failure handling: if vinegar strength, ingredient measurements, jar preparation or refrigeration history is uncertain, withhold the batch and consult a preservation service. A strong smell, sharp taste or sealed lid cannot validate it. Correct the preparation or storage problem before another batch and keep the actual observations separate from the recipe.

This is a U.S. refrigerated condiment method. It does not establish Polish regional dish identity, fermentation, commercial processing, room-temperature preservation or a dried-root method. [Source comparison](../sources/horseradish-harvest-food-research.md).


[^nchfp-horseradish]: [NCHFP — Pickled Horseradish Sauce, adapted from USDA Complete Guide to Home Canning, revised 2015](https://nchfp.uga.edu/how/pickle/vegetable-pickles/pickled-horseradish-sauce/).

[^kstate-horseradish2023]: [Karen Blakeslee, Kansas State University — Preserving Horseradish, 15 November 2023](https://www.k-state.edu/news/you-asked-it/articles/2023/11/preserving-horseradish-2.html).

[^foodsafety-four-steps]: [FoodSafety.gov — 4 Steps to Food Safety, last reviewed 18 September 2023; inspected 31 December 2026](https://www.foodsafety.gov/keep-food-safe/4-steps-to-food-safety).


[^missouri-horseradish2011]: [David Trinklein, University of Missouri — Horseradish: America’s Favorite Root?, 1 July 2011, revised 2 December 2011](https://ipm.missouri.edu/meg/2011/7/Horseradish-Americas-Favorite-Root/index.cfm).
