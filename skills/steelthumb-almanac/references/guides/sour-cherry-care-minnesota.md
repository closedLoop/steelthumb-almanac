---
type: Guide
title: 'Sour-cherry site and care: Minnesota branch'
description: Initial moisture and failure checks for nursery trees.
status: draft
sources:
- id: umn-stone
  title: UMN Extension — Growing stone fruits in the home garden
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-stone-fruits-in-the-home-garden
- id: isu-home
  title: Richard Jauron — Growing Cherries in the Home Garden; reviewed February 2026
  resource: https://yardandgarden.extension.iastate.edu/how-to/growing-cherries-home-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose a sunny site sheltered from harsh winds, avoiding standing water and heat-trapping
      southern building exposures.
    applicability:
      conditions: Minnesota stone-fruit siting applied to sour cherry; aspect advice is region-specific.
    evidence:
    - source_id: umn-stone
      relation: supports
      locator: Find a sunny location
  - id: water-check
    kind: recommendation
    statement: Check soil moisture 4–8 inches deep, avoiding roots; water when dry or only slightly damp,
      without saturating the soil.
    applicability:
      conditions: Young in-ground trees in Minnesota; soil and weather affect water need.
    evidence:
    - source_id: umn-stone
      relation: supports
      locator: Watering — Test to see if your tree needs water
    quantity:
      property: soil_moisture_check_depth
      unit: in
      min: 4
      max: 8
      basis: Observation depth, not irrigation volume or root burial depth.
  - id: leaf-spot
    kind: descriptive
    statement: Cherry leaf spot can produce purple-brown leaf spots followed by yellowing and premature
      leaf fall.
    applicability:
      conditions: Possible disease signs in Iowa cherry guidance; requires differential diagnosis.
    evidence:
    - source_id: isu-home
      relation: supports
      locator: Cherry Leaf Spot
---

# Sour-cherry site and care: Minnesota branch

<a id="site"></a>
Choose a sunny site sheltered from harsh winds, avoiding standing water and heat-trapping southern building exposures.[^umn-stone]

<a id="water-check"></a>
Check soil moisture 4–8 inches deep, avoiding roots; water when dry or only slightly damp, without saturating the soil.[^umn-stone]

<a id="leaf-spot"></a>
Cherry leaf spot can produce purple-brown leaf spots followed by yellowing and premature leaf fall.[^isu-home]

## Distinguish the problem before responding

Editorial checks: separate leaf wilt without spots, spotted leaves dropping early, flowers damaged after cold weather and fruit disappearing after set. For wilt, inspect soil moisture before adding water; prolonged saturation needs site/drainage assessment. For leaf spots, record symptom progression and seek local diagnosis instead of assuming nutrient deficiency. For poor fruit set, compare bloom and cold-weather observations with the cultivar's pollination requirements.

Keep dated observations and any action separate from its later result. Refer persistent decline or uncertain lesions to extension or the nursery. Complete [planting](../procedures/plant-bare-root-sour-cherry-minnesota.md) and use [harvest cues](../procedures/harvest-sour-cherries.md) as appropriate. Annual pruning, irrigation amounts, nutrient doses, bird exclusion, winter protection and disease treatment remain unresolved; source descriptions do not supply a complete regional program. [Source notes](../sources/sour-cherry-research.md).


[^umn-stone]: [UMN Extension — Growing stone fruits in the home garden](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-stone-fruits-in-the-home-garden).
[^isu-home]: [Richard Jauron — Growing Cherries in the Home Garden; reviewed February 2026](https://yardandgarden.extension.iastate.edu/how-to/growing-cherries-home-garden).
