---
type: Crop
title: Beet Microgreens (Beta vulgaris — Microgreen Stage)
description: Indoor and greenhouse production hub for table beet microgreens grown from corky multigerm
  Beta vulgaris seed balls through first true leaf harvest.
status: draft
sources:
- id: grin_beta_vulgaris
  title: 'GRIN-Global Taxonomy: Beta vulgaris L. subsp. vulgaris'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7057
- id: murphy_2006_thesis
  title: 'Greenhouse Production of Microgreens: Growth Media, Fertilization and Seed Treatments (UDel
    MS Thesis)'
  resource: https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content
- id: umd_microgreens
  title: Growing Microgreens and Baby Greens Indoors — University of Maryland Extension
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: ufl_microgreens
  title: Microgreens — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
- id: johnny_yield_trial
  title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
- id: johnny_bulls_blood
  title: Beet, Bull's Blood — Microgreen Seed (2912M)
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/beet-bulls-blood-microgreen-seed-2912M.html
- id: udel_cercospora
  title: Cercospora Leaf Spot on Beet and Swiss Chard — UDel Weekly Crop Update
  resource: https://sites.udel.edu/weeklycropupdate/?p=14503
- id: psu_food_safety
  title: Ensuring Food Safety in Microgreens Production — Penn State Extension
  resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
- id: psu_growing_microgreens
  title: Growing Microgreens — Penn State Extension
  resource: https://extension.psu.edu/growing-microgreens
- id: pmc9864543_review
  title: Microgreens—A Comprehensive Review of Bioactive Molecules and Health Benefits
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  identity:
    preferred_common_name: Beet Microgreens
    scientific_name: Beta vulgaris L. subsp. vulgaris
    cultivar_group: Table Beet / Garden Beet (Conditiva Group, microgreen stage)
  claims:
  - id: taxonomy-and-stage
    kind: descriptive
    statement: Beet microgreens are young shoots of table beet (Beta vulgaris subsp. vulgaris, family
      Amaranthaceae) harvested above the growing medium at full cotyledon expansion through the emerging
      first true leaf pair (~14–25 days after planting), botanically and food-safety distinct from rootless
      dark-grown sprouts and from mature 50–65 day root-and-greens beet crops.
    evidence:
    - source_id: grin_beta_vulgaris
      relation: supports
      locator: Taxon detail for Beta vulgaris L. subsp. vulgaris
    - source_id: murphy_2006_thesis
      relation: supports
      locator: Ch. 1.2–3.2 (Table Beet microgreen harvest definition)
    - source_id: psu_food_safety
      relation: supports
      locator: Microgreens vs. sprouts food-safety distinction
  - id: multigerm-seed-ball-morphology
    kind: descriptive
    statement: Table beet planting units are corky multigerm glomerules (seed balls) averaging ~53–56
      seed balls/g (~1,500/oz; 27,700–32,000/lb), each containing one to several compressed achenes that
      can yield 3–5 shoots per seed ball along with water-soluble phenolic germination inhibitors and
      a tight operculum.
    quantity:
      property: seed_count_per_gram
      unit: count/g
      min: 53
      max: 56
      basis: multigerm table beet seed balls (UMD ~53/g; Murphy 2006 56 +/- 0.1/g)
    evidence:
    - source_id: murphy_2006_thesis
      relation: supports
      locator: Sec. 1.2 & Sec. 2.3 Table 2.1 (56 +/- 0.1 seeds/g; Taylor et al. 2003; McDonald & Copeland
        1997)
    - source_id: umd_microgreens
      relation: supports
      locator: Beet seed count (~1,500 seeds/oz / 53 seeds/g)
  - id: bulls-blood-yield-benchmark
    kind: descriptive
    statement: In replicated 2017 farm trials harvested at the first true-leaf stage in 1020 flats, Bull's
      Blood beet sown at an average of 23 g per tray matured in an average of 17 days and yielded an average
      of 7.5 oz (213 g) of cut shoots per tray.
    quantity:
      property: fresh_yield_per_1020_tray
      unit: oz/tray
      value: 7.5
      basis: Bull's Blood beet seeded at 23 g/tray, 17-day mean maturity at first true leaf
    evidence:
    - source_id: johnny_yield_trial
      relation: supports
      locator: Table row 2912M Beet, Bull's Blood (23 g seed, 7.5 oz yield, 17 d)
  - id: postharvest-chill-and-bioactives
    kind: descriptive
    statement: Red beet microgreens concentrate betalains (reported at ~432.7 mg betaxanthins and ~226.7
      mg betacyanins per 100 g in 10-day shoots) and phylloquinone; chill-tolerant Beta vulgaris microgreens
      hold 10–14 days in dark cold storage at 41 °F (5 °C) when harvested dry with clean scissors, while
      commercial product should not be pre-washed and home harvests should be rinsed immediately before
      raw service.
    evidence:
    - source_id: pmc9864543_review
      relation: supports
      locator: Table 2 (Red Beets 10-day betalains/polyphenols) & Sec. 5.2 (Xiao et al. 2015 Bull's Blood
        phylloquinone)
    - source_id: psu_growing_microgreens
      relation: supports
      locator: 41 °F dark storage shelf life and unwashed commercial rule
    - source_id: psu_food_safety
      relation: supports
      locator: Potable water, scissor sanitation, and consumer raw-produce handling
