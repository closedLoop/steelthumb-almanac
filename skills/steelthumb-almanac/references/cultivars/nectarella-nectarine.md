---
type: Cultivar
title: Nectarella nectarine
description: Named compact nectarine with UK advisory context and explicit nursery-input gaps.
status: draft
sources:
- id: rhs-nectarella
  title: RHS — Prunus persica var. nectarina Nectarella cultivar profile
  resource: https://www.rhs.org.uk/plants/69405/prunus-persica-var-nectarina-nectarella-(f)/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: habit
    kind: descriptive
    statement: RHS describes Nectarella as a dwarf, slow-growing, self-fertile nectarine.
    applicability:
      conditions: Named RHS UK cultivar description; not an independent compatibility experiment.
    evidence:
    - source_id: rhs-nectarella
      relation: supports
      locator: Description
  - id: size
    kind: descriptive
    statement: RHS lists ultimate height and spread of 1.5–2.5 m for Nectarella.
    applicability:
      conditions: RHS profile; not a guarantee for every rootstock or container.
    evidence:
    - source_id: rhs-nectarella
      relation: supports
      locator: Size
    quantity:
      property: ultimate_height
      unit: m
      min: 1.5
      max: 2.5
      basis: Profile height and spread share this range; height is principal quantity.
  relations:
  - predicate: cultivar_of
    target: /crops/nectarine.md
---

# Nectarella nectarine

<a id="habit"></a>
RHS describes Nectarella as a dwarf, slow-growing, self-fertile nectarine.[^rhs-nectarella]

<a id="size"></a>
RHS lists ultimate height and spread of 1.5–2.5 m for Nectarella.[^rhs-nectarella]

A [nectarine](../crops/nectarine.md) selection. RHS records the formal name status as unresolved; retain the nursery label rather than treating this page as proof of registration.[^rhs-nectarella] Ask the nursery to identify the rootstock and actual supplied tree size. Ultimate dimensions are not a first-fruiting interval or the guaranteed footprint of a potted tree.

Use [UK container-care guidance](../guides/nectarine-container-care-uk.md) and [hand pollination](../procedures/hand-pollinate-nectarines-uk.md). Self-fertility does not demonstrate successful pollen transfer, protection from frost or subsequent fruit retention. For absent fruit, use the [care investigation](../guides/nectarine-care-and-fruit-problems.md).

Rootstock-specific pot placement, winter root protection, local chilling/bloom dates and independent performance remain unestablished. The RHS hardiness rating is not adopted as a pot-root or blossom injury threshold. [Source review](../sources/nectarine-container-research.md).


[^rhs-nectarella]: [RHS — Prunus persica var. nectarina Nectarella cultivar profile](https://www.rhs.org.uk/plants/69405/prunus-persica-var-nectarina-nectarella-(f)/details).
