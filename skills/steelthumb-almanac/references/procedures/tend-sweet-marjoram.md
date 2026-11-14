---
type: Procedure
title: Tend and protect sweet marjoram
description: Watering, pruning and winter planning with explicit input gaps.
status: draft
sources:
- id: rhs-marjoram
  title: RHS Advice Team — How to Grow Marjoram; date unspecified
  resource: https://www.rhs.org.uk/herbs/marjoram/grow-your-own
- id: illinois-marjoram
  title: 'Illinois Extension — Marjoram: Sweet; date unspecified'
  resource: https://extension.illinois.edu/herbs/marjoram-sweet
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Water new plants and containers in dry spells; established ground plants normally need
      no extra water in this UK route. Avoid waterlogging.
    applicability:
      conditions: RHS UK marjoram guidance applied to sweet marjoram, Origanum majorana; outdoor-ready
        young plants.
    evidence:
    - source_id: rhs-marjoram
      relation: supports
      locator: Watering
  - id: feed
    kind: recommendation
    statement: Ground plants need no extra feeding; containers older than one year benefit from general-purpose
      granular feed in late spring or early summer.
    applicability:
      conditions: RHS UK marjoram guidance applied to sweet marjoram, Origanum majorana; outdoor-ready
        young plants.
    evidence:
    - source_id: rhs-marjoram
      relation: supports
      locator: Feeding
  - id: winter
    kind: recommendation
    statement: For winter protection, RHS recommends a sunny indoor position, conservatory or frost-free
      greenhouse for sweet marjoram.
    applicability:
      conditions: RHS UK marjoram guidance applied to sweet marjoram, Origanum majorana; outdoor-ready
        young plants.
    evidence:
    - source_id: rhs-marjoram
      relation: supports
      locator: Winter protection
  - id: prune
    kind: recommendation
    statement: Illinois Extension recommends pruning sweet marjoram at 6–8 inches tall to encourage bushier
      growth.
    applicability:
      conditions: Illinois sweet marjoram guidance; pruning height trigger, not retained-stem height.
    evidence:
    - source_id: illinois-marjoram
      relation: supports
      locator: 'Growing: Very Tender Perennial/Annual'
    quantity:
      property: plant_height_at_pruning
      unit: in
      min: 6
      max: 8
      basis: Height before pruning; source does not quantify the amount removed.
  relations:
  - predicate: applies_to
    target: /crops/marjoram.md
---

# Tend and protect sweet marjoram

Use for established or newly planted [sweet marjoram](../crops/marjoram.md). Inspect medium and growth before setting a watering interval.

<a id="water"></a>
Water new plants and containers in dry spells; established ground plants normally need no extra water in this UK route. Avoid waterlogging.[^rhs-marjoram]

<a id="feed"></a>
Ground plants need no extra feeding; containers older than one year benefit from general-purpose granular feed in late spring or early summer.[^rhs-marjoram]

<a id="winter"></a>
For winter protection, RHS recommends a sunny indoor position, conservatory or frost-free greenhouse for sweet marjoram.[^rhs-marjoram]

<a id="prune"></a>
Illinois Extension recommends pruning sweet marjoram at 6–8 inches tall to encourage bushier growth.[^illinois-marjoram]

The [Polish field-production route](start-marjoram-poland.md) needs a separate soil-informed nutrient plan; do not export this UK home-garden no-feed advice to that context.

Use the fertilizer label for formulation and dose; the source's unmeasured sprinkling is not a reproducible application rate. The Illinois pruning trigger does not tell you to remove that length or cut down to that height. Choose a conservative cut from actual leafy growth and record it as an editorial implementation; the precise retained height needs further evidence.

Editorial investigation: distinguish decline after cold exposure from decline with persistently wet medium, and from visible leaf damage. Record weather, drainage and recent pruning/picking before responding. Check drainage if obstructed; seek local plant-health identification for persistent loss or lesions rather than assuming a cause. Recheck subsequent growth after any change.

Before winter, choose the intended shelter and a local move-in plan. The source gives no indoor temperature, lamp setting, winter irrigation interval or spring acclimation schedule; this is protection planning rather than a complete indoor production recipe. Follow [harvest guidance](harvest-sweet-marjoram.md) only when sufficient growth is available. [Sources](../sources/marjoram-research.md).


[^rhs-marjoram]: [RHS Advice Team — How to Grow Marjoram; date unspecified](https://www.rhs.org.uk/herbs/marjoram/grow-your-own).
[^illinois-marjoram]: [Illinois Extension — Marjoram: Sweet; date unspecified](https://extension.illinois.edu/herbs/marjoram-sweet).
