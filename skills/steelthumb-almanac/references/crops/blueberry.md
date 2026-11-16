---
type: Crop
title: Blueberry
description: Cultivated deciduous Vaccinium shrubs grouped by northern/half-high, southern highbush, and rabbiteye climate types.
status: draft
sources:
- id: rhs-blueberry
  title: RHS — How to grow blueberries
  resource: https://www.rhs.org.uk/fruit/blueberries/grow-your-own
- id: uf-blueberry
  title: UF/IFAS Gardening Solutions — Blueberries
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/blueberries/
- id: grin-rabbiteye
  title: USDA-ARS GRIN-Global — Vaccinium virgatum Aiton (rabbiteye blueberry)
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=41068
- id: umn-blueberry
  title: UMN Extension — Growing blueberries in the home garden
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-blueberries-in-the-home-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Garden blueberries are deciduous ericaceous shrubs in the genus Vaccinium that require acidic growing media rather than standard neutral garden soil.
    applicability:
      conditions: Cultivated fruit shrubs in Vaccinium; excludes wild lowbush foraging identification.
    evidence:
    - source_id: rhs-blueberry
      relation: supports
      locator: Introduction / Quick facts
  - id: cultivar-groups
    kind: descriptive
    statement: Warm-climate Florida production distinguishes low-chill southern highbush blueberries from colder-chill rabbiteye blueberries (Vaccinium virgatum), whereas cold northern gardens rely on cold-hardy northern or half-high cultivars.
    applicability:
      conditions: Regional cultivar selection across mild-winter versus severe-winter climates.
    evidence:
    - source_id: uf-blueberry
      relation: supports
      locator: Varieties
    - source_id: grin-rabbiteye
      relation: supports
      locator: Taxon Vaccinium virgatum Aiton (syn. V. ashei)
    - source_id: umn-blueberry
      relation: supports
      locator: Selecting plants / Varieties
  - id: pollination-pairing
    kind: recommendation
    statement: Plant at least two different cultivars of the same blueberry group (southern highbush paired with southern highbush, or rabbiteye with rabbiteye) that flower at overlapping times; although many northern types set some fruit alone, cross-pollination increases yield and berry size.
    applicability:
      conditions: Fruit set across rabbiteye, southern highbush, and northern highbush cultivars.
    evidence:
    - source_id: uf-blueberry
      relation: supports
      locator: Planting and Care
    - source_id: rhs-blueberry
      relation: supports
      locator: Choosing blueberries
  - id: acid-soil-ph
    kind: recommendation
    statement: Target acidic soil pH between 4.0 and 5.5 for cold-region northern gardens (4.0 to 5.0 ideal in Minnesota guidance) and 4.5 to 5.5 in UK garden soil or ericaceous container mixes; avoid mushroom compost and animal manures that raise pH.
    quantity:
      property: soil_ph
      min: 4.0
      max: 5.5
      unit: pH
    applicability:
      conditions: Mineral garden soils versus ericaceous container substrates.
    evidence:
    - source_id: umn-blueberry
      relation: supports
      locator: Soil preparation
    - source_id: rhs-blueberry
      relation: supports
      locator: Planting in the ground / Quick facts
---

# Blueberry

<a id="identity"></a>
Garden blueberries are deciduous ericaceous shrubs in the genus *Vaccinium* that require acidic growing media rather than standard neutral garden soil.[^rhs-blueberry]

<a id="cultivar-groups"></a>
Warm-climate Florida production distinguishes low-chill southern highbush blueberries from colder-chill rabbiteye blueberries (*Vaccinium virgatum*, syn. *V. ashei*),[^uf-blueberry][^grin-rabbiteye] whereas cold northern gardens rely on cold-hardy northern or half-high cultivars.[^umn-blueberry]

<a id="pollination-pairing"></a>
Plant at least two different cultivars of the same blueberry group (southern highbush paired with southern highbush, or rabbiteye with rabbiteye) that flower at overlapping times; although many northern types set some fruit alone, cross-pollination increases yield and berry size.[^uf-blueberry][^rhs-blueberry]

<a id="acid-soil-ph"></a>
Target acidic soil pH between 4.0 and 5.5 for cold-region northern gardens (4.0 to 5.0 ideal in Minnesota guidance)[^umn-blueberry] and 4.5 to 5.5 in UK garden soil or ericaceous container mixes; avoid mushroom compost and animal manures that raise pH.[^rhs-blueberry]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Select hardy northern/half-high, low-chill southern highbush, or rabbiteye (*V. virgatum*) stock matching local winter chill and pair same-group pollinators |
| Site / pH | Sunny (or light UK shade), moisture-retentive well-drained acidic soil, pH 4.0–5.5 (18 in drainage depth in wet warm climates); see [Establish blueberries](../procedures/establish-blueberry.md) |
| Containers | Peat-free soil-based ericaceous mix in a pot >= 30 cm wide for young plants (45–50 cm mature); water with rainwater where tap water is alkaline in [Establish blueberries](../procedures/establish-blueberry.md) |
| Spacing | 1–2 m (UK ground), 3–6 ft (southern highbush hedgerow vs circle), 5–10 ft (rabbiteye hedgerow vs circle) in [Establish blueberries](../procedures/establish-blueberry.md) |
| Mulch / Establishment | Top-dress with pine bark, sawdust, or oak leafmold; remove flowers in the first year(s) to build roots and framework |
| Pruning & Diagnostics | Check summer chlorosis for high soil/water pH (> 5.5) before assuming nitrogen deficit; keep 1/3 old, 1/3 mid-age, 1/3 young canes in [Harvest and prune blueberries](../procedures/harvest-blueberry.md) |
| Harvest | Pick completely dusky-blue, gently springy berries; chill unwashed in a shallow layer in [Harvest and prune blueberries](../procedures/harvest-blueberry.md) |
| Sources & Gaps | [Source inspection](../sources/blueberry-research.md) records cultivar-chill boundaries, sulphur lead-time, and unassessed lowbush management |

Lowbush foraging species (*Vaccinium angustifolium*), commercial fertigation schedules, and hydroponic substrate systems remain outside this initial scope. No supplied field report is attached.

[^rhs-blueberry]: [RHS — How to grow blueberries](https://www.rhs.org.uk/fruit/blueberries/grow-your-own).
[^uf-blueberry]: [UF/IFAS Gardening Solutions — Blueberries](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/blueberries/).
[^grin-rabbiteye]: [USDA-ARS GRIN-Global — Vaccinium virgatum Aiton (rabbiteye blueberry)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=41068).
[^umn-blueberry]: [UMN Extension — Growing blueberries in the home garden](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-blueberries-in-the-home-garden).
