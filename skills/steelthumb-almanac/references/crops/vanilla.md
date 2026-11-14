---
type: Crop
title: Vanilla planifolia
description: Vanilla vine establishment, hand pollination and green-pod collection.
status: draft
sources:
- id: uf-vanilla
  title: Wu, Moon, Chambers and Crane — Vanilla Growing in South Florida, HS1348
  resource: https://ask.ifas.ufl.edu/publication/HS1348
- id: uf-garden
  title: UF/IFAS Gardening Solutions — Vanilla
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/vanilla/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Vanilla planifolia is the principal commercial vanilla orchid.
    applicability:
      conditions: This profile covers authenticated V. planifolia.
    evidence:
    - source_id: uf-vanilla
      relation: supports
      locator: Scientific name; History
  - id: fruit
    kind: descriptive
    statement: Vanilla beans are the orchid’s seed capsules.
    applicability:
      conditions: Botanical fruit, not a legume.
    evidence:
    - source_id: uf-garden
      relation: supports
      locator: The Vanilla Orchid
  - id: flower-window
    kind: recommendation
    statement: Each Vanilla planifolia flower lasts only one day.
    applicability:
      conditions: Flower availability, not total flowering season.
    evidence:
    - source_id: uf-garden
      relation: supports
      locator: Vanilla in Your Home Garden
    quantity:
      property: individual_flower_duration
      unit: day
      value: 1
      basis: Individual V. planifolia flower.
---

# Vanilla planifolia

<a id="identity"></a>
Vanilla planifolia is the principal commercial vanilla orchid.[^uf-vanilla]

<a id="fruit"></a>
Vanilla beans are the orchid’s seed capsules.[^uf-garden]

<a id="flower-window"></a>
Each Vanilla planifolia flower lasts only one day.[^uf-garden]

Buy identified nursery stock and retain its propagation history. Other Vanilla species and hybrids require their own evidence; aromatic foliage or an orchid label alone does not establish the intended food crop. This first route follows South Florida growing guidance, with a separately attributed Indian harvest method.

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | [Cutting with at least two nodes](../procedures/establish-and-train-vanilla.md#nodes) |
| Placement | [Heal cut ends, then cover one node](../procedures/establish-and-train-vanilla.md#placement) |
| Light / support | [Bright mottled shade, airflow and support](../procedures/establish-and-train-vanilla.md#site) |
| Train | [Loop the vine](../procedures/establish-and-train-vanilla.md#loop) to keep flowers accessible |
| Pollinate | [Morning hand pollination](../procedures/hand-pollinate-vanilla.md), using identified flower structures |
| Check fruit set | [Retention and pod enlargement](../procedures/hand-pollinate-vanilla.md#follow-up) |
| Harvest | [Yellow distal tip and knife collection](../procedures/harvest-vanilla-pods.md) |
| Processing | Green-pod collection does not produce cured vanilla; validated curing remains open |

[Source decisions](../sources/vanilla-research.md). First flowering depends on planting material and environment; no single planting-to-spice clock is offered. Pot geometry, cold-climate greenhouse conditions, quantitative feeding and irrigation, hydroponics, aquaponics and aeroponics remain unassessed. Madagascar, Mexico, Uganda, Réunion, Indonesia and other production regions need direct regional research.


[^uf-vanilla]: [Wu, Moon, Chambers and Crane — Vanilla Growing in South Florida, HS1348](https://ask.ifas.ufl.edu/publication/HS1348).
[^uf-garden]: [UF/IFAS Gardening Solutions — Vanilla](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/vanilla/).
