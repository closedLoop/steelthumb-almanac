---
type: Procedure
title: Cook finger-millet flour porridge
description: A measured Kenyan cookbook route from food-grade flour to hot porridge.
status: draft
sources:
- id: icrisat-kenya-cookbook2019
  title: ICRISAT 2019 — Smart Food Kenyan cookbook
  resource: https://www.smartfood.org/wp-content/uploads/2019/07/Smart-Food-Recipe-Book_Kenya.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ingredients
    kind: recommendation
    statement: Use 45 g finger-millet flour, 1 litre water and 250 ml milk.
    applicability:
      conditions: ICRISAT Kenyan cookbook recipe; unfermented food-grade flour and milk, not whole grain.
    evidence:
    - source_id: icrisat-kenya-cookbook2019
      relation: supports
      locator: Page 7, Ingredients
  - id: slurry
    kind: recommendation
    statement: Boil 750 ml water; blend the flour with the remaining 250 ml, then stir the smooth slurry
      gradually into the boiling water.
    applicability:
      conditions: Same Kenyan flour-porridge recipe; water quantities partition the total, not additional
        water.
    evidence:
    - source_id: icrisat-kenya-cookbook2019
      relation: supports
      locator: Page 7, Directions 1–3
  - id: simmer
    kind: recommendation
    statement: Simmer the mixed porridge for 20 minutes, then 5 minutes after optional sugar, and another
      5 minutes after adding milk.
    applicability:
      conditions: ICRISAT Kenyan cookbook recipe; unfermented food-grade flour and milk, not whole grain.
    evidence:
    - source_id: icrisat-kenya-cookbook2019
      relation: supports
      locator: Page 7, Directions 4–6
  relations:
  - predicate: applies_to
    target: /crops/finger-millet.md
---

# Cook finger-millet flour porridge

Start with identified, food-grade finger-millet flour and potable water. Have a saucepan with room for stirring, a mixing bowl, spoon, scale, liquid measure and timer. This task begins after milling; the [harvest task](harvest-finger-millet.md) does not yet establish a complete home food-lot acceptance or milling protocol. Do not use this recipe to certify suspect grain as fit to eat.

## Measure and cook

<a id="ingredients"></a>
Use 45 g finger-millet flour, 1 litre water and 250 ml milk.[^icrisat-kenya-cookbook2019]

<a id="slurry"></a>
Boil 750 ml water; blend the flour with the remaining 250 ml, then stir the smooth slurry gradually into the boiling water.[^icrisat-kenya-cookbook2019]

<a id="simmer"></a>
Simmer the mixed porridge for 20 minutes, then 5 minutes after optional sugar, and another 5 minutes after adding milk.[^icrisat-kenya-cookbook2019]

Serve hot.[^icrisat-kenya-cookbook2019] Editorial implementation: optional flavorings are omitted here; keep the intermediate simmer even if omitting sugar, rather than shortening the method. If using sugar, the source specifies it to taste. This version includes milk; substitutions need their own tested directions.

## Check and follow up

Check the slurry for dry pockets before pouring. During addition, watch for lumps and keep stirring; a smooth paste and gradual addition are the source's preventive steps. If the batch scorches, dries out or remains lumpy, record the heat, quantities and stage before changing the next attempt. No tested rescue-water dose or alternate cooking time is supplied here. The recipe time is not a measured food-core temperature or a universal microbial kill claim.

For food not eaten promptly, use [cool cooked leftovers](cool-cooked-food-leftovers.md); then follow [storage and measured reheating](use-refrigerated-cooked-leftovers.md). These general tasks do not establish a porridge-specific shelf life. Record preparation time and handling conditions. Fermentation, sprouting, malting, infant feeding, nutritional therapy and high-altitude adaptations are outside this task.

[Crop hub](../crops/finger-millet.md) · [Evidence and recipe differences](../sources/finger-millet-cooking-research.md).

[^icrisat-kenya-cookbook2019]: [ICRISAT 2019 — Smart Food Kenyan cookbook](https://www.smartfood.org/wp-content/uploads/2019/07/Smart-Food-Recipe-Book_Kenya.pdf).
