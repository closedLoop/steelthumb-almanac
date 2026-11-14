---
type: Procedure
title: Harvest and renew common chives
description: Repeat leaf clipping and division of established crowded clumps.
status: draft
sources:
- id: umd-chives
  title: University of Maryland Extension — Chives, updated April 29, 2024
  resource: https://extension.umd.edu/resource/chives
- id: rhs-chives
  title: RHS Advice Team — How to Grow Chives
  resource: https://www.rhs.org.uk/herbs/chives/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: recommendation
    statement: Maryland advises starting harvest when chive plants are about 6 inches tall.
    applicability:
      conditions: Established common-chive leaf harvest; not days from seed.
    evidence:
    - source_id: umd-chives
      relation: supports
      locator: Description
    quantity:
      property: harvest_plant_height
      unit: in
      value: 6
      basis: Approximate first-harvest plant height.
  - id: cut
    kind: recommendation
    statement: Cut leaves with scissors or a knife about 1–2 inches above the soil.
    applicability:
      conditions: Maryland clipping guidance; not cutting below the crown.
    evidence:
    - source_id: umd-chives
      relation: supports
      locator: Harvesting
    quantity:
      property: cutting_height
      unit: in
      min: 1
      max: 2
      basis: Above soil surface.
  - id: flowers
    kind: recommendation
    statement: After flowering, remove the tough flower stalks at their base unless seed is wanted.
    applicability:
      conditions: Leaf-production branch; flower stalks distinguished from leaves.
    evidence:
    - source_id: rhs-chives
      relation: supports
      locator: Flowering
  - id: divide
    kind: recommendation
    statement: In spring or autumn, lift crowded clumps, separate into smaller clumps and replant immediately;
      RHS suggests renewal every three or four years.
    applicability:
      conditions: RHS UK renewal guidance; no exact division shoot count specified.
    evidence:
    - source_id: rhs-chives
      relation: supports
      locator: Propagating
    quantity:
      property: division_interval
      unit: year
      min: 3
      max: 4
      basis: Suggested interval for established clumps; inspect crowding.
  relations:
  - predicate: applies_to
    target: /crops/chives.md
---

# Harvest and renew common chives

For labeled [common chives](../crops/chives.md), have clean cutting tools and a collection container. For renewal, prepare a lifting tool and the destination soil or pot before disturbing the clump.

<a id="ready"></a>
Maryland advises starting harvest when chive plants are about 6 inches tall.[^umd-chives]

<a id="cut"></a>
Cut leaves with scissors or a knife about 1–2 inches above the soil.[^umd-chives]

<a id="flowers"></a>
After flowering, remove the tough flower stalks at their base unless seed is wanted.[^rhs-chives]

<a id="divide"></a>
In spring or autumn, lift crowded clumps, separate into smaller clumps and replant immediately; RHS suggests renewal every three or four years.[^rhs-chives]

Editorial harvest sequence: inspect living foliage, cut the leaves needed, and observe subsequent growth before repeating. No fixed weekly cut or harvest mass is established. Keep flower stalk removal separate in the record from edible leaf harvest.

For renewal, loosen around the rootball, lift it, gently separate rooted portions and follow the [same-level planting and watering instructions](plant-care-chive-clumps.md#plant). Keep stock labels with divisions and record later establishment. Unexplained decay is a diagnosis problem, not justification for distributing suspect divisions.

This procedure does not establish winter forcing, drying/freezing shelf life, seed saving or a commercial yield model. [Source limits](../sources/chives-research.md).


[^umd-chives]: [University of Maryland Extension — Chives, updated April 29, 2024](https://extension.umd.edu/resource/chives).
[^rhs-chives]: [RHS Advice Team — How to Grow Chives](https://www.rhs.org.uk/herbs/chives/grow-your-own).
