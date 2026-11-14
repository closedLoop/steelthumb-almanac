---
type: Cultivar
title: Raspberry Shortcake (NR7)
description: Named compact raspberry with supplier-specific container and cane-retention guidance.
status: draft
sources:
- id: bb-shortcake
  title: Bushel and Berry — Raspberry Shortcake
  resource: https://www.bushelandberry.com/raspberry-shortcake
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Raspberry Shortcake is the marketed name for cultivar NR7.
    applicability:
      conditions: Supplier guidance for Raspberry Shortcake (NR7); not all compact raspberries or independently
        tested climate performance.
    evidence:
    - source_id: bb-shortcake
      relation: supports
      locator: Raspberry Shortcake — designation line
  - id: habit
    kind: descriptive
    statement: The supplier describes a thornless, mounded plant 2–3 ft tall, suitable for patio pots
      without staking.
    applicability:
      conditions: Supplier guidance for Raspberry Shortcake (NR7); not all compact raspberries or independently
        tested climate performance.
    evidence:
    - source_id: bb-shortcake
      relation: supports
      locator: Description; Size
    quantity:
      property: plant_height
      unit: ft
      min: 2
      max: 3
      basis: Supplier mature size description; not guaranteed height in every environment.
  - id: season
    kind: descriptive
    statement: The supplier lists summer as the fruiting season.
    applicability:
      conditions: Supplier guidance for Raspberry Shortcake (NR7); not all compact raspberries or independently
        tested climate performance.
    evidence:
    - source_id: bb-shortcake
      relation: supports
      locator: Fruit Season
  relations:
  - predicate: cultivar_of
    target: /crops/raspberry.md
---

# Raspberry Shortcake (NR7)

<a id="identity"></a>
Raspberry Shortcake is the marketed name for cultivar NR7.[^bb-shortcake]

<a id="habit"></a>
The supplier describes a thornless, mounded plant 2–3 ft tall, suitable for patio pots without staking.[^bb-shortcake]

<a id="season"></a>
The supplier lists summer as the fruiting season.[^bb-shortcake]

This selection belongs to the [raspberry crop](../crops/raspberry.md). Confirm NR7 on the purchased label; a generic dwarf raspberry is not necessarily this cultivar. Supplier descriptions establish intended use, not comparative yield or independent performance.

## Decisions

| Decision | Supported destination |
| --- | --- |
| Container size and medium | [Supplier pot route](../guides/raspberry-shortcake-container-care.md#container) |
| Cane retention | [Spring live/dead distinction](../guides/raspberry-shortcake-container-care.md#canes) |
| Cold-container planning | [Winter shelter and moisture](../guides/raspberry-shortcake-container-care.md#winter) |
| Picking | [General raspberry harvest](../procedures/harvest-raspberries.md), editorial crop-level transfer |

The general [RHS container planting task](../procedures/plant-compact-raspberry-container.md) uses a different medium and support approach. Its staking instruction does not override this named supplier description. Do not assume this selection belongs in the autumn-only cut-all-canes branch of the general pruning procedure.

The supplier lists zones and chill hours but does not explain the chilling model or provide a container-root temperature limit. Those figures have not been converted into a worldwide suitability map. Named trials, local harvest timing, pollination performance, repotting and controlled-environment production remain research gaps. [Source record](../sources/raspberry-shortcake-research.md).


[^bb-shortcake]: [Bushel and Berry — Raspberry Shortcake](https://www.bushelandberry.com/raspberry-shortcake).
