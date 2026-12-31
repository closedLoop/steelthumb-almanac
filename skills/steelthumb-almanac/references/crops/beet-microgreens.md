---
type: Crop
title: Beet Microgreens (Beta vulgaris — Microgreen Stage)
description: Table beet microgreen identity, scoped supplier yield observation and navigation to home
  tray establishment and harvest.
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
- id: illinois_beet
  title: It’s hard to beat a good beet — Ryan Pankau, Illinois Extension (2019)
  resource: https://extension.illinois.edu/blogs/garden-scoop/2019-07-12-its-hard-beat-good-beet
steelthumb:
  ontology_version: '0.2'
  license: MIT
  identity:
    preferred_common_name: Beet Microgreens
    scientific_name: Beta vulgaris L. subsp. vulgaris
    cultivar_group: Garden Beet Group (table beet grown for microgreens)
  claims:
  - id: taxonomy-and-stage
    kind: descriptive
    statement: This profile covers table/garden beet grown for microgreen shoots. GRIN includes Garden
      Beet, Leaf Beet, Sugar Beet and Fodder Beet groups within Beta vulgaris subsp. vulgaris; the subspecies
      name alone does not distinguish their cropping purposes.
    evidence:
    - source_id: grin_beta_vulgaris
      relation: supports
      locator: 'Taxon summary, Comment: included cultivated groups'
  - id: multigerm-seed-ball-morphology
    kind: descriptive
    statement: Multigerm beet planting units are seed clusters in dried fruit, so several seedlings can
      emerge from a single planted unit; this is not a guaranteed shoot count for every lot.
    evidence:
    - source_id: illinois_beet
      relation: supports
      locator: 'Planning and planting beets: Planting beet seeds'
  - id: bulls-blood-yield-benchmark
    kind: descriptive
    statement: Johnny’s 2017 Bull’s Blood microgreen row reports averages of 23 g seed and 7.5 oz harvested
      shoots per 1020 tray, with 17 days to first-true-leaf harvest; these are rounded supplier trial
      observations, not a tested density optimum.
    quantity:
      property: fresh_yield_per_1020_tray
      unit: oz/tray
      value: 7.5
      basis: Rounded supplier average; Bull’s Blood, 2017 research-farm sowings, 23 g/1020 tray, first
        true-leaf harvest; obvious outliers excluded
    evidence:
    - source_id: johnny_yield_trial
      relation: supports
      locator: Page 1, row 2912M and rounding note; page 2, About the Yield Trial and Stage of Maturity
        at Harvest
---




Beet microgreens are young table-beet shoots cut above the growing medium. Use the [home establishment task](../procedures/establish-beet-microgreens.md) and [home harvest task](../procedures/harvest-beet-microgreens.md) for the selected tray route. Growing mature roots and tops is a separate task in [Beet](beet.md).

<a id="taxonomy-and-stage"></a>
## Identity and edible stage

