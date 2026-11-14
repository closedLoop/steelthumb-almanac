---
type: Guide
title: 'Lifted-crown rhubarb forcing: evidence and gaps'
description: Protected forcing branch with unresolved chilling and physical setup inputs.
status: draft
sources:
- id: rhs-rhubarb
  title: RHS Advice Team — How to grow rhubarb
  resource: https://www.rhs.org.uk/vegetables/rhubarb/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: lift
    kind: recommendation
    statement: Lift roots in November; RHS suggests up to two weeks outdoors for additional cold exposure.
    applicability:
      conditions: RHS UK lifted-root forcing in a cool room or greenhouse; seasonal example, not a cultivar-specific
        chilling protocol.
    evidence:
    - source_id: rhs-rhubarb
      relation: supports
      locator: Plant Care — Forcing rhubarb, lifted roots paragraph
    quantity:
      property: additional_outdoor_exposure_upper_duration
      unit: week
      value: 2
      basis: Suggested UK exposure; temperature and prior chilling unspecified.
  - id: force
    kind: recommendation
    statement: Pot in peat-free multipurpose compost; hold at 7–16°C in darkness, with roots only slightly
      moist.
    applicability:
      conditions: RHS UK lifted-root forcing in a cool room or greenhouse; seasonal example, not a cultivar-specific
        chilling protocol.
    evidence:
    - source_id: rhs-rhubarb
      relation: supports
      locator: Plant Care — Forcing rhubarb, lifted roots paragraph
    quantity:
      property: forcing_temperature
      unit: degC
      min: 7
      max: 16
      basis: Cool room or greenhouse after outdoor exposure.
  - id: endpoint
    kind: descriptive
    statement: RHS reports that lifted forced crowns are substantially weakened and usually discarded
      after harvest.
    applicability:
      conditions: RHS UK lifted-root forcing in a cool room or greenhouse; seasonal example, not a cultivar-specific
        chilling protocol.
    evidence:
    - source_id: rhs-rhubarb
      relation: supports
      locator: Plant Care — Forcing rhubarb, lifted roots paragraph
---

# Lifted-crown rhubarb forcing: evidence and gaps

This is a research guide for [rhubarb](../crops/rhubarb.md), not a complete production procedure. It concerns roots lifted and moved indoors; the [in-place forcing task](../procedures/force-rhubarb-in-place.md) retains roots in the garden. Select the intended endpoint before moving stock.

## Inspected branch

<a id="lift"></a>
Lift roots in November; RHS suggests up to two weeks outdoors for additional cold exposure.[^rhs-rhubarb]

<a id="force"></a>
Pot in peat-free multipurpose compost; hold at 7–16°C in darkness, with roots only slightly moist.[^rhs-rhubarb]

<a id="endpoint"></a>
RHS reports that lifted forced crowns are substantially weakened and usually discarded after harvest.[^rhs-rhubarb]

## Decisions still blocking a reproducible attempt

Resolve exact cultivar and crown maturity, lifting method, root-ball handling, pot dimensions, planting position, drainage and quantified cold eligibility with stock-specific or regional forcing guidance. The additional outdoor interval does not establish a chilling-hours threshold or prove suitability in a warm November. Neither an indoor set point nor pot size from long-term outdoor growing supplies those missing inputs.

For later procedure authoring, use the [forced-stalk physical picking claim](../procedures/force-rhubarb-in-place.md#pick) and [leaf handling boundary](../crops/rhubarb.md#edible-part), but research harvest scheduling and stock disposal/recovery for this lifted route. Do not attach the garden-crown recovery plan automatically to lifted stock.

Editorial records for a future attempt: origin, cultivar, crown age, lifting date, cold-temperature history, pot/medium, actual room temperature, moisture observations, emergence and stalk readiness. Compare non-emergence with post-emergence decline before attributing failure to chilling. No guaranteed harvest date, yield, sanitation treatment or repeat-forcing outcome adopted. [Source inspection](../sources/rhubarb-research.md).


[^rhs-rhubarb]: [RHS Advice Team — How to grow rhubarb](https://www.rhs.org.uk/vegetables/rhubarb/grow-your-own).
