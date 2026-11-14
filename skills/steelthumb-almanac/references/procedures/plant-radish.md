---
type: Procedure
title: Plant radish
description: Short-rooted salad radishes for fresh roots; UK ground/container route with Minnesota alternatives.
  Long daikon and winter types need separate settings.
status: draft
sources:
- id: rhs-radish
  title: How to grow radishes — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/radishes/grow-your-own
- id: umn-radish
  title: Growing radishes in home gardens — University of Minnesota Extension
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-radishes
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/radish.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: season-site
    kind: recommendation
    statement: Direct sow in sun during mild spring or late-summer conditions; use light shade in hot
      weather.
    applicability:
      conditions: RHS UK guidance for short-rooted salad radishes.
    evidence:
    - source_id: rhs-radish
      relation: supports
      locator: Preparing The Ground; Sowing
  - id: depth
    kind: recommendation
    statement: Sow salad-radish seed 1 cm deep.
    applicability:
      conditions: RHS UK guidance for short-rooted salad radishes.
    evidence:
    - source_id: rhs-radish
      relation: supports
      locator: Sowing
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
  - id: spacing
    kind: recommendation
    statement: Space seeds 2.5–5 cm apart in rows 15 cm apart; remove crowded seedlings.
    applicability:
      conditions: RHS UK guidance for short-rooted salad radishes.
    evidence:
    - source_id: rhs-radish
      relation: supports
      locator: Sowing; Thinning seedlings
  - id: container
    kind: recommendation
    statement: For short-rooted salad types, RHS specifies containers at least 30 cm wide and deep with
      peat-free multipurpose potting compost.
    applicability:
      conditions: RHS UK guidance for short-rooted salad radishes.
    evidence:
    - source_id: rhs-radish
      relation: supports
      locator: Sowing
  - id: emergence
    kind: recommendation
    statement: RHS gives 7–10 days for germination, without a specified temperature.
    applicability:
      conditions: RHS UK guidance for short-rooted salad radishes.
    evidence:
    - source_id: rhs-radish
      relation: supports
      locator: Sowing
    quantity:
      property: germination_time
      unit: d
      min: 7
      max: 10
      basis: From sowing; source does not specify temperature.
  - id: minnesota-alternative
    kind: recommendation
    statement: Minnesota instead sows small varieties ¼–½ inch deep and thins to about 2 inches apart.
    applicability:
      conditions: Minnesota garden-radish guidance.
    evidence:
    - source_id: umn-radish
      relation: supports
      locator: Direct seeding and thinning
---

# Plant radish

Establish the selected crop in the stated ground or container route.

Scope: Short-rooted salad radishes for fresh roots; UK ground/container route with Minnesota alternatives. Long daikon and winter types need separate settings.

## Before starting

Choose a packet explicitly sold as a short-rooted salad radish; have a prepared bed or measured container, suitable potting medium, and water available. Use the [outdoor grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and recording dimensions. Pot-to-fabric transfer is an editorial adaptation, not a tested bag result.

## Steps and supported decisions

<a id="season-site"></a>
Direct sow in sun during mild spring or late-summer conditions; use light shade in hot weather.[^rhs-radish]

<a id="depth"></a>
Sow salad-radish seed 1 cm deep.[^rhs-radish]

<a id="spacing"></a>
Space seeds 2.5–5 cm apart in rows 15 cm apart; remove crowded seedlings.[^rhs-radish]

<a id="container"></a>
For short-rooted salad types, RHS specifies containers at least 30 cm wide and deep with peat-free multipurpose potting compost.[^rhs-radish]

<a id="emergence"></a>
RHS gives 7–10 days for germination, without a specified temperature.[^rhs-radish]

<a id="minnesota-alternative"></a>
Minnesota instead sows small varieties ¼–½ inch deep and thins to about 2 inches apart.[^umn-radish]

## Follow-up and limits

The checking sequence below is an editorial application of the cited guidance; proposed observations are not field results.

After emergence or transplant establishment, check spacing and moisture and continue with [care](care-for-radish.md).

[Crop card and unresolved decisions](../crops/radish.md) · [Growing system](../systems/outdoor-grow-bags.md). [Shared evidence limits and source notes](../sources/next-crops-research.md).

[^rhs-radish]: [How to grow radishes — RHS Advice Team](https://www.rhs.org.uk/vegetables/radishes/grow-your-own).
[^umn-radish]: [Growing radishes in home gardens — University of Minnesota Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-radishes).
