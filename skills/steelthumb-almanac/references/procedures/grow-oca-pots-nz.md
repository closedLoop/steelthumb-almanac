---
type: Procedure
title: 'Grow oca in pots: Yates New Zealand route'
description: Supplier-specific pot establishment and care with explicit feeding and depth inputs.
status: draft
sources:
- id: yates-nz-yam
  title: Yates New Zealand — How to grow New Zealand Yams (Oxalis tuberosa)
  resource: https://www.yates.co.nz/plants/vegetable/new-zealand-yam/how-to-grow-new-zealand-yam/
- id: yates-premium-mix
  title: Yates New Zealand — Premium Potting Mix
  resource: https://www.yates.co.nz/products/potting-mixes/all-purpose/yates-premium-potting-mix/
- id: yates-fish-seaweed
  title: Yates New Zealand — Thrive Natural Fish & Seaweed+ Plant Food Concentrate
  resource: https://www.yates.co.nz/products/fertilisers-tonics/organic-based/yates-thrive-natural-fish-seaweed-plant-food-concentrate/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pot
    kind: recommendation
    statement: Use a pot holding at least 3 L of quality potting mix, positioned in sun or partial shade.
    applicability:
      conditions: Yates New Zealand pot-growing directions for oca; supplier method, not demonstrated
        optimum container yield.
    evidence:
    - source_id: yates-nz-yam
      relation: supports
      locator: How to grow NZ yams in a pot, step 1
    quantity:
      property: minimum_potting_mix_volume
      unit: L
      value: 3
      basis: Supplier minimum per pot; not a pot diameter or proven optimum.
  - id: plant
    kind: recommendation
    statement: Plant one sprouted tuber per pot, sprouts upward, at a depth of 8–10 cm, then water in.
    applicability:
      conditions: Yates New Zealand pot-growing directions for oca; supplier method, not demonstrated
        optimum container yield.
    evidence:
    - source_id: yates-nz-yam
      relation: supports
      locator: How to grow NZ yams in a pot, step 1
    quantity:
      property: planting_depth
      unit: cm
      min: 8
      max: 10
      basis: Pot branch; source does not define a top/base reference point.
  - id: water
    kind: recommendation
    statement: Water regularly during summer.
    applicability:
      conditions: Yates New Zealand pot-growing directions for oca; supplier method, not demonstrated
        optimum container yield.
    evidence:
    - source_id: yates-nz-yam
      relation: supports
      locator: How to grow NZ yams in a pot, step 2
  - id: feed
    kind: recommendation
    statement: The pot guide specifies fortnightly feeding with Yates Thrive Natural Fish & Seaweed+ Plant
      Food Concentrate.
    applicability:
      conditions: Yates New Zealand pot-growing directions for oca; supplier method, not demonstrated
        optimum container yield.
    evidence:
    - source_id: yates-nz-yam
      relation: supports
      locator: How to grow NZ yams in a pot, step 2
    quantity:
      property: feeding_interval
      unit: week
      value: 2
      basis: Named product in the pot route; dilution and application volume require current label.
  - id: drain
    kind: recommendation
    statement: Select a pot with drainage holes.
    applicability:
      conditions: General potting-mix supplier instruction applied editorially to this tuber route.
    evidence:
    - source_id: yates-premium-mix
      relation: supports
      locator: How to Use, Planting in pots, step 1
  - id: new-plant-dilution
    kind: recommendation
    statement: For new plantings, the named fertilizer instructions specify 20 mL concentrate in 9 L water.
    applicability:
      conditions: Yates New Zealand Thrive Natural Fish & Seaweed+ concentrate, new-planting branch only;
        general product instruction applied to the supplier oca route, not an oca nutrient trial or a
        per-pot volume.
    evidence:
    - source_id: yates-fish-seaweed
      relation: supports
      locator: How to Use, paragraph beginning Seedlings, transplanting, new plantings and new lawns
    quantity:
      property: concentrate_volume
      unit: mL
      value: 20
      basis: Per 9 L water for the new-planting branch; not 9 L solution per pot.
  - id: feed-moisture
    kind: recommendation
    statement: Do not apply this fertilizer to dry soil or moisture-stressed plants.
    applicability:
      conditions: Named Yates concentrate; product precaution, not diagnosis of the cause of wilting.
    evidence:
    - source_id: yates-fish-seaweed
      relation: supports
      locator: Precautions, first bullet
  - id: mix-fertilizer
    kind: descriptive
    statement: Yates describes its Premium Potting Mix as containing a nine-month controlled-release fertilizer.
    applicability:
      conditions: Supplier product specification at inspection; duration is not measured nutrient sufficiency
        for oca or permission to combine unrestricted liquid feed.
    evidence:
    - source_id: yates-premium-mix
      relation: supports
      locator: Features; Ingredients
    quantity:
      property: advertised_fertilizer_release_duration
      unit: month
      value: 9
      basis: Manufacturer description of fertilizer included in this named mix; not an oca feeding interval.
  relations:
  - predicate: applies_to
    target: /crops/oca.md
