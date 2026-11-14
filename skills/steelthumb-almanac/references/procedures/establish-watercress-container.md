---
type: Procedure
title: Establish watercress in a container
description: A dimensioned potting-mix route with explicit seed and water-source prerequisites.
status: draft
sources:
- id: yates-watercress
  title: Yates New Zealand — How to grow Watercress
  resource: https://www.yates.co.nz/plants/vegetable/watercress/how-to-grow-watercress/
- id: usu-watercress
  title: Trudy Kendrick and Dan Drost — Watercress in the Garden, USU, April 2020
  resource: https://extension.usu.edu/yardandgarden/research/watercress-in-the-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pot
    kind: recommendation
    statement: Yates specifies a pot at least 300 mm wide and deep, quality potting mix, and a sunny or
      partly shaded position.
    applicability:
      conditions: Yates New Zealand home watercress container guidance; potting-mix route, not hydroponic
        nutrient culture.
    evidence:
    - source_id: yates-watercress
      relation: supports
      locator: How to grow watercress in a pot, step 1
    quantity:
      property: minimum_pot_dimension
      unit: mm
      value: 300
      basis: Both width and depth; not a minimum measured root volume.
  - id: sow
    kind: recommendation
    statement: Yates sows clusters of 2–3 seeds, covers lightly with seed-raising mix, waters well and
      thins after emergence.
    applicability:
      conditions: Yates New Zealand home watercress container guidance; potting-mix route, not hydroponic
        nutrient culture.
    evidence:
    - source_id: yates-watercress
      relation: supports
      locator: How to grow watercress in a pot, steps 2–3
    quantity:
      property: seeds_per_cluster
      unit: seed
      min: 2
      max: 3
      basis: Cluster count, not total plants per pot; final thinning count unspecified.
  - id: usu-seed
    kind: recommendation
    statement: USU gives roughly ¼ inch seed depth and cool, wet germination conditions of 50–60°F.
    applicability:
      conditions: Nasturtium officinale in USU Utah garden guidance, April 2020.
    evidence:
    - source_id: usu-watercress
      relation: supports
      locator: Plants; Planting and Spacing
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: USU seed branch; germination temperature measurement location unspecified.
  relations:
  - predicate: applies_to
    target: /crops/watercress.md
---

# Establish watercress in a container

Have labeled culinary watercress seed, a suitable pot, fresh potting/seed-raising mix and a reliable potable water supply. Using clean equipment and potable water is editorial source-control implementation; it does not certify the eventual harvest. Keep the source protected from animal waste and unknown runoff. Read the [food boundary](harvest-watercress.md#raw-risk) before selecting a growing location.

<a id="pot"></a>
Yates specifies a pot at least 300 mm wide and deep, quality potting mix, and a sunny or partly shaded position.[^yates-watercress]

<a id="sow"></a>
Yates sows clusters of 2–3 seeds, covers lightly with seed-raising mix, waters well and thins after emergence.[^yates-watercress]

<a id="usu-seed"></a>
USU gives roughly ¼ inch seed depth and cool, wet germination conditions of 50–60°F.[^usu-watercress]

Choose the Yates pot route and use its actual packet for the unspecified cover depth, germination settings and thinning target. The separate USU depth is available as a disclosed cross-source option, not a tested combination with the Yates products. Do not average its cool germination recommendation with the warmer soil range in the New Zealand education report. Resolve the actual seed-lot setting first.

For a small trial, one cluster per pot thinned to one sound seedling is an editorial allocation, not a demonstrated optimum or the supplier's stated final count. Other counts require a supported layout. Maintain wet medium and record sowing/emergence dates. A plant bought already rooted avoids seed uncertainty, but transplant placement and stocking density still need nursery instructions.

This authored route maintains moisture by regular watering; it does not specify permanent submersion. If a water bath is needed, obtain an applicable source-water, replacement and hygiene procedure before use. General pond or stream recommendations are not food-safety approval. Container drainage arrangement and water access should permit inspection and renewal rather than trap inaccessible fouling.

Continue [care](care-for-watercress-container.md). Ground beds, propagation from cuttings and a hydroponic reservoir are separate tasks. [Crop](../crops/watercress.md) · [Sources](../sources/watercress-research.md).


[^yates-watercress]: [Yates New Zealand — How to grow Watercress](https://www.yates.co.nz/plants/vegetable/watercress/how-to-grow-watercress/).
[^usu-watercress]: [Trudy Kendrick and Dan Drost — Watercress in the Garden, USU, April 2020](https://extension.usu.edu/yardandgarden/research/watercress-in-the-garden).
