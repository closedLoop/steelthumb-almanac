---
type: Procedure
title: Establish cumin for seed
description: Select a regional seed route and establish Cuminum cyminum; home care and field depth gaps
  remain explicit.
status: draft
sources:
- id: rhs-cumin
  title: Cuminum cyminum — RHS
  resource: https://www.rhs.org.uk/plants/72392/cuminum-cyminum/details
- id: wcs-cumin
  title: Cumin HR1180 — West Coast Seeds
  resource: https://www.westcoastseeds.com/products/cumin
- id: icar-rabi
  title: ICAR Rabi Agro Advisory for Farmers — September 2021
  resource: https://icar.gov.in/sites/default/files/2022-09/Rabi-Agro-Advisory-2021-22_0.pdf
- id: iisr-cumin-gap
  title: Cumin — Good Agricultural Practices, ICAR-IISR, September 2019
  resource: https://spices.res.in/storage/app/public/pdfs/SEED%20SPICES/2ENG.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: For UK seed production, use fertile, freely draining soil in full sun with 3–4 warm summer
      months available.
    applicability:
      conditions: RHS UK garden guidance; seed-producing Cuminum cyminum.
    evidence:
    - source_id: rhs-cumin
      relation: supports
      locator: Cultivation
    quantity:
      property: warm_season_duration
      unit: month
      min: 3
      max: 4
      basis: Warm summer period for good seed production in RHS UK guidance.
  - id: start
    kind: recommendation
    statement: Start indoors four weeks before last frost; transplant when temperatures stay above 15°C.
    applicability:
      conditions: West Coast Seeds HR1180 supplier route in Canada; cultivar unnamed, seed purpose.
    evidence:
    - source_id: wcs-cumin
      relation: supports
      locator: Timing
    quantity:
      property: indoor_start_lead
      unit: week
      value: 4
      basis: Before local last frost; transplant temperature measurement location unspecified.
  - id: germination
    kind: recommendation
    statement: Use bottom heat at 20–30°C; expected emergence is 7–14 days.
    applicability:
      conditions: West Coast Seeds HR1180 supplier route in Canada; cultivar unnamed, seed purpose.
    evidence:
    - source_id: wcs-cumin
      relation: supports
      locator: Timing
    quantity:
      property: germination_temperature
      unit: °C
      min: 20
      max: 30
      basis: Supplier bottom-heat setting; sensor placement unspecified, not an outdoor minimum.
  - id: placement
    kind: recommendation
    statement: Sow 5 mm deep; space transplants 10 cm apart.
    applicability:
      conditions: West Coast Seeds HR1180 supplier route in Canada; cultivar unnamed, seed purpose.
    evidence:
    - source_id: wcs-cumin
      relation: supports
      locator: Starting
    quantity:
      property: sowing_depth
      unit: mm
      value: 5
      basis: Supplier metric depth; plant spacing separately retained in statement.
  - id: rajasthan
    kind: descriptive
    statement: The Rajasthan advisory names GC-4 and RZ-223, sowing in the second half of October through
      5 November in rows 30 cm apart.
    applicability:
      conditions: Historical ICAR September 2021 Rajasthan rabi field advisory, GC-4 and RZ-223; current
        local applicability requires confirmation.
    evidence:
    - source_id: icar-rabi
      relation: supports
      locator: Printed p. 95, Seed Spices — Cumin, varieties and sowing
    quantity:
      property: row_spacing
      unit: cm
      value: 30
      basis: Historical Rajasthan direct-sown field route; not within-row spacing.
  - id: iisr-season
    kind: descriptive
    statement: IISR gives Gujarat’s first November week and Rajasthan’s 15–30 November as sowing windows.
    applicability:
      conditions: ICAR-IISR September 2019 Indian seed-crop GAP; separate from 2021 Rajasthan advisory
        and Canadian supplier instructions.
    evidence:
    - source_id: iisr-cumin-gap
      relation: supports
      locator: Printed p. 5 (PDF p. 7), Transplanting and sowing
  - id: iisr-placement
    kind: recommendation
    statement: The IISR field layout uses 25 cm rows and 10 cm plants, with sowing no deeper than 1.5
      cm.
    applicability:
      conditions: ICAR-IISR September 2019 Indian seed-crop GAP; separate from 2021 Rajasthan advisory
        and Canadian supplier instructions.
    evidence:
    - source_id: iisr-cumin-gap
      relation: supports
      locator: Printed p. 5 (PDF p. 7), Transplanting and sowing
    quantity:
      property: maximum_sowing_depth
      unit: cm
      value: 1.5
      basis: Upper depth limit, not an exact sowing depth; row and plant settings retained in statement.
  relations:
  - predicate: applies_to
    target: /crops/cumin.md
