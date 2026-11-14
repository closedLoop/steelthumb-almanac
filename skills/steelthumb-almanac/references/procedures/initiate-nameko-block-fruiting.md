---
type: Procedure
title: 'Initiate nameko block fruiting: Kinokkusu method'
description: Capped-bag opening and moisture sequence for supplier-confirmed ready nameko blocks.
status: draft
sources:
- id: kinokkusu-block
  title: Kinokkusu — なめこの自然栽培・菌床栽培法(ブロック); revision unspecified
  resource: https://www.kinokkusu.co.jp/saibai/sa-nk-name.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: temperature
    kind: recommendation
    statement: Maintain 7–15°C during fruiting management.
    applicability:
      conditions: Kinokkusu seasonal nameko block method, section 5; suitable colonized capped bags confirmed
        ready by supplier. Not a universal strain or all-year indoor-room recipe.
    evidence:
    - source_id: kinokkusu-block
      relation: supports
      locator: Section 5, 発生と収穫
    quantity:
      property: fruiting_temperature
      unit: degC
      min: 7
      max: 15
      basis: Kinokkusu nameko block fruiting, not incubation or sterilization
  - id: humidity
    kind: recommendation
    statement: Maintain humidity around 90% during fruiting.
    applicability:
      conditions: Kinokkusu seasonal nameko block method, section 5; suitable colonized capped bags confirmed
        ready by supplier. Not a universal strain or all-year indoor-room recipe.
    evidence:
    - source_id: kinokkusu-block
      relation: supports
      locator: Section 5, 発生と収穫
    quantity:
      property: fruiting_relative_humidity
      unit: percent
      value: 90
      basis: Approximate surrounding-air humidity, not substrate water content
  - id: loosen
    kind: recommendation
    statement: Lift the cap and separate the bag from the block to admit oxygen.
    applicability:
      conditions: Kinokkusu seasonal nameko block method, section 5; suitable colonized capped bags confirmed
        ready by supplier. Not a universal strain or all-year indoor-room recipe.
    evidence:
    - source_id: kinokkusu-block
      relation: supports
      locator: Section 5, 発生と収穫
  - id: water-bag
    kind: recommendation
    statement: Water over the bag each evening; the supplier also describes morning-and-evening watering
      as effective.
    applicability:
      conditions: Kinokkusu seasonal nameko block method, section 5; suitable colonized capped bags confirmed
        ready by supplier. Not a universal strain or all-year indoor-room recipe.
    evidence:
    - source_id: kinokkusu-block
      relation: supports
      locator: Section 5, 発生と収穫
    quantity:
      property: baseline_over_bag_watering_frequency
      unit: event/day
      value: 1
      basis: Evening step before bag-top removal; optional twice daily described separately
  - id: open-top
    kind: recommendation
    statement: After confirming pin initiation, remove the upper part of the bag.
    applicability:
      conditions: Kinokkusu seasonal nameko block method, section 5; suitable colonized capped bags confirmed
        ready by supplier. Not a universal strain or all-year indoor-room recipe.
    evidence:
    - source_id: kinokkusu-block
      relation: supports
      locator: Section 5, 発生と収穫
  - id: surface
    kind: recommendation
    statement: Continue watering to prevent the block surface from drying.
    applicability:
      conditions: Kinokkusu seasonal nameko block method, section 5; suitable colonized capped bags confirmed
        ready by supplier. Not a universal strain or all-year indoor-room recipe.
    evidence:
    - source_id: kinokkusu-block
      relation: supports
      locator: Section 5, 発生と収穫
  - id: reduce
    kind: recommendation
    statement: Reduce watering once harvesting begins.
    applicability:
      conditions: Kinokkusu seasonal nameko block method, section 5; suitable colonized capped bags confirmed
        ready by supplier. Not a universal strain or all-year indoor-room recipe.
    evidence:
    - source_id: kinokkusu-block
      relation: supports
      locator: Section 5, 発生と収穫
  - id: heating
    kind: recommendation
    statement: After heating starts, limit direct watering of blocks and maintain room humidity by measures
      such as watering the floor.
    applicability:
      conditions: Kinokkusu seasonal nameko block method, section 5; suitable colonized capped bags confirmed
        ready by supplier. Not a universal strain or all-year indoor-room recipe.
    evidence:
    - source_id: kinokkusu-block
      relation: supports
      locator: Section 5, 発生と収穫
  - id: contamination
    kind: recommendation
    statement: Remove blocks showing contaminant growth promptly to limit spread during watering.
    applicability:
      conditions: Kinokkusu seasonal nameko block method, section 5; suitable colonized capped bags confirmed
        ready by supplier. Not a universal strain or all-year indoor-room recipe.
    evidence:
    - source_id: kinokkusu-block
      relation: supports
      locator: Section 5, 発生と収穫
  relations:
  - predicate: applies_to
    target: ../crops/nameko.md
