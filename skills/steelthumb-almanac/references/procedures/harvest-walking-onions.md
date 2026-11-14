---
type: Procedure
title: Harvest walking onions by plant part
description: Leaf clipping, top-set collection and underground bulb harvest with retained stock.
status: draft
sources:
- id: grower-walking-harvest
  title: The Egyptian Walking Onion — Harvesting
  resource: https://www.egyptianwalkingonion.com/harvest.html
- id: wisconsin-walking
  title: Susan Mahr — Egyptian Walking Onions, University of Wisconsin–Madison
  resource: https://hort.extension.wisc.edu/articles/egyptian-walking-onions/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: leaves
    kind: recommendation
    statement: Cut only one or two leaves per plant at a picking, retaining other leaves and the top-set
      stalk.
    applicability:
      conditions: Grower guidance for a retained plant; no fixed repeat interval.
    evidence:
    - source_id: grower-walking-harvest
      relation: supports
      locator: Harvesting the leaves
    quantity:
      property: leaves_per_picking
      unit: leaf/plant
      min: 1
      max: 2
      basis: Per picking from a retained plant; not a daily quota.
  - id: topsets
    kind: recommendation
    statement: Pluck mature top-sets from their stalks and collect fallen ones where additional plants
      are unwanted.
    applicability:
      conditions: Grower reports reddish top-sets and dry tan stalks in eastern Washington late summer;
        color and calendar are stock/site dependent.
    evidence:
    - source_id: grower-walking-harvest
      relation: supports
      locator: Harvesting the topsets
  - id: bulbs
    kind: recommendation
    statement: Underground bulbs can be harvested in late summer or fall; leave some or replace harvested
      plants with bulbils or divisions.
    applicability:
      conditions: Grower seasonal route; whole-bulb harvest removes that plant.
    evidence:
    - source_id: grower-walking-harvest
      relation: supports
      locator: Harvesting the bulbs in the ground
  - id: dig
    kind: recommendation
    statement: Dig a clump when harvesting whole walking-onion plants.
    applicability:
      conditions: Whole-plant branch, distinct from leaf clipping.
    evidence:
    - source_id: wisconsin-walking
      relation: supports
      locator: Final paragraph on use
  relations:
  - predicate: applies_to
    target: /crops/walking-onion.md
---

# Harvest walking onions by plant part

Identify the [walking-onion](../crops/walking-onion.md) stock and choose a harvest purpose. Have clean snips for leaves, a collection tray for top-sets and a lifting tool for underground bulbs. Keep propagation material labeled separately from the food harvest.

<a id="leaves"></a>
Cut only one or two leaves per plant at a picking, retaining other leaves and the top-set stalk.[^grower-walking-harvest]

<a id="topsets"></a>
Pluck mature top-sets from their stalks and collect fallen ones where additional plants are unwanted.[^grower-walking-harvest]

<a id="bulbs"></a>
Underground bulbs can be harvested in late summer or fall; leave some or replace harvested plants with bulbils or divisions.[^grower-walking-harvest]

<a id="dig"></a>
Dig a clump when harvesting whole walking-onion plants.[^wisconsin-walking]

Editorial sequence: inspect leaves for the tenderness wanted; distribute light picking across retained plants. For top-sets, assess stalk drying and maturity against the supplied stock rather than requiring every variety to have the same color. Separate the collected material intended for [planting](plant-care-walking-onion-topsets.md). For underground bulbs, loosen soil beside the selected clump, lift it and preserve the explicitly chosen remainder of the patch. Record each harvest type separately and inspect later regrowth before another picking.

No fixed percentage of the whole bed, repeat-cutting frequency, curing period or storage life is established. Pickling and other food preservation require separate evidence. [Source scope](../sources/walking-onion-research.md).


[^grower-walking-harvest]: [The Egyptian Walking Onion — Harvesting](https://www.egyptianwalkingonion.com/harvest.html).
[^wisconsin-walking]: [Susan Mahr — Egyptian Walking Onions, University of Wisconsin–Madison](https://hort.extension.wisc.edu/articles/egyptian-walking-onions/).
