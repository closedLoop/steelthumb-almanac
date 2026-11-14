---
type: Crop
title: Capsicum chinense peppers
description: Habanero-type culinary peppers with a named seedling route and explicit regional limits.
status: draft
sources:
- id: johnny-paper-lantern
  title: Johnny’s Selected Seeds — Hot Paper Lantern, product 2343G
  resource: https://www.johnnyseeds.com/vegetables/peppers/hot-peppers/hot-paper-lantern-organic-habanero-pepper-seed-2343G.html
- id: osu-peppers
  title: Brooke Edmunds, James Myers and Ed Peachey — Grow your own peppers, OSU Extension
  resource: https://extension.oregonstate.edu/catalog/ec-1227-grow-your-own-peppers
- id: ncsu-chinense
  title: NC Extension Gardener Plant Toolbox — Capsicum chinense
  resource: https://plants.ces.ncsu.edu/plants/capsicum-chinense/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Hot Paper Lantern is sold as an open-pollinated Capsicum chinense habanero bred by Janika
      Eckert.
    applicability:
      conditions: Named supplier selection, product 2343G.
    evidence:
    - source_id: johnny-paper-lantern
      relation: supports
      locator: Quick Facts; product description
  - id: mild
    kind: descriptive
    statement: Habanada and Caribbean Aji Dulce types are among the low-heat selections listed by OSU.
    applicability:
      conditions: Cultivar selection; species identity alone does not establish pungency.
    evidence:
    - source_id: osu-peppers
      relation: supports
      locator: Capsicum chinense
  - id: site
    kind: recommendation
    statement: Grow Capsicum chinense in full sun and moist, fertile, well-drained soil.
    applicability:
      conditions: NC Extension species guidance; cultivar and local climate still matter.
    evidence:
    - source_id: ncsu-chinense
      relation: supports
      locator: Description
---

# Capsicum chinense peppers

<a id="identity"></a>
Hot Paper Lantern is sold as an open-pollinated Capsicum chinense habanero bred by Janika Eckert.[^johnny-paper-lantern]

<a id="mild"></a>
Habanada and Caribbean Aji Dulce types are among the low-heat selections listed by OSU.[^osu-peppers]

<a id="site"></a>
Grow Capsicum chinense in full sun and moist, fertile, well-drained soil.[^ncsu-chinense]

Scope: fruit production from labeled cultivated material. Retain cultivar and intended harvest color; do not assign a heat level from fruit shape. [Sweet peppers](sweet-pepper.md) and [jalapeños](jalapeno-pepper.md) retain separate collections.

## Quick reference

| Decision | Supported entry |
| --- | --- |
| Seed | [Hot Paper Lantern nursery route](../procedures/start-hot-paper-lantern.md) |
| Germination | [Quarter-inch sowing and warm medium](../procedures/start-hot-paper-lantern.md#sow) |
| Final site | [Oregon establishment and care orientation](../guides/capsicum-chinense-growing.md) |
| Container | Supplier suitability icon is not a complete cultivar pot layout; depth, volume and feeding require further evidence |
| Harvest | [Named maturity stages and cutting](../procedures/harvest-hot-paper-lantern.md) |
| Failure | [Separate season, moisture and temperature checks](../guides/capsicum-chinense-growing.md#investigate) |

[Source notes](../sources/capsicum-chinense-research.md). Tropical and Caribbean regional production, named mild selections, overwintering, protected and hydroponic/aquaponic/aeroponic methods remain unfinished. This first collection is a partial draft, not proof of suitability in each global context. No preservation, leaf edibility or microgreen use is implied.


[^johnny-paper-lantern]: [Johnny’s Selected Seeds — Hot Paper Lantern, product 2343G](https://www.johnnyseeds.com/vegetables/peppers/hot-peppers/hot-paper-lantern-organic-habanero-pepper-seed-2343G.html).
[^osu-peppers]: [Brooke Edmunds, James Myers and Ed Peachey — Grow your own peppers, OSU Extension](https://extension.oregonstate.edu/catalog/ec-1227-grow-your-own-peppers).
[^ncsu-chinense]: [NC Extension Gardener Plant Toolbox — Capsicum chinense](https://plants.ces.ncsu.edu/plants/capsicum-chinense/).
