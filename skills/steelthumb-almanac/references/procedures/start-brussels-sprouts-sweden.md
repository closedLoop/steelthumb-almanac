---
type: Procedure
title: 'Establish Brussels sprouts: Swedish supplier branch'
description: Runåbergs sowing and transplant method with cold and nitrogen cautions.
status: draft
sources:
- id: runaberg-brussels
  title: Runåbergs fröer — Brysselkål, crop-growing guidance; date unspecified, inspected September 28,
    2026
  resource: https://www.runabergsfroer.se/?m=136
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Sow sparsely indoors or in a propagation frame about 1 cm deep, four to six weeks before
      planned transplanting.
    applicability:
      conditions: Swedish supplier guidance for Brussels sprouts; local transplant date and cultivar must
        be selected, not a universal Sweden-wide calendar.
    evidence:
    - source_id: runaberg-brussels
      relation: supports
      locator: SÅDD
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: Approximate seed-cover depth; nursery interval retained in statement.
  - id: nursery
    kind: recommendation
    statement: After emergence, keep seedlings bright, cool and airy; avoid prolonged temperatures below
      14 °C.
    applicability:
      conditions: Swedish supplier guidance for Brussels sprouts; local transplant date and cultivar must
        be selected, not a universal Sweden-wide calendar.
    evidence:
    - source_id: runaberg-brussels
      relation: supports
      locator: SÅDD
    quantity:
      property: prolonged_low_temperature_boundary
      unit: degC
      value: 14
      basis: Supplier nursery caution, not a lethal temperature or winter hardiness rating.
  - id: harden
    kind: recommendation
    statement: Harden gradually and transplant when frost risk has largely passed, setting seedlings slightly
      deeper and firming the soil.
    applicability:
      conditions: Swedish supplier guidance for Brussels sprouts; local transplant date and cultivar must
        be selected, not a universal Sweden-wide calendar.
    evidence:
    - source_id: runaberg-brussels
      relation: supports
      locator: SÅDD, second paragraph
  - id: layout
    kind: recommendation
    statement: Allow 45–60 cm between plants and up to 70 cm between rows.
    applicability:
      conditions: Swedish supplier guidance for Brussels sprouts; local transplant date and cultivar must
        be selected, not a universal Sweden-wide calendar.
    evidence:
    - source_id: runaberg-brussels
      relation: supports
      locator: AVSTÅND
    quantity:
      property: within_row_spacing
      unit: cm
      min: 45
      max: 60
      basis: Supplier field spacing; row value is an upper value in source, not a specified minimum.
  - id: nitrogen
    kind: recommendation
    statement: Runåbergs warns that excessive nitrogen can leave sprouts small or loose and increase cold
      sensitivity.
    applicability:
      conditions: Swedish supplier guidance for Brussels sprouts; local transplant date and cultivar must
        be selected, not a universal Sweden-wide calendar.
    evidence:
    - source_id: runaberg-brussels
      relation: supports
      locator: Opening cultivation paragraph
  relations:
  - predicate: applies_to
    target: /crops/brussels-sprouts.md
---

# Establish Brussels sprouts: Swedish supplier branch

Use labeled [Brussels sprout](../crops/brussels-sprouts.md) seed and a cultivar suited to the actual Swedish site and harvest plan. Identify the local outdoor planting window first; this source gives a relative nursery interval instead of assigning one calendar to the entire country. Prepare a nursery medium, light and temperature monitoring, and a soil/product-specific nutrient plan.

## Sow and manage the nursery

<a id="sow"></a>
Sow sparsely indoors or in a propagation frame about 1 cm deep, four to six weeks before planned transplanting.[^runaberg-brussels]

<a id="nursery"></a>
After emergence, keep seedlings bright, cool and airy; avoid prolonged temperatures below 14 °C.[^runaberg-brussels]

The source's low-temperature caution concerns the seedling stage; it does not contradict tolerance of frost by mature crops. Exact nursery irrigation, medium and feed settings remain inputs. Record sowing date, emergence, temperature and seedling form; no universal germination or harvest promise is made.

## Transplant and maintain

<a id="harden"></a>
Harden gradually and transplant when frost risk has largely passed, setting seedlings slightly deeper and firming the soil.[^runaberg-brussels]

<a id="layout"></a>
Allow 45–60 cm between plants and up to 70 cm between rows.[^runaberg-brussels]

<a id="nitrogen"></a>
Runåbergs warns that excessive nitrogen can leave sprouts small or loose and increase cold sensitivity.[^runaberg-brussels]

Slightly deeper is the source's qualitative placement, not an invented centimetre setting. Keep it separate from [Minnesota's same-level route](start-brussels-sprouts-minnesota.md). Choose a workable row width for the actual cultivar and access needs; the stated upper value alone does not define a full bed plan. This procedure cannot supply a nitrogen dose without soil and product information.

For loose buds, review actual nitrogen inputs as well as heat and moisture using the [care investigation](tend-brussels-sprouts.md). Do not infer excess nitrogen from loose buds alone. Record the diagnosis and later bud development after a justified adjustment; no rescue dose or tightening of existing loose sprouts is promised.

Use the [individual-harvest task](harvest-brussels-sprouts.md) for its physical picking action; that is an explicit cross-source continuation. Before deciding to remove the growing tip, read the [single-harvest and winter-holding tradeoff](../guides/brussels-sprouts-sweden-harvest.md). Mature container geometry, overwintering limits, quantified feed and full plant-health diagnosis remain unresolved.


[^runaberg-brussels]: [Runåbergs fröer — Brysselkål, crop-growing guidance; date unspecified, inspected September 28, 2026](https://www.runabergsfroer.se/?m=136).
