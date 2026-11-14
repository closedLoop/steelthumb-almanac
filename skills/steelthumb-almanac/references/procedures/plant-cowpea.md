---
type: Procedure
title: Plant cowpea for the selected harvest
description: Direct-sown regional branches; choose purpose and growth habit before combining settings.
status: draft
sources:
- id: kalro-cowpea-2019
  title: KCEP-CRAL Cowpeas Extension Manual — Esilaba et al., KALRO, April 2019
  resource: https://kalroerepository.kalro.org/bitstreams/b2cca6e1-20a6-47a2-bd46-f594fc0ad97d/download
- id: worldveg-cowpea
  title: How to Grow Cowpea — AVRDC–The World Vegetable Center, Regional Center for Africa
  resource: https://avrdc.org/download/v4pp/training-farmers/1-6-other-gap/1-6-1-production-guides/Grow_Cowpea.pdf
- id: umd-southern-peas
  title: Growing Southern Peas in a Home Garden — University of Maryland Extension, updated 25 March 2026
  resource: https://extension.umd.edu/resource/growing-southern-peas-home-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: purpose
    kind: recommendation
    statement: Select cowpea material for the intended leaf, grain or dual purpose and match its erect,
      semi-erect or spreading habit to the regional production guidance.
    applicability:
      conditions: KALRO 2019 Kenyan soil-grown cowpea; select locally appropriate grain, leaf or dual-purpose
        planting material.
    evidence:
    - source_id: kalro-cowpea-2019
      relation: supports
      locator: §2.1.1, printed p. 2
  - id: site
    kind: recommendation
    statement: Use a well-drained cowpea site; the crop has low tolerance of waterlogging.
    applicability:
      conditions: KALRO 2019 Kenyan soil-grown cowpea; select locally appropriate grain, leaf or dual-purpose
        planting material.
    evidence:
    - source_id: kalro-cowpea-2019
      relation: supports
      locator: §1.1.3, printed p. 2
  - id: kenya-season
    kind: recommendation
    statement: For Kenyan rain-fed production, sow at the onset of rains and choose timing and variety
      so grain harvest falls in dry weather.
    applicability:
      conditions: KALRO 2019 Kenyan soil-grown cowpea; select locally appropriate grain, leaf or dual-purpose
        planting material.
    evidence:
    - source_id: kalro-cowpea-2019
      relation: supports
      locator: §2.2.3, printed pp. 5–6
  - id: nutrition
    kind: recommendation
    statement: Use a soil test to establish nutrient needs; where inoculation is needed, select a cowpea-compatible
      rhizobial inoculant.
    applicability:
      conditions: KALRO 2019 Kenyan soil-grown cowpea; select locally appropriate grain, leaf or dual-purpose
        planting material.
    evidence:
    - source_id: kalro-cowpea-2019
      relation: supports
      locator: §2.1.4, printed p. 4
  - id: kenya-layout
    kind: recommendation
    statement: KALRO gives sole-crop grids of 60 × 20 cm for erect or semi-erect cowpeas and 50 × 75 cm
      for spreading varieties.
    applicability:
      conditions: KALRO 2019 Kenyan soil-grown cowpea; select locally appropriate grain, leaf or dual-purpose
        planting material.
    evidence:
    - source_id: kalro-cowpea-2019
      relation: supports
      locator: §2.2.3.1 Spacing, printed p. 6
    quantity:
      property: erect_grid_long_axis
      unit: cm
      value: 60
      basis: Paired with 20 cm; spreading alternative is 50 × 75 cm. Source does not explicitly label
        row versus within-row axes.
  - id: kenya-depth
    kind: recommendation
    statement: KALRO places cowpea seed 2–5 cm below the soil surface, with depth chosen for soil texture
      and moisture.
    applicability:
      conditions: KALRO 2019 Kenyan soil-grown cowpea; select locally appropriate grain, leaf or dual-purpose
        planting material.
    evidence:
    - source_id: kalro-cowpea-2019
      relation: supports
      locator: §2.2.3.1 Spacing, printed p. 6
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 5
      basis: Source range for field soil; not an arbitrary depth choice for every medium.
  - id: leaf-layout
    kind: recommendation
    statement: For a mainly leafy crop, WorldVeg uses a 1 m wide bed with six rows 15 cm apart and plants
      10 cm apart within rows.
    applicability:
      conditions: WorldVeg Regional Center for Africa soil-bed cowpea guidance; leaf-production branch,
        cultivar unspecified.
    evidence:
    - source_id: worldveg-cowpea
      relation: supports
      locator: PDF p. 1, Sowing
    quantity:
      property: leaf_row_spacing
      unit: cm
      value: 15
      basis: Six rows within a 1 m bed; final within-row plant spacing 10 cm.
  - id: leaf-depth
    kind: recommendation
    statement: WorldVeg’s cowpea sowing guidance places seed 5 cm deep.
    applicability:
      conditions: WorldVeg Regional Center for Africa soil-bed cowpea guidance; leaf-production branch,
        cultivar unspecified.
    evidence:
    - source_id: worldveg-cowpea
      relation: supports
      locator: PDF p. 1, Sowing
    quantity:
      property: sowing_depth
      unit: cm
      value: 5
      basis: Regional soil-bed instruction, not transferred to pots or microgreen trays.
  - id: maryland-season
    kind: recommendation
    statement: Maryland advises planting southern peas after frost danger has passed and soil has warmed,
      in at least six hours of direct sun daily.
    applicability:
      conditions: University of Maryland 2026 home-garden southern-pea guidance; warm-season soil production
        for seeds.
    evidence:
    - source_id: umd-southern-peas
      relation: supports
      locator: Planting Southern pea facts
    quantity:
      property: minimum_direct_sun
      unit: hour/day
      value: 6
      basis: Maryland outdoor garden guidance; prefers 8–10 hours, not an artificial-light prescription.
  - id: maryland-layout
    kind: recommendation
    statement: Maryland sows southern-pea seeds 2–3 inches apart in rows 3–4 feet apart, covered by ½–1
      inch of soil.
    applicability:
      conditions: University of Maryland 2026 home-garden southern-pea guidance; warm-season soil production
        for seeds.
    evidence:
    - source_id: umd-southern-peas
      relation: supports
      locator: Planting Southern pea facts, Spacing
    quantity:
      property: seed_spacing
      unit: inch
      min: 2
      max: 3
      basis: Sowing spacing; rows 3–4 ft, soil cover ½–1 in.
  relations:
  - predicate: applies_to
    target: /crops/cowpea.md
