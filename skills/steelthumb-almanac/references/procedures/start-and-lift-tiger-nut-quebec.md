---
type: Procedure
title: 'Start and lift tiger nut: Quebec supplier route'
description: Supplier establishment and physical harvest tasks; intervening care remains incomplete.
status: draft
sources:
- id: catherine
  title: Le potager ornemental de Catherine — Tiger nut
  resource: https://www.potagerornemental.com/en/produit/tiger-nut/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: start
    kind: recommendation
    statement: The supplier recommends indoor starting 3–6 weeks before the frost-free planting opportunity,
      or direct planting after frost risk.
    applicability:
      conditions: Directions for Catherine’s unnamed cultivated tiger-nut stock in its Quebec growing
        context.
    evidence:
    - source_id: catherine
      relation: supports
      locator: Description, Direct sowing paragraph
    quantity:
      property: indoor_start_lead
      unit: week
      min: 3
      max: 6
      basis: Before outdoor planting after frost risk; supplier stock.
  - id: depth
    kind: recommendation
    statement: Plant 2 cm deep, with 40 cm between plants.
    applicability:
      conditions: Directions for Catherine’s unnamed cultivated tiger-nut stock in its Quebec growing
        context.
    evidence:
    - source_id: catherine
      relation: supports
      locator: Description, Direct sowing paragraph
    quantity:
      property: planting_depth
      unit: cm
      value: 2
      basis: Supplier planting depth; top/base datum unspecified.
  - id: emergence
    kind: recommendation
    statement: The supplier reports emergence in 7–30 days at 28–30°C.
    applicability:
      conditions: Directions for Catherine’s unnamed cultivated tiger-nut stock in its Quebec growing
        context.
    evidence:
    - source_id: catherine
      relation: supports
      locator: Description, Germinates best sentence
    quantity:
      property: emergence_interval
      unit: d
      min: 7
      max: 30
      basis: After planting at the stated germination temperature; not maturity.
  - id: lift
    kind: recommendation
    statement: In autumn when leaves are dry, or immediately after frost, loosen the soil with a fork,
      lift plants and collect attached tubers.
    applicability:
      conditions: Directions for Catherine’s unnamed cultivated tiger-nut stock in its Quebec growing
        context.
    evidence:
    - source_id: catherine
      relation: supports
      locator: Note, first paragraph
  - id: clean
    kind: descriptive
    statement: The grower cleans harvested tubers immediately and spreads wet tubers in front of a fan.
    applicability:
      conditions: Directions for Catherine’s unnamed cultivated tiger-nut stock in its Quebec growing
        context.
    evidence:
    - source_id: catherine
      relation: supports
      locator: Note, cleaning paragraph
  relations:
  - predicate: applies_to
    target: /crops/tiger-nut.md
---

# Start and lift tiger nut: Quebec supplier route

## Scope and prerequisites

Use the supplier's labeled food-crop stock, a way to assess frost risk and germination temperature, planting medium/bed, a fork and a collection surface. Confirm with the supplier that the planting material is tubers: its shop uses the category “seeds” without distinguishing botanical seed in the sowing paragraph. Obtain its medium, watering, feeding and transplant directions before starting; this page is not a complete season-long care route.

## Establish

<a id="start"></a>
The supplier recommends indoor starting 3–6 weeks before the frost-free planting opportunity, or direct planting after frost risk.[^catherine]

<a id="depth"></a>
Plant 2 cm deep, with 40 cm between plants.[^catherine]

<a id="emergence"></a>
The supplier reports emergence in 7–30 days at 28–30°C.[^catherine]

Depth datum and indoor cell size are unspecified. Editorial follow-up: record planting date, material, temperature and first shoots. If emergence has not occurred by the stated interval, compare actual conditions with the supplied directions and refer the lot to the supplier before changing treatment; no supported soaking or dormancy-breaking recipe was established.

## Lift and separate

<a id="lift"></a>
In autumn when leaves are dry, or immediately after frost, loosen the soil with a fork, lift plants and collect attached tubers.[^catherine]

<a id="clean"></a>
The grower cleans harvested tubers immediately and spreads wet tubers in front of a fan.[^catherine]

Editorial follow-up: inspect the disturbed soil for detached tubers and record losses or damage. The supplier's pressure-washing and garage-curing details are not validated food-processing or storage endpoints here. Pot dimensions, count, medium and care remain unspecified despite the supplier's positive container description. Do not silently fill them with another region's trial settings. Return to the [crop hub](../crops/tiger-nut.md).


[^catherine]: [Le potager ornemental de Catherine — Tiger nut](https://www.potagerornemental.com/en/produit/tiger-nut/).
