---
type: Crop
title: 'Amaranth microgreens: home trays and research evidence'
status: draft
sources:
- id: grin-tricolor
  title: 'USDA GRIN-Global Taxonomy: Amaranthus tricolor L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=2807
- id: grin-cruentus
  title: 'USDA GRIN-Global Taxonomy: Amaranthus cruentus L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=70070
- id: kyriacou-2019
  title: Genotype-Specific Modulatory Effects of Select Spectral Bandwidths on the Nutritive and Phytochemical
    Composition of Microgreens (Kyriacou et al., 2019)
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01501/pdf
- id: bucky-2024
  title: Light manipulation as a route to enhancement of antioxidant properties in red amaranth and red
    lettuce (Bucky et al., 2024)
  resource: https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2024.1386988/pdf
- id: senevirathne-2019
  title: Germination, harvesting stage, antioxidant activity and consumer acceptance of ten microgreens
    (Senevirathne et al., 2019)
  resource: https://storage.googleapis.com/jnl-sljo-j-cjs-files/journals/1/articles/7593/submission/proof/7593-1-26819-1-10-20190311.pdf
- id: silva-2025
  title: 'Amaranth Microgreen Cultivation: Seeding Density, Substrate Type, Electrical Conductivity, and
    Application Interval of Nutrient Solutions (Silva et al., 2025)'
  resource: https://www.mdpi.com/2311-7524/11/8/870
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: amaranth-microgreens-taxonomy-stage
    kind: descriptive
    statement: The studied amaranth microgreens include Amaranthus tricolor Red Aztec and Amaranthus cruentus
      Asteca; these species belong to Amaranthaceae.
    applicability:
      conditions: Named experimental seed materials, not identification of all red or bicolor amaranth
        sold for microgreens.
    evidence:
    - source_id: grin-tricolor
      relation: supports
      locator: Taxon heading and family
    - source_id: grin-cruentus
      relation: supports
      locator: Taxon heading and family
    - source_id: bucky-2024
      relation: supports
      locator: Section 2.1, CN Seeds Red Aztec
    - source_id: silva-2025
      relation: supports
      locator: Introduction, species; Section 2.1, Isla Asteca
  - id: amaranth-microgreens-minerals-nitrates
    kind: descriptive
    statement: Kyriacou et al. reported amaranth species means of 2386 ± 139 mg nitrate/kg fresh weight
      and 20.17 ± 0.94 g magnesium/kg dry weight in Table 1 (mean ± standard error).
    applicability:
      conditions: Amaranthus tricolor 'Red garnet' from Condor Seed Production, peat trays in Nicosia
        growth chambers, harvested just after second true-leaf appearance at 19 days after sowing; species
        means across three spectral treatments, not a prediction range or safety threshold.
    evidence:
    - source_id: kyriacou-2019
      relation: supports
      locator: Plant Material and Growth-Chamber Conditions; Sampling and Fresh Yield Assessment; Table
        1 species row and uncertainty footnote
  - id: amaranth-microgreens-seed-germ-variability
    kind: descriptive
    statement: Senevirathne et al. reported day-seven germination of 7.0 ± 1.0% in darkness and 10.0 ±
      2.6% under a 12-hour light/12-hour dark cycle (mean ± SE, n=4).
    applicability:
      conditions: Red Amaranth, identified only as Amaranthus sp.; fungicide-treated planting seed purchased
        in Kandy, Sri Lanka, surface-sterilized and tested on moist paper in Petri dishes at 25 °C; four
        replicates of 25 seeds. Not untreated culinary-seed performance.
    evidence:
    - source_id: senevirathne-2019
      relation: supports
      locator: Methods pp. 91 and 93; Table 1 p. 93, Amaranth row and treatment/uncertainty footnote
---


<a id="amaranth-microgreens-taxonomy-stage"></a>
This profile concerns amaranth grown for microgreen shoots, with separate profiles for [leaf amaranth](leaf-amaranth.md) and [grain amaranth](grain-amaranth.md). GRIN lists *Amaranthus tricolor* and *A. cruentus* in Amaranthaceae.[^grin-tricolor][^grin-cruentus] Inspected experiments identify ‘Red Aztec’ from CN Seeds as *A. tricolor* and ‘Asteca’ from Isla as *A. cruentus*.[^bucky-2024][^silva-2025] These examples do not identify every product sold under a color name.

For a home route, start with [indoor microgreen trays](../systems/indoor-microgreen-trays.md) and [water and handling guidance](../guides/microgreen-water-and-handling.md). Cultivar identity, growing conditions and harvest endpoint matter when comparing the studies below.

<a id="amaranth-microgreens-seed-size-no-soak"></a><a id="amaranth-microgreens-warm-germination"></a>
Use the [home establishment task](../procedures/establish-amaranth-microgreens.md) for material selection, sowing and care. It distinguishes general home guidance from cultivar experiments and does not assert that seed size establishes a universal soaking rule.

