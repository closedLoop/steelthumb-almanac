---
type: Crop
title: Small green cardamom
description: Seed-spice crop with a Malabar-type field branch and explicit protected-fruiting limits.
status: draft
sources:
- id: nparks-cardamom
  title: NParks — Elettaria cardamomum
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/8/6/8648
- id: board-large
  title: Spices Board — Cardamom (large)
  resource: https://indianspices.com/spice-catalog/cardamom-large.html
- id: rhs-cardamom
  title: RHS — Cardamom, synonym record Amomum cardamomum
  resource: https://www.rhs.org.uk/plants/186714/amomum-cardamomum-l-non-auct/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: True or small cardamom is Elettaria cardamomum.
    applicability:
      conditions: Cultivated small cardamom.
    evidence:
    - source_id: nparks-cardamom
      relation: supports
      locator: Name
  - id: large-cardamom
    kind: descriptive
    statement: Large or black cardamom is Amomum subulatum, a separate species.
    applicability:
      conditions: Spices Board large-cardamom identity; no transferred growing route.
    evidence:
    - source_id: board-large
      relation: supports
      locator: Botanical Name; Foreign Name
  - id: food
    kind: descriptive
    statement: Small cardamom seeds season dishes, desserts and beverages, whole or crushed.
    applicability:
      conditions: Culinary seeds, not medicinal preparations.
    evidence:
    - source_id: nparks-cardamom
      relation: supports
      locator: Ethnobotanical Uses — Food
  - id: protected-limit
    kind: descriptive
    statement: RHS says cardamom needs tropical conditions to fruit well, although it can grow as foliage
      under glass.
    applicability:
      conditions: UK protected-growing context; foliage growth does not establish capsule yield.
    evidence:
    - source_id: rhs-cardamom
      relation: supports
      locator: Cultivation
---

# Small green cardamom

<a id="identity"></a>
True or small cardamom is Elettaria cardamomum.[^nparks-cardamom]

<a id="large-cardamom"></a>
Large or black cardamom is Amomum subulatum, a separate species.[^board-large]

<a id="food"></a>
Small cardamom seeds season dishes, desserts and beverages, whole or crushed.[^nparks-cardamom]

<a id="protected-limit"></a>
RHS says cardamom needs tropical conditions to fruit well, although it can grow as foliage under glass.[^rhs-cardamom]

Obtain authenticated planting stock and retain its cultivar and propagation history. A spice packet or aromatic leaf alone does not establish the identity of a nursery plant.

For the distinct Himalayan crop, see [large / black cardamom](large-cardamom.md).

## Quick reference

| Decision | Guidance |
| --- | --- |
| Named selection | [Kodagu Cardamom-Suvasini](../cultivars/kodagu-cardamom-suvasini.md), Karnataka adoption and clonal stock |
| Material | [Tiller, rhizome portion and developing shoot](../procedures/establish-and-care-for-small-cardamom.md#material) |
| Site | [Partial shade, fertile evenly moist loam](../procedures/establish-and-care-for-small-cardamom.md#site), with drainage |
| Malabar pit / layout | [45 cm cube; selected 2 × 2 m spacing](../procedures/establish-and-care-for-small-cardamom.md#layout) |
| Placement | [Avoid deep burial](../procedures/establish-and-care-for-small-cardamom.md#placement); pit depth is not planting depth |
| Water / feeding | Local soil and product program required; protect against both drying and waterlogging |
| Fruiting / harvest | [Dark-green capsule rind and black seeds](../procedures/harvest-small-cardamom-capsules.md#maturity) |
| Pots / greenhouse | [Protected foliage conditions](../procedures/establish-and-care-for-small-cardamom.md#protected); final geometry, pollination and capsule production unresolved |

[Establish and investigate](../procedures/establish-and-care-for-small-cardamom.md) · [Collect capsules](../procedures/harvest-small-cardamom-capsules.md) · [Sources](../sources/cardamom-research.md).

The route is an initial southern-Indian field reference. Guatemala, Tanzania, other producing regions, cold-climate protected growing, hydroponics, aquaponics and aeroponics need separate research. No field result or universal yield is claimed. Seed nursery production, complete nutrient programs and validated spice drying/storage remain open.


[^nparks-cardamom]: [NParks — Elettaria cardamomum](https://www.nparks.gov.sg/florafaunaweb/flora/8/6/8648).
[^board-large]: [Spices Board — Cardamom (large)](https://indianspices.com/spice-catalog/cardamom-large.html).
[^rhs-cardamom]: [RHS — Cardamom, synonym record Amomum cardamomum](https://www.rhs.org.uk/plants/186714/amomum-cardamomum-l-non-auct/details).
