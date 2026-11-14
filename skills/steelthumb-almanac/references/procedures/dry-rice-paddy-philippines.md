---
type: Procedure
title: 'Sun-dry and inspect rice paddy: Philippine guidance'
description: A threshed-paddy drying and monitoring route with explicit measurement limits.
status: draft
sources:
- id: philrice-faq-drying
  title: PhilRice — FAQ database, drying and grain-moisture answers; date unspecified
  resource: https://dbmp.philrice.gov.ph/FAQs/src/search.php
- id: philrice-palaycheck2022
  title: Philippine Rice Research Institute — PalayCheck System, 2022 Revised Edition, for irrigated lowland
    rice
  resource: https://www.philrice.gov.ph/wp-content/uploads/2023/02/PalayCheck-System-2022-Revised-Edition.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: surface
    kind: recommendation
    statement: Use a clean drying surface and spread paddy 2–4 cm deep.
    applicability:
      conditions: PhilRice guidance for Philippine rice paddy, hull retained. Drying-weather, instrument
        and storage conditions require local qualification; not a validated home food-safety process.
    evidence:
    - source_id: philrice-faq-drying
      relation: supports
      locator: Unlabelled sun-drying answer immediately after What is the significance of palay grain
        moisture content?
    quantity:
      property: drying_layer_depth
      unit: cm
      min: 2
      max: 4
      basis: Threshed paddy layer on drying surface, not field water or bag depth.
  - id: turn
    kind: recommendation
    statement: For sun-drying on clean concrete, stir at least every 30 minutes and protect dried paddy
      from rain.
    applicability:
      conditions: PhilRice guidance for Philippine rice paddy, hull retained. Drying-weather, instrument
        and storage conditions require local qualification; not a validated home food-safety process.
    evidence:
    - source_id: philrice-palaycheck2022
      relation: supports
      locator: Printed page 58, Key Check 9, recommendation 1
    quantity:
      property: maximum_stirring_interval
      unit: minute
      value: 30
      basis: Sun-drying branch; not a completion time.
  - id: target
    kind: descriptive
    statement: PalayCheck gives a 12–14% moisture target for dried grain.
    applicability:
      conditions: PhilRice guidance for Philippine rice paddy, hull retained. Drying-weather, instrument
        and storage conditions require local qualification; not a validated home food-safety process.
    evidence:
    - source_id: philrice-palaycheck2022
      relation: supports
      locator: Printed pages 57–58, Assessment and recommendation 1
    quantity:
      property: reported_dried_grain_moisture
      unit: '%'
      min: 12
      max: 14
      basis: Reported manual setting; wet/dry basis not explicit in these passages and must be confirmed
        with measurement method.
  - id: pallet
    kind: recommendation
    statement: Keep dried grain on pallets while it awaits cleaning.
    applicability:
      conditions: PhilRice guidance for Philippine rice paddy, hull retained. Drying-weather, instrument
        and storage conditions require local qualification; not a validated home food-safety process.
    evidence:
    - source_id: philrice-palaycheck2022
      relation: supports
      locator: Printed page 59, recommendation 2
  - id: clean
    kind: recommendation
    statement: Remove chaff, empty grains and straw; clean the grain cleaner before use.
    applicability:
      conditions: PhilRice guidance for Philippine rice paddy, hull retained. Drying-weather, instrument
        and storage conditions require local qualification; not a validated home food-safety process.
    evidence:
    - source_id: philrice-palaycheck2022
      relation: supports
      locator: Printed page 59, recommendation 3
  - id: storage-site
    kind: recommendation
    statement: Use waterproof, ventilated, pest-protected storage, separate from agricultural chemicals,
      fertilizer and cement.
    applicability:
      conditions: PhilRice guidance for Philippine rice paddy, hull retained. Drying-weather, instrument
        and storage conditions require local qualification; not a validated home food-safety process.
    evidence:
    - source_id: philrice-palaycheck2022
      relation: supports
      locator: Printed page 60, recommendation 4
  - id: inspect
    kind: recommendation
    statement: Inspect stored stacks at least weekly for pests, damage and water stains indicating rewetting.
    applicability:
      conditions: PhilRice guidance for Philippine rice paddy, hull retained. Drying-weather, instrument
        and storage conditions require local qualification; not a validated home food-safety process.
    evidence:
    - source_id: philrice-palaycheck2022
      relation: supports
      locator: Printed page 60, recommendation 4
    quantity:
      property: maximum_storage_inspection_interval
      unit: day
      value: 7
      basis: At least weekly inspection; not a guaranteed safe storage duration.
  relations:
  - predicate: applies_to
    target: ../crops/lowland-rice.md
  - predicate: applies_to
    target: ../crops/upland-rice.md