---

# Grow oca in pots: Yates New Zealand route

Obtain labeled [oca](../crops/oca.md) tubers, drained pots, suitable potting mix and a water supply. Start outdoors only in a locally appropriate frost-free growing period. Confirm the stock and site can retain a late-season tuber-growing window; use the [harvest decision](harvest-oca-tubers.md), not a fixed calendar imported from another region.

<a id="pot"></a>
Use a pot holding at least 3 L of quality potting mix, positioned in sun or partial shade.[^yates-nz-yam]

<a id="plant"></a>
Plant one sprouted tuber per pot, sprouts upward, at a depth of 8–10 cm, then water in.[^yates-nz-yam]

<a id="water"></a>
Water regularly during summer.[^yates-nz-yam]

<a id="feed"></a>
The pot guide specifies fortnightly feeding with Yates Thrive Natural Fish & Seaweed+ Plant Food Concentrate.[^yates-nz-yam]

<a id="drain"></a>
Select a pot with drainage holes.[^yates-premium-mix]

## Product-specific feeding decisions

<a id="new-plant-dilution"></a>
For new plantings, the named fertilizer instructions specify 20 mL concentrate in 9 L water.[^yates-fish-seaweed]

<a id="feed-moisture"></a>
Do not apply this fertilizer to dry soil or moisture-stressed plants.[^yates-fish-seaweed]

<a id="mix-fertilizer"></a>
Yates describes its Premium Potting Mix as containing a nine-month controlled-release fertilizer.[^yates-premium-mix]

The new-planting dilution does not resolve the established-plant rate or how much diluted solution a particular pot should receive. Do not pour a full mixing batch into one pot. Resolve those inputs and compatibility with the pre-fertilized mix from the current packaging or supplier before feeding. Do not extend the new-planting rate through the whole season by assumption. The web instructions also contain a temperature restriction; check the full current product precautions before use.

## Resolve product and geometry inputs

Before feeding, read the current container of the named fertilizer for dilution, application volume, growth stage and precautions. The inspected product web table does not attach a clear water denominator to every rate row; do not treat its concentrate volume as an undiluted dose. Ask the supplier to resolve any ambiguity. Check fertilizer already present in the chosen mix before adding more. The linked Premium Potting Mix is pre-fertilized; its contents do not establish that additional feeding is appropriate at any arbitrary dose.

Editorial setup: choose enough physical pot depth to accommodate the tuber and the supplier's planting-depth interpretation. The minimum volume alone does not specify shape, depth or long-term root space. Record actual pot dimensions, mix, tuber size and soil coverage. If the depth reference is unclear, resolve it with the stock supplier before planting.

## Monitor and harvest

Editorial observation: check mix moisture and unobstructed drainage before watering. If the plant wilts, distinguish a dry root zone from saturated mix before increasing irrigation or adding feed. Keep tuber labels and the product/dose record. Do not infer nutrient deficiency from small tubers without reviewing growing season, frost and container constraints.

At the locally appropriate [harvest stage](harvest-oca-tubers.md), support the substrate mass while removing the pot, gently separate the mix and collect the tubers. This physical container handling is editorial adaptation, not a supplier yield trial. Retain healthy identified culinary stock for [cooking](simmer-culinary-oca.md) or a separately resolved planting-stock program.

The small-pot directions differ from other growers' preference for substantially larger containers. They establish a supplier route, not comparable yields or universal suitability. Greenhouse climate control, fabric-bag transfer and soilless feeding remain unassessed. [Source comparisons](../sources/oca-research.md).


[^yates-nz-yam]: [Yates New Zealand — How to grow New Zealand Yams (Oxalis tuberosa)](https://www.yates.co.nz/plants/vegetable/new-zealand-yam/how-to-grow-new-zealand-yam/).
[^yates-premium-mix]: [Yates New Zealand — Premium Potting Mix](https://www.yates.co.nz/products/potting-mixes/all-purpose/yates-premium-potting-mix/).

[^yates-fish-seaweed]: [Yates New Zealand — Thrive Natural Fish & Seaweed+ Plant Food Concentrate](https://www.yates.co.nz/products/fertilisers-tonics/organic-based/yates-thrive-natural-fish-seaweed-plant-food-concentrate/).
