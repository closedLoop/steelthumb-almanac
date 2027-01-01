---
type: Procedure
title: Form raised nursery beds for finger millet
description: TNAU nursery-bed geometry and inlet arrangement, separate from fertility and sowing.
status: draft
sources:
- id: tnau-finger
  title: TNAU Agritech — Crop Production, Ragi; publication date unspecified
  resource: https://agritech.tnau.ac.in/agriculture/millets_ragi.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose a nursery site near water where water does not stagnate.
    applicability:
      conditions: Tamil Nadu irrigated finger-millet soil nursery.
    evidence:
    - source_id: tnau-finger
      relation: supports
      locator: I.1 Preparation of land
  - id: layout
    kind: recommendation
    statement: Lay out six 3 m × 1.5 m plots per unit, with 30 cm irrigation spaces between plots.
    applicability:
      conditions: Tamil Nadu irrigated finger-millet soil nursery.
    evidence:
    - source_id: tnau-finger
      relation: supports
      locator: I.2 Forming raised bed
  - id: channels
    kind: recommendation
    statement: Excavate surrounding and intervening channels 15 cm deep; spread the excavated soil onto
      the beds and level it.
    applicability:
      conditions: Tamil Nadu irrigated finger-millet soil nursery.
    evidence:
    - source_id: tnau-finger
      relation: supports
      locator: I.2 Forming raised bed
  - id: inlet
    kind: recommendation
    statement: Provide one water inlet per nursery unit.
    applicability:
      conditions: Tamil Nadu irrigated finger-millet soil nursery.
    evidence:
    - source_id: tnau-finger
      relation: supports
      locator: I.5 Water management
  relations:
  - predicate: applies_to
    target: /crops/finger-millet.md
---

# Form raised nursery beds for finger millet

This task prepares the physical bed-and-channel arrangement for [finger millet](../crops/finger-millet.md). It begins with a suitable site and worked soil, and ends with marked, formed beds connected to a controllable inlet. It does not prescribe nursery fertilizer products or seed treatments.

## Before forming beds

Resolve local soil preparation, fertility and water supply before construction. Have a measuring tape, marking line, digging tool and a way to stop inflow. Confirm where water can leave the site; this reference does not provide a drainage-engineering design or demonstrate suitability on a flood-prone plot.

## Form the unit

<a id="site"></a>

1. Choose a nursery site near water where water does not stagnate.[^tnau-finger]

<a id="layout"></a>

2. Lay out six 3 m × 1.5 m plots per unit, with 30 cm irrigation spaces between plots.[^tnau-finger]

<a id="channels"></a>

3. Excavate surrounding and intervening channels 15 cm deep; spread the excavated soil onto the beds and level it.[^tnau-finger]

<a id="inlet"></a>

4. Provide one water inlet per nursery unit.[^tnau-finger]

The excavation depth is not a finished bed-height specification. Do not add a second unsupported height requirement or infer one from the source photograph. Record bed dimensions and the full nursery footprint separately; these are different measurements when channels occupy space.

## Check before sowing

Editorial implementation: measure the completed plots and gaps, check that channels connect to the inlet, and inspect for unintended low spots or blocked flow. Correct obvious discontinuities before sowing. If the site retains standing water or cannot be supplied evenly, resolve the layout or drainage locally before using it as a nursery. Retain a sketch and measurements for later comparison with emergence patterns.

Continue with [nursery sowing and initial watering](sow-finger-millet-tnau-nursery.md), once its fertility, material and seed-treatment prerequisites are satisfied. That task owns the wetting endpoint and rates; the [transplant task](transplant-finger-millet-tnau.md) owns seedling selection and field placement. Household layout adaptations, complete nutrient preparation, ongoing water delivery and disease management remain open.

[^tnau-finger]: [TNAU Agritech — Crop Production, Ragi](https://agritech.tnau.ac.in/agriculture/millets_ragi.html), I. Preparation of nursery, sections 1, 2 and 5; publication date unspecified.
