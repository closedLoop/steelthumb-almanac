---
type: Guide
title: Choose and care for a container pear
description: UK container dimensions, rootstocks, moisture and feeding with open potting and repotting
  decisions.
status: draft
sources:
- id: rhs-pear
  title: RHS Advice Team — How to grow pears
  resource: https://www.rhs.org.uk/fruit/pears/grow-your-own
- id: rhs-fruit-pots
  title: RHS Advice Team — Fruit in containers
  resource: https://www.rhs.org.uk/fruit/fruit-trees/containers
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rootstock
    kind: recommendation
    statement: RHS recommends Quince C or Quince Eline rootstocks for container pears.
    applicability:
      conditions: UK outdoor European pears in containers; no universal cultivar, climate or rootstock
        suitability.
    evidence:
    - source_id: rhs-pear
      relation: supports
      locator: Planting in a container
  - id: width
    kind: recommendation
    statement: Choose a container 45–50 cm wide.
    applicability:
      conditions: UK outdoor European pears in containers; no universal cultivar, climate or rootstock
        suitability.
    evidence:
    - source_id: rhs-pear
      relation: supports
      locator: Planting in a container
    quantity:
      property: container_width
      unit: cm
      min: 45
      max: 50
      basis: RHS container pear width; no volume inferred
  - id: depth
    kind: recommendation
    statement: Choose a container 45–50 cm deep.
    applicability:
      conditions: UK outdoor European pears in containers; no universal cultivar, climate or rootstock
        suitability.
    evidence:
    - source_id: rhs-pear
      relation: supports
      locator: Planting in a container
    quantity:
      property: container_depth
      unit: cm
      min: 45
      max: 50
      basis: RHS container pear depth; not planting depth
  - id: stability
    kind: recommendation
    statement: Choose a heavy, stable container that will not blow over.
    applicability:
      conditions: UK outdoor European pears in containers; no universal cultivar, climate or rootstock
        suitability.
    evidence:
    - source_id: rhs-pear
      relation: supports
      locator: Planting in a container
  - id: medium
    kind: recommendation
    statement: Use good-quality loam-based potting compost, such as peat-free John Innes No. 3.
    applicability:
      conditions: UK outdoor European pears in containers; no universal cultivar, climate or rootstock
        suitability.
    evidence:
    - source_id: rhs-pear
      relation: supports
      locator: Planting in a container
  - id: site
    kind: recommendation
    statement: Place the container in a warm, sunny, sheltered position.
    applicability:
      conditions: UK outdoor European pears in containers; no universal cultivar, climate or rootstock
        suitability.
    evidence:
    - source_id: rhs-pear
      relation: supports
      locator: Planting in a container
  - id: water
    kind: recommendation
    statement: Keep container compost evenly moist during active growth.
    applicability:
      conditions: UK outdoor European pears in containers; no universal cultivar, climate or rootstock
        suitability.
    evidence:
    - source_id: rhs-pear
      relation: supports
      locator: Plant Care — Watering
  - id: feed
    kind: recommendation
    statement: One RHS feeding option is organic high-potassium liquid fertilizer every fortnight during
      active growth.
    applicability:
      conditions: UK outdoor European pears in containers; no universal cultivar, climate or rootstock
        suitability.
    evidence:
    - source_id: rhs-pear
      relation: supports
      locator: Plant Care — Feeding
    quantity:
      property: liquid_feed_interval
      unit: day
      value: 14
      basis: Fortnightly option; dose/dilution depend on product label
  - id: label
    kind: recommendation
    statement: Follow the liquid fertilizer packet instructions.
    applicability:
      conditions: UK outdoor European pears in containers; no universal cultivar, climate or rootstock
        suitability.
    evidence:
    - source_id: rhs-fruit-pots
      relation: supports
      locator: Planting fruit in containers — Tomato feed definition
  - id: pruning
    kind: descriptive
    statement: Container fruit uses the same form-specific pruning methods as fruit in the ground.
    applicability:
      conditions: UK outdoor European pears in containers; no universal cultivar, climate or rootstock
        suitability.
    evidence:
    - source_id: rhs-fruit-pots
      relation: supports
      locator: Pruning and training