<a id="amaranth-microgreens-damping-off-airflow"></a>
Use the [seedling-failure guide](../guides/microgreen-seedling-failure.md) to investigate symptoms and determine follow-up. The home route does not promise disease prevention or prescribe a temperature cutoff for pathogen activity.

<a id="amaranth-microgreens-harvest-window-split"></a>
Use [visible harvest readiness and home handling](../procedures/harvest-amaranth-microgreens.md). Different study endpoints do not establish a universal two-window harvest schedule.

<a id="amaranth-microgreens-fertility-yield"></a>Use the [feeding-route guidance](../procedures/establish-amaranth-microgreens.md#establish-amaranth-light-and-ec) and [research comparison](../sources/amaranth-microgreens-research.md#feeding-scope). Results from different species, substrates and experimental designs are not combined into a universal yield range or EC target. <a id="amaranth-microgreens-minerals-nitrates"></a>In Kyriacou et al.'s chamber experiment, *A. tricolor* ‘Red garnet’ was harvested just after the second true leaf appeared, at 19 days after sowing. The amaranth species means were **2386 ± 139 mg nitrate/kg fresh weight** and **20.17 ± 0.94 g magnesium/kg dry weight** (mean ± standard error).[^kyriacou-2019] These differently based measurements are not a food-safety limit, a serving-value estimate or a home nitrate forecast. See the [assay scope note](../sources/amaranth-microgreens-research.md#assay-scope) before interpreting them. <a id="amaranth-microgreens-seed-germ-variability"></a>
## Germination evidence needs seed-treatment context

Senevirathne et al. measured **7.0 ± 1.0%** germination in darkness and **10.0 ± 2.6%** under alternating light/dark by day seven (mean ± SE, four replicates). The tested material was fungicide-treated planting seed identified only as *Amaranthus* sp.[^senevirathne-2019] Its G75 entry, >14 days, is beyond the observation window; eventual attainment was not demonstrated. Poor germination does not itself diagnose deep dormancy. This experiment is not a recommendation to use treated seed for food; follow [seed selection](../procedures/establish-amaranth-microgreens.md#establish-amaranth-untreated-dry-seed).


## Quick Reference

| Field | Summary |
| :--- | :--- |
| **Material** | Identify the edible microgreen seed and treatment status using the [material-selection step](../procedures/establish-amaranth-microgreens.md#establish-amaranth-untreated-dry-seed). |
| **Site/Soil/pH or Substrate** | Home soilless-mix trays: [bed preparation](../procedures/establish-amaranth-microgreens.md#establish-amaranth-warm-bed-light-mist). Inert-system guidance remains incomplete. |
| **Planting/Spacing/Propagules** | Use the explicitly general [small-seed starting density and covering instructions](../procedures/establish-amaranth-microgreens.md#home-small-seed-sowing); record actual tray area. |
| **Care/Pruning/Training or Sanitation** | [Uncover by emergence](../procedures/establish-amaranth-microgreens.md#establish-amaranth-early-un-dome-bottom-water), then follow [light, moisture and feeding care](../procedures/establish-amaranth-microgreens.md#establish-amaranth-light-and-ec). |
| **Diagnostics/Investigate** | Inspect symptoms using the [seedling-failure guide](../guides/microgreen-seedling-failure.md). A mist or odor test does not establish food safety. |
| **Harvest & Postharvest/Preparation** | [Harvest by leaf stage, cut above the medium, and use or refrigerate](../procedures/harvest-amaranth-microgreens.md). No cultivar-specific storage duration is established. |
| **Safety/Toxins/Lookalikes** | Follow [water and handling guidance](../guides/microgreen-water-and-handling.md); [nitrate assays](../sources/amaranth-microgreens-research.md#assay-scope) are not a universal safety threshold. |
| **Sources/Gaps** | [Reviewed evidence and unresolved decisions](../sources/amaranth-microgreens-research.md). Species and seed-test context are scoped above; controlled-system reproduction and global system/climate coverage remain incomplete. |

[^grin-tricolor]: USDA GRIN-Global Taxonomy, *Amaranthus tricolor* L.: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=2807
[^grin-cruentus]: USDA GRIN-Global Taxonomy, *Amaranthus cruentus* L.: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=70070
[^kyriacou-2019]: Kyriacou et al. (2019), *Frontiers in Plant Science* 10:1501: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01501/pdf
[^bucky-2024]: Bucky et al. (2024), *Frontiers in Nutrition* 11:1386988: https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2024.1386988/pdf
[^senevirathne-2019]: Senevirathne et al. (2019), *Ceylon Journal of Science* (seed dormancy and germination): https://storage.googleapis.com/jnl-sljo-j-cjs-files/journals/1/articles/7593/submission/proof/7593-1-26819-1-10-20190311.pdf

[^silva-2025]: Silva et al. (2025), *Amaranth Microgreen Cultivation: Seeding Density, Substrate Type, Electrical Conductivity, and Application Interval of Nutrient Solutions*: https://www.mdpi.com/2311-7524/11/8/870
