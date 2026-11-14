---
type: Guide
title: Choose and care for a container apple
description: UK pot-selection and active-growth care decisions with unresolved planting and repotting
  details.
status: draft
sources:
- id: rhs-apple
  title: RHS Advice Team — How to grow apples
  resource: https://www.rhs.org.uk/fruit/apples/grow-your-own
- id: rhs-fruit-pots
  title: RHS Advice Team — Fruit in containers
  resource: https://www.rhs.org.uk/fruit/fruit-trees/containers
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rootstock
    kind: recommendation
    statement: RHS recommends M9 or M26 for container apples.
    applicability:
      conditions: UK outdoor apples in containers; RHS guidance, not universal rootstock or climate suitability.
    evidence:
    - source_id: rhs-apple
      relation: supports
      locator: Planting in a container
  - id: diameter
    kind: recommendation
    statement: Use a container at least 45 cm in diameter.
    applicability:
      conditions: UK outdoor apples in containers; RHS guidance, not universal rootstock or climate suitability.
    evidence:
    - source_id: rhs-apple
      relation: supports
      locator: Planting in a container
    quantity:
      property: minimum_container_diameter
      unit: cm
      value: 45
      basis: Minimum diameter only; no numeric depth, volume or lifetime capacity established.
  - id: medium
    kind: recommendation
    statement: Use good-quality loam-based potting compost, such as peat-free John Innes No 3.
    applicability:
      conditions: UK outdoor apples in containers; RHS guidance, not universal rootstock or climate suitability.
    evidence:
    - source_id: rhs-apple
      relation: supports
      locator: Planting in a container
  - id: site
    kind: recommendation
    statement: Choose a warm, sunny, sheltered position.
    applicability:
      conditions: UK outdoor apples in containers; RHS guidance, not universal rootstock or climate suitability.
    evidence:
    - source_id: rhs-apple
      relation: supports
      locator: Planting in a container
  - id: moisture
    kind: recommendation
    statement: Keep container compost evenly moist during active growth.
    applicability:
      conditions: UK outdoor apples in containers; RHS guidance, not universal rootstock or climate suitability.
    evidence:
    - source_id: rhs-apple
      relation: supports
      locator: Plant Care — Watering
  - id: feed
    kind: recommendation
    statement: One RHS option is high-potassium liquid feeding every fortnight during active growth.
    applicability:
      conditions: UK outdoor apples in containers; RHS guidance, not universal rootstock or climate suitability.
    evidence:
    - source_id: rhs-apple
      relation: supports
      locator: Plant Care — Feeding
    quantity:
      property: liquid_feed_interval
      unit: day
      value: 14
      basis: Fortnightly option; product dilution and application volume remain label inputs.
  - id: label
    kind: recommendation
    statement: Follow the liquid feed’s packet instructions.
    applicability:
      conditions: RHS high-potassium liquid-feed option for container fruit including apples.
    evidence:
    - source_id: rhs-fruit-pots
      relation: supports
      locator: Planting fruit in containers — Tomato feed definition
  - id: pruning
    kind: descriptive
    statement: Container fruit follows the same form-specific pruning methods as ground-grown fruit.
    applicability:
      conditions: Apples among container fruit; choose method by actual form and stage.
    evidence:
    - source_id: rhs-fruit-pots
      relation: supports
      locator: Pruning and training
---

# Choose and care for a container apple

## Scope and starting material

This guide supports decisions for outdoor container [apples](../crops/apple.md). It is not yet a complete potting procedure. Resolve cultivar suitability and pollination through the [material guide](apple-material-selection.md); a small rootstock does not itself resolve those questions.

<a id="rootstock"></a>
RHS recommends M9 or M26 for container apples.[^rhs-apple]

<a id="diameter"></a>
Use a container at least 45 cm in diameter.[^rhs-apple]

<a id="medium"></a>
Use good-quality loam-based potting compost, such as peat-free John Innes No 3.[^rhs-apple]

<a id="site"></a>
Choose a warm, sunny, sheltered position.[^rhs-apple]

Editorial setup checklist: record actual pot diameter, depth, drainage outlets, root-ball dimensions, medium product, stock labels and support arrangement. Obtain supplier advice on a pot that fits the actual root system and intended growing period. The diameter minimum does not establish depth, volume, an optimum plant count or a mature lifetime container. Resolve planting level and root-ball fit before transplanting; the [ground procedure](../procedures/plant-apple-tree.md) is not a complete potting method.

The [M9 support requirement](apple-material-selection.md#support) still matters. A container is not evidence that support is unnecessary; specify a stable support design for the tree and site before proceeding.

## Active-growth care

<a id="moisture"></a>
Keep container compost evenly moist during active growth.[^rhs-apple]

<a id="feed"></a>
One RHS option is high-potassium liquid feeding every fortnight during active growth.[^rhs-apple]

<a id="label"></a>
Follow the liquid feed’s packet instructions.[^rhs-fruit-pots]

Choose the liquid-feed branch above rather than automatically combining it with controlled-release or granular products. Record the medium's existing nutrient charge and the selected product label. Dose, dilution and volume must come from that label; “high potassium” does not define them. If label timing differs from the general interval, resolve the product-specific plan before application.

Editorial moisture check: inspect the root-zone medium and drainage behavior, not only a calendar. Record hot/windy periods, recent watering and whether water penetrates or escapes without wetting the root ball. If leaves brown or fruit drops, compare those observations with moisture history and inspect for other injury; these signs do not identify a unique cause. Obtain diagnosis if deterioration continues despite correcting a demonstrated moisture problem.

## Training, harvest and longer-term care

<a id="pruning"></a>
Container fruit follows the same form-specific pruning methods as ground-grown fruit.[^rhs-fruit-pots]

Choose [initial unbranched pruning](../procedures/prune-unbranched-apple-maiden.md), [bush framework training](../procedures/train-apple-bush-framework.md) or [established bush/standard maintenance](../procedures/prune-established-apple.md) only when the tree fits that form and stage. Restricted forms need their own methods. [Hand harvest](../procedures/harvest-apples.md) remains a separate task; container yield and time to bearing are not established here.

Repotting/root pruning, drainage construction, cold-root protection and a full potting sequence remain open. The [source comparison](../sources/apple-container-research.md) records differing repot schedules and moisture wording. Fabric bags, greenhouse forcing and nutrient-solution systems are not validated by this outdoor pot guidance.


[^rhs-apple]: [RHS Advice Team — How to grow apples](https://www.rhs.org.uk/fruit/apples/grow-your-own).
[^rhs-fruit-pots]: [RHS Advice Team — Fruit in containers](https://www.rhs.org.uk/fruit/fruit-trees/containers).