---

# Sun-dry and inspect rice paddy: Philippine guidance

## Scope and preparation

Start with identified, threshed paddy and choose weather suitable for attended drying. Arrange a clean drying area, stirring tool, rain protection, containers and a paddy-calibrated moisture meter with its manual. This is Philippine guidance linked as a processing option from other regional crops; transferring it to a different climate is an editorial adaptation. No fixed number of sunny days establishes completion.

## Dry and measure

<a id="surface"></a>
Use a clean drying surface and spread paddy 2–4 cm deep.[^philrice-faq-drying]

<a id="turn"></a>
For sun-drying on clean concrete, stir at least every 30 minutes and protect dried paddy from rain.[^philrice-palaycheck2022]

<a id="target"></a>
PalayCheck gives a 12–14% moisture target for dried grain.[^philrice-palaycheck2022]

Use the [grain-moisture method’s rice supplement](../methods/measure-grain-moisture.md#rice-meter-check) and the actual instrument instructions. Keep raw readings and sampling locations; do not hide a wet pocket in a lot-wide mean. Resolve moisture basis, sampling/temperature requirements and the destination’s acceptance target before comparing readings with the source range. This page does not supply those missing controls for an unidentified meter.

The older FAQ permits a longer turning interval than the manual; the step above deliberately follows the manual’s more frequent schedule. Layer depth comes from the FAQ and is a disclosed cross-document combination. The [Nigerian upland reference](dry-upland-rice-paddy.md) retains its own thinner layer and drying target; do not average source settings.

## Clean, protect and inspect

<a id="pallet"></a>
Keep dried grain on pallets while it awaits cleaning.[^philrice-palaycheck2022]

<a id="clean"></a>
Remove chaff, empty grains and straw; clean the grain cleaner before use.[^philrice-palaycheck2022]

<a id="storage-site"></a>
Use waterproof, ventilated, pest-protected storage, separate from agricultural chemicals, fertilizer and cement.[^philrice-palaycheck2022]

<a id="inspect"></a>
Inspect stored stacks at least weekly for pests, damage and water stains indicating rewetting.[^philrice-palaycheck2022]

## Follow-up and limits

Editorial record: retain lot/cultivar, drying start/stop, layer depth, stirring, weather, grain temperature, moisture samples, instrument calibration, cleaning and storage inspections. If rain rewets grain or readings vary, reassess the lot and drying conditions before storage. Unexpected heating, odor, pests or visible damage require investigation; a later moisture reading cannot establish that damaged grain is fit to eat.

The source does not establish one storage life for every package, climate or starting quality. This is not a fumigation, seed-preservation, toxin-testing or cooking protocol. Hulling is separate from threshing and drying. [Lowland rice](../crops/lowland-rice.md) · [Upland rice](../crops/upland-rice.md) · [Source inspection](../sources/lowland-rice-research.md).


[^philrice-faq-drying]: [PhilRice — FAQ database, drying and grain-moisture answers; date unspecified](https://dbmp.philrice.gov.ph/FAQs/src/search.php).
[^philrice-palaycheck2022]: [Philippine Rice Research Institute — PalayCheck System, 2022 Revised Edition, for irrigated lowland rice](https://www.philrice.gov.ph/wp-content/uploads/2023/02/PalayCheck-System-2022-Revised-Edition.pdf).

For a matching instrument and long-paddy sample, consult the [PM-450 Version 4501 measurement example](../methods/measure-long-paddy-kett-pm450.md). Other rice types and instruments need their own matching calibration and manual.
