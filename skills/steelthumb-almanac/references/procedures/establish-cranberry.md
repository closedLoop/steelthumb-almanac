---
type: Procedure
title: 'Establish, sand, and prune cranberries'
description: 'Prepare acidic well-drained coarse-sand or upland beds, plant rooted cuttings or mowed vines, protect against winter desiccation, sand periodically to root runners, and thin rank canopy growth.'
status: draft
sources:
- id: umass-homeowner
  title: 'UMass CAFE — Homeowners Guide to Cranberry Vine Propagation'
  resource: https://www.umass.edu/agriculture-food-environment/home-lawn-garden/fact-sheets/homeowners-guide-to-cranberry-vine-propagation
- id: wsu-planting
  title: 'UMass / WSU CAHNRS — Planting New Cranberry Beds'
  resource: https://wpcdn.web.wsu.edu/wp-wsucahnrs/uploads/sites/2166/2025/07/Planting-New-Cranberry-Beds-1.pdf
- id: umass-sanding-bmp
  title: 'UMass CAFE — Sanding BMP'
  resource: https://www.umass.edu/agriculture-food-environment/sites/ag.umass.edu/files/pdf-doc-ppt/bmp_sanding_2000.pdf
- id: umass-cp08
  title: 'UMass Extension CP-08 — Cranberry Production: A Guide for Massachusetts'
  resource: https://www.umass.edu/agriculture-food-environment/sites/ag.umass.edu/files/pdf-doc-ppt/cranberry_production_guide.pdf
- id: umaine-growing
  title: 'UMaine Cooperative Extension — How to Grow Cranberries'
  resource: https://extension.umaine.edu/cranberries/growing-cranberries/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site-ph-water
    kind: recommendation
    statement: 'Test soil pH and irrigation water alkalinity before planting; acidify mineral soils above pH 5.0 with elemental sulfur ahead of planting, improve heavy silt or clay drainage with coarse sand and organic matter so water does not puddle, and never irrigate cranberries with brackish or alkaline water.'
    applicability:
      conditions: Home upland beds and newly constructed mineral/peat beds.
    evidence:
    - source_id: umass-homeowner
      relation: supports
      locator: Is the soil ready to support cranberry growth? / Will I need to do any special preparation prior to planting?
  - id: construction-sand-layer
    kind: recommendation
    statement: 'In commercial bog construction or renovation, place a minimum 4-inch layer of coarse sand (8 to 10 inches better, with at least 60 to 70 percent coarse particles and minimal silt or clay) over leveled peat or base soil to promote drainage and vertical upright rooting.'
    quantity:
      property: construction_sand_depth
      min: 4
      max: 10
      unit: in
    applicability:
      conditions: Commercial bog construction or bed renovation; smaller home beds amend well-drained acid beds with organic matter and coarse sand.
    evidence:
    - source_id: wsu-planting
      relation: supports
      locator: Sanding / Soil Preparation
  - id: planting-density
    kind: recommendation
    statement: 'Plant rooted cuttings at 1 plug per square foot in home gardens in cool spring weather (May in New England) to fill the mat within 1 to 2 years, or scatter unrooted mowed vines at 1 to 2 tons per acre on commercial sand beds (1.5 tons per acre or higher if planting late).'
    quantity:
      property: home_cutting_spacing
      value: 1
      unit: plants/ft2
    applicability:
      conditions: Rooted plugs for small beds versus unrooted vines pressed lightly into moist sand commercials; seed sowing is discouraged.
    evidence:
    - source_id: umass-homeowner
      relation: supports
      locator: How many cuttings do I need? / When should I plant?
    - source_id: wsu-planting
      relation: supports
      locator: Planting New Cranberry Beds (vine densities)
  - id: establishment-irrigation-fertility
    kind: recommendation
    statement: 'Water new cuttings daily for the first 1 to 2 weeks until new shoot growth begins, then shift to reliable freshwater irrigation (roughly 0.5 to 2 acre-inches weekly in dry weather on bearing beds) and apply light split doses of ammonium-form nitrogen rather than high nitrate.'
    applicability:
      conditions: First-year runner establishment through Year 3 bearing transition.
    evidence:
    - source_id: umass-homeowner
      relation: supports
      locator: How do I care for the newly planted cuttings?
    - source_id: umass-cp08
      relation: supports
      locator: Description of Bogs in Massachusetts (water)
    - source_id: umaine-growing
      relation: supports
      locator: Fertilizer Schedule / Years 1-3
  - id: winter-protection
    kind: recommendation
    statement: 'Protect evergreen cranberry vines from winter desiccation whenever soil freezes for 3 or more consecutive days accompanied by freezing winds, using a winter flood inside contained beds or breathable organic mulch such as pine boughs on upland home plantings.'
    applicability:
      conditions: Cold windy winter regions after chilling dormancy has set in.
    evidence:
    - source_id: umass-homeowner
      relation: supports
      locator: If you plan to manage your plants to be fruit producers, you must protect them from winter injury
  - id: periodic-sanding
    kind: recommendation
    statement: 'Top-dress establishing runners lightly with 0.5 inch of coarse sand after the first or second season, and apply 0.5 to 2 inches of coarse washed sand (0.5 to 2 mm particles) every 2 to 5 years on producing beds to anchor runners, stimulate fruiting uprights, bury rot inoculum, and suppress cranberry girdler.'
    quantity:
      property: maintenance_sand_depth
      min: 0.5
      max: 2.0
      unit: in
    applicability:
      conditions: Wait until winter dormancy or approved ice/rail window; avoid heavy burying sand on thick peat or immediately after Casoron herbicide.
    evidence:
    - source_id: wsu-planting
      relation: supports
      locator: Sanding
    - source_id: umass-sanding-bmp
      relation: supports
      locator: Sanding / Recommended Practices
  - id: canopy-pruning
    kind: recommendation
    statement: 'When overgrown vines block airflow and berry coloring (especially in dry-harvested upland beds or where sand is unavailable), comb out excess trailing runners and dead uprights lightly with a knife rake or pruning blade rather than severe mowing that strips flower buds.'
    applicability:
      conditions: Overgrown upland or dry-harvested mats needing light penetration without removing excessive fruiting tips.
    evidence:
    - source_id: umass-homeowner
      relation: supports
      locator: Any other long-term considerations?
    - source_id: umass-cp08
      relation: supports
      locator: 'Cultural Practices in Cranberry Production: Sanding and Pruning'
  relations:
  - predicate: applies_to
    target: /crops/cranberry.md
