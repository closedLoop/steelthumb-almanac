---
type: Procedure
title: Track shiitake reference-log weight
description: Alabama weight-loss monitoring with baseline renewal and explicit limits on moisture interpretation.
status: draft
sources:
- id: aces-shiitake-2026
  title: Allyson Shabel, Bronson Lubresky and Catherine Sabota — Shiitake Mushroom Gardening, Alabama
    Extension (21 May 2026)
  resource: https://www.aces.edu/blog/topics/fruits-vegetables-urban/shiitake-mushroom-gardening/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: baseline
    kind: recommendation
    statement: Tag and weigh at least one average-sized log immediately after inoculation.
    applicability:
      conditions: Alabama Extension outdoor shiitake log guidance; intact reference logs with recorded
        inoculation baseline, not absolute wet-basis moisture measurement.
    evidence:
    - source_id: aces-shiitake-2026
      relation: supports
      locator: Log Moisture / Monitoring moisture
  - id: repeat
    kind: recommendation
    statement: Reweigh the marked logs every few weeks.
    applicability:
      conditions: Alabama Extension outdoor shiitake log guidance; intact reference logs with recorded
        inoculation baseline, not absolute wet-basis moisture measurement.
    evidence:
    - source_id: aces-shiitake-2026
      relation: supports
      locator: Log Moisture / Monitoring moisture
  - id: trigger
    kind: recommendation
    statement: Above 10% loss of baseline weight, increase misting or watering.
    applicability:
      conditions: Alabama Extension outdoor shiitake log guidance; intact reference logs with recorded
        inoculation baseline, not absolute wet-basis moisture measurement.
    evidence:
    - source_id: aces-shiitake-2026
      relation: supports
      locator: Monitoring moisture, formula and following paragraph
    quantity:
      property: baseline_weight_loss_trigger
      value: 10
      unit: percent
      basis: Action when loss exceeds 10% of recorded baseline mass; not 10% log water content.
  - id: reset
    kind: recommendation
    statement: 'Every six months, reset the baseline: soak 24 hours, drain 24 hours, then weigh.'
    applicability:
      conditions: Alabama Extension outdoor shiitake log guidance; intact reference logs with recorded
        inoculation baseline, not absolute wet-basis moisture measurement.
    evidence:
    - source_id: aces-shiitake-2026
      relation: supports
      locator: Monitoring moisture, baseline reset steps
  - id: soak-boundary
    kind: recommendation
    statement: Outside planned fruiting, the guide discourages soaking to restore moisture because it
      can disrupt growth timing.
    applicability:
      conditions: Alabama Extension outdoor shiitake log guidance; intact reference logs with recorded
        inoculation baseline, not absolute wet-basis moisture measurement.
    evidence:
    - source_id: aces-shiitake-2026
      relation: supports
      locator: Monitoring moisture, final paragraph
  relations:
  - predicate: applies_to
    target: /crops/shiitake.md
---

# Track shiitake reference-log weight

Use this task for [shiitake](../crops/shiitake.md) alongside [log incubation](incubate-shiitake-logs.md). Have an identified log batch, a scale of adequate capacity, durable labels and a record of inoculation, wood type, watering and fruiting. Keep the scale and weighing conditions consistent. The Alabama method supplies a repeatable monitoring route; its applicability to other climates and strains requires local assessment.

## Establish and compare

<a id="baseline"></a>
Tag and weigh at least one average-sized log immediately after inoculation.[^aces-shiitake-2026]

<a id="repeat"></a>
Reweigh the marked logs every few weeks.[^aces-shiitake-2026]

<a id="trigger"></a>
Above 10% loss of baseline weight, increase misting or watering.[^aces-shiitake-2026]

Calculate relative mass loss as `100 × (baseline mass − current mass) / baseline mass`, using the same units. Editorial arithmetic example: a 10 kg baseline and 8.9 kg current reading gives 11% loss. This synthetic example is not a garden observation. Check labels, scale readings and any physical damage before acting on an unexpected change. Record weather and watering, then reweigh under comparable conditions to assess the response; the cited interval is not permission to ignore a severe drying episode.

## Baseline renewal and soaking boundary

<a id="reset"></a>
Every six months, reset the baseline: soak 24 hours, drain 24 hours, then weigh.[^aces-shiitake-2026]

<a id="soak-boundary"></a>
Outside planned fruiting, the guide discourages soaking to restore moisture because it can disrupt growth timing.[^aces-shiitake-2026]

The source's reset step and routine-watering caution serve different purposes. Plan the reset around the log's stage and intended fruiting with the strain supplier; do not treat the reset soak as an instruction for every low reading. If the reset cannot be scheduled appropriately, record that the old baseline is stale and seek guidance before using it as a precise water-management target. Keep deliberate [forcing](force-shiitake-logs.md) separate from routine monitoring.

## Interpretation and failure handling

This calculation measures total mass change relative to a baseline. It does not measure the fraction of water in the current log, and cannot be substituted into wet-basis moisture thresholds. Wood consumption, lost bark or a changed specimen can confound the comparison. Record such changes instead of attributing all loss to evaporation. Maintain separate reference identities for different batches; one log is not proven representative of every wood species or yard exposure.

If watering fails to restore the expected trend, investigate exposure, equipment delivery, log condition and baseline validity with the supplier. No universal water volume, recovery deadline or dead-spawn diagnosis follows from this task. Document the action and later result separately. See [mass-basis interpretation](../guides/shiitake-log-moisture-basis.md) before comparing this ratio with disk-derived moisture. A complete destructive calibration protocol and validated regional irrigation schedule remain open. [Source notes](../sources/shiitake-research.md#reference-weight).

[^aces-shiitake-2026]: [Allyson Shabel, Bronson Lubresky and Catherine Sabota — Shiitake Mushroom Gardening, Alabama Extension (21 May 2026)](https://www.aces.edu/blog/topics/fruits-vegetables-urban/shiitake-mushroom-gardening/).