---

# Plant cowpea for the selected harvest

Begin with the [crop identity](../crops/cowpea.md), labeled viable seed, a soil assessment, water access and the chosen harvest purpose. This task ends with an observed established stand; it does not authorize transplanting nursery plants or growing an unidentified bean as a leaf vegetable.

<a id="purpose"></a>
Select cowpea material for the intended leaf, grain or dual purpose and match its erect, semi-erect or spreading habit to the regional production guidance.[^kalro-cowpea-2019]

<a id="site"></a>
Use a well-drained cowpea site; the crop has low tolerance of waterlogging.[^kalro-cowpea-2019]

<a id="kenya-season"></a>
For Kenyan rain-fed production, sow at the onset of rains and choose timing and variety so grain harvest falls in dry weather.[^kalro-cowpea-2019]

<a id="nutrition"></a>
Use a soil test to establish nutrient needs; where inoculation is needed, select a cowpea-compatible rhizobial inoculant.[^kalro-cowpea-2019]

Use the soil report and the actual amendment/product instructions to decide additions. The source's blanket field fertilizer rates are not a universal home-bed prescription. If an inoculant is appropriate, follow its cowpea labeling, handling and application directions; no dose or storage condition is invented. Keep treated planting seed separate from food. A seed lot whose treatment or identity is unknown is an unresolved starting input.

