---
type: Procedure
title: Sow and maintain a small teff grain plot
description: Named supplier bunch layout with disclosed establishment guidance transfer and unresolved
  grain-season inputs.
status: draft
sources:
- id: adaptive-teff
  title: Teff, A. L. White — Adaptive Seeds
  resource: https://www.adaptiveseeds.com/product/grains/teff-a-l-white-organic/
- id: osu-teff
  title: 'Teff grass for forage: Nitrogen and irrigation requirements — Roseberg, Norberg and Charlton,
    PNW 709, 2018'
  resource: https://extension.oregonstate.edu/catalog/pnw-709-teff-grass-forage-nitrogen-irrigation-requirements
- id: adet-teff
  title: Sowing methods and seeding rates effects on yield and yield components of Tef at Adet — Mengie,
    Assefa and Jenber, Heliyon 7, e06519, 2021
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8020411/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Direct-sow A. L. White into weed-free, prepared soil in spring, preferably during warm,
      dry weather.
    applicability:
      conditions: Adaptive Seeds A. L. White grain selection in the Pacific Northwest; supplier directions,
        not independent comparative trials.
    evidence:
    - source_id: adaptive-teff
      relation: supports
      locator: Growing and Seed Saving
  - id: layout
    kind: recommendation
    statement: Plant bunches of 6–10 plants one foot apart on center.
    applicability:
      conditions: Adaptive Seeds A. L. White grain selection in the Pacific Northwest; supplier directions,
        not independent comparative trials.
    evidence:
    - source_id: adaptive-teff
      relation: supports
      locator: Growing and Seed Saving
    quantity:
      property: plants_per_bunch
      unit: plant
      min: 6
      max: 10
      basis: Supplier home-plot layout; one-foot spacing is between bunch centers.
  - id: warmth
    kind: recommendation
    statement: After killing frosts end, sow when soil measured at 4 inches deep exceeds 60°F.
    applicability:
      conditions: PNW 709 forage guidance; establishment biology applied to grain as an explicit editorial
        adaptation, not a grain-yield trial.
    evidence:
    - source_id: osu-teff
      relation: supports
      locator: Table 1, Seeding date
    quantity:
      property: minimum_soil_temperature
      unit: °F
      value: 60
      basis: Strictly greater than 60°F at four-inch measurement depth; not air temperature.
  - id: depth
    kind: recommendation
    statement: Place seed no deeper than ¼ inch; deeper placement impairs emergence.
    applicability:
      conditions: PNW 709 forage guidance; establishment biology applied to grain as an explicit editorial
        adaptation, not a grain-yield trial.
    evidence:
    - source_id: osu-teff
      relation: supports
      locator: Table 1, Seeding method
    quantity:
      property: maximum_sowing_depth
      unit: in
      value: 0.25
      basis: Forage establishment ceiling transferred to the grain pilot; not an exact optimum.
  - id: moisture
    kind: recommendation
    statement: Keep soil moist until emergence.
    applicability:
      conditions: PNW 709 forage guidance; establishment biology applied to grain as an explicit editorial
        adaptation, not a grain-yield trial.
    evidence:
    - source_id: osu-teff
      relation: supports
      locator: Table 1, first Irrigation row
  - id: lodging
    kind: descriptive
    statement: Excess nitrogen, irrigation, wind and delayed harvest can contribute to teff lodging.
    applicability:
      conditions: PNW forage context; candidate contributors for grain-plot investigation, not a grain
        dose-response experiment.
    evidence:
    - source_id: osu-teff
      relation: supports
      locator: Total seasonal yield, lodging paragraph
  - id: adet-layout
    kind: descriptive
    statement: The Quncho trial compared broadcast sowing with drilling in rows 20 cm apart.
    applicability:
      conditions: Quncho, Adet Agricultural Research Center, Ethiopia, 2018 main season on well-drained
        Nitisol; trial methods, not a universal growing prescription.
    evidence:
    - source_id: adet-teff
      relation: supports
      locator: Sections 2.1–2.3
    quantity:
      property: row_spacing
      unit: cm
      value: 20
      basis: Tested row treatment, not an optimum or plant-to-plant spacing.
  - id: adet-rate
    kind: descriptive
    statement: Both methods tested seed rates from 5 to 15 kg/ha.
    applicability:
      conditions: Quncho, Adet Agricultural Research Center, Ethiopia, 2018 main season on well-drained
        Nitisol; trial methods, not a universal growing prescription.
    evidence:
    - source_id: adet-teff
      relation: supports
      locator: Section 2.3, treatment design
    quantity:
      property: tested_seed_rate
      unit: kg/ha
      min: 5
      max: 15
      basis: Experimental treatment bounds; not a recommended range.
  - id: adet-weeding
    kind: descriptive
    statement: Researchers hand-weeded and cultivated twice.
    applicability:
      conditions: Quncho, Adet Agricultural Research Center, Ethiopia, 2018 main season on well-drained
        Nitisol; trial methods, not a universal growing prescription.
    evidence:
    - source_id: adet-teff
      relation: supports
      locator: Section 2.3, final sentence
  relations:
  - predicate: applies_to
    target: /crops/teff.md
