---
type: Procedure
title: Establish winter savory
description: Raise perennial savory transplants or begin with rooted nursery stock.
status: draft
sources:
- id: rhs-savory
  title: RHS Advice Team — How to Grow Savory
  resource: https://www.rhs.org.uk/herbs/savory/grow-your-own
- id: johnny-summer-savory
  title: 'Johnny’s Selected Seeds — Summer Savory: Key Growing Information'
  resource: https://www.johnnyseeds.com/growers-library/herbs/savory/summer-savory-key-growing-information.html
- id: johnny-winter-savory
  title: 'Johnny’s Selected Seeds — Winter Savory: Key Growing Information'
  resource: https://www.johnnyseeds.com/growers-library/herbs/savory/winter-savory-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seed
    kind: recommendation
    statement: Sow winter savory indoors 6–8 weeks before the last spring frost; press seed gently into
      the medium or sow shallowly with light access.
    applicability:
      conditions: Winter savory, Johnny’s temperate transplant route; local last spring frost required.
    evidence:
    - source_id: johnny-winter-savory
      relation: supports
      locator: 'Sowing: Transplant'
    quantity:
      property: sowing_lead_time
      unit: week
      min: 6
      max: 8
      basis: Before local last spring frost.
  - id: germination
    kind: descriptive
    statement: Johnny’s lists winter savory emergence in 7–14 days at 18–21°C.
    applicability:
      conditions: Winter savory, Johnny’s temperate transplant route; local last spring frost required.
    evidence:
    - source_id: johnny-winter-savory
      relation: supports
      locator: Days to Germination
    quantity:
      property: germination_temperature
      unit: degC
      min: 18
      max: 21
      basis: Source does not specify air versus medium temperature; emergence is a reported interval,
        not guarantee.
  - id: pot-on
    kind: recommendation
    statement: Pot winter savory seedlings individually at four true leaves.
    applicability:
      conditions: Winter savory, Johnny’s temperate transplant route; local last spring frost required.
    evidence:
    - source_id: johnny-winter-savory
      relation: supports
      locator: 'Sowing: Transplant'
    quantity:
      property: potting_stage
      unit: true_leaf
      value: 4
      basis: Excludes cotyledons.
  - id: field
    kind: recommendation
    statement: Set winter savory outside after the last spring frost, 8 inches apart in rows 12–18 inches
      apart.
    applicability:
      conditions: Winter savory, Johnny’s temperate transplant route; local last spring frost required.
    evidence:
    - source_id: johnny-winter-savory
      relation: supports
      locator: 'Sowing: Transplant'
    quantity:
      property: plant_spacing
      unit: in
      value: 8
      basis: Initial transplant layout; rows 12–18 inches apart.
  - id: site
    kind: recommendation
    statement: Use sun and light, well-drained soil for winter savory; Johnny’s describes a preference
      for somewhat alkaline soil.
    applicability:
      conditions: Winter savory, Johnny’s temperate transplant route; local last spring frost required.
    evidence:
    - source_id: johnny-winter-savory
      relation: supports
      locator: Light Preference; Soil Requirements
  relations:
  - predicate: applies_to
    target: /crops/winter-savory.md
---

# Establish winter savory

Have labeled Satureja montana seed, seed-starting medium, trays and individual pots. Retain the packet and local frost date. The source supplies no numeric seed-cover depth or pH target; its alkaline preference does not authorize unmeasured liming.

<a id="seed"></a>
Sow winter savory indoors 6–8 weeks before the last spring frost; press seed gently into the medium or sow shallowly with light access.[^johnny-winter-savory]

<a id="germination"></a>
Johnny’s lists winter savory emergence in 7–14 days at 18–21°C.[^johnny-winter-savory]

<a id="pot-on"></a>
Pot winter savory seedlings individually at four true leaves.[^johnny-winter-savory]

<a id="field"></a>
Set winter savory outside after the last spring frost, 8 inches apart in rows 12–18 inches apart.[^johnny-winter-savory]

<a id="site"></a>
Use sun and light, well-drained soil for winter savory; Johnny’s describes a preference for somewhat alkaline soil.[^johnny-winter-savory]

RHS adds regular seedling watering without overwatering and transfer only after plants are well rooted and growing strongly. It also requires acclimatizing indoor-grown plants before outdoor planting.[^rhs-savory] This nursery-care addition is a disclosed combination with the supplier settings, not one experimental protocol. Resolve a hardening schedule for current exposure before transfer; no fixed number of days is established here.

Use [planting depth and container setup](care-for-savory.md#plant) for rooted plants. A nursery purchase bypasses seed propagation but still needs acclimatization if raised indoors. After planting, inspect moisture and new growth, then follow [care](care-for-savory.md) and [harvest](harvest-savory-leaves.md). Ground spacing is an initial layout, not evidence for indefinite mature spacing or yield. Complete division/cutting propagation, regional winter survival and climate-controlled nursery controls remain open.

[Crop](../crops/winter-savory.md) · [Sources](../sources/savory-research.md).


[^rhs-savory]: [RHS Advice Team — How to Grow Savory](https://www.rhs.org.uk/herbs/savory/grow-your-own).
[^johnny-summer-savory]: [Johnny’s Selected Seeds — Summer Savory: Key Growing Information](https://www.johnnyseeds.com/growers-library/herbs/savory/summer-savory-key-growing-information.html).
[^johnny-winter-savory]: [Johnny’s Selected Seeds — Winter Savory: Key Growing Information](https://www.johnnyseeds.com/growers-library/herbs/savory/winter-savory-key-growing-information.html).
