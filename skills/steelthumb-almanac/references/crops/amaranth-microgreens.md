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
- id: umd-microgreens
  title: Growing Microgreens and Baby Greens Indoors (University of Maryland Extension)
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: psu-microgreens
  title: Growing Microgreens (Penn State Extension)
  resource: https://extension.psu.edu/growing-microgreens
- id: psu-damping-off
  title: Damping-Off (Penn State Extension Plant Pathology)
  resource: https://extension.psu.edu/damping-off
- id: lsu-microgreens
  title: 'Microgreens: Small Plants, Big Flavors (LSU AgCenter)'
  resource: https://www.lsuagcenter.com/articles/page1625257098667
- id: johnny-prod
  title: 'Micro Greens Production: Growing From Seed (Johnny''s Selected Seeds)'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
- id: johnny-garnet-2247
  title: Amaranth, Garnet Red Organic Microgreen Seed (Johnny's Selected Seeds 2247MG)
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/amaranth-garnet-red-organic-microgreen-seed-2247MG.html
- id: johnny-bicolor-4426
  title: Amaranth, Bicolor Microgreen Seed (Johnny's Selected Seeds 4426M)
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/amaranth-bicolor-microgreen-seed-4426M.html
- id: digioia-2023
  title: Yield performance, mineral profile, and nitrate content in a selection of seventeen microgreen
    species (Di Gioia et al., 2023)
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/pdf
- id: kyriacou-2019
  title: Genotype-Specific Modulatory Effects of Select Spectral Bandwidths on the Nutritive and Phytochemical
    Composition of Microgreens (Kyriacou et al., 2019)
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01501/pdf
- id: bucky-2024
  title: Light manipulation as a route to enhancement of antioxidant properties in red amaranth and red
    lettuce (Bucky et al., 2024)
  resource: https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2024.1386988/pdf
- id: souza-2025
  title: Densidade de semeio de microverdes de Amaranthus cruentus sob diferentes condutividades elétricas
    das soluções nutritivas (Souza et al., 2025)
  resource: https://revista.lapprudes.net/RM/en/article/download/1573/1451
- id: senevirathne-2019
  title: Seed dormancy and slow emergence in tropical leafy vegetable microgreen lots including Amaranthus
    (Senevirathne et al., 2019)
  resource: https://storage.googleapis.com/jnl-sljo-j-cjs-files/journals/1/articles/7593/submission/proof/7593-1-26819-1-10-20190311.pdf
- id: pmc-10930722
  title: Bioactive properties and phenolic profile of microgreen juices including amaranth (Frontiers
    / PMC10930722, 2024)
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10930722
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: amaranth-microgreens-taxonomy-stage
    kind: descriptive
    statement: Amaranth microgreens are immature tender shoots of Amaranthus tricolor (commonly red-magenta
      Garnet Red, Red Aztec, or Bicolor types) and Amaranthus cruentus (such as cv. Asteca) harvested
      indoors at the cotyledon to second-true-leaf stage, distinct from mature field-grown greens and
      grain crops.
    applicability:
      conditions: Protected indoor tray, greenhouse, or controlled-environment cultivation using untreated
        culinary-stage seed.
    evidence:
    - source_id: grin-tricolor
      relation: supports
      locator: Taxon record 2807 for Amaranthus tricolor L.
    - source_id: grin-cruentus
      relation: supports
      locator: Taxon record 70070 for Amaranthus cruentus L.
    - source_id: souza-2025
      relation: supports
      locator: Amaranthus cruentus cv. Asteca microgreen study, Materials and Methods
    - source_id: bucky-2024
      relation: supports
      locator: Amaranthus tricolor Red Aztec microgreen trial, Introduction and Methods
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
    statement: Unverified commercial amaranth seed lots can carry deep dormancy or low vigor, in one trial
      producing only 7 to 10% paper-towel germination by day 7 at 25 °C (over 14 days to 75% germination)
      despite greater than 80% package labeling, mimicking disease failure when cool or dry spots compound
      emergence lag.
    applicability:
      conditions: Unprimed lots lacking lot-specific germination verification prior to heavy misting.
    quantity:
      property: day7_germination_outlier
      unit: '%'
      min: 7
      max: 10
    evidence:
    - source_id: senevirathne-2019
      relation: supports
      locator: Germination assay of red amaranth at 25 °C in light and dark, G75 >14 d
---

Amaranth microgreens (*Amaranthus tricolor* and *Amaranthus cruentus*) are grown for crisp, vivid crimson-magenta hypocotyls, delicate cotyledons, and tender early true leaves used raw as bright garnishes, salads, and juices.[^grin-tricolor][^grin-cruentus][^pmc-10930722] <a id="amaranth-microgreens-taxonomy-stage"></a>Unlike outdoor [leaf amaranth](../crops/leaf-amaranth.md) or [grain amaranth](../crops/grain-amaranth.md) managed through full canopy branching or seed-head maturity, culinary amaranth microgreens are cropped indoors or in protected benches inside [indoor microgreen trays](../systems/indoor-microgreen-trays.md) before stem fiber develops, following hygienic raw produce rules outlined in the [microgreen water and handling guide](../guides/microgreen-water-and-handling.md) rather than mature field agronomy.[^umd-microgreens][^johnny-prod][^bucky-2024][^souza-2025]

<a id="amaranth-microgreens-seed-size-no-soak"></a><a id="amaranth-microgreens-warm-germination"></a>
Use the [home establishment task](../procedures/establish-amaranth-microgreens.md) for material selection, sowing and care. It distinguishes general home guidance from cultivar experiments and does not assert that seed size establishes a universal soaking rule.

<a id="amaranth-microgreens-damping-off-airflow"></a>
Use the [seedling-failure guide](../guides/microgreen-seedling-failure.md) to investigate symptoms and determine follow-up. The home route does not promise disease prevention or prescribe a temperature cutoff for pathogen activity.

<a id="amaranth-microgreens-harvest-window-split"></a>
Use [visible harvest readiness and home handling](../procedures/harvest-amaranth-microgreens.md). Different study endpoints do not establish a universal two-window harvest schedule.

<a id="amaranth-microgreens-fertility-yield"></a>Use the [feeding-route guidance](../procedures/establish-amaranth-microgreens.md#establish-amaranth-light-and-ec) and [research comparison](../sources/amaranth-microgreens-research.md#feeding-scope). Results from different species, substrates and experimental designs are not combined into a universal yield range or EC target. <a id="amaranth-microgreens-minerals-nitrates"></a>In Kyriacou et al.'s chamber experiment, *A. tricolor* ‘Red garnet’ was harvested just after the second true leaf appeared, at 19 days after sowing. The amaranth species means were **2386 ± 139 mg nitrate/kg fresh weight** and **20.17 ± 0.94 g magnesium/kg dry weight** (mean ± standard error).[^kyriacou-2019] These differently based measurements are not a food-safety limit, a serving-value estimate or a home nitrate forecast. See the [assay scope note](../sources/amaranth-microgreens-research.md#assay-scope) before interpreting them. <a id="amaranth-microgreens-seed-germ-variability"></a>Finally, growers diagnosing weak early stands should test seed vigor before blaming pathogens alone: one germination trial found a red amaranth lot labeled over 80% germination yielded only 7 to 10% sprouting by day 7 at 25 °C and required more than 14 days to reach 75% emergence.[^senevirathne-2019]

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
| **Sources/Gaps** | [Reviewed evidence and unresolved decisions](../sources/amaranth-microgreens-research.md). Identity and seed-lot claims still need audit; global system/climate coverage remains unassessed. |

[^grin-tricolor]: USDA GRIN-Global Taxonomy, *Amaranthus tricolor* L.: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=2807
[^grin-cruentus]: USDA GRIN-Global Taxonomy, *Amaranthus cruentus* L.: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=70070
[^umd-microgreens]: University of Maryland Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^psu-microgreens]: Penn State Extension, *Growing Microgreens*: https://extension.psu.edu/growing-microgreens
[^psu-damping-off]: Penn State Extension Plant Pathology, *Damping-Off*: https://extension.psu.edu/damping-off
[^lsu-microgreens]: LSU AgCenter, *Microgreens: Small Plants, Big Flavors*: https://www.lsuagcenter.com/articles/page1625257098667
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production: Growing From Seed* (8079): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-garnet-2247]: Johnny's Selected Seeds, *Amaranth, Garnet Red Organic Microgreen Seed (2247MG)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/amaranth-garnet-red-organic-microgreen-seed-2247MG.html
[^johnny-bicolor-4426]: Johnny's Selected Seeds, *Amaranth, Bicolor Microgreen Seed (4426M)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/amaranth-bicolor-microgreen-seed-4426M.html
[^digioia-2023]: Di Gioia et al. (2023), *Frontiers in Plant Science* 14:1220691: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/pdf
[^kyriacou-2019]: Kyriacou et al. (2019), *Frontiers in Plant Science* 10:1501: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01501/pdf
[^bucky-2024]: Bucky et al. (2024), *Frontiers in Nutrition* 11:1386988: https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2024.1386988/pdf
[^souza-2025]: Souza et al. (2025), *Revista Macambira* 9(1), DOI 10.35642/rm.v9i1.1573: https://revista.lapprudes.net/RM/en/article/download/1573/1451
[^senevirathne-2019]: Senevirathne et al. (2019), *Ceylon Journal of Science* (seed dormancy and germination): https://storage.googleapis.com/jnl-sljo-j-cjs-files/journals/1/articles/7593/submission/proof/7593-1-26819-1-10-20190311.pdf
[^pmc-10930722]: *Broccoli, Amaranth, and Red Beet Microgreen Juices* (2024, PMC10930722): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10930722
