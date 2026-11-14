---
type: Guide
title: Naranjilla material and establishment decisions
description: Distinguish seed, hybrid and grafted material before applying Ecuadorian layout guidance.
status: draft
sources:
- id: iniap-establishment
  title: Pablo Viteri, Juan León, Wilson Vásquez, Jorge Revelo, Manuel Posso and Milton Hinojosa — chapter
    4, Manual del cultivo ecológico de la naranjilla, INIAP Manual Técnico 77, first edition 2010
  resource: https://repositorio.iniap.gob.ec/bitstreams/031aa62d-0df7-4d3e-bff0-a6330b743a1e/download
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: descriptive
    statement: INIAP distinguishes seed propagation of common juice varieties from cutting propagation
      of hybrids.
    applicability:
      conditions: INIAP 2010 Ecuadorian field-production guidance; distinguish common juice naranjilla,
        named hybrids and grafted material. Not a universal container or controlled-environment setting.
    evidence:
    - source_id: iniap-establishment
      relation: supports
      locator: Propagación del cultivo, printed p. 42 / PDF p. 14
  - id: hybrids
    kind: descriptive
    statement: The cutting-propagation section specifically names the Puyo and Palora hybrids.
    applicability:
      conditions: INIAP 2010 Ecuadorian field-production guidance; distinguish common juice naranjilla,
        named hybrids and grafted material. Not a universal container or controlled-environment setting.
    evidence:
    - source_id: iniap-establishment
      relation: supports
      locator: Propagación asexual o por estacas, printed p. 44 / PDF p. 16
  - id: seed-water
    kind: descriptive
    statement: The seedbed instructions call for frequent watering while avoiding waterlogging.
    applicability:
      conditions: INIAP 2010 Ecuadorian field-production guidance; distinguish common juice naranjilla,
        named hybrids and grafted material. Not a universal container or controlled-environment setting.
    evidence:
    - source_id: iniap-establishment
      relation: supports
      locator: Propagación sexual o por semilla, printed p. 43 / PDF p. 15
  - id: layout-factors
    kind: descriptive
    statement: INIAP makes planting distance depend on variety, management, topography, soil fertility
      and relative humidity.
    applicability:
      conditions: INIAP 2010 Ecuadorian field-production guidance; distinguish common juice naranjilla,
        named hybrids and grafted material. Not a universal container or controlled-environment setting.
    evidence:
    - source_id: iniap-establishment
      relation: supports
      locator: Distancias de plantación, printed p. 50 / PDF p. 22
  - id: juice-plants
    kind: descriptive
    statement: For juice naranjilla, INIAP gives 2 m between plants in its field layout.
    applicability:
      conditions: INIAP 2010 Ecuadorian field-production guidance; distinguish common juice naranjilla,
        named hybrids and grafted material. Not a universal container or controlled-environment setting.
    evidence:
    - source_id: iniap-establishment
      relation: supports
      locator: Distancias de plantación, printed p. 50 / PDF p. 22
    quantity:
      property: juice_naranjilla_in_row_spacing
      unit: m
      value: 2
      basis: INIAP Ecuadorian juice-naranjilla field layout, paired with 2.5 m rows.
  - id: juice-rows
    kind: descriptive
    statement: For juice naranjilla, INIAP gives 2.5 m between rows in the same layout.
    applicability:
      conditions: INIAP 2010 Ecuadorian field-production guidance; distinguish common juice naranjilla,
        named hybrids and grafted material. Not a universal container or controlled-environment setting.
    evidence:
    - source_id: iniap-establishment
      relation: supports
      locator: Distancias de plantación, printed p. 50 / PDF p. 22
    quantity:
      property: juice_naranjilla_row_spacing
      unit: m
      value: 2.5
      basis: INIAP Ecuadorian juice-naranjilla field layout, paired with 2 m between plants.
  - id: puyo
    kind: descriptive
    statement: For the Puyo hybrid, INIAP gives a 2 m by 2 m field layout.
    applicability:
      conditions: INIAP 2010 Ecuadorian field-production guidance; distinguish common juice naranjilla,
        named hybrids and grafted material. Not a universal container or controlled-environment setting.
    evidence:
    - source_id: iniap-establishment
      relation: supports
      locator: Distancias de plantación, printed p. 50 / PDF p. 22
    quantity:
      property: puyo_square_layout_spacing
      unit: m
      value: 2
      basis: Spacing along both dimensions of the source Puyo field layout.
  - id: palora
    kind: descriptive
    statement: For the Palora hybrid, INIAP gives a 2.5 m by 2.5 m field layout.
    applicability:
      conditions: INIAP 2010 Ecuadorian field-production guidance; distinguish common juice naranjilla,
        named hybrids and grafted material. Not a universal container or controlled-environment setting.
    evidence:
    - source_id: iniap-establishment
      relation: supports
      locator: Distancias de plantación, printed p. 50 / PDF p. 22
    quantity:
      property: palora_square_layout_spacing
      unit: m
      value: 2.5
      basis: Spacing along both dimensions of the source Palora field layout.
  - id: planting-weather
    kind: descriptive
    statement: INIAP recommends transplanting during the rainy period, preferably on cloudy days, to reduce
      plant dehydration.
    applicability:
      conditions: INIAP 2010 Ecuadorian field-production guidance; distinguish common juice naranjilla,
        named hybrids and grafted material. Not a universal container or controlled-environment setting.
    evidence:
    - source_id: iniap-establishment
      relation: supports
      locator: Plantación, printed p. 51 / PDF p. 23
  - id: collar
    kind: descriptive
    statement: INIAP places the plant collar slightly above the surrounding soil surface at transplanting.
    applicability:
      conditions: INIAP 2010 Ecuadorian field-production guidance; distinguish common juice naranjilla,
        named hybrids and grafted material. Not a universal container or controlled-environment setting.
    evidence:
    - source_id: iniap-establishment
      relation: supports
      locator: Plantación, printed p. 51 / PDF p. 23
