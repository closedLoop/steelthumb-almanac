---
type: Procedure
title: Prepare swamp wirilda seed using TreeProject guidance
description: Species-specific soak ending with a readiness check before separately
  planned sowing.
status: draft
sources:
- id: treeproject-provincialis
  title: TreeProject — Acacia provincialis, Wirilda (previously known as Acacia retinodes
    var. retinodes)
  resource: https://treeproject.org.au/seedlings/wirilda-previously-known-as-a-retinodes-retinodes/
- id: treeproject-sowing
  title: 'TreeProject — Grower Manual: Sowing seed'
  resource: https://treeproject.org.au/grower-manual/sowing-seed/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: duration
    kind: descriptive
    statement: TreeProject’s provincialis page specifies a boiled-water soak lasting
      12–15 hours.
    applicability:
      conditions: Species-specific duration, distinct from the general manual’s 18–24
        hours.
    evidence:
    - source_id: treeproject-provincialis
      relation: supports
      locator: 'Sowing: Seed Pre-Treatment'
  - id: method
    kind: descriptive
    statement: TreeProject’s manual covers seed in a nonporous container with boiled
      water and uses swelling as the endpoint for selecting seed to sow.
    applicability:
      conditions: General method mechanics paired explicitly with the species-specific
        duration; no claim that floating or unswollen seed is necessarily nonviable.
    evidence:
    - source_id: treeproject-sowing
      relation: supports
      locator: 'Seed pre-treatment: Hot water treatment'
---

# Prepare swamp wirilda seed using TreeProject guidance

## Scope and prerequisites

Use documented *Acacia provincialis* propagation seed. Complete the [identity check](check-retinodes-stock-identity.md) first. Arrange a sowing medium, containers, depth, moisture and follow-up plan with the nursery before soaking. Have a labelled heat-resistant nonporous container and a way to handle hot water safely.

## Method

<a id="method"></a>Place seed in the container and cover it with boiled water, following TreeProject's general method.[^treeproject-sowing] This describes a soak, not keeping seed continuously boiling.

<a id="duration"></a>Use the provincialis page's 12–15-hour duration.[^treeproject-provincialis] The general manual gives 18–24 hours; this task explicitly chooses the species-specific instruction rather than combining the intervals.

Check for swelling and transfer swollen seed to the already arranged sowing plan.[^treeproject-sowing] Keep uncertain or unswollen material labelled separately and ask the nursery about assessment or retreatment. Do not infer viability from floating or lack of swelling alone.

## Endpoint and follow-up

Record lot, treatment dates, duration and observed swelling. This preparation task ends at the readiness check; actual germination must be observed later. Keep propagation material separate from food lots. If the planned nursery method is unavailable, resolve it before beginning the soak. For a later failure, use the [investigation route](../guides/swamp-wirilda-growing.md#investigate).

[Crop hub](../crops/swamp-wirilda.md) · [source reconciliation](../sources/swamp-wirilda-research.md).

[^treeproject-provincialis]: [TreeProject — Acacia provincialis, Wirilda (previously known as Acacia retinodes var. retinodes)](https://treeproject.org.au/seedlings/wirilda-previously-known-as-a-retinodes-retinodes/).

[^treeproject-sowing]: [TreeProject — Grower Manual: Sowing seed](https://treeproject.org.au/grower-manual/sowing-seed/).