---

# Establish, sand, and prune cranberries

Use this procedure to prepare an acidic site, establish runners, protect dormant foliage, and renew uprights on [cranberry](../crops/cranberry.md) beds.

## Prerequisites and site setup

<a id="site-ph-water"></a>
Test soil pH and irrigation water alkalinity before planting; acidify mineral soils above pH 5.0 with elemental sulfur ahead of planting, improve heavy silt or clay drainage with coarse sand and organic matter so water does not puddle, and never irrigate cranberries with brackish or alkaline water.[^umass-homeowner] Cranberries also require roughly 3 months of cool dormant temperatures (32 to 45°F) to set flower buds normally.[^umass-homeowner]

<a id="construction-sand-layer"></a>
In commercial bog construction or renovation, place a minimum 4-inch layer of coarse sand (8 to 10 inches better, with at least 60 to 70% coarse particles and minimal silt or clay) over leveled peat or base soil to promote drainage and vertical upright rooting.[^wsu-planting] Do not till or invert the sand layer once established: mature cranberry bogs rely on an undisturbed alternating "layer-cake" stratification of sand and fallen organic litter.[^umass-cp08]

## Planting and Years 1–3 establishment

<a id="planting-density"></a>
Plant rooted cuttings at 1 plug per square foot in home gardens in cool spring weather (May in New England) to fill the mat within 1 to 2 years, or scatter unrooted mowed vines at 1 to 2 tons per acre on commercial sand beds (1.5 tons per acre or higher if planting late).[^umass-homeowner][^wsu-planting] Handle rooted plugs gently to preserve fine roots and skip seed sowing.[^umass-homeowner]

<a id="establishment-irrigation-fertility"></a>
Water new cuttings daily for the first 1 to 2 weeks until new shoot growth begins, then shift to reliable freshwater irrigation (roughly 0.5 to 2 acre-inches weekly in dry weather on bearing beds) and apply light split doses of ammonium-form nitrogen rather than high nitrate.[^umass-homeowner][^umass-cp08][^umaine-growing] Year 1 plantings typically take 5 to 10 lb/A ammonium-N increments to stimulate 6 to 12 inches of runner spread, stepping down to 25 to 40 lb N/A total per year once vines close in; excess nitrogen produces rank vegetative vines and soft, rot-prone berries.[^umass-homeowner][^umaine-growing]

## Winter protection, sanding, and pruning

<a id="winter-protection"></a>
Protect evergreen cranberry vines from winter desiccation whenever soil freezes for 3 or more consecutive days accompanied by freezing winds, using a winter flood inside contained beds or breathable organic mulch such as pine boughs on upland home plantings.[^umass-homeowner] Remove opaque winter mulches promptly in spring before new buds bleach or suffocate, and watch spring frost forecasts carefully once buds swell.[^umaine-growing][^umass-homeowner]

<a id="periodic-sanding"></a>
Top-dress establishing runners lightly with 0.5 inch of coarse sand after the first or second season,[^wsu-planting] and apply 0.5 to 2 inches of coarse washed sand (0.5 to 2 mm particles) every 2 to 5 years on producing beds to anchor runners, stimulate fruiting uprights, bury rot inoculum, and suppress cranberry girdler.[^umass-sanding-bmp] Reduce spring nitrogen when sanding because sand stimulates nitrogen release and vine vigor, and avoid deep heavy dumps that bury upright tips or restrict oxygen under ice.[^umass-sanding-bmp][^wsu-planting]

<a id="canopy-pruning"></a>
When overgrown vines block airflow and berry coloring (especially in dry-harvested upland beds or where sand is unavailable), comb out excess trailing runners and dead uprights lightly with a knife rake or pruning blade rather than severe mowing that strips flower buds.[^umass-homeowner][^umass-cp08]

[^umass-homeowner]: [UMass CAFE — Homeowners Guide to Cranberry Vine Propagation](https://www.umass.edu/agriculture-food-environment/home-lawn-garden/fact-sheets/homeowners-guide-to-cranberry-vine-propagation).
[^wsu-planting]: [UMass / WSU CAHNRS — Planting New Cranberry Beds](https://wpcdn.web.wsu.edu/wp-wsucahnrs/uploads/sites/2166/2025/07/Planting-New-Cranberry-Beds-1.pdf).
[^umass-sanding-bmp]: [UMass CAFE — Sanding BMP](https://www.umass.edu/agriculture-food-environment/sites/ag.umass.edu/files/pdf-doc-ppt/bmp_sanding_2000.pdf).
[^umass-cp08]: [UMass Extension CP-08 — Cranberry Production: A Guide for Massachusetts](https://www.umass.edu/agriculture-food-environment/sites/ag.umass.edu/files/pdf-doc-ppt/cranberry_production_guide.pdf).
[^umaine-growing]: [UMaine Cooperative Extension — How to Grow Cranberries](https://extension.umaine.edu/cranberries/growing-cranberries/).
