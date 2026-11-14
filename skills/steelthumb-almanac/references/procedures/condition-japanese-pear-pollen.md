---
type: Procedure
title: Condition stored Japanese pear pollen in a cooler
description: Saga humid-conditioning setup with explicit viability and temperature limitations.
status: draft
sources:
- id: saga-pollination
  title: 加藤恵 (Kato), Saga Prefectural Fruit Tree Experiment Station — 人工授粉のポイントを押さえよう！; cataloged May
    2022
  resource: https://www.pref.saga.lg.jp/kiji00323052/3_23052_242003_up_5r73od6s.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: portion
    kind: recommendation
    statement: Divide pollen removed from cold storage into small portions in newspaper.
    applicability:
      conditions: Saga cooler-conditioning method for refrigerated/frozen Japanese pear pollen before
        testing or dry application; not long-term storage or liquid formulation.
    evidence:
    - source_id: saga-pollination
      relation: supports
      locator: PDF page 3 — 順化処理 step 1; photograph 5
  - id: cooler
    kind: recommendation
    statement: Put a cold pack wrapped in a wetted, wrung-out towel inside a cooler.
    applicability:
      conditions: Saga cooler-conditioning method for refrigerated/frozen Japanese pear pollen before
        testing or dry application; not long-term storage or liquid formulation.
    evidence:
    - source_id: saga-pollination
      relation: supports
      locator: PDF page 3 — 順化処理 step 2; photograph 6
  - id: plate
    kind: recommendation
    statement: Place the portioned pollen on a small plate inside the cooler.
    applicability:
      conditions: Saga cooler-conditioning method for refrigerated/frozen Japanese pear pollen before
        testing or dry application; not long-term storage or liquid formulation.
    evidence:
    - source_id: saga-pollination
      relation: supports
      locator: PDF page 3 — 順化処理 step 3; photograph 7
  - id: duration
    kind: recommendation
    statement: Allow pear pollen to take up moisture in the cooler for 6–24 hours.
    applicability:
      conditions: Saga cooler-conditioning method for refrigerated/frozen Japanese pear pollen before
        testing or dry application; not long-term storage or liquid formulation.
    evidence:
    - source_id: saga-pollination
      relation: supports
      locator: PDF page 3 — 順化処理 step 4
    quantity:
      property: pollen_conditioning_duration
      unit: hour
      min: 6
      max: 24
      basis: Saga cooler method for pear; not plum timing or pollen storage life
  - id: overrun
    kind: descriptive
    statement: Excessively long conditioning can reduce germination.
    applicability:
      conditions: Saga cooler-conditioning method for refrigerated/frozen Japanese pear pollen before
        testing or dry application; not long-term storage or liquid formulation.
    evidence:
    - source_id: saga-pollination
      relation: supports
      locator: PDF page 3 — sentence after step 4
  relations:
  - predicate: applies_to
    target: ../crops/asian-pear.md
---

# Condition stored Japanese pear pollen in a cooler

## Prerequisites

This task covers stored pollen for identified [Asian/Japanese pear](../crops/asian-pear.md).

Confirm [donor and recipient compatibility](../guides/japanese-pear-pollen-compatibility.md) and label the stored batch, cultivar and storage history. Obtain supplier guidance on whether this method fits the supplied pollen. Have newspaper, a cooler, a cold pack, a towel, a small plate and a timer. Plan the subsequent germination assessment or [dry application](hand-pollinate-japanese-pear.md) before starting; conditioning is not proof of viability.

The source provides a physical setup and a duration range, but not a numerical chamber temperature, humidity target or rule for choosing a particular endpoint within that range. If the supplier's specified preparation differs, resolve that difference before treating the batch. Do not splice NARO's separate room-temperature or controlled-humidity schedules into this method.

## Set up and time the treatment

<a id="portion"></a>
Divide pollen removed from cold storage into small portions in newspaper.[^saga-pollination]

<a id="cooler"></a>
Put a cold pack wrapped in a wetted, wrung-out towel inside a cooler.[^saga-pollination]

<a id="plate"></a>
Place the portioned pollen on a small plate inside the cooler.[^saga-pollination]

<a id="duration"></a>
Allow pear pollen to take up moisture in the cooler for 6–24 hours.[^saga-pollination]

<a id="overrun"></a>
Excessively long conditioning can reduce germination.[^saga-pollination]

Editorial handling check: keep the labeled pollen on its paper/plate arrangement, separate from liquid water. This is moisture uptake from the chamber, not a pollen-water slurry. Record start time and planned removal time, then remove the batch at the selected endpoint within the source range. Record actual duration and any visible wetting or clumping rather than assuming treatment succeeded.

## Assess and hand off

Keep conditioning history with any germination result. The [application task's viability requirement](hand-pollinate-japanese-pear.md#viability) still applies. Use a supplier or competent service for a suitable germination assessment; A [separate Tottori assay reference](../methods/assess-japanese-pear-pollen-germination.md) now documents incubation and counting; medium preparation and comparability still need laboratory/supplier resolution. An untested conditioned batch is not automatically suitable for dilution or application.

If results are poor, review storage history, treatment duration, donor identity and test conditions before deciding whether to replace pollen. Do not repeatedly extend treatment to rescue a low result. Extender mixing, collection and long-term storage remain separate tasks.

[Inspected source and photographs](../sources/japanese-pear-hand-pollination-research.md). No field outcome, recovery percentage or guaranteed fruit set claimed.


[^saga-pollination]: [加藤恵 (Kato), Saga Prefectural Fruit Tree Experiment Station — 人工授粉のポイントを押さえよう！; cataloged May 2022](https://www.pref.saga.lg.jp/kiji00323052/3_23052_242003_up_5r73od6s.pdf).
