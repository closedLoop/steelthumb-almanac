---
type: Procedure
title: Prepare nameko with grated daikon, Yamagata style
description: A regional cooked dish with separate general cold-handling guidance and
  explicit storage limits.
status: draft
sources:
- id: yamagata-neri-recipe
  title: Yamagata Wild Vegetable and Mushroom Promotion Association — ねりなめこ; undated
  resource: https://sansai-kinoko.nmai.org/eat/recipe/p005.html
- id: fda-food-storage
  title: FDA — Are You Storing Food Safely?
  resource: https://www.fda.gov/consumers/consumer-updates/are-you-storing-food-safely
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ingredients
    kind: descriptive
    statement: For four servings, the association specifies 200 g nameko, 200 g daikon,
      1½ tablespoons mentsuyu and a little negi.
    applicability:
      conditions: Yamagata household culinary example using authenticated cultivated
        nameko; not a wild-mushroom identification or preservation process.
    evidence:
    - source_id: yamagata-neri-recipe
      relation: supports
      locator: Ingredients (4 servings)
  - id: clean
    kind: recommendation
    statement: Trim the tough stem bases, soak the nameko, and change the water several
      times to remove debris.
    applicability:
      conditions: Yamagata household culinary example using authenticated cultivated
        nameko; not a wild-mushroom identification or preservation process.
    evidence:
    - source_id: yamagata-neri-recipe
      relation: supports
      locator: Method 1
  - id: heat
    kind: recommendation
    statement: Heat the nameko in a pan while stirring continuously to prevent sticking;
      add mentsuyu, bring to a boil, then turn off the heat.
    applicability:
      conditions: Yamagata household culinary example using authenticated cultivated
        nameko; not a wild-mushroom identification or preservation process.
    evidence:
    - source_id: yamagata-neri-recipe
      relation: supports
      locator: Methods 2–3
  - id: finish
    kind: recommendation
    statement: After cooling the cooked nameko, mix with grated daikon and add negi.
    applicability:
      conditions: Yamagata household culinary example using authenticated cultivated
        nameko; not a wild-mushroom identification or preservation process.
    evidence:
    - source_id: yamagata-neri-recipe
      relation: supports
      locator: Method 4
  - id: cold
    kind: recommendation
    statement: FDA advises refrigerator temperatures at or below 4°C (40°F) and freezer
      temperatures of −18°C (0°F), checked with appliance thermometers.
    applicability:
      conditions: General United States household perishable-food handling guidance,
        applied separately from the Japanese recipe; not a nameko-specific shelf-life
        study.
    evidence:
    - source_id: fda-food-storage
      relation: supports
      locator: Storage Basics
  - id: time-out
    kind: recommendation
    statement: FDA limits room-temperature holding of foods needing refrigeration
      to two hours, or one hour when air temperature exceeds 90°F.
    applicability:
      conditions: General United States household perishable-food handling guidance,
        applied separately from the Japanese recipe; not a nameko-specific shelf-life
        study.
    evidence:
    - source_id: fda-food-storage
      relation: supports
      locator: Storage Basics, two-hour rule
  relations:
  - predicate: applies_to
    target: /crops/nameko.md
---

# Prepare nameko with grated daikon, Yamagata style

Use authenticated [cultivated nameko](../crops/nameko.md) harvested and handled for food, with sound daikon, mentsuyu (Japanese noodle-soup seasoning) and negi. This preparation is not a way to identify or salvage unknown mushrooms. Keep the actual growing lot and harvest date available.

Have a pan, stirring utensil, knife, grater, bowl and clean food-storage containers ready. Read the seasoning label: the recipe does not identify brand or concentration, so resolve concentrate/dilution instructions before measuring. Do not assume every mentsuyu bottle has the same strength.

## Ingredients and preparation

<a id="ingredients"></a>
For four servings, the association specifies 200 g nameko, 200 g daikon, 1½ tablespoons mentsuyu and a little negi.[^yamagata-neri-recipe]

<a id="clean"></a>
Trim the tough stem bases, soak the nameko, and change the water several times to remove debris.[^yamagata-neri-recipe]

<a id="heat"></a>
Heat the nameko in a pan while stirring continuously to prevent sticking; add mentsuyu, bring to a boil, then turn off the heat.[^yamagata-neri-recipe]

<a id="finish"></a>
After cooling the cooked nameko, mix with grated daikon and add negi.[^yamagata-neri-recipe]

This is the association's culinary sequence. Its brief boil is not a quantified pathogen-reduction validation: no pan size, heat setting, hold time or internal-temperature endpoint is specified. Keep stirring through heating; if sticking begins, check pan heat and agitation rather than interpreting browning as the required endpoint. Do not treat the boiling instruction as a canning, drying or room-temperature storage process.

## Cooling and serving

The recipe calls for cooling before mixing. Apply the following separately sourced household handling limits; the recipe does not authorize prolonged countertop cooling.

<a id="cold"></a>
FDA advises refrigerator temperatures at or below 4°C (40°F) and freezer temperatures of −18°C (0°F), checked with appliance thermometers.[^fda-food-storage]

<a id="time-out"></a>
FDA limits room-temperature holding of foods needing refrigeration to two hours, or one hour when air temperature exceeds 90°F.[^fda-food-storage]

Serve the prepared dish or refrigerate it promptly in a covered food container. FDA advises discarding suspicious food and notes that normal appearance or smell does not establish safety.[^fda-food-storage] If time/temperature history is uncertain, seek applicable food-safety guidance rather than relying on the recipe's texture cue.

No safe refrigerated lifespan for this finished nameko–daikon mixture is established here. The separate Yamagata leaflet's storage table is explicitly a quality example and does not validate this mixed dish or home-grown kit packaging. [Source inspection and storage distinctions](../sources/nameko-food-research.md). Record actual preparation and holding conditions if reporting an outcome; no household attempt is claimed.

[^yamagata-neri-recipe]: [Yamagata Wild Vegetable and Mushroom Promotion Association — ねりなめこ; undated](https://sansai-kinoko.nmai.org/eat/recipe/p005.html).
[^fda-food-storage]: [FDA — Are You Storing Food Safely?](https://www.fda.gov/consumers/consumer-updates/are-you-storing-food-safely).
