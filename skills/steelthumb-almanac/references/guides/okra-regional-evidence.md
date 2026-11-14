---
type: Guide
title: 'Okra: regional and protected-growing evidence'
description: Keep regional thresholds, cultivar claims and protected-culture limits distinct.
status: draft
sources:
- id: ciks-climate
  title: 'Centre for Indian Knowledge Systems, via TNAU — Bhendi: Climate and varieties (2014)'
  resource: https://agritech.tnau.ac.in/org_farm/orgfarm_bhendi_climate.html
- id: rhs-okra
  title: RHS Advice Team — How to grow okra
  resource: https://www.rhs.org.uk/vegetables/okra/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: india-season
    kind: descriptive
    statement: The CIKS guidance hosted by TNAU describes northern Indian summer sowing in February–March
      and rainy-season sowing in June–July; moderate southern conditions can support a longer planting
      season.
    applicability:
      conditions: Indian regional orientation updated December 2014; not a district-specific current calendar.
    evidence:
    - source_id: ciks-climate
      relation: supports
      locator: Growing season; Climate and varieties
  - id: india-germination
    kind: descriptive
    statement: The same guidance gives 25–35 °C with adequate soil moisture as favorable for germination.
    applicability:
      conditions: CIKS/TNAU regional guidance, distinct from other sources’ sowing thresholds.
    evidence:
    - source_id: ciks-climate
      relation: supports
      locator: Climate and varieties
    quantity:
      property: germination_temperature
      unit: degC
      min: 25
      max: 35
      basis: Source germination condition; not a greenhouse fruiting setpoint.
  - id: rhs-nursery
    kind: descriptive
    statement: RHS advises keeping covered okra seed above 16 °C during its UK indoor nursery stage.
    applicability:
      conditions: Comparison of published nursery guidance with unmatched seed material and temperature
        measurement context.
    quantity:
      property: nursery_temperature_boundary
      unit: degC
      value: 16
      basis: Lower bound expressed as above 16 °C; measured temperature location unspecified.
    evidence:
    - source_id: rhs-okra
      relation: supports
      locator: Sowing
  - id: india-lower-limit
    kind: descriptive
    statement: CIKS guidance hosted by TNAU states that okra seed does not germinate below 20 °C.
    applicability:
      conditions: Comparison of published nursery guidance with unmatched seed material and temperature
        measurement context.
    quantity:
      property: nursery_temperature_boundary
      unit: degC
      value: 20
      basis: Source assertion of a lower limit; not independently confirmed and conflicts with RHS nursery
        guidance.
    evidence:
    - source_id: ciks-climate
      relation: supports
      locator: Climate and varieties
---

# Okra: regional and protected-growing evidence

<a id="india-season"></a>
The CIKS guidance hosted by TNAU describes northern Indian summer sowing in February–March and rainy-season sowing in June–July; moderate southern conditions can support a longer planting season.[^ciks-climate]

<a id="india-germination"></a>
The same guidance gives 25–35 °C with adequate soil moisture as favorable for germination.[^ciks-climate]

## Select by place, material and purpose

[Georgia direct sowing](../procedures/plant-okra.md) provides a soil route. Oklahoma has a higher stated soil-temperature threshold and a different fresh-market pod-size cue. These are recommendations for different contexts, not paired experiments proving one superior.

The [UK pot branch](../procedures/plant-okra.md#pot) begins with a young plant in a protected location. It does not establish that any unheated structure in Sweden, Poland or Ontario supplies sufficient heat, or that a sunny Oakland patio does. Collect local seasonal conditions and named cultivar instructions before transferring the route.

[Arka Anamika](../cultivars/okra-arka-anamika.md) adds breeder-specific identity and a qualified tolerance claim. It does not convert generic Indian climate advice into a full cultivar protocol. The TNAU-hosted climate page credits Centre for Indian Knowledge Systems, Chennai; it is one guidance origin, not two independent studies.

## Differences to preserve

RHS nursery guidance says to keep covered seed above 16 °C, while the Indian climate page states seeds do not germinate below 20 °C. Those passages do not match temperature measurement location, seed material or experimental conditions. The nursery branch remains outside the completed tasks; neither limit is used to overrule the other.[^rhs-okra][^ciks-climate] Seek a measured, cultivar-specific germination protocol rather than average them.

Moisture management for mites and foliar disease also needs context; see the [care tradeoff](../procedures/care-for-okra.md). Soil fertilizer amounts cannot be transferred into a recirculating nutrient solution. Pots with compost are not hydroponic proof.

African regional production, Asian district-level cultivation, cultural food uses and climate-specific controlled systems remain open. [Crop](../crops/okra.md) · [Sources](../sources/okra-research.md).


[^ciks-climate]: [Centre for Indian Knowledge Systems, via TNAU — Bhendi: Climate and varieties (2014)](https://agritech.tnau.ac.in/org_farm/orgfarm_bhendi_climate.html).

[^rhs-okra]: [RHS Advice Team — How to grow okra](https://www.rhs.org.uk/vegetables/okra/grow-your-own).

<a id="rhs-nursery"></a>
RHS advises keeping covered okra seed above 16 °C during its UK indoor nursery stage.[^rhs-okra]

<a id="india-lower-limit"></a>
CIKS guidance hosted by TNAU states that okra seed does not germinate below 20 °C.[^ciks-climate]