GRIN treats *Beta vulgaris* L. subsp. *vulgaris* as including Garden Beet, Leaf Beet, Sugar Beet and Fodder Beet groups. Select table/garden beet material for this profile; the subspecies label alone does not select the crop purpose.[^grin_beta_vulgaris] Microgreens here are harvested stems and leaves above the medium, using the [selected leaf-stage endpoint](../procedures/harvest-beet-microgreens.md#harvest-timing-and-one-cut-method). This page is not a sprout-production procedure or a universal days-to-harvest calendar.

<a id="multigerm-seed-ball-morphology"></a>
<a id="asynchronous-germination-and-cap-clinging"></a>
## Planting units and emergence

A multigerm beet planting unit is a cluster of seeds in dried fruit; several seedlings may emerge from it.[^illinois_beet] Count planted units separately from emerged shoots when recording a tray. This does not guarantee a fixed number of shoots per unit or establish that all commercial lots are multigerm. Confirm the supplier’s cultivar and seed processing description. Use the [selected presoak and sowing route](../procedures/establish-beet-microgreens.md#presoak-and-pregermination-options); retained coats do not by themselves establish a cause or a need for tray weights.

<a id="bulls-blood-yield-benchmark"></a>
## Supplier yield observation

Johnny’s Bull’s Blood row reports 23 g seed per 1020 tray, 7.5 oz harvested shoots and 17 days to maturity, all averages. Each variety was sown at least three times from mid-August through late October 2017; sowing was judged by eye and seed mass measured by packet-weight difference. Obvious outliers, including poor germination, were excluded; values were rounded to half units. All varieties were harvested at first true leaf.[^johnny_yield_trial]

This is a starting observation, not a randomized density comparison, a guaranteed yield or the expected duration of the home route. It does not establish an equivalence between grams per tray and the general planting-unit spacing in the establishment task. Record local seed lot, actual growing area and harvest stage before comparing results.

## Quick Reference

| Attribute | Microgreen Guidance |
| :--- | :--- |
| **Material** | [Untreated seed and clean materials](../procedures/establish-beet-microgreens.md#seed-lot-and-untreated-requirement). |
| **Site / Substrate / pH** | [Soilless bed depth](../procedures/establish-beet-microgreens.md#peat-lite-media-depth) and [general indoor care](../procedures/establish-beet-microgreens.md#emergence-temperature-lighting-and-fertigation). |
| **Planting / Spacing / Propagules** | [Scoped presoak](../procedures/establish-beet-microgreens.md#presoak-and-pregermination-options), [starting density](../procedures/establish-beet-microgreens.md#seeding-rate-density), and [light covering/emergence cue](../procedures/establish-beet-microgreens.md#thin-cover-and-weighted-blackout). |
| **Care / Sanitation** | Use the [short-cycle home care guidance](../procedures/establish-beet-microgreens.md#emergence-temperature-lighting-and-fertigation). Commercial fertilizer treatments have [unresolved dosing and interpretation limits](../sources/beet-microgreens-research.md#fertility-response-tradeoff). |
| **Diagnostics / Investigate** | Use the [seedling-failure guide](../guides/microgreen-seedling-failure.md) and [suspect-crop response](../guides/microgreen-water-and-handling.md#mold-disposition). Crop-specific pathology claims remain under review. |
| **Harvest & Postharvest / Preparation** | Follow the [selected home leaf-stage harvest](../procedures/harvest-beet-microgreens.md#harvest-timing-and-one-cut-method), [refrigerator method](../procedures/harvest-beet-microgreens.md#chill-tolerant-cold-storage) and [preparation links](../procedures/harvest-beet-microgreens.md#consumer-rinse-and-oxalate-safety). Commercial shelf life remains unresolved. |
| **Safety / Nutrition / Lookalikes** | Use the shared [handling guidance](../guides/microgreen-water-and-handling.md). See the [scoped red-beet composition observation](../sources/beet-microgreens-research.md#red-beet-composition-study). Cultivar-specific ranges and oxalate remain unresolved; no therapeutic advice or identification by color alone is established here. |
| **Controlled systems** | [Yellow Lady floating-hydroponic study](../sources/beet-microgreens-research.md#yellow-lady-floating-study): cultivation demonstrated in one study. Also see the [NFT comparison and its limits](../sources/beet-microgreens-research.md#nft-comparison-scope). Complete operating methods and local applicability remain unresolved. Aquaponics and aeroponics need separate evidence. |
| **Sources / Gaps** | See [research scope](../sources/beet-microgreens-research.md). Home establishment and harvest have scoped extension routes; composition applicability, commercial pregermination, beet-specific storage and controlled-system routes remain under review. |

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

[^illinois_beet]: [Ryan Pankau (2019), Illinois Extension: It’s hard to beat a good beet](https://extension.illinois.edu/blogs/garden-scoop/2019-07-12-its-hard-beat-good-beet), Planning and planting beets.