## Choose one layout

### Kenyan sole-crop grain or dual-purpose branch

<a id="kenya-layout"></a>
KALRO gives sole-crop grids of 60 × 20 cm for erect or semi-erect cowpeas and 50 × 75 cm for spreading varieties.[^kalro-cowpea-2019]

<a id="kenya-depth"></a>
KALRO places cowpea seed 2–5 cm below the soil surface, with depth chosen for soil texture and moisture.[^kalro-cowpea-2019]

The grid pairs are retained as published. Editorial layout choice: put the longer dimension between rows and the shorter between plant stations when laying out a small bed; that orientation is not an additional source claim. The source specifies two seeds per hill for its cereal-intercrop branch, not unambiguously for this sole-crop branch. Obtain the lot's sowing/thinning directions and aim for the selected final plant stations; do not invent a universal seeds-per-hole setting. Intercropping requires the companion crop's own layout.

### WorldVeg leaf-production branch

<a id="leaf-layout"></a>
For a mainly leafy crop, WorldVeg uses a 1 m wide bed with six rows 15 cm apart and plants 10 cm apart within rows.[^worldveg-cowpea]

<a id="leaf-depth"></a>
WorldVeg’s cowpea sowing guidance places seed 5 cm deep.[^worldveg-cowpea]

Use a leaf-purpose selection suitable for the warm local season. Six rows separated by five 15 cm gaps leave 25 cm total bed margin; splitting that margin between edges is an editorial layout aid. This calculation does not establish an optimum plant count. The WorldVeg source supplies the regional layout and depth; nutrition and diagnosis below use the explicitly linked complementary guidance. The combined home-bed route has not been field-tested here.

### Maryland southern-pea seed-production branch

<a id="maryland-season"></a>
Maryland advises planting southern peas after frost danger has passed and soil has warmed, in at least six hours of direct sun daily.[^umd-southern-peas]

<a id="maryland-layout"></a>
Maryland sows southern-pea seeds 2–3 inches apart in rows 3–4 feet apart, covered by ½–1 inch of soil.[^umd-southern-peas]

This shallower sowing and wider-row example is separate from Kenyan and WorldVeg settings. Do not average their numbers or apply Maryland frost dates in East Africa. A vining selection still needs its actual support plan; choose an identified bush/erect type if using this initial unsupported-bed route.

## Establish and check

Prepare a weed-free bed, lay out the selected branch, place and cover seed, and maintain moisture through establishment using the [care procedure](care-for-cowpea.md). Record sowing depth, rainfall/irrigation, lot and date. Count emerging plants and inspect gaps against the seed supplier's emergence window. If emergence is poor, check soil moisture, crusting, temperature and seed condition before repeating the same sowing; obtain seed-testing or local agronomic help where the cause is unresolved. No source in this collection establishes one emergence deadline for all cultivars.

Continue to [care](care-for-cowpea.md) and the selected [harvest route](harvest-cowpea.md). Numeric pot depth/volume, grow-bag support and controlled-environment nutrient recipes remain unfinished. [Source notes](../sources/cowpea-research.md).


[^kalro-cowpea-2019]: [KCEP-CRAL Cowpeas Extension Manual — Esilaba et al., KALRO, April 2019](https://kalroerepository.kalro.org/bitstreams/b2cca6e1-20a6-47a2-bd46-f594fc0ad97d/download).
[^worldveg-cowpea]: [How to Grow Cowpea — AVRDC–The World Vegetable Center, Regional Center for Africa](https://avrdc.org/download/v4pp/training-farmers/1-6-other-gap/1-6-1-production-guides/Grow_Cowpea.pdf).
[^umd-southern-peas]: [Growing Southern Peas in a Home Garden — University of Maryland Extension, updated 25 March 2026](https://extension.umd.edu/resource/growing-southern-peas-home-garden).