---


Beet microgreens are tender culinary shoots of *Beta vulgaris* L. subsp. *vulgaris* (commonly 'Bull's Blood', 'Early Wonder Tall Top', 'Red Beet', or 'Yellow') harvested cleanly above the substrate at full cotyledon expansion through the emerging first true leaf pair. Unlike the mature 50–65+ day root and top crop described in [Beet](../crops/beet.md), microgreen-stage trays finish in roughly 14–25 days inside protected shelves or greenhouses using the tray baseline in [Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md) and sanitation standards in [Microgreen Water and Handling](../guides/microgreen-water-and-handling.md).

<a id="taxonomy-and-stage"></a>
## Stage Separation and Botany

Botanically placed in Amaranthaceae (historically Chenopodiaceae) alongside Swiss chard and sugar beet [^grin_beta_vulgaris], *Beta vulgaris* microgreens must be kept clearly separate from **sprouts** (germinated without soil or light in stagnant water where the entire seedling and radicle are eaten raw) and from **mature garden beets** harvested for enlarged hypocotyl-taproots and large fibrous leaves [^psu_food_safety][^murphy_2006_thesis].

<a id="multigerm-seed-ball-morphology"></a>
<a id="asynchronous-germination-and-cap-clinging"></a>
## Why Multigerm Glomerules Dictate Every Step

Each planted unit of standard open-pollinated beet seed is not a single seed but a **corky multigerm seed ball (glomerule)**—a woody fruit encapsulating one to several compressed achenes that can send up 3–5 shoots per ball (`~53–56 glomerules/g`, or `~1,500/oz`) [^murphy_2006_thesis][^umd_microgreens]. This fruit anatomy creates three linked grower challenges:
- **Soluble phenolic inhibitors and tough ovary caps (opercula):** corky pericarp tissues leach germination-inhibiting phenolics unless rinsed/soaked, and dense coats restrict oxygen uptake [^murphy_2006_thesis].
- **Emergence variation:** cultivar/lot-specific germination measurements need a separate audit before they become a sowing schedule.
- **Retained seed coats:** use the [establishment route](../procedures/establish-beet-microgreens.md); this page does not establish a required tray weight or diagnose the cause from coat retention alone.

<a id="bulls-blood-yield-benchmark"></a>
## Quick Reference

| Attribute | Microgreen Guidance |
| :--- | :--- |
| **Material** | [Untreated seed and clean materials](../procedures/establish-beet-microgreens.md#seed-lot-and-untreated-requirement). |
| **Site / Substrate / pH** | [Soilless bed depth](../procedures/establish-beet-microgreens.md#peat-lite-media-depth) and [general indoor care](../procedures/establish-beet-microgreens.md#emergence-temperature-lighting-and-fertigation). |
| **Planting / Spacing / Propagules** | [Scoped presoak](../procedures/establish-beet-microgreens.md#presoak-and-pregermination-options), [starting density](../procedures/establish-beet-microgreens.md#seeding-rate-density), and [light covering/emergence cue](../procedures/establish-beet-microgreens.md#thin-cover-and-weighted-blackout). |
| **Care / Sanitation** | Use the [short-cycle home care guidance](../procedures/establish-beet-microgreens.md#emergence-temperature-lighting-and-fertigation). Commercial fertilizer treatments have [unresolved dosing and interpretation limits](../sources/beet-microgreens-research.md#fertility-response-tradeoff). |
| **Diagnostics / Investigate** | Use the [seedling-failure guide](../guides/microgreen-seedling-failure.md) and [suspect-crop response](../guides/microgreen-water-and-handling.md#mold-disposition). Crop-specific pathology claims remain under review. |
| **Harvest & Postharvest / Preparation** | Cut **one-cut** cleanly above media at expanded cotyledons to 1st true leaf (`~14–25 d`; Johnny's `'Bull's Blood'` trial mean `17 d`, `7.5 oz` yield from `23 g` seed) using sanitized sharp scissors so perlite/peat never contaminates pack-outs [^johnny_yield_trial][^psu_growing_microgreens]. Do not wash commercial cuts before packing; chill dark at `41 °F (5 °C)` (`10–14 d` commercial life vs `2–4 d` ambient). Home growers rinse gently under cool running potable water immediately before raw consumption [^psu_growing_microgreens][^umd_microgreens]. |
| **Safety / Nutrition / Lookalikes** | High betalains (`432.7 mg` betaxanthins & `226.7 mg` betacyanins per `100 g` in 10-day red beet) and phylloquinone (`~2.1–4 µg/g` across *Xiao et al.* microgreen surveys) [^pmc9864543_review]. Caution: mature *Beta vulgaris* greens are high-oxalate and nitrate-accumulating, while cultivar-level soluble oxalate and nitrate data across N-fertilized microgreen harvests remain limited; treat severe calcium-oxalate stone diets conservatively. Distinguish beet microgreens (succulent crimson/burgundy or bright red stems, sweet earthy flavor) from crimson-stemmed amaranth (smaller smooth oval leaves, tiny seeds) and brassicas. |
| **Sources / Gaps** | See [Beet Microgreens Research Sources](../sources/beet-microgreens-research.md). Fertility scope is corrected; propagation, storage and nutritional claims still need passage-level review; quantitative soluble-oxalate ranges across cultivar × N-rate microgreen harvests and *Cercospora* transmission thresholds in 14–21 day indoor flats remain priority gaps. |

<a id="beet-slow-crop-protocol"></a>
<a id="cercospora-and-damping-off-risk"></a>
<a id="postharvest-chill-and-bioactives"></a>
## Workflow Navigation

- **Establishment & Cultural Protocol:** [Establish Beet Microgreens](../procedures/establish-beet-microgreens.md)
- **Diagnostics, Harvest, Postharvest & Culinary Safety:** [Harvest Beet Microgreens](../procedures/harvest-beet-microgreens.md)
- **Supporting Bundle Standards:** [Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md), [Microgreen Water and Handling](../guides/microgreen-water-and-handling.md), and mature-stage field reference [Beet](../crops/beet.md)

[^grin_beta_vulgaris]: [GRIN-Global: Beta vulgaris L. subsp. vulgaris](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7057)
[^murphy_2006_thesis]: [Murphy (2006): Greenhouse Production of Microgreens (UDel MS Thesis)](https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content)
[^umd_microgreens]: [UMD Extension: Growing Microgreens and Baby Greens Indoors](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors)
[^ufl_microgreens]: [UF/IFAS Gardening Solutions: Microgreens](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/)
[^johnny_yield_trial]: [Johnny's Selected Seeds: Micro Greens Yield Trial Comparison Chart](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf)
[^johnny_bulls_blood]: [Johnny's Selected Seeds: Beet, Bull's Blood Microgreen Seed (2912M)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/beet-bulls-blood-microgreen-seed-2912M.html)
[^udel_cercospora]: [UDel/Rutgers Weekly Crop Update: Cercospora Leaf Spot on Beet and Swiss Chard](https://sites.udel.edu/weeklycropupdate/?p=14503)
[^psu_food_safety]: [Penn State Extension: Ensuring Food Safety in Microgreens Production](https://extension.psu.edu/ensuring-food-safety-in-microgreens-production)
[^psu_growing_microgreens]: [Penn State Extension: Growing Microgreens](https://extension.psu.edu/growing-microgreens)
[^pmc9864543_review]: [Bhaswant et al. (2023): Microgreens Bioactive Molecules Review (PMC9864543)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/)
