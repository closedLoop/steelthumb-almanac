---
type: Guide
title: Plan a goumi ground planting
description: Separate nursery site, water, pollination and pruning guidance from unresolved planting execution.
status: draft
sources:
- id: isons-goumi
  title: Ison’s Nursery & Vineyard — Goumi Berry Planting Instructions; undated PDF
  resource: https://www.isons.com/wp-content/uploads/2021/06/Goumi-Berries-Planting-Instructions.pdf
- id: useful-goumi
  title: Useful Plants Nursery — Goumi, revision 1.0; undated
  resource: https://www.usefulplants.org/reference/goumis.pdf
- id: jung-goumi
  title: Jung Seed Company — Goumi Berry Garden Guide; undated
  resource: https://jungseed.com/pages/garden_guides/goumi-berry-garden-guide
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Ison’s recommends a sunny position and freely draining soil.
    applicability:
      conditions: Ison’s goumi ground-growing advice; unspecified cultivar and stock age.
    evidence:
    - source_id: isons-goumi
      relation: supports
      locator: p. 1, Planting Information
  - id: spacing
    kind: recommendation
    statement: Ison’s spaces goumi bushes 8–10 feet apart.
    applicability:
      conditions: Ison’s goumi ground layout; not a container, hedge-training or cultivar trial.
    evidence:
    - source_id: isons-goumi
      relation: supports
      locator: p. 1, Planting Information
    quantity:
      property: plant_spacing
      min: 8
      max: 10
      unit: ft
      basis: Distance between bushes in the nursery instructions.
  - id: water
    kind: recommendation
    statement: Ison’s advises soaking the soil lightly, then waiting until its upper two inches dry before
      watering again.
    applicability:
      conditions: Ison’s ground bushes; not established as a nursery-rootball or container watering program.
    evidence:
    - source_id: isons-goumi
      relation: supports
      locator: p. 1, Planting Information, watering paragraph
    quantity:
      property: soil_dryness_check_depth
      value: 2
      unit: in
      basis: Upper soil layer in this nursery’s watering trigger; not water application depth.
  - id: pollination
    kind: recommendation
    statement: Useful Plants Nursery recommends two varieties to improve production despite self-fertility.
    applicability:
      conditions: Nursery goumi advice; compatible cultivar pair and improvement magnitude unspecified.
    evidence:
    - source_id: useful-goumi
      relation: supports
      locator: p. 1, Pollination
  - id: young
    kind: recommendation
    statement: Jung advises little or no pruning for the first two years.
    applicability:
      conditions: Jung goumi care after planting; separate from its initial bare-root trimming instruction.
    evidence:
    - source_id: jung-goumi
      relation: supports
      locator: Care & Maintenance
    quantity:
      property: minimal_pruning_period
      value: 2
      unit: year
      basis: First two years of growth in the care section; not an instruction to delay needed damage
        assessment.
  - id: mature
    kind: recommendation
    statement: For mature bushes, Jung recommends thinning old wood during early-spring dormancy to keep
      the center open.
    applicability:
      conditions: Jung ground-grown mature goumi; no numerical cut count or removal fraction provided.
    evidence:
    - source_id: jung-goumi
      relation: supports
      locator: Care & Maintenance
---

# Plan a goumi ground planting

Use this guide to plan a labeled [goumi](../crops/goumi.md) planting and select questions for its nursery. The sources below are separate recommendations, not one tested combined recipe. Confirm local planting suitability and any restrictions before acquiring stock; a broad internet statement about invasiveness is not a local assessment.

## Site and water

<a id="site"></a>Ison’s recommends a sunny position and freely draining soil.[^isons-goumi]

<a id="spacing"></a>Ison’s spaces goumi bushes 8–10 feet apart.[^isons-goumi]

<a id="water"></a>Ison’s advises soaking the soil lightly, then waiting until its upper two inches dry before watering again.[^isons-goumi]

Do not turn this surface-soil trigger into a fixed weekly dose. The document does not specify application volume or distinguish the moisture of a recently planted rootball from surrounding ground. Resolve those inputs with the stock supplier. See the source comparison before choosing a different watering approach.

## Pollination and pruning

<a id="pollination"></a>Useful Plants Nursery recommends two varieties to improve production despite self-fertility.[^useful-goumi]

<a id="young"></a>Jung advises little or no pruning for the first two years.[^jung-goumi]

<a id="mature"></a>For mature bushes, Jung recommends thinning old wood during early-spring dormancy to keep the center open.[^jung-goumi]

For Japanese named stock, read the [Bikkuri-gumi pollination disagreement](../cultivars/goumi-bikkuri-gumi.md#niitsu); species-level advice above does not settle it. A separate [Japanese deciduous pruning method](../procedures/prune-goumi-japanese-deciduous.md) retains bud-bearing branches.

Keep the cultivar labels and record flowering overlap. Do not automatically perform both this dormant thinning and another source’s postharvest branch removal in the same season. Ask the nursery to demonstrate branch selection where the intended cut is unclear.

<a id="establishment"></a>
## Establishment remains unresolved

A purchase-ready planting plan still needs stock type, planting season, root/collar placement, suitable hole/backfill treatment and establishment water. Jung’s crown wording is internally unclear; Promesse de fleurs gives different hole/backfill and drainage-layer advice. Their instructions are not silently combined here. Obtain a consistent local method for the actual bare-root or container plant before planting. Soil-test interpretation and a product-specific nutrient plan also remain open; nitrogen-fixation claims do not supply fertilizer quantities.

<a id="checks"></a>
## Distinguish failure before acting

Editorial observation workflow: if fruiting is poor, record whether flowers were absent, flowers appeared without fruit set, or fruit disappeared later. Compare cultivar identity and flowering overlap before attributing the problem to pollination. For damaged shoots, record fresh chewing and animal access separately from dieback without chewing; take that evidence to the nursery for an appropriate response. Do not compensate with unverified fertilizer or aggressive pruning. Observe new shoots and the next flowering/fruit-set stage after any advised action, retaining failures as well as improvements.

Use the separate [harvest task](../procedures/harvest-goumi.md) when fruit develops. The [source notes](../sources/goumi-research.md) preserve calendar, watering, pruning and spread uncertainties. No actual planting outcome has been supplied.

[^isons-goumi]: [Ison’s Nursery & Vineyard — Goumi Berry Planting Instructions; undated PDF](https://www.isons.com/wp-content/uploads/2021/06/Goumi-Berries-Planting-Instructions.pdf).
[^useful-goumi]: [Useful Plants Nursery — Goumi, revision 1.0; undated](https://www.usefulplants.org/reference/goumis.pdf).
[^jung-goumi]: [Jung Seed Company — Goumi Berry Garden Guide; undated](https://jungseed.com/pages/garden_guides/goumi-berry-garden-guide).
