---
type: Procedure
title: Plant culinary oregano
description: UK soil and container establishment from purchased young plants.
status: draft
sources:
- id: illinois-oregano
  title: Illinois Extension — Oregano, Greek Oregano; date unspecified
  resource: https://extension.illinois.edu/herbs/oregano
- id: rhs-oregano-grow
  title: RHS Advice Team — How to Grow Oregano; date unspecified
  resource: https://www.rhs.org.uk/herbs/oregano/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: recommendation
    statement: Illinois Extension recommends cutting-grown oregano selected for flavor because seed offspring
      may differ from their parents.
    applicability:
      conditions: Illinois Greek oregano guidance; obtain labeled culinary planting stock.
    evidence:
    - source_id: illinois-oregano
      relation: supports
      locator: 'Growing: Perennial, first paragraph'
  - id: site
    kind: recommendation
    statement: For the UK route, late spring favors establishment; choose sun and freely draining soil.
    applicability:
      conditions: RHS UK oregano guidance, applied to labeled culinary Origanum vulgare; purchased outdoor-ready
        young plants.
    evidence:
    - source_id: rhs-oregano-grow
      relation: supports
      locator: Planting, first paragraph
  - id: placement
    kind: recommendation
    statement: Retain the previous planting depth; RHS specifies at least 20–30 cm from neighbouring plants.
    applicability:
      conditions: RHS UK oregano guidance, applied to labeled culinary Origanum vulgare; purchased outdoor-ready
        young plants.
    evidence:
    - source_id: rhs-oregano-grow
      relation: supports
      locator: Planting, second paragraph
    quantity:
      property: plant_spacing_guidance
      unit: cm
      min: 20
      max: 30
      basis: Source wording is at least 20–30 cm; this is a minimum-spacing guidance range, not a maximum
        spread.
  - id: pot
    kind: recommendation
    statement: For one young plant, choose a draining pot at least 15 cm wide and deep; use peat-free
      soil-based compost with up to 25% grit by volume.
    applicability:
      conditions: RHS UK oregano guidance, applied to labeled culinary Origanum vulgare; purchased outdoor-ready
        young plants.
    evidence:
    - source_id: rhs-oregano-grow
      relation: supports
      locator: Planting, container paragraph
    quantity:
      property: minimum_pot_width_and_depth
      unit: cm
      value: 15
      basis: Minimum dimensions for a single young plant, not mature capacity.
  relations:
  - predicate: applies_to
    target: /crops/oregano.md
---

# Plant culinary oregano

Start with a labeled [oregano plant](../crops/oregano.md) suitable for culinary use and already acclimated to outdoor conditions. Indoor-raised stock needs hardening; follow nursery guidance before this task.

<a id="material"></a>
Illinois Extension recommends cutting-grown oregano selected for flavor because seed offspring may differ from their parents.[^illinois-oregano]

<a id="site"></a>
For the UK route, late spring favors establishment; choose sun and freely draining soil.[^rhs-oregano-grow]

<a id="placement"></a>
Retain the previous planting depth; RHS specifies at least 20–30 cm from neighbouring plants.[^rhs-oregano-grow]

<a id="pot"></a>
For one young plant, choose a draining pot at least 15 cm wide and deep; use peat-free soil-based compost with up to 25% grit by volume.[^rhs-oregano-grow]

Editorial implementation: retain the species/cultivar label and prepare a hole or pot space for the root ball. Remove the nursery pot, position the plant, backfill and settle the medium while retaining the stated depth. Check drainage and move to [establishment care](tend-oregano.md). Match room for later growth to the actual stock label rather than treating a minimum interval as an optimum.

The pot recipe is a starting option, not an exact compulsory grit fraction or permanent container size. Feeding/product decisions and repotting thresholds need further evidence. A fabric-bag transfer is untested. No root disturbance or trimming method is inferred from the supplier recommendation to purchase cutting-grown material. [Source notes](../sources/oregano-research.md).


[^illinois-oregano]: [Illinois Extension — Oregano, Greek Oregano; date unspecified](https://extension.illinois.edu/herbs/oregano).
[^rhs-oregano-grow]: [RHS Advice Team — How to Grow Oregano; date unspecified](https://www.rhs.org.uk/herbs/oregano/grow-your-own).
