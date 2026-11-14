---
type: Crop
title: Bread wheat for grain
description: Separate spring and Minnesota winter establishment, plus small-plot harvest and cleaning.
status: draft
sources:
- id: rhs-wheat
  title: Triticum aestivum — RHS, undated
  resource: https://www.rhs.org.uk/plants/142255/triticum-aestivum/details
- id: johnny-wheat
  title: Wheat Seed — Johnny’s Selected Seeds, undated
  resource: https://www.johnnyseeds.com/cover-crops/grains-and-grasses/wheat/
- id: kalro-wheat2016
  title: Kenya Wheat Production Handbook — KALRO, 2016; public text mirror
  resource: https://www.scribd.com/document/653965056/Wheat-Handbook-2016
- id: tnau-wheat-care
  title: 'Wheat: After Cultivation — TNAU, undated'
  resource: https://agritech.tnau.ac.in/agriculture/agri_cropproduction_wheat_aftercultivation.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Bread wheat is Triticum aestivum, an annual cereal.
    applicability:
      conditions: RHS bread-wheat identity; cultivar and spring/winter habit still need identification.
    evidence:
    - source_id: rhs-wheat
      relation: supports
      locator: Plant name and introductory description
  - id: purpose
    kind: descriptive
    statement: Johnny’s describes hard red spring wheat as suitable for milling into flour for breads
      and other baked foods.
    applicability:
      conditions: Supplier hard red spring wheat category; no guarantee of a particular seed lot’s baking
        quality.
    evidence:
    - source_id: johnny-wheat
      relation: supports
      locator: Introductory paragraph
  - id: kenya-context
    kind: descriptive
    statement: KALRO describes predominantly rainfed Kenyan wheat, including highland and moisture-limited
      marginal production areas.
    applicability:
      conditions: KALRO 2016 Kenyan bread-wheat field guidance, Chapter 3; regional cultivar and rainfall
        context. Public mirror text, not publisher PDF.
    evidence:
    - source_id: kalro-wheat2016
      relation: supports
      locator: Chapter 3, printed p. 19, Land Preparation
  - id: chapatti-use
    kind: descriptive
    statement: TNAU names chapatti, an unleavened pan-baked bread, among Indian wheat uses.
    applicability:
      conditions: TNAU food-use description; not a recipe or cultivar-quality guarantee.
    evidence:
    - source_id: tnau-wheat-care
      relation: supports
      locator: Value Addition in Wheat
---

# Bread wheat for grain

<a id="identity"></a>
Bread wheat is Triticum aestivum, an annual cereal.[^rhs-wheat]

<a id="purpose"></a>
Johnny’s describes hard red spring wheat as suitable for milling into flour for breads and other baked foods.[^johnny-wheat]

Retain the seed label, cultivar, spring/winter habit, treatment and intended grain use. This profile does not supply durum, spelt, wheatgrass, sprout or fodder production protocols. A grain crop and a cover crop have different endpoints.

## Kenyan field context

<a id="kenya-context"></a>
KALRO describes predominantly rainfed Kenyan wheat, including highland and moisture-limited marginal production areas.[^kalro-wheat2016]

[Kenyan establishment branch](../procedures/sow-and-maintain-bread-wheat.md#kenya-depth) adds local guidance. It does not assign every Kenyan site one climate or make the US spring/winter calendar applicable there.

## Food-use context

<a id="chapatti-use"></a>
TNAU names chapatti, an unleavened pan-baked bread, among Indian wheat uses.[^tnau-wheat-care]

Processing specifications and regional recipes remain separate research tasks.

## Quick reference

| Decision | Scoped guidance |
| --- | --- |
| Site | [Sun and drained fertile soil](../procedures/sow-and-maintain-bread-wheat.md#site) |
| Spring season | [Early spring for seed maturity](../procedures/sow-and-maintain-bread-wheat.md#spring-season); local cultivar/calendar required |
| Spring depth | [Supplier drilled depth](../procedures/sow-and-maintain-bread-wheat.md#spring-depth) versus [UMN field alternative](../procedures/sow-and-maintain-bread-wheat.md#umn-depth); retain separate sources |
| Seed amount | [Lot-specific calculation](../procedures/sow-and-maintain-bread-wheat.md#seed-rate); spring target population remains unresolved |
| Western Sweden | [Organic field drainage, spring/winter seed densities and winter harrowing conditions](../procedures/sow-and-maintain-bread-wheat.md#sweden-drainage); depth and complete care unresolved |
| Tamil Nadu branch | [Season, mass rate, rows/depth and hand weeding](../procedures/sow-and-maintain-bread-wheat.md#tnau-season); local water delivery and cultivar selection remain inputs |
| Kenya field branch | [Soil testing, conditional seed rate, depth and rainfall timing](../procedures/sow-and-maintain-bread-wheat.md#kenya-soil-test); row layout and complete care still unresolved |
| Minnesota winter branch | [Standing stubble](../procedures/sow-and-maintain-bread-wheat.md#stubble), [depth](../procedures/sow-and-maintain-bread-wheat.md#winter-depth), [target stand](../procedures/sow-and-maintain-bread-wheat.md#winter-stand) |
| Emergence / winter recovery | [Depth investigation](../procedures/sow-and-maintain-bread-wheat.md#emergence); [wait for regrowth before replanting decisions](../procedures/sow-and-maintain-bread-wheat.md#winter-recovery) |
| Harvest | [Seed and plant cues, cut and dry](../procedures/harvest-bread-wheat.md#ready); [hand separation with recorded limitations](../procedures/harvest-bread-wheat.md#hand-thresh) |
| Containers / protected / soilless | Geometry, water/nutrients and mature-grain outcomes unassessed; no inferred transfer from field wheat |

[Establish and maintain](../procedures/sow-and-maintain-bread-wheat.md) · [Harvest and separate](../procedures/harvest-bread-wheat.md) · [Source review](../sources/bread-wheat-research.md).

These are partial regional drafts. Local cultivar selection, row layout, water/nutrients, weed management and food-grade drying/storage need further work. Source conflicts prevent a universal seed rate. Cultural milling and food traditions, tropical/highland and Mediterranean routes, and performance across the global registry remain research tasks.


[^rhs-wheat]: [Triticum aestivum — RHS, undated](https://www.rhs.org.uk/plants/142255/triticum-aestivum/details).
[^johnny-wheat]: [Wheat Seed — Johnny’s Selected Seeds, undated](https://www.johnnyseeds.com/cover-crops/grains-and-grasses/wheat/).

[^kalro-wheat2016]: [Kenya Wheat Production Handbook — KALRO, 2016; public text mirror](https://www.scribd.com/document/653965056/Wheat-Handbook-2016).

[^tnau-wheat-care]: [Wheat: After Cultivation — TNAU, undated](https://agritech.tnau.ac.in/agriculture/agri_cropproduction_wheat_aftercultivation.html).

[Durum wheat](durum-wheat.md) has a separate crop and regional field collection.
