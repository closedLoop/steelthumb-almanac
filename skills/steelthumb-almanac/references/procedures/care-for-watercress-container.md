---
type: Procedure
title: Care for container watercress
description: Maintain wet medium and distinguish pest signs from water or nutrient problems.
status: draft
sources:
- id: yates-watercress
  title: Yates New Zealand — How to grow Watercress
  resource: https://www.yates.co.nz/plants/vegetable/watercress/how-to-grow-watercress/
- id: usu-watercress
  title: Trudy Kendrick and Dan Drost — Watercress in the Garden, USU, April 2020
  resource: https://extension.usu.edu/yardandgarden/research/watercress-in-the-garden
- id: yates-feed
  title: Yates New Zealand — Thrive Natural Fish & Seaweed+ Plant Food Concentrate
  resource: https://www.yates.co.nz/products/fertilisers-tonics/organic-based/yates-thrive-natural-fish-seaweed-plant-food-concentrate/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: moisture
    kind: recommendation
    statement: Yates says watercress medium must not dry out and directs regular watering of potted plants.
    applicability:
      conditions: Yates New Zealand home watercress container guidance; potting-mix route, not hydroponic
        nutrient culture.
    evidence:
    - source_id: yates-watercress
      relation: supports
      locator: Introductory growing requirements; How to grow in a pot, step 3
  - id: feed
    kind: recommendation
    statement: After emergence, the Yates crop guide calls for weekly feeding with Thrive Natural Fish
      Seaweed+ Plant Food Concentrate.
    applicability:
      conditions: Yates New Zealand home watercress container guidance; potting-mix route, not hydroponic
        nutrient culture.
    evidence:
    - source_id: yates-watercress
      relation: supports
      locator: How to grow watercress in a pot, step 3
  - id: pests
    kind: descriptive
    statement: USU directs attention to whiteflies beneath leaves and associates spider mites with flecking,
      discoloration and scorching.
    applicability:
      conditions: Nasturtium officinale in USU Utah garden guidance, April 2020.
    evidence:
    - source_id: usu-watercress
      relation: supports
      locator: Pests
  - id: feed-precautions
    kind: recommendation
    statement: Yates says not to apply this feed when soil is dry, plants are moisture-stressed or the
      maximum temperature exceeds 30°C.
    applicability:
      conditions: Yates New Zealand Thrive Natural Fish & Seaweed+ product directions; not a watercress
        temperature optimum.
    evidence:
    - source_id: yates-feed
      relation: supports
      locator: Precautions after How to Use table
    quantity:
      property: maximum_temperature_application_exclusion
      unit: degC
      value: 30
      basis: Do not apply when maximum temperature exceeds this threshold.
  relations:
  - predicate: applies_to
    target: /crops/watercress.md
---

# Care for container watercress

Keep the [stock, medium and water-source record](establish-watercress-container.md). Inspect foliage and actual medium moisture regularly. Do not transfer a fertilizer intended for soil/potting mix into fish water or a hydroponic reservoir without a separate compatible method.

<a id="moisture"></a>
Yates says watercress medium must not dry out and directs regular watering of potted plants.[^yates-watercress]

<a id="feed"></a>
After emergence, the Yates crop guide calls for weekly feeding with Thrive Natural Fish Seaweed+ Plant Food Concentrate.[^yates-watercress]

<a id="pests"></a>
USU directs attention to whiteflies beneath leaves and associates spider mites with flecking, discoloration and scorching.[^usu-watercress]

The named product still requires the current package dilution and application instructions for seedling versus established plants. Its web table does not clearly attach a water-volume denominator to every row; no dose is reconstructed here. 

<a id="feed-precautions"></a>
Yates says not to apply this feed when soil is dry, plants are moisture-stressed or the maximum temperature exceeds 30°C.[^yates-feed]

 Read those precautions and the actual label before using the crop guide's calendar. Product marketing trials on lettuce/pansies are not watercress trials.

## Water-bath boundary

USU describes a pot in a shallow bucket with weekly water changes, while Johnny’s watercress branch calls for daily renewal. Love Watercress warns against eating plants grown in ponds or stagnant water. These statements are retained in [source notes](../sources/watercress-research.md), not collapsed into a universal safe replacement interval. The regularly watered potting-mix branch here supplies no validated reservoir sanitation process. If water quality is uncertain or runoff/animal contamination occurs, stop treating the crop as food pending appropriate local assessment; changing the water alone is not a validated remedy.

## Investigate and follow up

Editorial checks: compare wilt with dry medium against wilt despite wet medium; inspect water delivery, heat exposure, root condition and actual pests. For flecking or scorch, inspect leaf undersides before diagnosing mites or nutrient deficiency. USU lists nutrient-deficiency patterns, but symptoms overlap; review the product, medium and water history and seek local diagnosis for continuing decline. No blanket soap, pesticide or iron treatment is prescribed.

Record the change and inspect newly produced leaves for improvement. Persistent collapse, uncertain contamination or unexplained lesions need referral rather than repeated harvesting. Winter slowdown is not itself proof of deficient feed. Protected temperature/light controls and quantitative water demand remain unresolved. [Harvest](harvest-watercress.md) · [Crop](../crops/watercress.md) · [Sources](../sources/watercress-research.md).


[^yates-watercress]: [Yates New Zealand — How to grow Watercress](https://www.yates.co.nz/plants/vegetable/watercress/how-to-grow-watercress/).
[^usu-watercress]: [Trudy Kendrick and Dan Drost — Watercress in the Garden, USU, April 2020](https://extension.usu.edu/yardandgarden/research/watercress-in-the-garden).

[^yates-feed]: [Yates New Zealand — Thrive Natural Fish & Seaweed+ Plant Food Concentrate](https://www.yates.co.nz/products/fertilisers-tonics/organic-based/yates-thrive-natural-fish-seaweed-plant-food-concentrate/).
