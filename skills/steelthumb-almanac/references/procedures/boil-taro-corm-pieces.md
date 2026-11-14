---
type: Procedure
title: Boil taro corm pieces
description: A Pacific Community preparation route for identified culinary Colocasia corms.
status: draft
sources:
- id: spc-taro-2006
  title: 'Secretariat of the Pacific Community — Pacific food leaflet 5: Taro (2006)'
  resource: https://nutritioncenter.ctahr.hawaii.edu/wp-content/uploads/2023/04/5-TARO-web.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: prepare
    kind: recommendation
    statement: For Colocasia corms, remove the peel and divide into serving pieces.
    applicability:
      conditions: Culinary Colocasia corms; source gives no measured piece dimensions.
    evidence:
    - source_id: spc-taro-2006
      relation: supports
      locator: Page 5, Stir-fried taro with vegetables, ingredient list and step 1
  - id: cover
    kind: recommendation
    statement: Put the pieces in a saucepan with water covering them.
    applicability:
      conditions: Peeled corm pieces, not whole corms or leaves.
    evidence:
    - source_id: spc-taro-2006
      relation: supports
      locator: Page 5, Stir-fried taro with vegetables, step 2
  - id: boil
    kind: recommendation
    statement: The leaflet gives approximately 30 minutes of boiling, or until cooked, for these pieces.
    applicability:
      conditions: Recipe estimate, not a universal minimum or assurance of adequate preparation.
    evidence:
    - source_id: spc-taro-2006
      relation: supports
      locator: Page 5, Stir-fried taro with vegetables, step 3
    quantity:
      property: boiling_time_estimate
      unit: min
      value: 30
      basis: Approximate time for peeled serving-size Colocasia pieces; source also requires cooked condition.
  - id: soft
    kind: descriptive
    statement: The companion recipe boils peeled Colocasia cubes until soft, then drains them.
    applicability:
      conditions: Corm preparation step only; not the leaf or seafood cooking instructions.
    evidence:
    - source_id: spc-taro-2006
      relation: supports
      locator: Page 6, Taro with seafood, ingredients and step 1
  relations:
  - predicate: applies_to
    target: /crops/taro.md
---

# Boil taro corm pieces

Start with identified culinary [taro](../crops/taro.md), clean water, a knife, cutting board, saucepan, heat source, draining equipment and a utensil for checking texture. Follow the crop's [cook-before-eating requirement](../crops/taro.md#cook). This procedure does not identify ornamental or wild plants and excludes leaves, stalks and other genera sold as taro.

## Source-supported preparation

<a id="prepare"></a>
For Colocasia corms, remove the peel and divide into serving pieces.[^spc-taro-2006]

<a id="cover"></a>
Put the pieces in a saucepan with water covering them.[^spc-taro-2006]

<a id="boil"></a>
The leaflet gives approximately 30 minutes of boiling, or until cooked, for these pieces.[^spc-taro-2006]

<a id="soft"></a>
The companion recipe boils peeled Colocasia cubes until soft, then drains them.[^spc-taro-2006]

## Follow-up and limits

Editorial implementation: use a utensil to check the interior of a representative large piece rather than tasting raw or partly cooked tissue. Continue cooking if the interior remains firm. The softness endpoint is combined here with the preceding recipe's preparation steps; this is an editorial synthesis, not a tested time/size protocol. Drain the cooked pieces for the intended meal. Do not use elapsed time alone as a declaration that unfamiliar stock is suitable to eat.

If identity or appropriate preparation for the supplied cultivar is uncertain, resolve it with the food-crop supplier or a locally documented culinary method before use. Unexpected irritation is a reason to stop eating, not a cue to conduct further tasting tests. No rescue process, storage interval or preservation method is established here. Record cultivar, approximate piece size and actual cooking duration if documenting an attempt; no cooking outcome has been supplied to the Almanac.

Leaf and stalk recipes require separate review. [Harvest](harvest-upland-taro.md) · [Source scope](../sources/taro-research.md).


[^spc-taro-2006]: [Secretariat of the Pacific Community — Pacific food leaflet 5: Taro (2006)](https://nutritioncenter.ctahr.hawaii.edu/wp-content/uploads/2023/04/5-TARO-web.pdf).
