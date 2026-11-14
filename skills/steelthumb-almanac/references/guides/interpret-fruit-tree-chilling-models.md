---
type: Guide
title: Interpret fruit-tree chilling model labels
description: Compare cultivar requirements and climate records without silently changing the model.
status: draft
sources:
- id: ogundeji-2017
  title: Abiodun A. Ogundeji and Henry Jordaan — A simulation study on the effect of climate change on
    crop water use and chill unit accumulation (2017)
  resource: https://scielo.org.za/scielo.php?pid=S0038-23532017000400017&script=sci_arttext
- id: uc-chill
  title: UC Davis Fruit and Nut Research and Information Center — About Chilling Hours, Units, and Portions,
    updated 6 July 2025
  resource: https://fruitsandnuts.ucdavis.edu/about-chilling-hours-units-and-portions
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: infruitec
    kind: descriptive
    statement: The Infruitec model is also called the daily positive Utah model.
    applicability:
      conditions: Model terminology in a South African simulation study; not a cultivar threshold validation.
    evidence:
    - source_id: ogundeji-2017
      relation: supports
      locator: Impact of climate change on chill unit accumulation — model definitions
  - id: daily
    kind: descriptive
    statement: In the described Infruitec calculation, hourly chill contributions are summed daily; a
      negative daily total becomes zero before accumulation.
    applicability:
      conditions: Description of daily treatment only; exact temperature weights and software implementation
        remain unverified.
    evidence:
    - source_id: ogundeji-2017
      relation: supports
      locator: Impact of climate change on chill unit accumulation — paragraph beginning The Infruitec
        model calculates
  - id: variety
    kind: descriptive
    statement: The chilling requirement for normal bud development varies by fruit species and cultivar.
    applicability:
      conditions: Deciduous fruit guidance; no generic species range proves suitability of a named cultivar.
    evidence:
    - source_id: uc-chill
      relation: supports
      locator: Opening paragraphs
---

# Interpret fruit-tree chilling model labels

<a id="infruitec"></a>
The Infruitec model is also called the daily positive Utah model.[^ogundeji-2017]

<a id="daily"></a>
In the described Infruitec calculation, hourly chill contributions are summed daily; a negative daily total becomes zero before accumulation.[^ogundeji-2017]

<a id="variety"></a>
The chilling requirement for normal bud development varies by fruit species and cultivar.[^uc-chill]

## Match the requirement to the climate calculation

Editorial comparison workflow:

1. Retain the cultivar requirement exactly as sourced: model name, unit, range, source and applicable region. If the label only says “chill units,” ask the nursery or author which calculation produced it.
2. Obtain the weather provider's model documentation, accumulation dates, location and temperature-data history. Check missing observations and whether hourly temperatures were measured or reconstructed.
3. Compare only requirements and climate estimates using the same documented model and compatible accumulation period. Treat a mismatched comparison as unresolved; do not relabel hours as units or portions.
4. Review several local seasons and bloom observations with a fruit advisor before choosing long-lived nursery stock. A seasonal total alone does not resolve frost exposure, pollination, soil or rootstock suitability.

## Existing cultivar examples

[African Rose plum](../cultivars/african-rose-japanese-plum.md#chill) and [ARC-NE-2 nectarine](../cultivars/arc-ne-2-nectarine.md) retain Infruitec Chilling Units in their owning claims. The description above helps identify the model family; it does not establish which implementation or accumulation dates were used for those cultivar sheets. Request those details before assessing a new climate.

The UC page distinguishes hour-counting models, Utah weighted units and Dynamic Model portions. Its operational season settings belong to that service, not every hemisphere.[^uc-chill] The South African study likewise treats model choice as consequential.[^ogundeji-2017]

## Limits and next evidence

This guide does not calculate chill, supply a conversion factor, or recommend an algorithm. Obtain the original Infruitec weights and daily boundaries, an inspected implementation and a suitable local series before creating a numerical assessment. Confirm any nursery threshold's method independently. Inspect buds and record flowering alongside weather; poor set alone does not diagnose insufficient chill.

The [source notes](../sources/fruit-tree-chilling-model-research.md) separate inspected model descriptions from uninspected original formulations and simulations. No yield guarantee or dormancy-breaking chemical recommendation is implied.


[^ogundeji-2017]: [Abiodun A. Ogundeji and Henry Jordaan — A simulation study on the effect of climate change on crop water use and chill unit accumulation (2017)](https://scielo.org.za/scielo.php?pid=S0038-23532017000400017&script=sci_arttext).
[^uc-chill]: [UC Davis Fruit and Nut Research and Information Center — About Chilling Hours, Units, and Portions, updated 6 July 2025](https://fruitsandnuts.ucdavis.edu/about-chilling-hours-units-and-portions).
