---
type: Procedure
title: Establish and care for skirret crowns
description: Partial UK ground route requiring planting-stock depth and timing instructions.
status: draft
sources:
- id: iv-skirret
  title: Incredible Vegetables — Skirrets, the long forgotten vegetable
  resource: https://incrediblevegetables.co.uk/skirrets-the-long-forgotten-vegetable/
- id: rhs-skirret
  title: RHS — Sium sisarum
  resource: https://www.rhs.org.uk/plants/82232/sium-sisarum/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: descriptive
    statement: Incredible Vegetables offers a one-year-old rooted crown as an alternative to starting
      skirret from seed.
    applicability:
      conditions: Supplier UK route; age refers to purchased stock, not a guaranteed harvest interval.
    evidence:
    - source_id: iv-skirret
      relation: supports
      locator: How to grow Skirrets, first paragraph
    quantity:
      property: starting_crown_age
      unit: year
      value: 1
      basis: Supplier example of established planting material.
  - id: site
    kind: recommendation
    statement: Choose sunny ground with deep, fertile, moisture-retentive soil that drains well.
    applicability:
      conditions: RHS UK cultivated root crop.
    evidence:
    - source_id: rhs-skirret
      relation: supports
      locator: Growing Conditions; Cultivation
  - id: spacing
    kind: recommendation
    statement: Space skirret plants about 30 cm apart.
    applicability:
      conditions: Supplier UK planting guidance; no separate commercial row width specified.
    evidence:
    - source_id: iv-skirret
      relation: supports
      locator: How to grow Skirrets, first paragraph
    quantity:
      property: plant_spacing
      unit: cm
      value: 30
      basis: Approximate spacing between plants.
  - id: water
    kind: recommendation
    statement: Water during dry spells when growing skirret for root harvest.
    applicability:
      conditions: UK soil-grown crop; no fixed volume or frequency established.
    evidence:
    - source_id: rhs-skirret
      relation: supports
      locator: Cultivation
  relations:
  - predicate: applies_to
    target: /crops/skirret.md
---

# Establish and care for skirret crowns

Gather labeled rooted [skirret](../crops/skirret.md) stock, its planting directions, measuring tools and water. Obtain the supplier's planting depth and suitable planting season for that stock before planting: the inspected pages do not resolve these inputs. This is a partial establishment route, not a complete seed protocol.

<a id="material"></a>
Incredible Vegetables offers a one-year-old rooted crown as an alternative to starting skirret from seed.[^iv-skirret]

<a id="site"></a>
Choose sunny ground with deep, fertile, moisture-retentive soil that drains well.[^rhs-skirret]

<a id="spacing"></a>
Space skirret plants about 30 cm apart.[^iv-skirret]

<a id="water"></a>
Water during dry spells when growing skirret for root harvest.[^rhs-skirret]

Editorial sequence: prepare the selected bed, mark the spacing, and plant at the depth specified for the delivered crown. Label its source, age and planting date. Inspect soil moisture during growth and apply the dry-spell instruction. Fertilizer formulation, dose and schedule are unresolved; obtain a soil-based recommendation before adding a product. Generic liquid-feed advice does not supply those settings.

<a id="investigate"></a>
## Investigate woody roots

At [harvest](harvest-divide-skirret.md), distinguish a fibrous center from small but otherwise usable roots. Record crown age, recent drying and the identity of each plant. Compare later harvests from retained stock; age and water history are checks, not a diagnosis that excludes genetic differences or promises to soften existing roots. The sources give no controlled test separating these causes. Unexpected decay or tissue damage needs a separate diagnosis.

Container depth, transplant readiness of newly rooted offsets, nutrient programs and wider regional calendars need further evidence. [Source limits](../sources/skirret-research.md).


[^iv-skirret]: [Incredible Vegetables — Skirrets, the long forgotten vegetable](https://incrediblevegetables.co.uk/skirrets-the-long-forgotten-vegetable/).
[^rhs-skirret]: [RHS — Sium sisarum](https://www.rhs.org.uk/plants/82232/sium-sisarum/details).
