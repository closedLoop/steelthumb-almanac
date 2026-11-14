---
type: Cultivar
title: Windsor fava bean
description: Supplier-scoped Windsor identity, habit and distinct spring/fall maturity clocks.
status: draft
sources:
- id: wcs-windsor
  title: West Coast Seeds — Windsor, BN150
  resource: https://www.westcoastseeds.com/products/windsor
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selection
    kind: descriptive
    statement: West Coast Seeds lists Windsor (BN150) as an open-pollinated food-purpose broad bean.
    applicability:
      conditions: West Coast Seeds Windsor BN150 instructions; regional adaptation requires local season
        and packet checks.
    evidence:
    - source_id: wcs-windsor
      relation: supports
      locator: Seed type; Product Details
  - id: height
    kind: descriptive
    statement: The supplier describes Windsor plants as 90–120 cm tall.
    applicability:
      conditions: West Coast Seeds Windsor BN150 instructions; regional adaptation requires local season
        and packet checks.
    evidence:
    - source_id: wcs-windsor
      relation: supports
      locator: Product Details
    quantity:
      property: plant_height
      unit: cm
      min: 90
      max: 120
      basis: Supplier description, not measured local performance.
  - id: spring-clock
    kind: descriptive
    statement: The supplier estimates 85 days to maturity for spring-sown Windsor, counted from direct
      sowing.
    applicability:
      conditions: West Coast Seeds Windsor BN150 instructions; regional adaptation requires local season
        and packet checks.
    evidence:
    - source_id: wcs-windsor
      relation: supports
      locator: Product Details; How to Grow Beans, Step 4
    quantity:
      property: maturity_interval
      unit: day
      value: 85
      basis: Spring direct sowing; supplier estimate, harvest stage not precisely defined.
  - id: fall-clock
    kind: descriptive
    statement: The supplier estimates six months to maturity for fall-sown Windsor.
    applicability:
      conditions: West Coast Seeds Windsor BN150 instructions; regional adaptation requires local season
        and packet checks.
    evidence:
    - source_id: wcs-windsor
      relation: supports
      locator: Product Details; How to Grow Beans, Step 4
    quantity:
      property: maturity_interval
      unit: month
      value: 6
      basis: Fall direct sowing in suitable conditions; not a universal winter calendar.
  relations:
  - predicate: cultivar_of
    target: /crops/fava-bean.md
---

# Windsor fava bean

<a id="selection"></a>
West Coast Seeds lists Windsor (BN150) as an open-pollinated food-purpose broad bean.[^wcs-windsor]

<a id="height"></a>
The supplier describes Windsor plants as 90–120 cm tall.[^wcs-windsor]

<a id="spring-clock"></a>
The supplier estimates 85 days to maturity for spring-sown Windsor, counted from direct sowing.[^wcs-windsor]

<a id="fall-clock"></a>
The supplier estimates six months to maturity for fall-sown Windsor.[^wcs-windsor]

Cultivar of [fava bean](../crops/fava-bean.md). Use [planting](../procedures/plant-fava-bean.md), [care](../procedures/care-for-fava-bean.md) and observed [harvest readiness](../procedures/harvest-fava-bean.md). Retain supplier and lot; this page does not demonstrate equivalence among every seed lot sold as Windsor. Do not assign this tall selection the dwarf-pot route without additional evidence.

The estimates do not specify a trial location, weather series or exact edible maturity endpoint. No local yield, frost-survival guarantee, disease-resistance rating or plants-per-pot optimum is adopted. [Source limits](../sources/fava-bean-research.md).


[^wcs-windsor]: [West Coast Seeds — Windsor, BN150](https://www.westcoastseeds.com/products/windsor).
