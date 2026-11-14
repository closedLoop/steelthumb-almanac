---
type: Cultivar
title: Radicchio Leonardo F1
description: Supplier head form and explicitly based maturity estimate for a named radicchio.
status: draft
sources:
- id: johnny-leonardo
  title: Johnny’s Selected Seeds — Leonardo F1, 2555.51
  resource: https://www.johnnyseeds.com/vegetables/chicory/radicchio/leonardo-f1-radicchio-seed-2555.51.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: form
    kind: descriptive
    statement: Leonardo is an F1 Chioggia type with dense heads described as 4–5 inches in diameter.
    applicability:
      conditions: Johnny’s Leonardo F1 radicchio product 2555.51; supplier descriptions, not local performance
        trials.
    evidence:
    - source_id: johnny-leonardo
      relation: supports
      locator: Quick Facts — Hybrid Status; product description
    quantity:
      property: described_head_diameter
      unit: in
      min: 4
      max: 5
      basis: Supplier cultivar description, not a required harvest size.
  - id: maturity
    kind: recommendation
    statement: The listed 65-day maturity is measured from cool-weather or spring transplanting.
    applicability:
      conditions: Johnny’s Leonardo F1 radicchio product 2555.51; supplier descriptions, not local performance
        trials.
    evidence:
    - source_id: johnny-leonardo
      relation: supports
      locator: Quick Facts — 65 days; Growing Information — DAYS TO MATURITY
    quantity:
      property: maturity_interval
      unit: day
      value: 65
      basis: From cool-weather/spring transplanting.
  - id: adjustments
    kind: recommendation
    statement: The supplier subtracts 10–14 days for warm-weather transplanting and adds about 14 days
      for direct sowing.
    applicability:
      conditions: Johnny’s Leonardo F1 radicchio product 2555.51; supplier descriptions, not local performance
        trials.
    evidence:
    - source_id: johnny-leonardo
      relation: supports
      locator: Growing Information — DAYS TO MATURITY
    quantity:
      property: warm_weather_maturity_reduction
      unit: day
      min: 10
      max: 14
      basis: From transplant-based estimate; direct-sown addition is about 14 days.
  relations:
  - predicate: cultivar_of
    target: /crops/radicchio.md
---

# Radicchio Leonardo F1

<a id="form"></a>
Leonardo is an F1 Chioggia type with dense heads described as 4–5 inches in diameter.[^johnny-leonardo]

<a id="maturity"></a>
The listed 65-day maturity is measured from cool-weather or spring transplanting.[^johnny-leonardo]

<a id="adjustments"></a>
The supplier subtracts 10–14 days for warm-weather transplanting and adds about 14 days for direct sowing.[^johnny-leonardo]

Use the crop-specific Growing Information basis above; the page’s generic maturity tooltip is not authoritative for this crop. These are planning estimates, not measured local outcomes. No comparative bolting superiority, winter survival guarantee, certification or shipping claim is adopted.

[Radicchio hub](../crops/radicchio.md) · [Transplant route](../procedures/transplant-radicchio.md) · [UK direct-sown alternative](../procedures/sow-radicchio.md) · [Harvest](../procedures/harvest-radicchio.md). The UK route is an explicit regional transfer, not a Leonardo trial. The [Washington winter trial](../guides/radicchio-washington-winter-evidence.md#leonardo) adds historical evidence from a different seed supplier; current local performance, named container depth and protected/soilless systems remain untested. [Sources](../sources/radicchio-research.md).


[^johnny-leonardo]: [Johnny’s Selected Seeds — Leonardo F1, 2555.51](https://www.johnnyseeds.com/vegetables/chicory/radicchio/leonardo-f1-radicchio-seed-2555.51.html).
