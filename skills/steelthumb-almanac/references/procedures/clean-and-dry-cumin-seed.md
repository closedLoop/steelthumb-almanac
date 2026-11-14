---
type: Procedure
title: Separate and clean dried cumin seed
description: Manual seed separation and batch handling; drying endpoint and storage validation remain
  unresolved.
status: draft
sources:
- id: dasd-seed-spices
  title: 'Gopal Lal and Dhirendra Singh: Planting material production technology in seed spices — DASD,
    2016'
  resource: https://dasd.kerala.gov.in/wp-content/uploads/2025/01/Souvenir_for-web_single-file_test.pdf
- id: iisr-cumin-gap
  title: Cumin — Good Agricultural Practices, ICAR-IISR, September 2019
  resource: https://spices.res.in/storage/app/public/pdfs/SEED%20SPICES/2ENG.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: separate
    kind: recommendation
    statement: After drying, gently beat plants with sticks or rub them between lint-free bag or tarpaulin
      pieces; then winnow.
    applicability:
      conditions: DASD 2016 seminar chapter on planting-material production in seed spices, explicitly
        including cumin; manual postharvest handling, not a validated food decontamination process.
    evidence:
    - source_id: dasd-seed-spices
      relation: supports
      locator: Printed p. 180 (PDF p. 198), Post harvest handling — Harvesting and threshing
  - id: surface
    kind: recommendation
    statement: Separate seed on a clean threshing surface or tarpaulin, avoiding soil contact.
    applicability:
      conditions: DASD 2016 seminar chapter on planting-material production in seed spices, explicitly
        including cumin; manual postharvest handling, not a validated food decontamination process.
    evidence:
    - source_id: dasd-seed-spices
      relation: supports
      locator: Printed p. 180 (PDF p. 198), precautions v
  - id: exclude
    kind: recommendation
    statement: Keep weeds, diseased material, animals and birds out of the drying batch.
    applicability:
      conditions: DASD 2016 seminar chapter on planting-material production in seed spices, explicitly
        including cumin; manual postharvest handling, not a validated food decontamination process.
    evidence:
    - source_id: dasd-seed-spices
      relation: supports
      locator: Printed p. 180 (PDF p. 198), precautions vi–x
  - id: sort
    kind: recommendation
    statement: Sort dried produce before packing into clean, dry, undamaged packaging.
    applicability:
      conditions: ICAR-IISR September 2019 Indian seed-crop GAP; separate from 2021 Rajasthan advisory
        and Canadian supplier instructions.
    evidence:
    - source_id: iisr-cumin-gap
      relation: supports
      locator: Printed p. 14 (PDF p. 16), Harvest and post harvest management
  relations:
  - predicate: applies_to
    target: /crops/cumin.md
---

# Separate and clean dried cumin seed

## Scope and prerequisites

Begin with correctly identified [cumin](../crops/cumin.md) collected through the [seed-head harvest procedure](care-and-harvest-cumin.md#harvest). Prepare a clean collection surface, lint-free material or sticks, a way to winnow, and labeled containers. The seed-production source describes dry plant material. Applying its manual separation to individually cut heads is an editorial home-batch adaptation; no performance trial of that adaptation is claimed.

This is a partial postharvest task. Obtain a cumin-specific drying method and moisture measurement protocol before deciding that a batch is dry enough to separate or store. No fixed indoor drying duration is established here.

## Prepare, separate and sort

<a id="surface"></a>
Separate seed on a clean threshing surface or tarpaulin, avoiding soil contact.[^dasd-seed-spices]

<a id="exclude"></a>
Keep weeds, diseased material, animals and birds out of the drying batch.[^dasd-seed-spices]

<a id="separate"></a>
After drying, gently beat plants with sticks or rub them between lint-free bag or tarpaulin pieces; then winnow.[^dasd-seed-spices]

<a id="sort"></a>
Sort dried produce before packing into clean, dry, undamaged packaging.[^iisr-cumin-gap]

Winnowing means using moving air to separate lighter chaff from the seed. Airflow and equipment settings are not supplied by the inspected chapter; begin with a small retained test portion and check seed loss and remaining chaff before processing the batch. This last check is an editorial handling precaution, not a validated setting. Keep suspect lots separate and obtain a plant-health or food-quality assessment; sorting does not establish microbiological safety.

## Drying and storage decision still open

The seed-production chapter and GAP publication give different moisture guidance without a shared measurement basis or method. They also address different processing stages. Do not average their percentages or use visual dryness as a substitute. A complete route needs the moisture basis, sampling method, cumin-calibrated instrument or reference test, drying temperature/airflow and storage conditions appropriate to the intended planting-seed or food use. No shelf life, pathogen reduction or saved-seed germination rate is asserted.

Record lot identity, harvest and handling dates, method, any measurements and the amount rejected or lost. A proposed future check is seed/chaff separation before and after changing the handling method; only a real supplied observation can become outcome evidence. See [source notes](../sources/cumin-research.md).


[^dasd-seed-spices]: [Gopal Lal and Dhirendra Singh: Planting material production technology in seed spices — DASD, 2016](https://dasd.kerala.gov.in/wp-content/uploads/2025/01/Souvenir_for-web_single-file_test.pdf).
[^iisr-cumin-gap]: [Cumin — Good Agricultural Practices, ICAR-IISR, September 2019](https://spices.res.in/storage/app/public/pdfs/SEED%20SPICES/2ENG.pdf).