---

# Establish cumin for seed

## Before starting

Obtain labeled planting seed, retain its supplier/selection and sowing date, and choose a locally feasible season. Have a prepared bed, nursery equipment if choosing the supplier branch, a thermometer and irrigation access. Confirm the missing watering/feeding inputs with the seed supplier or local extension before committing the planting. A grocery spice packet is not the planting-stock specification used here.

## UK site and Canadian supplier branch

<a id="site"></a>
For UK seed production, use fertile, freely draining soil in full sun with 3–4 warm summer months available.[^rhs-cumin]

<a id="start"></a>
Start indoors four weeks before last frost; transplant when temperatures stay above 15°C.[^wcs-cumin]

<a id="germination"></a>
Use bottom heat at 20–30°C; expected emergence is 7–14 days.[^wcs-cumin]

<a id="placement"></a>
Sow 5 mm deep; space transplants 10 cm apart.[^wcs-cumin]

The supplier's metric depth is retained; its parenthetical inch equivalent is rounded and is not used as an exact conversion. Temperature measurement placement, nursery medium, transplant leaf stage and row spacing are unspecified. A single row avoids assuming an unsupported between-row distance, but is an editorial layout rather than a trial result. No container count or depth can be inferred from plant spacing alone.

## Rajasthan field branch

<a id="rajasthan"></a>
The Rajasthan advisory names GC-4 and RZ-223, sowing in the second half of October through 5 November in rows 30 cm apart.[^icar-rabi]

This branch is separately scoped. The inspected field passage supplies no sowing depth or within-row thinning distance: obtain those for the named seed and local soil. Do not silently combine the Canadian depth/spacing with the Indian field calendar. Nutrient prescriptions need a current local soil-based plan; historical fertilizer mixtures are not scaled into a pot recipe here.

## Additional Indian field alternative

<a id="iisr-season"></a>
IISR gives Gujarat’s first November week and Rajasthan’s 15–30 November as sowing windows.[^iisr-cumin-gap]

<a id="iisr-placement"></a>
The IISR field layout uses 25 cm rows and 10 cm plants, with sowing no deeper than 1.5 cm.[^iisr-cumin-gap]

These are a separate published set of directions, not missing values to insert into the earlier Rajasthan branch. The two publications disagree on Rajasthan timing and row layout; neither identifies an experiment that reconciles the difference. Confirm the current local season and named seed instructions before choosing. The depth limit still requires a suitable actual depth for the seedbed. No average calendar or blended layout is prescribed.

## Follow-up

Record emergence, measured temperature and the actual seed lot; if emergence fails, check seed instructions, medium moisture and temperature location before changing the next sowing. No supported rescue treatment is established. Continue with [care and harvest](care-and-harvest-cumin.md) and keep [crop identity](../crops/cumin.md) attached to records. See [source notes](../sources/cumin-research.md) for differing propagation temperatures and uninspected leads.


[^rhs-cumin]: [Cuminum cyminum — RHS](https://www.rhs.org.uk/plants/72392/cuminum-cyminum/details).
[^wcs-cumin]: [Cumin HR1180 — West Coast Seeds](https://www.westcoastseeds.com/products/cumin).
[^icar-rabi]: [ICAR Rabi Agro Advisory for Farmers — September 2021](https://icar.gov.in/sites/default/files/2022-09/Rabi-Agro-Advisory-2021-22_0.pdf).

[^iisr-cumin-gap]: [Cumin — Good Agricultural Practices, ICAR-IISR, September 2019](https://spices.res.in/storage/app/public/pdfs/SEED%20SPICES/2ENG.pdf).
