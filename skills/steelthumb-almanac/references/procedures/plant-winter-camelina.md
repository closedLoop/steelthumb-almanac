---
type: Procedure
title: Plant winter camelina using a scoped supplier route
description: Shallow establishment with separated supplier and Wisconsin timing guidance.
status: draft
sources:
- id: wi-camelina
  title: University of Wisconsin Extension — Winter Camelina
  resource: https://cropsandsoils.extension.wisc.edu/winter-camelina/
- id: fedco-camelina
  title: Fedco Seeds — Winter Camelina, item 8020
  resource: https://fedcoseeds.com/ogs/winter-camelina-8020
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: wisconsin-season
    kind: recommendation
    statement: Wisconsin Extension recommends winter camelina sowing in September to early October.
    applicability:
      conditions: Wisconsin winter branch; not a spring-type planting calendar.
    evidence:
    - source_id: wi-camelina
      relation: supports
      locator: Production, opening paragraph
  - id: supplier-season
    kind: recommendation
    statement: Fedco places its winter camelina sowing around the first autumn frost.
    applicability:
      conditions: Supplier item 8020; confirm local winter adaptation.
    evidence:
    - source_id: fedco-camelina
      relation: supports
      locator: Product description
  - id: depth
    kind: recommendation
    statement: Fedco specifies a maximum sowing depth of 0.5 inch for its winter camelina.
    applicability:
      conditions: Supplier item 8020; upper limit, not an optimum depth.
    evidence:
    - source_id: fedco-camelina
      relation: supports
      locator: Product description, Small seeds paragraph
    quantity:
      property: maximum_sowing_depth
      unit: in
      value: 0.5
      basis: Maximum soil cover specified by supplier.
  - id: rate
    kind: recommendation
    statement: Fedco gives a garden-area seeding rate of 0.25 pound per 1,000 square feet.
    applicability:
      conditions: Supplier item 8020; mass rate does not specify final plants per station.
    evidence:
    - source_id: fedco-camelina
      relation: supports
      locator: Product description and Quick Details
    quantity:
      property: seed_mass_rate
      unit: lb/1000 ft2
      value: 0.25
      basis: Supplier garden-area rate; not an exact conversion of its acre range.
  relations:
  - predicate: applies_to
    target: /crops/camelina.md
---

# Plant winter camelina using a scoped supplier route

Have labeled winter-type seed, a measured weed-managed plot, a fine scale, a shallow placement tool and water access. Confirm local suitability, drainage, exposure and soil-test nutrition. Record prior crops and any residual herbicide history with local agronomic advice before planting.

<a id="wisconsin-season"></a>
Wisconsin Extension recommends winter camelina sowing in September to early October.[^wi-camelina]

<a id="supplier-season"></a>
Fedco places its winter camelina sowing around the first autumn frost.[^fedco-camelina]

<a id="depth"></a>
Fedco specifies a maximum sowing depth of 0.5 inch for its winter camelina.[^fedco-camelina]

<a id="rate"></a>
Fedco gives a garden-area seeding rate of 0.25 pound per 1,000 square feet.[^fedco-camelina]

Editorial garden adaptation: measure the intended sown area, scale the supplier's area-based seed mass, distribute it evenly, incorporate within the stated shallow limit and firm for seed contact. Broadcast hand sowing is not a tested substitute for a calibrated drill; observe establishment and document the method. Neither this mass rate nor a guessed seed count establishes an optimum stand. Ask the supplier for method-specific directions when precision equipment is unavailable.

The supplier also lists an acre range that is not exactly equivalent to its small-area rate. Do not label one as an exact conversion of the other. This route retains the explicit small-area figure. Wisconsin calendar guidance is an independently scoped local branch, not proof that the supplier lot was tested there.

Check emergence, soil moisture, seed burial and residue coverage before resowing gaps. Obtain local watering and nutrition amounts; drought tolerance does not specify establishment irrigation. Spring types and winter types require separate evidence. [Care](care-for-camelina.md) · [Harvest plan](plan-camelina-harvest.md) · [Crop hub](../crops/camelina.md).


[^wi-camelina]: [University of Wisconsin Extension — Winter Camelina](https://cropsandsoils.extension.wisc.edu/winter-camelina/).
[^fedco-camelina]: [Fedco Seeds — Winter Camelina, item 8020](https://fedcoseeds.com/ogs/winter-camelina-8020).
