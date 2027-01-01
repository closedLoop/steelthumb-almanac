---
type: Procedure
title: Prepare jute-mallow leaf ohitashi
description: An attributed Japanese leaf-and-dashi dish, separate from growing-stage and storage approval.
status: draft
sources:
- id: ohara-jute-ohitashi2024
  title: Chizuru Ohara — モロヘイヤのおひたし, NHK Educational Minna no Kyo no Ryori, August 14 2024
  resource: https://www.kyounoryouri.jp/recipe/604753_%E3%83%A2%E3%83%AD%E3%83%98%E3%82%A4%E3%83%A4%E3%81%AE%E3%81%8A%E3%81%B2%E3%81%9F%E3%81%97.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: mallow
    kind: recommendation
    statement: Start with approximately 100 g of culinary jute mallow.
    applicability:
      conditions: Ohara’s two-serving Japanese recipe for ordinary culinary jute mallow; not a toxic-part
        treatment or a validated storage method.
    evidence:
    - source_id: ohara-jute-ohitashi2024
      relation: supports
      locator: 材料, 2人分
    quantity:
      property: recipe_mallow_mass
      value: 100
      unit: g
      basis: One approximate bunch before the recipe’s leaf stripping; two-serving recipe.
  - id: dashi
    kind: recommendation
    statement: Use three-quarters of a recipe cup of prepared dashi.
    applicability:
      conditions: Ohara’s two-serving Japanese recipe for ordinary culinary jute mallow; not a toxic-part
        treatment or a validated storage method.
    evidence:
    - source_id: ohara-jute-ohitashi2024
      relation: supports
      locator: 材料, A
    quantity:
      property: recipe_dashi_volume
      value: 0.75
      unit: cup
      basis: Japanese source recipe cup; no US-cup or metric conversion adopted.
  - id: soy
    kind: recommendation
    statement: Use two teaspoons of usukuchi soy sauce.
    applicability:
      conditions: Ohara’s two-serving Japanese recipe for ordinary culinary jute mallow; not a toxic-part
        treatment or a validated storage method.
    evidence:
    - source_id: ohara-jute-ohitashi2024
      relation: supports
      locator: 材料, A
    quantity:
      property: recipe_soy_volume
      value: 2
      unit: tsp
      basis: Source teaspoon measure for this two-serving recipe; usukuchi, not an assumed low-sodium
        substitute.
  - id: ginger
    kind: recommendation
    statement: Prepare 10 g of fresh young ginger in fine strips.
    applicability:
      conditions: Ohara’s two-serving Japanese recipe for ordinary culinary jute mallow; not a toxic-part
        treatment or a validated storage method.
    evidence:
    - source_id: ohara-jute-ohitashi2024
      relation: supports
      locator: 材料, 新しょうが
    quantity:
      property: recipe_young_ginger_mass
      value: 10
      unit: g
      basis: Source two-serving recipe.
  - id: leaves
    kind: recommendation
    statement: Strip off the leaves, excluding the tough stems.
    applicability:
      conditions: Ohara’s two-serving Japanese recipe for ordinary culinary jute mallow; not a toxic-part
        treatment or a validated storage method.
    evidence:
    - source_id: ohara-jute-ohitashi2024
      relation: supports
      locator: つくり方 1 and point
  - id: boil
    kind: recommendation
    statement: Briefly boil leaves, cool in water, squeeze and place in a heatproof container.
    applicability:
      conditions: Ohara’s two-serving Japanese recipe for ordinary culinary jute mallow; not a toxic-part
        treatment or a validated storage method.
    evidence:
    - source_id: ohara-jute-ohitashi2024
      relation: supports
      locator: つくり方 2
  - id: dress
    kind: recommendation
    statement: Bring dashi and soy sauce to a boil over medium heat; pour hot over leaves and add ginger.
    applicability:
      conditions: Ohara’s two-serving Japanese recipe for ordinary culinary jute mallow; not a toxic-part
        treatment or a validated storage method.
    evidence:
    - source_id: ohara-jute-ohitashi2024
      relation: supports
      locator: つくり方 3
  - id: serve
    kind: recommendation
    statement: Mix, let cool with leaves immersed, then serve.
    applicability:
      conditions: Ohara’s two-serving Japanese recipe for ordinary culinary jute mallow; not a toxic-part
        treatment or a validated storage method.
    evidence:
    - source_id: ohara-jute-ohitashi2024
      relation: supports
      locator: つくり方 3 and point
  relations:
  - predicate: applies_to
    target: /crops/jute-mallow.md
---

# Prepare jute-mallow leaf ohitashi

This method is credited to Chizuru Ohara. Use identified culinary [jute mallow](../crops/jute-mallow.md) meeting the [food-stage boundaries](../guides/jute-mallow-food-stage-boundaries.md). It does not authorize eating seedlings, seeds or pods, or convert uncertain harvested material into food.

Have clean preparation tools, boiling water, prepared dashi, a saucepan and a heatproof food container. Match the source’s Japanese recipe measures to your equipment before measuring; this page does not substitute a US cup. Check ingredient labels for the people eating the dish. Dashi preparation and ingredient substitutions are separate decisions.

## Ingredients

<a id="mallow"></a>Start with approximately 100 g of culinary jute mallow.[^ohara-jute-ohitashi2024]

<a id="dashi"></a>Use three-quarters of a recipe cup of prepared dashi.[^ohara-jute-ohitashi2024]

<a id="soy"></a>Use two teaspoons of usukuchi soy sauce.[^ohara-jute-ohitashi2024]

<a id="ginger"></a>Prepare 10 g of fresh young ginger in fine strips.[^ohara-jute-ohitashi2024]

## Prepare and serve

<a id="leaves"></a>Strip off the leaves, excluding the tough stems.[^ohara-jute-ohitashi2024]

<a id="boil"></a>Briefly boil leaves, cool in water, squeeze and place in a heatproof container.[^ohara-jute-ohitashi2024]

<a id="dress"></a>Bring dashi and soy sauce to a boil over medium heat; pour hot over leaves and add ginger.[^ohara-jute-ohitashi2024]

<a id="serve"></a>Mix, let cool with leaves immersed, then serve.[^ohara-jute-ohitashi2024]

The source’s brief boiling instruction has no measured duration or internal-temperature endpoint. It is a culinary step for accepted leaf material, not evidence of detoxification. Do not extend it to excluded plant parts.

For the cooling step, use the separately sourced [cooked-food cooling guidance](cool-cooked-food-leftovers.md) rather than interpreting “let cool” as unlimited counter storage. If saving portions, follow [refrigerated-leftover handling](use-refrigerated-cooked-leftovers.md); no jute-specific shelf life is established here.

Editorial check: if the finished dish is unexpectedly tough, review whether tough stems remained and whether the intended leaf preparation was followed. Do not infer plant identity or food safety from texture. Record the ingredient lot, method and result before adjusting a later batch. No observed cooking outcome has been supplied. [Source inspection and alternatives](../sources/jute-mallow-cooking-research.md).

[^ohara-jute-ohitashi2024]: [Chizuru Ohara — モロヘイヤのおひたし, NHK Educational Minna no Kyo no Ryori, August 14 2024](https://www.kyounoryouri.jp/recipe/604753_%E3%83%A2%E3%83%AD%E3%83%98%E3%82%A4%E3%83%A4%E3%81%AE%E3%81%8A%E3%81%B2%E3%81%9F%E3%81%97.html).
