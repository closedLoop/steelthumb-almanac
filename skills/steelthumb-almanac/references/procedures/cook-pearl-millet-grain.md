---
type: Procedure
title: Cook dehulled pearl millet as rice
description: Explicit adaptation of FAO millet cooking, supported by pearl-millet food-use guidance.
status: draft
sources:
- id: fao-millet-recipes1995
  title: FAO — Sorghum and millets in human nutrition, Food and Nutrition Series 27 (Rome, 1995), recipe
    annex
  resource: https://www.fao.org/4/t0818e/t0818e0k.htm
- id: icrisat-pearl
  title: 'Khairwal et al. (2007) — Pearl millet: Crop management and seed production manual'
  resource: https://oar.icrisat.org/4060/1/158_07_Pearl_Millet_Manual.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: food-use
    kind: descriptive
    statement: ICRISAT describes pearl millet as suitable for rice-style cooking.
    applicability:
      conditions: Identified food-grade dehulled pearl millet. Editorial application of FAO general millet
        recipe; crop food use separately supported by ICRISAT. Not a validated cultivar, high-altitude,
        pressure-cooker or contaminant-removal protocol.
    evidence:
    - source_id: icrisat-pearl
      relation: supports
      locator: Printed page 3 / PDF page 13, Uses of pearl millet
  - id: ratio
    kind: recommendation
    statement: FAO’s rice-style millet recipe uses one volume of grain and 3–4 volumes of water.
    applicability:
      conditions: Identified food-grade dehulled pearl millet. Editorial application of FAO general millet
        recipe; crop food use separately supported by ICRISAT. Not a validated cultivar, high-altitude,
        pressure-cooker or contaminant-removal protocol.
    evidence:
    - source_id: fao-millet-recipes1995
      relation: supports
      locator: Sorghum or millet “rice” — Ingredients
  - id: cook
    kind: recommendation
    statement: Boil the dehulled grain until soft; FAO gives 20–40 minutes.
    applicability:
      conditions: Identified food-grade dehulled pearl millet. Editorial application of FAO general millet
        recipe; crop food use separately supported by ICRISAT. Not a validated cultivar, high-altitude,
        pressure-cooker or contaminant-removal protocol.
    evidence:
    - source_id: fao-millet-recipes1995
      relation: supports
      locator: Sorghum or millet “rice” — Method 2, boiling alternative
  - id: serve
    kind: recommendation
    statement: Serve the cooked grain hot with meat or vegetables.
    applicability:
      conditions: Identified food-grade dehulled pearl millet. Editorial application of FAO general millet
        recipe; crop food use separately supported by ICRISAT. Not a validated cultivar, high-altitude,
        pressure-cooker or contaminant-removal protocol.
    evidence:
    - source_id: fao-millet-recipes1995
      relation: supports
      locator: Sorghum or millet “rice” — Method 3
  relations:
  - predicate: applies_to
    target: /crops/pearl-millet.md
---

# Cook dehulled pearl millet as rice

Start with identified, food-grade **dehulled pearl millet**, potable water, a cooking pot with room for expansion, a heat source, measuring vessel, spoon and timer. Confirm the processor's preparation instructions and grain form. This task begins after food-lot acceptance and dehulling; the [harvest task](harvest-pearl-millet.md) has not yet established those home-processing steps. Treated planting seed or a suspect harvest lot is not a substitute for the specified ingredient.

<a id="food-use"></a>
ICRISAT describes pearl millet as suitable for rice-style cooking.[^icrisat-pearl]

FAO attributes its broader millet/sorghum recipe to India.[^fao-millet-recipes1995] Applying its dehulled-grain boiling branch specifically to pearl millet is an editorial synthesis, not a reported trial combining these sources. This is one preparation, not a definition of every millet dish or a regional authenticity claim.

## Measure, cook and serve

<a id="ratio"></a>
FAO’s rice-style millet recipe uses one volume of grain and 3–4 volumes of water.[^fao-millet-recipes1995]

<a id="cook"></a>
Boil the dehulled grain until soft; FAO gives 20–40 minutes.[^fao-millet-recipes1995]

<a id="serve"></a>
Serve the cooked grain hot with meat or vegetables.[^fao-millet-recipes1995]

Use the same measuring vessel for grain and water so the ratio remains volumetric; do not substitute gram weights for volumes. Combine the measured ingredients and bring them to a boil, maintaining cooking until the grain reaches the stated softness. Record heat, elapsed time and texture. The clock alone is not the endpoint. This branch excludes the source's whole-grain soaking and steaming alternatives, which need their own handling instructions.

## Check and follow up

Editorial check: inspect a small cooked sample for hard centers before serving. If grain remains hard, distinguish insufficient cooking from a different grain form or an incorrect water measure. If the pot dries or scorches, stop using the timer as a success signal and review the product directions before repeating. No tested rescue-water dose, universal absorption yield or microbial kill claim is supplied.

For portions not eaten promptly, use [cool cooked leftovers](cool-cooked-food-leftovers.md), followed by [refrigerated handling and reheating](use-refrigerated-cooked-leftovers.md). Those general household tasks do not establish a pearl-millet-specific shelf life. Record preparation and handling separately from crop yield.

[Crop hub](../crops/pearl-millet.md) · [Source scope](../sources/pearl-millet-cooking-research.md). Fermentation, malting, flour dishes, infant feeding and nutritional therapy are outside this task. Grain cleaning, calibrated drying/storage and home dehulling remain unresolved prerequisites for a complete garden-to-kitchen route.

[^fao-millet-recipes1995]: [FAO — Sorghum and millets in human nutrition, Food and Nutrition Series 27 (Rome, 1995), recipe annex](https://www.fao.org/4/t0818e/t0818e0k.htm).

[^icrisat-pearl]: [Khairwal et al. (2007) — Pearl millet: Crop management and seed production manual](https://oar.icrisat.org/4060/1/158_07_Pearl_Millet_Manual.pdf).

