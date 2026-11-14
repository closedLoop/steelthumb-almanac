---
type: Guide
title: Plan common thyme from Swedish seed guidance
description: K590 sowing and spacing directions, winter planning and unresolved source conflicts.
status: draft
sources:
- id: runaberg-thyme-k590
  title: Runåbergs fröer — Timjan, ekofrö, article K590; date unspecified
  resource: https://www.runabergsfroer.se/?p=594
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Runåbergs advises shallow indoor sowing in April and outdoor planting after frost risk
      has passed.
    applicability:
      conditions: Runåbergs Swedish common-thyme seed listing K590; supplier directions, not independent
        regional performance data.
    evidence:
    - source_id: runaberg-thyme-k590
      relation: supports
      locator: Odlingsråd — Sådd
  - id: depth
    kind: recommendation
    statement: The K590 product attributes specify a sowing depth of 0.2 cm.
    applicability:
      conditions: Runåbergs Swedish common-thyme seed listing K590; supplier directions, not independent
        regional performance data.
    evidence:
    - source_id: runaberg-thyme-k590
      relation: supports
      locator: Attributes — Sådjup
    quantity:
      property: sowing_depth
      unit: cm
      value: 0.2
      basis: Supplier K590 setting; differs from RHS uncovered sowing.
  - id: spacing
    kind: recommendation
    statement: The supplier gives 15–20 cm between plants.
    applicability:
      conditions: Runåbergs Swedish common-thyme seed listing K590; supplier directions, not independent
        regional performance data.
    evidence:
    - source_id: runaberg-thyme-k590
      relation: supports
      locator: Odlingsråd — Avstånd
    quantity:
      property: plant_spacing
      unit: cm
      min: 15
      max: 20
      basis: K590 supplier guidance, not combined with the RHS spacing range.
  - id: winter
    kind: recommendation
    statement: For northern growing areas, the supplier advises winter covering or keeping the plant indoors
      in a cool bright place.
    applicability:
      conditions: Runåbergs Swedish common-thyme seed listing K590; supplier directions, not independent
        regional performance data.
    evidence:
    - source_id: runaberg-thyme-k590
      relation: supports
      locator: Odlingsråd — Sådd, second sentence
---

# Plan common thyme from Swedish seed guidance

The Swedish Runåbergs listing identifies its K590 seed as Thymus vulgaris. Use this guide to select a local plan for [common thyme](../crops/thyme.md); the product name does not establish a distinct named cultivar. Translation of the Swedish growing directions is editorial.

<a id="season"></a>
Runåbergs advises shallow indoor sowing in April and outdoor planting after frost risk has passed.[^runaberg-thyme-k590]

<a id="depth"></a>
The K590 product attributes specify a sowing depth of 0.2 cm.[^runaberg-thyme-k590]

<a id="spacing"></a>
The supplier gives 15–20 cm between plants.[^runaberg-thyme-k590]

<a id="winter"></a>
For northern growing areas, the supplier advises winter covering or keeping the plant indoors in a cool bright place.[^runaberg-thyme-k590]

## Keep source routes distinct

The [RHS indoor method](../procedures/sow-thyme-indoors.md) supplies substrate, temperature and potting-stage details missing from this listing, but combining them with the Swedish calendar is an editorial adaptation, not a tested supplier protocol. RHS leaves seed uncovered; K590 specifies shallow cover. Do not average these depths or present them as identical. Likewise, use the selected source's plant spacing rather than a new blended range.

The supplier's descriptive prose says perennial while the attribute Årighet says annual. Retain the [established perennial crop identity](../crops/thyme.md#identity); ask the supplier to clarify the catalog attribute if it affects stock selection. Winter advice lacks a temperature threshold, cover material and ventilation/removal instructions. It therefore supports planning, not a complete winter-protection procedure or a guarantee across Sweden. Resolve local frost exposure and shelter design before relying on it.

Use the [planting task](../procedures/plant-thyme.md) for its explicitly UK-scoped physical planting guidance, with [care](../procedures/tend-thyme.md) and [picking](../procedures/harvest-thyme.md) as reachable tasks. Record any regional adaptation and outcome separately. Seedling hardening, indoor winter temperature/light, feed and local field performance remain open. [Source notes](../sources/thyme-research.md).


[^runaberg-thyme-k590]: [Runåbergs fröer — Timjan, ekofrö, article K590; date unspecified](https://www.runabergsfroer.se/?p=594).