---

# Choose and care for a container pear

## Select the tree and its container

Start with an identified [European pear](../crops/pear-european.md) and resolve [cultivar and partner selection](pear-material-and-harvest-type.md). Record both cultivar and rootstock; compact growth does not settle bloom compatibility or local suitability.

<a id="rootstock"></a>
RHS recommends Quince C or Quince Eline rootstocks for container pears.[^rhs-pear]

<a id="width"></a>
Choose a container 45–50 cm wide.[^rhs-pear]

<a id="depth"></a>
Choose a container 45–50 cm deep.[^rhs-pear]

<a id="stability"></a>
Choose a heavy, stable container that will not blow over.[^rhs-pear]

<a id="medium"></a>
Use good-quality loam-based potting compost, such as peat-free John Innes No. 3.[^rhs-pear]

<a id="site"></a>
Place the container in a warm, sunny, sheltered position.[^rhs-pear]

Editorial preparation checklist: record actual root-ball size, pot width/depth, drainage outlets, medium product, planting level and support design. Confirm that the actual tree fits before buying a pot. The dimensions are not a lifetime capacity, planting depth or validated fabric-bag specification. Obtain stock-specific planting and support instructions; the [ground planting task](../procedures/plant-european-pear.md) does not establish a complete container sequence.

## Maintain an established potted tree

<a id="water"></a>
Keep container compost evenly moist during active growth.[^rhs-pear]

<a id="feed"></a>
One RHS feeding option is organic high-potassium liquid fertilizer every fortnight during active growth.[^rhs-pear]

<a id="label"></a>
Follow the liquid fertilizer packet instructions.[^rhs-fruit-pots]

Editorial monitoring sequence: inspect the root-zone medium, recent weather and drainage before watering. Note whether added water wets the root ball or immediately bypasses it. Record moisture history if leaves deteriorate or fruit drops; neither symptom alone identifies its cause. No fixed daily irrigation volume or sensor threshold is established.

Choose the liquid-feed option explicitly. Record product dilution, application volume, label interval and the medium's existing nutrient charge. Resolve a conflicting product interval before applying; do not stack liquid, controlled-release and granular options by default. The source's alternative handful of granules is not converted to an invented dose.

## Crop care and longer-term decisions

<a id="pruning"></a>
Container fruit uses the same form-specific pruning methods as fruit in the ground.[^rhs-fruit-pots]

Use [established bush/standard pear pruning](../procedures/prune-established-pear.md) only for a tree of that form and stage; young bush stock uses the [initial cut](../procedures/prune-unbranched-pear-maiden.md) and [framework stages](../procedures/train-pear-bush-framework.md); restricted forms still need separate methods. Use [fruit thinning](../procedures/thin-european-pear-fruit.md) only for its established-tree scope and form; young-tree crop loading remains separate. Link onward to [picking](../procedures/harvest-european-pears.md) and [named-cultivar ripening](../procedures/ripen-european-pears.md).

Repotting schedules differ between the inspected RHS pages. Before moving or root-pruning the tree, obtain a plan matching its actual root condition, season and pot size. Neither a root-removal percentage nor a complete physical repotting sequence is established here. Winter root protection needs local climatic evidence; a UK outdoor guide does not establish survival in Ontario or Sweden. Full potting, anchoring, repotting and winter protection remain open.

[Inspected sources and conflicts](../sources/pear-container-research.md). Greenhouse forcing and hydroponic, aquaponic or aeroponic production require separate evidence.


[^rhs-pear]: [RHS Advice Team — How to grow pears](https://www.rhs.org.uk/fruit/pears/grow-your-own).
[^rhs-fruit-pots]: [RHS Advice Team — Fruit in containers](https://www.rhs.org.uk/fruit/fruit-trees/containers).
