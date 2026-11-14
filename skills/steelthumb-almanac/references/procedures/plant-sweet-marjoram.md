---
type: Procedure
title: Plant sweet marjoram
description: Outdoor placement from young plants, with a movable container option.
status: draft
sources:
- id: rhs-marjoram
  title: RHS Advice Team — How to Grow Marjoram; date unspecified
  resource: https://www.rhs.org.uk/herbs/marjoram/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: In the UK route, move hardened plants outdoors in late spring or summer to a warm sunny
      position with freely draining soil.
    applicability:
      conditions: RHS UK marjoram guidance applied to sweet marjoram, Origanum majorana; outdoor-ready
        young plants.
    evidence:
    - source_id: rhs-marjoram
      relation: supports
      locator: Planting, second paragraph
  - id: spacing
    kind: recommendation
    statement: Leave at least 20 cm between marjoram and neighbouring plants.
    applicability:
      conditions: RHS UK marjoram guidance applied to sweet marjoram, Origanum majorana; outdoor-ready
        young plants.
    evidence:
    - source_id: rhs-marjoram
      relation: supports
      locator: Planting, final sentence
    quantity:
      property: minimum_neighbour_spacing
      unit: cm
      value: 20
      basis: Minimum source interval, not a maximum mature spread.
  - id: pot
    kind: recommendation
    statement: For one young plant, use a pot at least 15 cm wide and deep, with peat-free soil-based
      compost and up to 25% grit by volume.
    applicability:
      conditions: RHS UK marjoram guidance applied to sweet marjoram, Origanum majorana; outdoor-ready
        young plants.
    evidence:
    - source_id: rhs-marjoram
      relation: supports
      locator: Planting, first paragraph
    quantity:
      property: minimum_pot_width_and_depth
      unit: cm
      value: 15
      basis: Single young plant; future repotting needs separate assessment.
  relations:
  - predicate: applies_to
    target: /crops/marjoram.md
---

# Plant sweet marjoram

Start with labeled [sweet marjoram](../crops/marjoram.md). Obtain acclimated stock or follow nursery hardening instructions before outdoor placement. Select a container with working drainage holes and access for later movement if winter protection is planned.

<a id="site"></a>
In the UK route, move hardened plants outdoors in late spring or summer to a warm sunny position with freely draining soil.[^rhs-marjoram]

<a id="spacing"></a>
Leave at least 20 cm between marjoram and neighbouring plants.[^rhs-marjoram]

<a id="pot"></a>
For one young plant, use a pot at least 15 cm wide and deep, with peat-free soil-based compost and up to 25% grit by volume.[^rhs-marjoram]

Editorial planting implementation: prepare space for the root ball, remove the nursery pot, set the plant and backfill gently. Retain its existing soil level as a practical transplant convention; the inspected crop passage does not specify planting depth. Record this implementation choice rather than treating it as a crop-tested depth recommendation. Check drainage and continue with [watering and care](tend-sweet-marjoram.md).

The minimum pot dimensions describe a young plant, not a permanent production vessel. The grit fraction is an upper limit, not a required exact recipe. Local frost timing, hardening duration, feed dose and mature-pot sizing remain inputs. [Sources](../sources/marjoram-research.md).


[^rhs-marjoram]: [RHS Advice Team — How to Grow Marjoram; date unspecified](https://www.rhs.org.uk/herbs/marjoram/grow-your-own).
