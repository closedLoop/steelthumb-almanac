---
type: Procedure
title: Harvest zucchini
description: Outdoor zucchini for immature fruit; Astia is the compact container example, provisionally
  adapted to fabric.
status: draft
sources:
- id: astia-packet
  title: Astia container zucchini — Renee’s Garden
  resource: https://www.reneesgarden.com/products/squash-zucchini-container-astia
- id: umd-zucchini
  title: Growing summer squash (zucchini) in a home garden — Maryland Extension
  resource: https://www.extension.umd.edu/resource/growing-summer-squash-zucchini-home-garden
- id: illinois-summer-squash
  title: Summer squash — Illinois Extension
  resource: https://extension.illinois.edu/gardening/summer-squash
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/zucchini.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: readiness
    kind: recommendation
    statement: Pick Astia at about 5 inches long and harvest frequently.
    applicability:
      conditions: Renee’s Garden Astia container zucchini.
    evidence:
    - source_id: astia-packet
      relation: supports
      locator: Harvest and Use
    quantity:
      property: fruit_length_at_harvest
      unit: in
      value: 5
      basis: Approximate Astia picking length.
  - id: overmature
    kind: recommendation
    statement: Check fruit daily once bearing; a rind too hard to mark with a thumbnail indicates overmaturity.
      Remove old fruits.
    applicability:
      conditions: Maryland summer-squash guidance; pollination-dependent route unless cultivar evidence
        establishes otherwise.
    evidence:
    - source_id: umd-zucchini
      relation: supports
      locator: Harvesting
  - id: cutting
    kind: recommendation
    statement: Cut squash from the plant with a sharp knife or pruning shears; handle the tender fruit
      carefully. Gloves can protect hands from prickly stems.
    applicability:
      conditions: Summer squash harvested as immature fruit.
    evidence:
    - source_id: illinois-summer-squash
      relation: supports
      locator: Harvesting Summer Squash; Selection & Storage
---

# Harvest zucchini

Recognize readiness and collect the intended edible part.

Scope: Outdoor zucchini for immature fruit; Astia is the compact container example, provisionally adapted to fabric.

## Steps and supported decisions

<a id="readiness"></a>
Pick Astia at about 5 inches long and harvest frequently.[^astia-packet]

<a id="overmature"></a>
Check fruit daily once bearing; a rind too hard to mark with a thumbnail indicates overmaturity. Remove old fruits.[^umd-zucchini]

<a id="cutting"></a>
Cut squash from the plant with a sharp knife or pruning shears; handle the tender fruit carefully. Gloves can protect hands from prickly stems.[^illinois-summer-squash]

## Follow-up and limits

The checking sequence below is an editorial application of the cited guidance; proposed observations are not field results.

Observe picking length and rind tenderness, recording oversized fruit separately.

[Crop card and unresolved decisions](../crops/zucchini.md) · [Growing system](../systems/outdoor-grow-bags.md). [Shared evidence limits and source notes](../sources/next-crops-research.md).

[^astia-packet]: [Astia container zucchini — Renee’s Garden](https://www.reneesgarden.com/products/squash-zucchini-container-astia).
[^umd-zucchini]: [Growing summer squash (zucchini) in a home garden — Maryland Extension](https://www.extension.umd.edu/resource/growing-summer-squash-zucchini-home-garden).
[^illinois-summer-squash]: [Summer squash — Illinois Extension](https://extension.illinois.edu/gardening/summer-squash).
