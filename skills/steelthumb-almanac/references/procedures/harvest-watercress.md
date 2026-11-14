---
type: Procedure
title: Harvest cultivated watercress shoots
description: Keep harvest height, retained stems and food-safety decisions separate.
status: draft
sources:
- id: yates-watercress
  title: Yates New Zealand — How to grow Watercress
  resource: https://www.yates.co.nz/plants/vegetable/watercress/how-to-grow-watercress/
- id: usu-watercress
  title: Trudy Kendrick and Dan Drost — Watercress in the Garden, USU, April 2020
  resource: https://extension.usu.edu/yardandgarden/research/watercress-in-the-garden
- id: cdc-fasciola
  title: CDC — About Fasciola, February 2024
  resource: https://www.cdc.gov/liver-flukes/fasciola/index.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: yates-cut
    kind: recommendation
    statement: Yates harvests tender growth when plants are 10–15 cm tall and uses scissors to cut above
      ground level.
    applicability:
      conditions: Yates New Zealand home watercress container guidance; potting-mix route, not hydroponic
        nutrient culture.
    evidence:
    - source_id: yates-watercress
      relation: supports
      locator: Introductory harvest cue; How to grow in a pot, step 4
    quantity:
      property: plant_height_at_harvest
      unit: cm
      min: 10
      max: 15
      basis: Plant height, not a specified cutting height.
  - id: usu-cut
    kind: recommendation
    statement: USU describes cutting watercress back to 4 inches tall and allowing regrowth.
    applicability:
      conditions: Nasturtium officinale in USU Utah garden guidance, April 2020.
    evidence:
    - source_id: usu-watercress
      relation: supports
      locator: How to Harvest and Store Watercress
    quantity:
      property: retained_plant_height
      unit: in
      value: 4
      basis: Height retained after cutting, not first-harvest plant height.
  - id: raw-risk
    kind: recommendation
    statement: CDC advises avoiding raw watercress and other freshwater plants, especially from livestock-grazing
      areas where Fasciola occurs.
    applicability:
      conditions: Fasciola prevention guidance, 14 February 2024; not a validated home growing or cooking
        protocol.
    evidence:
    - source_id: cdc-fasciola
      relation: supports
      locator: Prevention
  - id: water-risk
    kind: descriptive
    statement: CDC notes that contaminated drinking, washing or irrigation water can transmit Fasciola.
    applicability:
      conditions: Contamination pathway; no safety inference from water appearance.
    evidence:
    - source_id: cdc-fasciola
      relation: supports
      locator: Overview; Causes
  relations:
  - predicate: applies_to
    target: /crops/watercress.md
---

# Harvest cultivated watercress shoots

Use known cultivated stock and retain its water/medium history. Have clean sharp scissors and a clean collection container. These equipment choices are editorial hygiene implementation. Review the water-source boundary before harvesting for food.

<a id="yates-cut"></a>
Yates harvests tender growth when plants are 10–15 cm tall and uses scissors to cut above ground level.[^yates-watercress]

<a id="usu-cut"></a>
USU describes cutting watercress back to 4 inches tall and allowing regrowth.[^usu-watercress]

<a id="raw-risk"></a>
CDC advises avoiding raw watercress and other freshwater plants, especially from livestock-grazing areas where Fasciola occurs.[^cdc-fasciola]

<a id="water-risk"></a>
CDC notes that contaminated drinking, washing or irrigation water can transmit Fasciola.[^cdc-fasciola]

Choose one cutting route. The Yates readiness height and USU retained height describe different things: they cannot be subtracted to invent a common cut length. Yates does not state exactly how much stem to retain. If selecting USU's regrowth method, wait for enough shoot growth above its retained-height setting to make a useful cut. Harvest only sound shoots and observe regrowth before another cutting; no repeat interval or guaranteed yield is established.

Do not use leaf colour, running water, a recent water change or vigorous growth as evidence of pathogen absence. Love Watercress's pond/stagnant-water exclusion is retained in the source catalog. This procedure provides no validated wash or cooking treatment for contaminated plants; do not infer that rinsing makes an uncertain crop safe. Culinary processing needs its own applicable evidence.

USU prefers preflowering harvest, while Love Watercress says flowers do not harm taste or quality. The disagreement remains scoped rather than a universal flowering discard rule. A New Zealand supplier's calendar estimate is not substituted for the size cue. Record cutting date, retained height and subsequent growth; investigate decline before repeating. [Care](care-for-watercress-container.md) · [Crop](../crops/watercress.md) · [Sources](../sources/watercress-research.md).


[^yates-watercress]: [Yates New Zealand — How to grow Watercress](https://www.yates.co.nz/plants/vegetable/watercress/how-to-grow-watercress/).
[^usu-watercress]: [Trudy Kendrick and Dan Drost — Watercress in the Garden, USU, April 2020](https://extension.usu.edu/yardandgarden/research/watercress-in-the-garden).
[^cdc-fasciola]: [CDC — About Fasciola, February 2024](https://www.cdc.gov/liver-flukes/fasciola/index.html).
