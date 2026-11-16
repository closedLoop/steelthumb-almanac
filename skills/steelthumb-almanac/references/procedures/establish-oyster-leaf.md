---
type: Procedure
title: Establish oyster leaf in cold-stratified mineral scree with slug protection
description: Break physiological seed dormancy with 2 to 4 °C cold stratification, build gritty low-fertility mineral scree beds irrigated with freshwater rather than salt brine, protect brittle taproots, and guard soft shoots from slugs.
status: draft
sources:
- id: rhs-oyster-leaf
  title: 'RHS Plant Finder — Mertensia maritima (oyster plant)'
  resource: https://www.rhs.org.uk/plants/11077/mertensia-maritima/details
- id: botsoc-oyster-leaf
  title: 'Botanical Society of Scotland — Plant of the Week: Mertensia maritima (Oyster plant)'
  resource: https://botsoc.scot/2024/04/07/plant-of-the-week-april-8th-2024-mertensia-maritima-oyster-plant/
- id: pmc10427017
  title: 'Farzana et al. (2023) — Salinity and nitrogen source affect productivity and nutritional value of edible halophytes'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10427017/
- id: pmc6540335
  title: 'Park et al. (2019) — Carotenoid, tocopherol, and fatty acid profiles and micropropagation of Mertensia maritima'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6540335/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cold-stratification
    kind: recommendation
    statement: Break seed dormancy before germination by chilling seed in damp sand at 4 °C for 2 weeks, at or below 2 °C for 16 days, or by autumn-sowing directly in an outdoor cold frame over winter.
    quantity:
      property: cold_stratification_temp
      min: 2
      max: 4
      unit: degC
    applicability:
      conditions: Freshly purchased or home-harvested Mertensia maritima seed; warm spring sowing without chill stalls germination.
    evidence:
    - source_id: pmc10427017
      relation: supports
      locator: Materials and methods Experiment 1 (4 °C damp sand 2 weeks)
    - source_id: botsoc-oyster-leaf
      relation: supports
      locator: Germination ecology (Scott 1963 <= 2 °C for 16 d)
    - source_id: pmc6540335
      relation: supports
      locator: Introduction (2 °C dormancy breaking)
    - source_id: rhs-oyster-leaf
      relation: supports
      locator: Propagation (autumn cold-frame sowing)
  - id: sharp-mineral-scree
    kind: recommendation
    statement: Grow in poor, gritty, sharply drained mineral substrate (deep alpine troughs, gravel scree, or coarse 1:1:1 peat/perlite/vermiculite pots topped with gravel) under full light with midday shade in warm summers, mimicking ventilated coastal shingle so wet collars and stagnant warm humidity cannot rot the crown.
    applicability:
      conditions: Raised beds, deep alpine troughs, and coastal rockeries; poorly aerated clay or damp stagnation is fatal.
    evidence:
    - source_id: rhs-oyster-leaf
      relation: supports
      locator: Cultivation & Soil (poor, gritty, sharply drained, midday shade)
    - source_id: botsoc-oyster-leaf
      relation: supports
      locator: Wild coastal shingle ecology (2–20 cm stones)
    - source_id: pmc10427017
      relation: supports
      locator: Experiment 1 substrate (1:1:1 peat:perlite:vermiculite)
  - id: freshwater-over-brine
    kind: recommendation
    statement: Irrigate cultivated oyster leaf with freshwater (0 mM added salt) rather than brackish water; unlike obligate halophytes, greenhouse shoot biomass peaked under 0 mM NaCl and fell continuously as salinity rose while leaf calcium and zinc declined under salt loading.
    quantity:
      property: target_irrigation_salinity
      value: 0
      unit: mM NaCl
    applicability:
      conditions: Container and garden culture seeking clean foliage vigor and mineral quality.
    evidence:
    - source_id: pmc10427017
      relation: supports
      locator: Results Experiment 1 (monotone yield decline above 0 mM NaCl)
  - id: taproot-and-slug-defense
    kind: recommendation
    statement: Sow direct where plants will stay or shift young seedlings undisturbed into deep containers sized for spreading 0.1 to 0.5 m mats (wild plants form deep twisted taproots up to 60 cm), and maintain physical slug and snail barriers around young crowns and succulent emerging leaves.
    quantity:
      property: mature_plant_spread
      min: 0.1
      max: 0.5
      unit: m
    applicability:
      conditions: Seedling transplant stage, spring emergence, and coastal damp weather when slugs graze soft growth.
    evidence:
    - source_id: botsoc-oyster-leaf
      relation: supports
      locator: Morphology (60 cm spirally twisted anchor taproot)
    - source_id: rhs-oyster-leaf
      relation: supports
      locator: Spread, spring division, & Pests (slugs/snails)
  relations:
  - predicate: applies_to
    target: /crops/oyster-leaf.md
