---
type: Procedure
title: Force rhubarb in place
description: UK light-exclusion harvest with explicit crown recovery after the first flush.
status: draft
sources:
- id: rhs-rhubarb
  title: RHS Advice Team — How to grow rhubarb
  resource: https://www.rhs.org.uk/vegetables/rhubarb/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cover
    kind: recommendation
    statement: In midwinter, cover a strong, healthy early variety with an opaque forcing jar, tall bucket
      or bin.
    applicability:
      conditions: RHS UK in-situ winter forcing of established culinary rhubarb; crowns remain in the
        ground.
    evidence:
    - source_id: rhs-rhubarb
      relation: supports
      locator: Plant Care — Forcing rhubarb
  - id: pick
    kind: recommendation
    statement: Harvest forced stalks around 30 cm long by gently pulling and twisting at the base.
    applicability:
      conditions: RHS UK in-situ winter forcing of established culinary rhubarb; crowns remain in the
        ground.
    evidence:
    - source_id: rhs-rhubarb
      relation: supports
      locator: Harvesting — forced stalks and image caption
    quantity:
      property: forced_stalk_harvest_length
      unit: cm
      value: 30
      basis: Approximate readiness cue, not guaranteed growth or elapsed duration.
  - id: recover
    kind: recommendation
    statement: After the first forced flush, uncover; take no further stalks that year and do not force
      in consecutive years.
    applicability:
      conditions: RHS UK in-situ winter forcing of established culinary rhubarb; crowns remain in the
        ground.
    evidence:
    - source_id: rhs-rhubarb
      relation: supports
      locator: Plant Care — Forcing rhubarb; Harvesting — forced stalks
  relations:
  - predicate: applies_to
    target: /crops/rhubarb.md
---

# Force rhubarb in place

## Purpose and prerequisites

Produce a forced harvest from [rhubarb](../crops/rhubarb.md) whose crown stays outdoors in its growing site. Retain cultivar, planting age, previous forcing history and current condition. Obtain a suitable opaque cover and a length measure. Confirm the plant is established and suitable for forcing with stock-specific guidance before starting; the inspected paragraph does not quantify minimum crown age or stored reserves.

## Cover, pick and recover

<a id="cover"></a>
In midwinter, cover a strong, healthy early variety with an opaque forcing jar, tall bucket or bin.[^rhs-rhubarb]

<a id="pick"></a>
Harvest forced stalks around 30 cm long by gently pulling and twisting at the base.[^rhs-rhubarb]

<a id="recover"></a>
After the first forced flush, uncover; take no further stalks that year and do not force in consecutive years.[^rhs-rhubarb]

Apply the [leaf exclusion rule](../crops/rhubarb.md#edible-part) when collecting stalks. This page owns forced-crown eligibility and recovery; the ordinary outdoor harvest calendar and proportional limit are not substituted for it. Lifted crowns require the [separate research guide](../guides/rhubarb-lifted-crown-forcing.md).

## Observe and follow up

Editorial observation plan: record cover date, crown identity, emergence, stalk length and condition. Distinguish no emergence from emerged shoots that deteriorate. Check light exclusion, soil moisture, weather and visible damage; obtain local diagnosis for unexplained deterioration before repeating the attempt. The source does not provide calibrated moisture, ventilation or temperature settings for the outdoor cover. Do not invent a heat treatment when emergence is delayed.

After uncovering, continue [outdoor care](care-for-rhubarb.md) and record subsequent growth through the recovery season. A successful harvest does not prove the crown has recovered. [Source scope](../sources/rhubarb-research.md).


[^rhs-rhubarb]: [RHS Advice Team — How to grow rhubarb](https://www.rhs.org.uk/vegetables/rhubarb/grow-your-own).
