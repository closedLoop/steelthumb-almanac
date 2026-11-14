---
type: Procedure
title: Start Pinetree W558 jicama indoors
description: Product-scoped seed starting and transplant timing, with later root-production limits.
status: draft
sources:
- id: pinetree-w558
  title: Pinetree Garden Seeds — Jicama W558
  resource: https://www.superseeds.com/products/jicama
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: schedule
    kind: recommendation
    statement: Start W558 indoors 12–14 weeks before the local last frost.
    applicability:
      conditions: Pinetree Garden Seeds product W558, current web directions inspected 2026-09-28; indoor
        start for northern growers, not independent regional performance evidence.
    evidence:
    - source_id: pinetree-w558
      relation: supports
      locator: Sowing Indoors
    quantity:
      property: indoor_start_lead
      unit: week
      min: 12
      max: 14
      basis: Before local last frost; supplier directions, not a fixed month.
  - id: depth
    kind: recommendation
    statement: Sow W558 seed 1 inch deep in flats, cells or pots.
    applicability:
      conditions: Pinetree Garden Seeds product W558, current web directions inspected 2026-09-28; indoor
        start for northern growers, not independent regional performance evidence.
    evidence:
    - source_id: pinetree-w558
      relation: supports
      locator: Seed Sowing Depth; Sowing Indoors
    quantity:
      property: sowing_depth
      unit: in
      value: 1
      basis: W558 indoor seed route.
  - id: temperature
    kind: recommendation
    statement: Maintain soil at 70–80 °F for the indoor sowing route.
    applicability:
      conditions: Pinetree Garden Seeds product W558, current web directions inspected 2026-09-28; indoor
        start for northern growers, not independent regional performance evidence.
    evidence:
    - source_id: pinetree-w558
      relation: supports
      locator: Sowing Indoors
    quantity:
      property: indoor_seed_soil_temperature
      unit: degF
      min: 70
      max: 80
      basis: Soil temperature; separate general germination range in source is 70–85 °F.
  - id: transplant
    kind: recommendation
    statement: Transplant outdoors after the last frost, spacing plants 12 inches apart.
    applicability:
      conditions: Pinetree Garden Seeds product W558, current web directions inspected 2026-09-28; indoor
        start for northern growers, not independent regional performance evidence.
    evidence:
    - source_id: pinetree-w558
      relation: supports
      locator: Sowing Indoors
    quantity:
      property: transplant_spacing
      unit: in
      value: 12
      basis: Within-row plant spacing; row width not specified.
  relations:
  - predicate: applies_to
    target: /crops/jicama.md
---

# Start Pinetree W558 jicama indoors

For identified [jicama](../crops/jicama.md). Use the labeled W558 seed product and retain its packet and lot. Provide sowing containers, a soil thermometer and an indoor growing position. Nursery light, water amount, container size, hardening-off and transplant-readiness details are not fully specified by the inspected product page; obtain those instructions before starting. This is a partial nursery route, not a complete greenhouse crop protocol.

<a id="schedule"></a>
Start W558 indoors 12–14 weeks before the local last frost.[^pinetree-w558]

<a id="depth"></a>
Sow W558 seed 1 inch deep in flats, cells or pots.[^pinetree-w558]

<a id="temperature"></a>
Maintain soil at 70–80 °F for the indoor sowing route.[^pinetree-w558]

<a id="transplant"></a>
Transplant outdoors after the last frost, spacing plants 12 inches apart.[^pinetree-w558]

Keep the supplier's narrower indoor soil-temperature range separate from its broader germination heading. Seed soaking is mentioned by the supplier but is not required as an added step here. Track sowing, emergence and actual transplant date. Investigate failed emergence with the supplier using lot, temperature and moisture records; do not infer nonviability from the calendar alone.

The product title's “150 Days” lacks an explicit starting event and conditions and is not used as a guaranteed maturity interval. Post-transplant establishment depth, row width, support, fertility and regional root development still need a local route. Singapore care can inform research questions but is not a tested extension of this nursery protocol. See [regional limits](../sources/jicama-research.md).


[^pinetree-w558]: [Pinetree Garden Seeds — Jicama W558](https://www.superseeds.com/products/jicama).