---

# Establish oyster leaf in cold-stratified mineral scree with slug protection

Establish cultivated [oyster leaf](../crops/oyster-leaf.md) in cool, hyper-aerated mineral scree rather than rich damp border soil, protecting brittle seedlings from root disturbance and mollusks from day one.

## Seed stratification and cold starts

<a id="cold-stratification"></a>
Break seed dormancy before germination by chilling seed in damp sand at 4 °C for 2 weeks,[^pmc10427017] at or below 2 °C for 16 days,[^botsoc-oyster-leaf][^pmc6540335] or by autumn-sowing directly in an outdoor cold frame over winter.[^rhs-oyster-leaf] Unstratified room-temperature sowing gives erratic, low emergence.

## Mineral scree substrate and freshwater irrigation

<a id="sharp-mineral-scree"></a>
Grow in poor, gritty, sharply drained mineral substrate (deep alpine troughs, gravel scree, or coarse `1:1:1` peat/perlite/vermiculite pots topped with gravel) under full light with midday shade in warm summers, mimicking ventilated coastal shingle so wet collars and stagnant warm humidity cannot rot the crown.[^rhs-oyster-leaf][^botsoc-oyster-leaf][^pmc10427017]

<a id="freshwater-over-brine"></a>
Irrigate cultivated oyster leaf with freshwater (0 mM added salt) rather than brackish water; unlike obligate halophytes, greenhouse shoot biomass peaked under 0 mM NaCl and fell continuously as salinity rose while leaf calcium and zinc declined under salt loading.[^pmc10427017]

## Taproot care, spacing, and slug defense

<a id="taproot-and-slug-defense"></a>
Sow direct where plants will stay or shift young seedlings undisturbed into deep containers sized for spreading 0.1 to 0.5 m mats (wild plants form deep twisted taproots up to 60 cm),[^botsoc-oyster-leaf] and maintain physical slug and snail barriers around young crowns and succulent emerging leaves.[^rhs-oyster-leaf] Where dividing established clumps, divide carefully only in spring without burying crowns.[^rhs-oyster-leaf]

[^rhs-oyster-leaf]: [RHS Plant Finder — Mertensia maritima (oyster plant)](https://www.rhs.org.uk/plants/11077/mertensia-maritima/details).
[^botsoc-oyster-leaf]: [Botanical Society of Scotland — Plant of the Week: Mertensia maritima (Oyster plant)](https://botsoc.scot/2024/04/07/plant-of-the-week-april-8th-2024-mertensia-maritima-oyster-plant/).
[^pmc10427017]: [Farzana et al. (2023) — Salinity and nitrogen source affect productivity and nutritional value of edible halophytes](https://pmc.ncbi.nlm.nih.gov/articles/PMC10427017/).
[^pmc6540335]: [Park et al. (2019) — Carotenoid, tocopherol, and fatty acid profiles and micropropagation of Mertensia maritima](https://pmc.ncbi.nlm.nih.gov/articles/PMC6540335/).