---

# Initiate nameko block fruiting: Kinokkusu method

## Prerequisites and boundary

Use identified [cultivated nameko](../crops/nameko.md) blocks appropriate for this supplier method. Confirm strain, bag/cap design, colonization and physiological readiness with the producer before opening. The source does not supply an elapsed incubation time or a readiness test here. A freshly inoculated bag is not automatically a fruiting-ready block.

Have temperature/humidity measurements and a growing space suited to controlled watering, drainage and ventilation. The [indoor block system overview](../systems/indoor-mushroom-fruiting-blocks.md) distinguishes purchased colonized material from making substrate and spawn. This task does not set a CO₂ concentration, ventilation rate or light dose. Obtain those inputs from the strain/block producer when sizing a controlled room. The source's floor-watering option presupposes a suitable cultivation facility; it is not an instruction to wet a household floor.

## Set conditions and start fruiting

<a id="temperature"></a>
Maintain 7–15°C during fruiting management.[^kinokkusu-block]

<a id="humidity"></a>
Maintain humidity around 90% during fruiting.[^kinokkusu-block]

<a id="loosen"></a>
Lift the cap and separate the bag from the block to admit oxygen.[^kinokkusu-block]

<a id="water-bag"></a>
Water over the bag each evening; the supplier also describes morning-and-evening watering as effective.[^kinokkusu-block]

<a id="open-top"></a>
After confirming pin initiation, remove the upper part of the bag.[^kinokkusu-block]

Editorial sequence check: retain the bag during the over-bag watering stage; opening its upper portion depends on observed pins, not a guessed number of days. Have the supplier demonstrate the intended cap-lifting/bag-loosening action for the actual package. Do not substitute an X-cut oyster-kit instruction. Log opening date and observed pin date separately.

## Maintain and hand off

<a id="surface"></a>
Continue watering to prevent the block surface from drying.[^kinokkusu-block]

<a id="reduce"></a>
Reduce watering once harvesting begins.[^kinokkusu-block]

<a id="heating"></a>
After heating starts, limit direct watering of blocks and maintain room humidity by measures such as watering the floor.[^kinokkusu-block]

<a id="contamination"></a>
Remove blocks showing contaminant growth promptly to limit spread during watering.[^kinokkusu-block]

Exact water amount and the meaning of “reduce” remain qualitative. Inspect actual surface condition and record applications; ask the producer to resolve persistent drying, standing water or damaged pins before repeating a fixed schedule. For suspect contamination, separate the affected unit from healthy blocks and obtain supplier assessment; this task does not identify contaminants by color or authorize salvaging food from a compromised block.

This task ends with established fruiting and its care record. Block-specific maturity cues, physical detachment, subsequent flush management and food preparation need separate instructions. The [Japanese log harvest guide](../guides/nameko-japanese-log-management.md#harvest-stage) is not proof that its size criterion applies to these blocks. Record harvested mass only from actual picking; the source's yield figure is not a promised outcome.

[Source inspection and production gaps](../sources/nameko-block-research.md).


[^kinokkusu-block]: [Kinokkusu — なめこの自然栽培・菌床栽培法(ブロック); revision unspecified](https://www.kinokkusu.co.jp/saibai/sa-nk-name.html).