---

# Sow and maintain a small teff grain plot

## Before sowing

Obtain labeled A. L. White [teff](../crops/teff.md) seed, a weed-free plot, a soil thermometer, markers and irrigation access. Confirm the remaining frost-free season and local grain suitability with the supplier. The source gives no counted days to maturity for this selection. This pilot combines supplier grain directions with PNW forage establishment biology; no one source tested the combined route.

<a id="season"></a>
Direct-sow A. L. White into weed-free, prepared soil in spring, preferably during warm, dry weather.[^adaptive-teff]

<a id="layout"></a>
Plant bunches of 6–10 plants one foot apart on center.[^adaptive-teff]

<a id="warmth"></a>
After killing frosts end, sow when soil measured at 4 inches deep exceeds 60°F.[^osu-teff]

<a id="depth"></a>
Place seed no deeper than ¼ inch; deeper placement impairs emergence.[^osu-teff]

<a id="moisture"></a>
Keep soil moist until emergence.[^osu-teff]

The bunch count is a target plant stand, not a guaranteed number of seedlings per seed sown. The supplier does not specify over-sowing/thinning details. Mark bunch centers and confirm the seed lot's germination before choosing seed quantity. Soil-temperature measurement depth is distinct from seed burial depth.

## Ethiopian grain-trial context

<a id="adet-layout"></a>
The Quncho trial compared broadcast sowing with drilling in rows 20 cm apart.[^adet-teff]

<a id="adet-rate"></a>
Both methods tested seed rates from 5 to 15 kg/ha.[^adet-teff]

<a id="adet-weeding"></a>
Researchers hand-weeded and cultivated twice.[^adet-teff]

These observations provide a separate field comparison, not replacement instructions for A. L. White bunches. Select the cultivar and regional management plan before choosing a layout. The [results interpretation](../guides/teff-adet-results.md) explains its yield units and overlapping treatment comparisons. The study does not establish the best density for a home garden, containers or a different climate. Its fertilizer treatment is not adopted as a household nutrient prescription. Obtain current local grain recommendations and soil-based advice; this trial does not resolve the supplier water discrepancy.

## Maintain and investigate

Keep access to the small bunches for manual weed removal; avoid assuming a forage herbicide program applies to a food-grain plot. Record emergence, stand, weather and irrigation. Grain-season watering and feeding remain local decisions requiring a soil-based recommendation and supplier clarification: the supplier page and its older reply describe water needs differently. Neither provides an executable volume or interval. Hay nitrogen rates and repeated-cut irrigation schedules have not been imported.

<a id="lodging"></a>
Excess nitrogen, irrigation, wind and delayed harvest can contribute to teff lodging.[^osu-teff]

For stems falling over, distinguish stem bending or collapse from an upright plant with wilted leaves. Record recent weather, water and fertilizer and whether grain is already ripe. Use the [harvest cues](harvest-and-clean-teff-grain.md) if maturity has arrived; otherwise seek local crop advice before changing inputs. Do not add nitrogen just because the stand looks weak. Record whether new lodging occurs after the advised change; no rescue treatment is established here.

If emergence fails, check actual burial depth, measured soil temperature and surface moisture against the establishment conditions, then consult the supplier about the seed lot. No universal emergence deadline is established. Container volume, medium, drainage layout, count and nutrient recipe require separate evidence. [Source notes](../sources/teff-research.md).


[^adaptive-teff]: [Teff, A. L. White — Adaptive Seeds](https://www.adaptiveseeds.com/product/grains/teff-a-l-white-organic/).
[^osu-teff]: [Teff grass for forage: Nitrogen and irrigation requirements — Roseberg, Norberg and Charlton, PNW 709, 2018](https://extension.oregonstate.edu/catalog/pnw-709-teff-grass-forage-nitrogen-irrigation-requirements).

[^adet-teff]: [Sowing methods and seeding rates effects on yield and yield components of Tef at Adet — Mengie, Assefa and Jenber, Heliyon 7, e06519, 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8020411/).

For a separate national trial benchmark, see [Kenyan teff trial methods](../guides/teff-kenya-trial-methods.md). Those plot inputs are not a replacement home-plot recommendation.

The [Dessie study profile](../cultivars/teff-dessie.md) provides a separate western Türkiye comparison; its sowing depth and sprinkler context do not replace the pilot above.
