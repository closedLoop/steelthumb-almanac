---
type: MeasurementMethod
title: Assess Japanese pear pollen germination
description: Tottori project assay conditions and scoring, with laboratory preparation inputs still required.
status: draft
sources:
- id: tottori-pollen2022
  title: Takahiro Takemura, Tottori University — 輸入花粉に依存しない国産花粉の安定供給マニュアル, 18 April 2022
  resource: https://muses.muses.tottori-u.ac.jp/faculty/y-takemura/manual.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: conditioning-setup
    kind: descriptive
    statement: The assay wraps pollen in paper and places it with a cold pack wrapped in a damp, firmly
      wrung towel in a foam box.
    applicability:
      conditions: Tottori-led 2019–2021 project assay, manual printed page 30; Japanese pear application,
        not a universal pollen test or direct fruit-set estimate.
    evidence:
    - source_id: tottori-pollen2022
      relation: supports
      locator: Printed page 30 (PDF page 18), conditioning steps and photograph 1
  - id: conditioning-temperature
    kind: descriptive
    statement: Its refrigerated conditioning range is 4–8°C.
    applicability:
      conditions: Tottori-led 2019–2021 project assay, manual printed page 30; Japanese pear application,
        not a universal pollen test or direct fruit-set estimate.
    evidence:
    - source_id: tottori-pollen2022
      relation: supports
      locator: Printed page 30 (PDF page 18), conditioning temperature
    quantity:
      property: conditioning_temperature
      unit: degC
      min: 4
      max: 8
      basis: Tottori assay preparation, not incubation
  - id: conditioning-duration
    kind: descriptive
    statement: Its conditioning interval is 4–24 hours.
    applicability:
      conditions: Tottori-led 2019–2021 project assay, manual printed page 30; Japanese pear application,
        not a universal pollen test or direct fruit-set estimate.
    evidence:
    - source_id: tottori-pollen2022
      relation: supports
      locator: Printed page 30 (PDF page 18), conditioning time
    quantity:
      property: conditioning_duration
      unit: hour
      min: 4
      max: 24
      basis: Tottori assay preparation
  - id: medium
    kind: descriptive
    statement: The reported medium contains 10% sucrose and 1% agarose (parenthetically called agar);
      percentage bases are unspecified.
    applicability:
      conditions: Tottori-led 2019–2021 project assay, manual printed page 30; Japanese pear application,
        not a universal pollen test or direct fruit-set estimate.
    evidence:
    - source_id: tottori-pollen2022
      relation: supports
      locator: Printed page 30 (PDF page 18), culture method 1
    quantity:
      property: reported_sucrose_concentration
      unit: percent
      value: 10
      basis: Reported medium percentage; mass/volume basis unspecified; not a preparation recipe
  - id: temperature
    kind: descriptive
    statement: Incubation is at 20°C.
    applicability:
      conditions: Tottori-led 2019–2021 project assay, manual printed page 30; Japanese pear application,
        not a universal pollen test or direct fruit-set estimate.
    evidence:
    - source_id: tottori-pollen2022
      relation: supports
      locator: Printed page 30 (PDF page 18), culture method 2
    quantity:
      property: incubation_temperature
      unit: degC
      value: 20
      basis: Assay medium incubation
  - id: duration
    kind: descriptive
    statement: Observation follows three hours of incubation.
    applicability:
      conditions: Tottori-led 2019–2021 project assay, manual printed page 30; Japanese pear application,
        not a universal pollen test or direct fruit-set estimate.
    evidence:
    - source_id: tottori-pollen2022
      relation: supports
      locator: Printed page 30 (PDF page 18), culture method 3
    quantity:
      property: incubation_duration
      unit: hour
      value: 3
      basis: Time from culture start to observation
  - id: replicates
    kind: descriptive
    statement: The assay uses six observation replicates, each containing about 50 grains, without cotton-blue
      staining.
    applicability:
      conditions: Tottori-led 2019–2021 project assay, manual printed page 30; Japanese pear application,
        not a universal pollen test or direct fruit-set estimate.
    evidence:
    - source_id: tottori-pollen2022
      relation: supports
      locator: Printed page 30 (PDF page 18), observation methods 1–2
    quantity:
      property: observation_replicates
      unit: replicate
      value: 6
      basis: About 50 grains per replicate; not six independent pollen batches
  - id: definition
    kind: descriptive
    statement: A grain counts as germinated when its pollen tube is at least as long as the grain diameter.
    applicability:
      conditions: Tottori-led 2019–2021 project assay, manual printed page 30; Japanese pear application,
        not a universal pollen test or direct fruit-set estimate.
    evidence:
    - source_id: tottori-pollen2022
      relation: supports
      locator: Printed page 30 (PDF page 18), criterion and photograph 2
  - id: calculation
    kind: descriptive
    statement: Germination percentage is 100 times germinated grains divided by the sum of germinated
      and ungerminated grains.
    applicability:
      conditions: Tottori-led 2019–2021 project assay, manual printed page 30; Japanese pear application,
        not a universal pollen test or direct fruit-set estimate.
    evidence:
    - source_id: tottori-pollen2022
      relation: supports
      locator: Printed page 30 (PDF page 18), equation
