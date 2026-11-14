---
type: Procedure
title: Hand-pollinate Japanese pear with prepared dry pollen
description: A Japanese extension-based application task separating pollen preparation from flower treatment.
status: draft
sources:
- id: saga-pollination
  title: 加藤恵 (Kato), Saga Prefectural Fruit Tree Experiment Station — 人工授粉のポイントを押さえよう！ (Key points of
    artificial pollination); cataloged May 2022
  resource: https://www.pref.saga.lg.jp/kiji00323052/3_23052_242003_up_5r73od6s.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: viability
    kind: recommendation
    statement: Use pollen with a germination rate of at least 40%.
    applicability:
      conditions: Japanese pear dry-pollen application adapted from Saga prefectural guidance; identified
        compatible donor, prepared pollen and accessible receptive flowers.
    evidence:
    - source_id: saga-pollination
      relation: supports
      locator: PDF page 2 — 花粉の取り扱い
    quantity:
      property: minimum_pollen_germination
      unit: '%'
      value: 40
      basis: Measured pollen viability; not fruit-set percentage
  - id: window
    kind: descriptive
    statement: Pear flowers are receptive for roughly four days after opening, with weather-dependent
      variation.
    applicability:
      conditions: Japanese pear dry-pollen application adapted from Saga prefectural guidance; identified
        compatible donor, prepared pollen and accessible receptive flowers.
    evidence:
    - source_id: saga-pollination
      relation: supports
      locator: PDF page 2 — 人工授粉のタイミング
    quantity:
      property: flower_receptive_period
      unit: day
      value: 4
      basis: Approximate from individual flower opening; not a fixed expiry
  - id: conditions
    kind: descriptive
    statement: Saga identifies about 20–25°C as favorable for pollen germination and tube growth.
    applicability:
      conditions: Japanese pear dry-pollen application adapted from Saga prefectural guidance; identified
        compatible donor, prepared pollen and accessible receptive flowers.
    evidence:
    - source_id: saga-pollination
      relation: supports
      locator: PDF page 1 — 人工授粉に最適な気温
    quantity:
      property: favorable_pollination_temperature
      unit: degC
      min: 20
      max: 25
      basis: General process guidance applied to pear; not a whole-season greenhouse setpoint
  - id: passes
    kind: recommendation
    statement: Make several passes according to flower opening.
    applicability:
      conditions: Japanese pear dry-pollen application adapted from Saga prefectural guidance; identified
        compatible donor, prepared pollen and accessible receptive flowers.
    evidence:
    - source_id: saga-pollination
      relation: supports
      locator: PDF page 2 — 人工授粉のタイミング
  - id: apply
    kind: recommendation
    statement: Use a brush or bonten to place dry pollen onto the stigma.
    applicability:
      conditions: Japanese pear dry-pollen application adapted from Saga prefectural guidance; identified
        compatible donor, prepared pollen and accessible receptive flowers.
    evidence:
    - source_id: saga-pollination
      relation: supports
      locator: PDF pages 1 and 3 — introductory method; 粉末授粉の特徴
  - id: dry-tool
    kind: recommendation
    statement: Replace a damp applicator with a dry one.
    applicability:
      conditions: Japanese pear dry-pollen application adapted from Saga prefectural guidance; identified
        compatible donor, prepared pollen and accessible receptive flowers.
    evidence:
    - source_id: saga-pollination
      relation: supports
      locator: PDF page 3 — 粉末授粉の特徴
  - id: rain
    kind: recommendation
    statement: Repeat outdoor pollination if rain occurs within the first 2–3 hours.
    applicability:
      conditions: Japanese pear dry-pollen application adapted from Saga prefectural guidance; identified
        compatible donor, prepared pollen and accessible receptive flowers.
    evidence:
    - source_id: saga-pollination
      relation: supports
      locator: PDF page 2 — 人工授粉のタイミング
    quantity:
      property: rain_reapplication_window
      unit: hour
      min: 2
      max: 3
      basis: Elapsed time after application; source wash-off precaution
  - id: batch
    kind: recommendation
    statement: Prepare only the day’s needed amount of pollen mixed with extender.
    applicability:
      conditions: Japanese pear dry-pollen application adapted from Saga prefectural guidance; identified
        compatible donor, prepared pollen and accessible receptive flowers.
    evidence:
    - source_id: saga-pollination
      relation: supports
      locator: PDF page 3 — 花粉の取り扱い
  relations:
  - predicate: applies_to
    target: ../crops/asian-pear.md
