---
type: Procedure
title: Start Hot Paper Lantern seedlings
description: Named supplier seedling route with separate germination and post-emergence conditions.
status: draft
sources:
- id: johnny-paper-lantern
  title: Johnny’s Selected Seeds — Hot Paper Lantern, product 2343G
  resource: https://www.johnnyseeds.com/vegetables/peppers/hot-peppers/hot-paper-lantern-organic-habanero-pepper-seed-2343G.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Sow ¼ inch deep about eight weeks before transplanting; keep the sowing medium at 80–90°F.
    applicability:
      conditions: Supplier general pepper directions presented on Hot Paper Lantern page; no cold-treatment
        branch.
    evidence:
    - source_id: johnny-paper-lantern
      relation: supports
      locator: Growing Information — Transplanting
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: Nursery seed cover; eight-week lead and 80–90°F medium retained in statement.
  - id: pot-up
    kind: recommendation
    statement: At first true leaves, move seedlings into 2-inch cells or 4-inch pots; grow near 70°F days
      and 60°F nights.
    applicability:
      conditions: Post-emergence nursery air temperatures, not germination medium temperatures.
    evidence:
    - source_id: johnny-paper-lantern
      relation: supports
      locator: Growing Information — Transplanting
    quantity:
      property: nursery_day_temperature
      unit: degF
      value: 70
      basis: Approximate air temperature after potting; night 60°F.
  - id: outdoors
    kind: recommendation
    statement: Transplant after frost, into warm soil and settled weather; suitable seedlings have buds
      but no open flowers.
    applicability:
      conditions: Supplier outdoor transplant readiness; not a fixed global calendar.
    evidence:
    - source_id: johnny-paper-lantern
      relation: supports
      locator: Growing Information — Transplanting
  relations:
  - predicate: applies_to
    target: /crops/capsicum-chinense-peppers.md
---

# Start Hot Paper Lantern seedlings

Use labeled Hot Paper Lantern seed, a draining seed flat and propagation medium, nursery pots, water, light and equipment to measure medium and air temperatures. This task is for [Capsicum chinense fruit production](../crops/capsicum-chinense-peppers.md). Keep the packet and sowing date.

<a id="sow"></a>
Sow ¼ inch deep about eight weeks before transplanting; keep the sowing medium at 80–90°F.[^johnny-paper-lantern]

<a id="pot-up"></a>
At first true leaves, move seedlings into 2-inch cells or 4-inch pots; grow near 70°F days and 60°F nights.[^johnny-paper-lantern]

<a id="outdoors"></a>
Transplant after frost, into warm soil and settled weather; suitable seedlings have buds but no open flowers.[^johnny-paper-lantern]

The eight-week lead is planning guidance rather than a promise of transplant readiness. The source’s March calendar is not transferred to other climates. Editorial nursery checks: keep medium from drying or remaining saturated, inspect emergence and root condition, and obtain local propagation advice if seedlings collapse. Slow emergence warrants checking measured medium temperature and seed condition before discarding the batch; no exact germination deadline was established here.

Before outdoor placement, acclimate plants gradually following an appropriate local hardening protocol; that full protocol is not supplied here. [Site and care orientation](../guides/capsicum-chinense-growing.md) covers the next decisions. Do not adopt the supplier’s optional cold-treatment experiment or pesticide directions from this condensed route. Nutrition and lighting intensity still need medium/product and nursery-specific instructions. [Evidence](../sources/capsicum-chinense-research.md).


[^johnny-paper-lantern]: [Johnny’s Selected Seeds — Hot Paper Lantern, product 2343G](https://www.johnnyseeds.com/vegetables/peppers/hot-peppers/hot-paper-lantern-organic-habanero-pepper-seed-2343G.html).
