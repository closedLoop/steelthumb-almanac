---
type: Guide
title: Assess the DeBay passive hydroponic chayote method
description: A credited cool-season grower account with explicit barriers to a reproducible nutrient and
  refill procedure.
status: draft
sources:
- id: debay-hydro
  title: Lance Hill reporting William DeBay — DeBay Hydroponic Method for Growing Mirlitons (Chayote),
    19 May 2026
  resource: https://www.mirliton.org/2026/05/19/debay-hydroponic-method-for-growing-mirlitons-chayote/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: account
    kind: descriptive
    statement: Hill reports DeBay grew chayote from sprouting through fruit harvest in Haverhill, Florida,
      during January 10–April 15, 2026.
    applicability:
      conditions: William DeBay method as reported by Lance Hill; Haverhill, Florida, January–April 2026;
        one published account, not replicated evidence.
    evidence:
    - source_id: debay-hydro
      relation: supports
      locator: Opening description above Supplies
  - id: arrangement
    kind: descriptive
    statement: The reported arrangement transfers a net-pot plant from a 5-gallon nursery bucket to a
      reflective-wrapped 55-gallon passive hydroponic barrel.
    applicability:
      conditions: William DeBay method as reported by Lance Hill; Haverhill, Florida, January–April 2026;
        one published account, not replicated evidence.
    evidence:
    - source_id: debay-hydro
      relation: supports
      locator: Supplies; steps 1, 13–17 and 25
    quantity:
      property: nominal_barrel_capacity
      unit: gal
      value: 55
      basis: Source gallon convention unspecified; nominal container capacity, not measured solution volume.
  - id: season
    kind: descriptive
    statement: The author limits this method to cooler short-day seasons and advises against summer use.
    applicability:
      conditions: William DeBay method as reported by Lance Hill; Haverhill, Florida, January–April 2026;
        one published account, not replicated evidence.
    evidence:
    - source_id: debay-hydro
      relation: supports
      locator: Opening method limitations
  - id: transfer
    kind: descriptive
    statement: The reported transfer preparation starts when several roots extend at least 5 inches below
      the net pot, followed by hardening off.
    applicability:
      conditions: William DeBay method as reported by Lance Hill; Haverhill, Florida, January–April 2026;
        one published account, not replicated evidence.
    evidence:
    - source_id: debay-hydro
      relation: supports
      locator: Step 12
    quantity:
      property: minimum_root_extension
      unit: in
      value: 5
      basis: Below net pot; source transfer-readiness instruction, not a comparative threshold trial.
  - id: ph
    kind: descriptive
    statement: The reported nutrient-solution pH target is 5.5–6.0.
    applicability:
      conditions: William DeBay method as reported by Lance Hill; Haverhill, Florida, January–April 2026;
        one published account, not replicated evidence.
    evidence:
    - source_id: debay-hydro
      relation: supports
      locator: Steps 24 and 27
    quantity:
      property: nutrient_solution_pH
      unit: pH
      min: 5.5
      max: 6.0
      basis: Reported method target; not established crop optimum.
---

# Assess the DeBay passive hydroponic chayote method

This guide helps evaluate a published method for [chayote](../crops/chayote.md). It is not an executable nutrient recipe or an independently verified field report. William DeBay is credited for the growing method; Lance Hill published the account. Observation, author advice and the Almanac’s assessment remain distinct.

## What the source records

<a id="account"></a>
Hill reports DeBay grew chayote from sprouting through fruit harvest in Haverhill, Florida, during January 10–April 15, 2026.[^debay-hydro]

<a id="arrangement"></a>
The reported arrangement transfers a net-pot plant from a 5-gallon nursery bucket to a reflective-wrapped 55-gallon passive hydroponic barrel.[^debay-hydro]

<a id="season"></a>
The author limits this method to cooler short-day seasons and advises against summer use.[^debay-hydro]

<a id="transfer"></a>
The reported transfer preparation starts when several roots extend at least 5 inches below the net pot, followed by hardening off.[^debay-hydro]

<a id="ph"></a>
The reported nutrient-solution pH target is 5.5–6.0.[^debay-hydro]

The source does not provide a replicated comparison, complete environmental log, cultivar identity or a measured harvested-yield series. Its title’s claim of a perfected method is not adopted as evidence of general reliability.

## Resolve before reproducing

| Decision | Missing or ambiguous input | Next evidence required |
| --- | --- | --- |
| Nursery concentration | Water is set by net-pot geometry, without a measured solution volume | Actual filled volume and product labels for the reported nutrient masses |
| Barrel concentration | Nominal barrel capacity differs from final solution fill | Measured final volume after the stated headspace, plus initial water chemistry |
| Conductivity | The EC range lacks a unit and temperature-compensation basis | Author’s meter units, calibration and solution readings; do not silently assume mS/cm |
| Refill rule | Percentage drop lacks an unambiguous reference datum; added-volume limit is not a resulting water-level limit | Diagram or measurements of initial/minimum/maximum liquid heights and retained air-root zone |
| Establishment | Source fruit orientation differs from the linked regional soil routes | Labeled anatomy, actual root/shoot placement and nursery photographs before combining methods |
| Heat and oxygen | Reflective wrapping does not specify a measured operating-temperature range | Solution/air temperatures and root observations across the intended local season |
| Sanitation and reset | No complete reservoir cleaning, carryover or discard protocol | Current crop/system hygiene procedure and compatible material instructions |
| Fruit production | Support, pollinator access and harvest are not fully specified in the method | Actual trellis/pollination setup and crop-stage records |

These are editorial reproducibility findings. Do not turn the reported masses into a per-litre recipe using barrel capacity as the denominator, copy soil fertilizer into the reservoir, or adopt a unitless EC target. Do not refill by percentage until the air-root zone and level datum are established. Declining growth is not enough to diagnose nutrient shortage: retain liquid-level, temperature, pH/EC-with-units and root observations for assessment.

## Relation to maintained guidance

The [fruit-harvest procedure](../procedures/harvest-chayote.md) supplies a sourced physical harvest method, but it was not documented as DeBay’s exact action. [Flowering and fruit-set investigation](../procedures/care-for-chayote.md#daylength) offers crop-level questions, not proof of hydroponic performance. The [aerated DWC system](../systems/aerated-deep-water-culture.md) uses mechanical aeration and must not be treated as this passive arrangement or as a chayote recipe.

A complete passive chayote Procedure remains pending the inputs above. Aquaponic compatibility, aeroponics, summer production, other climates and comparative yield are unassessed. No universal success rate is inferred from this account.

[Source catalog](../sources/chayote-research.md).


[^debay-hydro]: [Lance Hill reporting William DeBay — DeBay Hydroponic Method for Growing Mirlitons (Chayote), 19 May 2026](https://www.mirliton.org/2026/05/19/debay-hydroponic-method-for-growing-mirlitons-chayote/).