---

# Assess Japanese pear pollen germination

## What the result means

This reference describes a documented assay for [Japanese pear pollen](../crops/asian-pear.md). It measures the fraction meeting an in-vitro growth criterion under the recorded conditions. Keep it separate from genetic compatibility, pollen purity, and orchard fruit set. It is not a complete laboratory preparation SOP.

Before testing, obtain a laboratory or supplier protocol resolving the medium's concentration basis, exact gelling reagent, preparation and dispensing, pollen loading, microscope setup and selection of observation areas. The source does not settle those inputs. Do not convert unspecified percentages into weighed quantities by assumption. A competent pollen-testing service is the practical alternative when these inputs or equipment are unavailable.

## Documented assay

<a id="conditioning-setup"></a>
The assay wraps pollen in paper and places it with a cold pack wrapped in a damp, firmly wrung towel in a foam box.[^tottori-pollen2022]

<a id="conditioning-temperature"></a>
Its refrigerated conditioning range is 4–8°C.[^tottori-pollen2022]

<a id="conditioning-duration"></a>
Its conditioning interval is 4–24 hours.[^tottori-pollen2022]

<a id="medium"></a>
The reported medium contains 10% sucrose and 1% agarose (parenthetically called agar); percentage bases are unspecified.[^tottori-pollen2022]

<a id="temperature"></a>
Incubation is at 20°C.[^tottori-pollen2022]

<a id="duration"></a>
Observation follows three hours of incubation.[^tottori-pollen2022]

<a id="replicates"></a>
The assay uses six observation replicates, each containing about 50 grains, without cotton-blue staining.[^tottori-pollen2022]

<a id="definition"></a>
A grain counts as germinated when its pollen tube is at least as long as the grain diameter.[^tottori-pollen2022]

<a id="calculation"></a>
Germination percentage is 100 times germinated grains divided by the sum of germinated and ungerminated grains.[^tottori-pollen2022]

## Record and interpret

Editorial recording workflow: identify donor, batch and storage history; retain preparation method and actual temperatures/times; record germinated and ungerminated counts separately for every observation area. Retain photographs where possible. Mark unscorable material and explain exclusions. A zero denominator gives no result, not zero germination. Preserve per-area percentages and denominators; any pooled calculation or averaging choice must be labeled because the manual does not specify aggregation here.

The [Saga conditioning task](../procedures/condition-japanese-pear-pollen.md) is a different source method. Do not silently substitute its duration or append this assay's temperature to it. When a service supplies a result, retain the service's actual method instead of retrospectively labeling it Tottori's protocol.

If tubes cannot be distinguished or counts differ strongly between areas, record the uncertainty and ask the testing service to assess preparation, loading and scoring before rejecting the entire batch. These are editorial checks, not demonstrated rescue treatments. The manual provides no precision interval, inter-laboratory calibration or source-equivalence test for applying [Saga's application threshold](../procedures/hand-pollinate-japanese-pear.md#viability). Resolve assay comparability with the supplier before using a percentage to select extender dilution. Record any later pollination and fruit outcome separately.

[Source inspection and method boundaries](../sources/japanese-pear-pollen-testing-research.md).


[^tottori-pollen2022]: [Takahiro Takemura, Tottori University — 輸入花粉に依存しない国産花粉の安定供給マニュアル, 18 April 2022](https://muses.muses.tottori-u.ac.jp/faculty/y-takemura/manual.pdf).
