---
type: Procedure
title: Harvest saffron flowers and stigmas
description: Pick clean flowers and separate the culinary red stigmas.
status: draft
sources:
- id: uvm-bmp
  title: Skinner, Estrin, Ghalehgolabbehbahani and Wilson — Saffron Post-Harvest Handling Best Practice
    Recommendations, March 2023
  resource: https://www.uvm.edu/~saffron/pages/factsheets/SaffronBMPMar2023.pdf
- id: uvm-harvest
  title: Skinner, Ghalehgolabbehbahani and Parker — Harvesting Saffron Flowers, August 2021
  resource: https://www.uvm.edu/~saffron/pages/factsheets/HarvestingSaffronAugust2021.pdf
- id: rhs-saffron
  title: RHS Advice Team — How to grow saffron
  resource: https://www.rhs.org.uk/herbs/saffron
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: hygiene
    kind: recommendation
    statement: Wash hands and sanitize collection containers and work surfaces before handling saffron.
    applicability:
      conditions: Saffron harvest and post-harvest handling.
    evidence:
    - source_id: uvm-bmp
      relation: supports
      locator: p. 1, General guidelines
  - id: stage
    kind: recommendation
    statement: Pick fully elongated flowers just beginning to open, after dew has dried and frost has
      thawed.
    applicability:
      conditions: UVM northern Vermont saffron guidance; Crocus sativus, outdoor or protected soil as
        specified. Calendars are regional.
    evidence:
    - source_id: uvm-harvest
      relation: supports
      locator: p. 1, stage and timing questions
  - id: pick
    kind: recommendation
    statement: Pinch or cut each flower at its base with thumbnail and forefinger, leaving the leaves;
      handle flowers gently.
    applicability:
      conditions: UVM northern Vermont saffron guidance; Crocus sativus, outdoor or protected soil as
        specified. Calendars are regional.
    evidence:
    - source_id: uvm-harvest
      relation: supports
      locator: p. 2, How do you pick the flowers?
  - id: reject
    kind: recommendation
    statement: Select clean fresh flowers; discard moldy, dirt-covered or soil-contact flowers.
    applicability:
      conditions: Saffron flower selection.
    evidence:
    - source_id: uvm-bmp
      relation: supports
      locator: p. 1, Flower Harvest — Hygiene
  - id: hold
    kind: recommendation
    statement: Spread flowers shallowly in a clean ventilated container; keep them covered and cool.
    applicability:
      conditions: Saffron before separation.
    evidence:
    - source_id: uvm-bmp
      relation: supports
      locator: p. 1, Collection and Holding & Transfer
  - id: separate
    kind: recommendation
    statement: Use tweezers to remove the red stigmas, excluding the paler upright stamens.
    applicability:
      conditions: Identified Crocus sativus flowers for culinary stigmas.
    evidence:
    - source_id: rhs-saffron
      relation: supports
      locator: Harvesting saffron
  - id: timing
    kind: recommendation
    statement: Separate stigmas within a few hours if possible; refrigerate delayed flowers and aim to
      finish within 24 hours of harvest.
    applicability:
      conditions: Post-harvest handling, not a validated maximum storage life.
    evidence:
    - source_id: uvm-bmp
      relation: supports
      locator: p. 1, Separation
    quantity:
      property: separation_target_limit
      unit: hour
      value: 24
      basis: UVM target after harvest when immediate separation is impossible.
  relations:
  - predicate: applies_to
    target: /crops/saffron.md
---

# Harvest saffron flowers and stigmas


## Prerequisites

Confirmed [Crocus sativus](../crops/saffron.md), clean shallow collecting tray, clean tweezers, a clean separation area, and a ready [drying setup](dry-saffron.md). Do not harvest an unidentified autumn-flowering plant. Keep harvest lots separate by bed/date.

## Steps

<a id="hygiene"></a>
Wash hands and sanitize collection containers and work surfaces before handling saffron.[^uvm-bmp]

<a id="stage"></a>
Pick fully elongated flowers just beginning to open, after dew has dried and frost has thawed.[^uvm-harvest]

<a id="pick"></a>
Pinch or cut each flower at its base with thumbnail and forefinger, leaving the leaves; handle flowers gently.[^uvm-harvest]

<a id="reject"></a>
Select clean fresh flowers; discard moldy, dirt-covered or soil-contact flowers.[^uvm-bmp]

<a id="hold"></a>
Spread flowers shallowly in a clean ventilated container; keep them covered and cool.[^uvm-bmp]

<a id="separate"></a>
Use tweezers to remove the red stigmas, excluding the paler upright stamens.[^rhs-saffron]

<a id="timing"></a>
Separate stigmas within a few hours if possible; refrigerate delayed flowers and aim to finish within 24 hours of harvest.[^uvm-bmp]

## Follow-up

Move separated stigmas to [drying](dry-saffron.md) and retain the lot identifier. If flowers are becoming wilted or dirty before picking, compare the observed stage with visit frequency and weather; schedule the next inspection to catch fresh opening flowers. Discard contaminated flowers rather than trying to wash them into this route. Preserve the foliage for [seasonal corm growth](care-for-saffron.md#leaves).

The whole-flower method is used here; directly tweezing stigmas from standing flowers is a source-described alternative, not an additional proven labor-saving claim. Yield per bed, labor economics and uses for other flower parts are outside this procedure.


[^uvm-bmp]: [Skinner, Estrin, Ghalehgolabbehbahani and Wilson — Saffron Post-Harvest Handling Best Practice Recommendations, March 2023](https://www.uvm.edu/~saffron/pages/factsheets/SaffronBMPMar2023.pdf).
[^uvm-harvest]: [Skinner, Ghalehgolabbehbahani and Parker — Harvesting Saffron Flowers, August 2021](https://www.uvm.edu/~saffron/pages/factsheets/HarvestingSaffronAugust2021.pdf).
[^rhs-saffron]: [RHS Advice Team — How to grow saffron](https://www.rhs.org.uk/herbs/saffron).
