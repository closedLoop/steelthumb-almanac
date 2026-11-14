---
type: Procedure
title: Pinch and harvest Burgundy broccoli
description: Named pinching decision and repeated physical shoot harvest.
status: draft
sources:
- id: johnnys-burgundy
  title: Johnny’s Selected Seeds — Burgundy F1, product 3460
  resource: https://www.johnnyseeds.com/featured/burgundy-f1-broccoli-seed-3460.html?cgid=featured
- id: johnnys-mini-8304
  title: Johnny’s Selected Seeds — Mini Broccoli Production, sheet 8304
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwf8cc89c2/assets/information/8304-broccoli-early-sprouting-production.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pinch
    kind: recommendation
    statement: For Burgundy, pinch the initial head as soon as it forms.
    applicability:
      conditions: Burgundy F1 sprouting broccoli in soil beds; supplier direct-sowing branch, local season
        and fertility plan required.
    evidence:
    - source_id: johnnys-burgundy
      relation: supports
      locator: Product description (Pinching recommended); Growing Information — Crop Maintenance
  - id: pick
    kind: recommendation
    statement: Before buds open, harvest shoots with 4–8 inches of stem.
    applicability:
      conditions: Burgundy F1 sprouting broccoli in soil beds; supplier direct-sowing branch, local season
        and fertility plan required.
    evidence:
    - source_id: johnnys-burgundy
      relation: supports
      locator: Growing Information — Harvest
    quantity:
      property: harvest_stem_length
      unit: in
      min: 4
      max: 8
      basis: Shoot stem included at picking; not whole plant height.
  - id: snap
    kind: recommendation
    statement: The mini-broccoli sheet recommends snapping side shoots by hand and trimming as needed
      to avoid knife damage to developing buds or the main stem.
    applicability:
      conditions: Burgundy F1 sprouting broccoli in soil beds; supplier direct-sowing branch, local season
        and fertility plan required.
    evidence:
    - source_id: johnnys-mini-8304
      relation: supports
      locator: PDF page 1, Harvest
  - id: repeat
    kind: recommendation
    statement: Check for harvestable side shoots every 2–3 days in warm weather or 5–7 days in cool weather.
    applicability:
      conditions: Burgundy F1 sprouting broccoli in soil beds; supplier direct-sowing branch, local season
        and fertility plan required.
    evidence:
    - source_id: johnnys-burgundy
      relation: supports
      locator: Growing Information — Harvest
    quantity:
      property: warm_weather_harvest_interval
      unit: day
      min: 2
      max: 3
      basis: Warm-weather side-shoot picking; cool-weather interval 5–7 days.
  relations:
  - predicate: applies_to
    target: /crops/sprouting-broccoli.md
---

# Pinch and harvest Burgundy broccoli

Use identified [Burgundy](../cultivars/broccoli-burgundy.md), with plants established by an applicable route such as [direct sowing](sow-burgundy-broccoli.md). Observe developing heads and closed flower buds; colour alone is not a readiness test.

<a id="pinch"></a>
For Burgundy, pinch the initial head as soon as it forms.[^johnnys-burgundy]

<a id="pick"></a>
Before buds open, harvest shoots with 4–8 inches of stem.[^johnnys-burgundy]

<a id="snap"></a>
The mini-broccoli sheet recommends snapping side shoots by hand and trimming as needed to avoid knife damage to developing buds or the main stem.[^johnnys-mini-8304]

<a id="repeat"></a>
Check for harvestable side shoots every 2–3 days in warm weather or 5–7 days in cool weather.[^johnnys-burgundy]

## Observe the response

Editorial follow-up: record the initial pinch and subsequent shoot formation and picking. If shoots remain absent, distinguish an unpinched initial head from failure to form any head; review the cultivar label, seasonal temperatures, moisture and fertility. The [unresolved cold requirement](../cultivars/broccoli-burgundy.md#cold) prevents a definitive temperature diagnosis. No yield or response time is guaranteed.

This named route takes precedence over generic guidance to wait for a well-formed central spear. Pinching removes the small initial head; later shoot picking is a separate stage. Storage, preservation and food-safety procedures are outside this task. [Source scope](../sources/sprouting-broccoli-research.md#burgundy-route).


[^johnnys-burgundy]: [Johnny’s Selected Seeds — Burgundy F1, product 3460](https://www.johnnyseeds.com/featured/burgundy-f1-broccoli-seed-3460.html?cgid=featured).
[^johnnys-mini-8304]: [Johnny’s Selected Seeds — Mini Broccoli Production, sheet 8304](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwf8cc89c2/assets/information/8304-broccoli-early-sprouting-production.pdf).

[Sprouting broccoli crop hub](../crops/sprouting-broccoli.md).