---

# Naranjilla material and establishment decisions

This guide supports material selection and layout planning for the [naranjilla / lulo crop](../crops/naranjilla.md). It does not yet provide a complete nursery or transplanting procedure. The cited chapter is a 2010 Ecuadorian production manual; its regional recommendations need local site and planting-stock interpretation.

## Identify what will be planted

<a id="material"></a>
INIAP distinguishes seed propagation of common juice varieties from cutting propagation of hybrids.[^iniap-establishment]

<a id="hybrids"></a>
The cutting-propagation section specifically names the Puyo and Palora hybrids.[^iniap-establishment]

Ask the nursery or seed supplier for the species or named hybrid, propagation origin, and—if grafted—the rootstock and scion identity. Do not substitute a hybrid's cutting instructions for a seed lot, or assume an unidentified rootstock has the resistance reported for material in a research trial. No related wild Solanum is identified as food by this guide.

## Nursery evidence and missing decisions

<a id="seed-water"></a>
The seedbed instructions call for frequent watering while avoiding waterlogging.[^iniap-establishment]

The chapter describes seed extraction, seedbeds, nursery bags, cuttings and grafting, but interweaves older substrate and plant treatments. A complete modern nursery route still needs an appropriate clean substrate, treatment decisions if any, material-specific propagation details and local conditions. Do not extract its numerical growth intervals as guaranteed emergence or transplant dates. A wet, declining seedling is not diagnosed solely by the watering instruction; inspect drainage, roots and symptoms and obtain a local diagnosis before applying a treatment.

## Choose a material-specific field layout

<a id="layout-factors"></a>
INIAP makes planting distance depend on variety, management, topography, soil fertility and relative humidity.[^iniap-establishment]

<a id="juice-plants"></a>
For juice naranjilla, INIAP gives 2 m between plants in its field layout.[^iniap-establishment]

<a id="juice-rows"></a>
For juice naranjilla, INIAP gives 2.5 m between rows in the same layout.[^iniap-establishment]

<a id="puyo"></a>
For the Puyo hybrid, INIAP gives a 2 m by 2 m field layout.[^iniap-establishment]

<a id="palora"></a>
For the Palora hybrid, INIAP gives a 2.5 m by 2.5 m field layout.[^iniap-establishment]

These are three distinct source layouts, not alternative numbers to average. Mark both plant and row distances for the selected material and leave access for maintenance. The source specifically calls for wider layouts in fertile soils, greater row spacing on slopes and wider planting under high relative humidity, without giving a numerical adjustment rule. Obtain local guidance where those conditions make the base layout inappropriate. Do not invent an adjustment coefficient.

The distances do not establish minimum pot dimensions, greenhouse stocking rates, pruning responses or optimal yield. Keep seed-grown juice plants and the named hybrids separately labeled when comparing their subsequent growth. The historical Colombian guide's statement that optimal distances were not defined remains compatible with reporting these later regional recommendations; neither proves a global optimum.

## Planting cues and remaining dependencies

<a id="planting-weather"></a>
INIAP recommends transplanting during the rainy period, preferably on cloudy days, to reduce plant dehydration.[^iniap-establishment]

<a id="collar"></a>
INIAP places the plant collar slightly above the surrounding soil surface at transplanting.[^iniap-establishment]

Cloudy weather and a rainy season do not justify planting into waterlogged soil. The chapter's planting method removes the nursery bag and firms soil around roots, but its hole preparation and nutrition refer to chapter 5. The [nutrition chapter has now been inspected](naranjilla-nutrition-decisions.md); its soil-test and interpretation dependencies still require local amendment and nutrient decisions. Do not treat the retained collar instruction as a complete transplanting method for every root ball or graft union.

Use the [nutrition investigation](naranjilla-nutrition-decisions.md), [maintenance guide](naranjilla-maintenance-decisions.md) and local material instructions to complete the still-missing planting and moisture-management inputs. The separate [harvest task](../procedures/harvest-naranjilla.md) already covers one market-stage picking route. [Source inspection and exclusions](../sources/naranjilla-establishment-research.md).


[^iniap-establishment]: [Pablo Viteri, Juan León, Wilson Vásquez, Jorge Revelo, Manuel Posso and Milton Hinojosa — chapter 4, Manual del cultivo ecológico de la naranjilla, INIAP Manual Técnico 77, first edition 2010](https://repositorio.iniap.gob.ec/bitstreams/031aa62d-0df7-4d3e-bff0-a6330b743a1e/download).

A subsequent [supplier-based germination task](../procedures/germinate-naranjilla-seed.md) covers protected sowing and early assessment with a disclosed general hygiene adaptation. It does not complete potting on, hardening or graft propagation.

The [nursery-transition task](../procedures/pot-on-naranjilla-seedlings.md) now supplies an explicit general handling adaptation and crop-specific outdoor eligibility; it does not resolve graft propagation or final transplant inputs.

Next field task: [plant naranjilla and check establishment](../procedures/plant-naranjilla-in-ground.md), with local site, climate and soil/nutrient inputs required before starting.