---

# Hand-pollinate Japanese pear with prepared dry pollen

## Scope and prerequisites

Use for labeled [Asian/Japanese pear](../crops/asian-pear.md) flowers with a [documented compatible donor](../guides/japanese-pear-pollen-compatibility.md). Confirm the recipient cultivar, donor, batch, preparation history and intended growing context. Have prepared dry pollen, dry brushes or bonten applicators and a weather record. Bonten is the Japanese term used by the source for a soft pollination applicator.

<a id="viability"></a>
Use pollen with a germination rate of at least 40%.[^saga-pollination]

Obtain germination evidence and preparation instructions from the pollen supplier or a competent local service. The source requires conditioning before evaluating stored pollen; a raw result from unconditioned material is not equivalent. For appropriate stored material, see [Saga cooler conditioning](condition-japanese-pear-pollen.md). Pollen extraction, long-term storage, germination testing and extender dilution remain separate tasks. Resolve those inputs before application, including the actual product's handling plan. Use prepared material rather than inventing a mixing ratio.

## Select a working window

<a id="window"></a>
Pear flowers are receptive for roughly four days after opening, with weather-dependent variation.[^saga-pollination]

<a id="conditions"></a>
Saga identifies about 20–25°C as favorable for pollen germination and tube growth.[^saga-pollination]

<a id="passes"></a>
Make several passes according to flower opening.[^saga-pollination]

Editorial inspection: mark or record newly opening groups of flowers and inspect their stigmas before treatment. If you cannot identify the stigma or the flowers are damaged, obtain a practical demonstration or diagnosis. Use observed opening and weather, not a fixed calendar date transferred between prefectures. The temperature range is process orientation, not a guarantee of fruit set or permission to hold a greenhouse at one setting.

## Apply pollen

<a id="apply"></a>
Use a brush or bonten to place dry pollen onto the stigma.[^saga-pollination]

<a id="dry-tool"></a>
Replace a damp applicator with a dry one.[^saga-pollination]

Work flower by flower on accessible branches. Keep donor identity with the working container and use the selected product's loading instructions. Record which groups were treated so later passes address flowers opening at different times. No number of brush strokes or per-flower pollen mass is established here.

## Revisit and record

<a id="rain"></a>
Repeat outdoor pollination if rain occurs within the first 2–3 hours.[^saga-pollination]

<a id="batch"></a>
Prepare only the day’s needed amount of pollen mixed with extender.[^saga-pollination]

Record treatment time, flower stage, weather, donor batch and any repeat after rain. Inspect later fruit set separately from the act of application. Compare untreated or differently treated groups only where an actual planned comparison exists; do not label a successful set as proof of this method without evidence. Investigate failed set using donor identity, viability, flower damage and weather before attributing it solely to technique.

[Source audit](../sources/japanese-pear-hand-pollination-research.md). Liquid pollination, commercial sprayers and bee management are different routes. Local product preparation remains an input; this is a scoped application procedure, not a complete pollen-production protocol.


[^saga-pollination]: [加藤恵 (Kato), Saga Prefectural Fruit Tree Experiment Station — 人工授粉のポイントを押さえよう！ (Key points of artificial pollination); cataloged May 2022](https://www.pref.saga.lg.jp/kiji00323052/3_23052_242003_up_5r73od6s.pdf).

For interpreting a pollen test, see the [Tottori assay reference](../methods/assess-japanese-pear-pollen-germination.md); do not assume its result is calibrated to this task’s threshold.
