---
type: Crop
title: Chard microgreens (Beta vulgaris, leaf beet selections)
description: Swiss chard microgreen identity, supplier material distinctions and a scoped Bright Lights
  yield observation.
status: draft
sources:
- id: grin_beta_vulgaris
  title: 'GRIN-Global Taxonomy: Beta vulgaris L. subsp. vulgaris'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7057
- id: johnny_bright_lights
  title: Bright Lights — Swiss Chard Seed (703D) | Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/vegetables/swiss-chard/bright-lights-swiss-chard-seed-703D.html
- id: johnny_rainbow_sprinkles
  title: Rainbow Sprinkles Mix — Organic Beet & Chard Microgreen Seeds (4106MG)
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-mixes/chard-and-beet-rainbow-sprinkles-mix-organic-microgreen-seed-4106MG.html
- id: johnny_yield_trial
  title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
- id: psu_growing_microgreens
  title: Growing Microgreens — Penn State Extension
  resource: https://extension.psu.edu/growing-microgreens
- id: umd_microgreens
  title: Growing Microgreens and Baby Greens Indoors — University of Maryland Extension
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: ufl_microgreens
  title: Microgreens — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
- id: murphy_2006_thesis
  title: 'Greenhouse Production of Microgreens: Growth Media, Fertilization and Seed Treatments (UDel
    MS Thesis)'
  resource: https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content
- id: udel_cercospora
  title: Cercospora Leaf Spot on Beet and Swiss Chard — UDel Weekly Crop Update
  resource: https://sites.udel.edu/weeklycropupdate/?p=14503
- id: psu_food_safety
  title: Ensuring Food Safety in Microgreens Production — Penn State Extension
  resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
- id: pmc9864543_review
  title: Microgreens—A Comprehensive Review of Bioactive Molecules and Health Benefits
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  identity:
    preferred_common_name: Chard Microgreens
    scientific_name: Beta vulgaris L. subsp. vulgaris
    cultivar_group: Leaf Beet Group / Swiss chard, microgreen use
  claims:
  - id: botany-and-stage-separation
    kind: descriptive
    statement: This profile covers leaf-beet/Swiss chard selections of Beta vulgaris subsp. vulgaris grown
      for microgreen shoots; the subspecies also includes other cultivated beet groups.
    evidence:
    - source_id: grin_beta_vulgaris
      relation: supports
      locator: 'Summary/Comment: included Garden Beet, Leaf Beet, Sugar Beet and Fodder Beet Groups'
  - id: multigerm-seed-and-color-stagger
    kind: descriptive
    statement: Johnny’s describes Bright Lights 703D as rubbed seed, whereas Rainbow Sprinkles 4106MG
      is a beet-and-chard blend whose varieties can change; their catalog seed counts do not demonstrate
      a seed-processing effect.
    evidence:
    - source_id: johnny_bright_lights
      relation: supports
      locator: Product description and Specs
    - source_id: johnny_rainbow_sprinkles
      relation: qualifies
      locator: 'Product description: beet-and-chard mix; varieties subject to change'
  - id: cultivar-trial-yield-contrast
    kind: descriptive
    statement: Johnny’s 2017 Bright Lights 703DM trial row reports averages of 31.5 g seed per 1020 tray,
      9.5 oz harvested shoots and 16.5 days to first-true-leaf harvest; these rounded observations are
      not a density optimum or a household yield forecast.
    quantity:
      property: fresh_yield_per_1020_tray
      unit: oz/tray
      value: 9.5
      basis: Bright Lights 703DM, 2017 repeated sowings; 31.5 g seed/tray; first true-leaf stage; obvious
        outliers excluded
    evidence:
    - source_id: johnny_yield_trial
      relation: supports
      locator: Page 1, row 703DM and rounding note; page 2, About the Yield Trial and harvest stage
---





Chard microgreens are young Swiss chard shoots grown for a single cut above the medium. Use the [home establishment](../procedures/establish-chard-microgreens.md) and [harvest](../procedures/harvest-chard-microgreens.md) tasks. Mature leaf harvesting is a separate route in [Swiss chard](swiss-chard.md).

<a id="botany-and-stage-separation"></a>
## Crop identity and stage

This profile selects leaf beet/Swiss chard within *Beta vulgaris* L. subsp. *vulgaris*. GRIN includes several cultivated beet groups within that subspecies, so the scientific name alone does not select the crop purpose.[^grin_beta_vulgaris] Use the selected [leaf-stage harvest cue](../procedures/harvest-chard-microgreens.md#staggered-first-true-leaf-harvest), not a universal calendar. Johnny’s 55-day label for Bright Lights concerns bunching, not microgreens.[^johnny_bright_lights]

<a id="multigerm-seed-and-color-stagger"></a>
## Supplier material distinctions

Johnny’s describes Bright Lights 703D as decorticated (rubbed) seed and lists an average 30,400 seeds/lb. Rainbow Sprinkles 4106MG is explicitly a beet-and-chard mixture, with varieties subject to availability; its separate average is 25,700 seeds/lb.[^johnny_bright_lights][^johnny_rainbow_sprinkles] These are different products, not a controlled rubbed-versus-unrubbed comparison. No faster emergence, improved hull shedding or fixed color-development schedule follows from the count difference.

Record the actual product, lot and processing. Rainbow Sprinkles’ supplier description selects components for similar maturity; it does not establish that the mix must be held to let particular colors catch up.[^johnny_rainbow_sprinkles] Use the [covered-sowing procedure](../procedures/establish-chard-microgreens.md#cover-burial-and-weighted-cap) while investigating retained coats separately.

<a id="cultivar-trial-yield-contrast"></a>
## Bright Lights supplier trial

Johnny’s 2017 row 703DM reports averages of 31.5 g seed per 1020 tray, 9.5 oz shoots and 16.5 days to maturity. Harvest was at first true leaf. Each variety was sown at least three times from mid-August through late October; density was judged by eye, seed mass measured by packet-weight difference, obvious outliers excluded and results rounded to half units.[^johnny_yield_trial]

This observation is neither a randomized density comparison nor a yield forecast for the home route. A separate trial with a different cultivar, tray and environment cannot isolate a light or seeding-rate effect. Record actual growing area, seed lot and harvest stage before comparing results.

<a id="burial-and-weight-hull-shedding"></a>
## Quick Reference

| Attribute | Microgreen Guidance |
| :--- | :--- |
| **Material** | [Untreated seed and clean materials](../procedures/establish-chard-microgreens.md#seed-preparation-rubbed-vs-raw). |
| **Site / Substrate / pH** | [Home tray substrate](../procedures/establish-chard-microgreens.md#seeding-rate-low-vs-high-density) and [indoor care](../procedures/establish-chard-microgreens.md#stagger-management-and-bottom-irrigation). |
| **Planting / Spacing / Propagules** | [Selected presoak](../procedures/establish-chard-microgreens.md#presoak-and-vermiculite-conditioning), [starting density](../procedures/establish-chard-microgreens.md#seeding-rate-low-vs-high-density) and [covered sowing](../procedures/establish-chard-microgreens.md#cover-burial-and-weighted-cap). |
| **Care / Sanitation** | Follow the [short-cycle home care task](../procedures/establish-chard-microgreens.md#stagger-management-and-bottom-irrigation); inert substrates and longer cycles need separate nutrient guidance. |
| **Diagnostics / Investigate** | Use [seedling-failure checks](../guides/microgreen-seedling-failure.md) and [suspect-crop response](../guides/microgreen-water-and-handling.md#mold-disposition). Crop-specific diagnostic assertions remain under review. |
| **Harvest & Postharvest / Preparation** | Follow the [selected home harvest stage](../procedures/harvest-chard-microgreens.md#staggered-first-true-leaf-harvest) and [refrigerator/preparation route](../procedures/harvest-chard-microgreens.md#postharvest-chill-storage). Chard-specific commercial shelf life remains unresolved. |
| **Safety / Nutrition / Lookalikes** | Use the [shared handling guide](../guides/microgreen-water-and-handling.md). Composition, oxalate and cultivar-specific nitrate values need original-method review; no dietary prescription or identification by stem color alone is established here. |
| **Sources / Gaps** | Home establishment and harvest now have scoped extension routes. A [floating study and nitrate observation](../sources/chard-microgreens-research.md#floating-study-scope) now have scoped evidence. Processing effects, other composition and complete controlled-system tasks remain unresolved; see [sources](../sources/chard-microgreens-research.md). |

<a id="cercospora-and-cold-storage"></a>
## Workflow Navigation

- **Establishment & Cultural Protocol:** [Establish Chard Microgreens](../procedures/establish-chard-microgreens.md)
- **Diagnostics, Harvest, Postharvest & Culinary Safety:** [Harvest Chard Microgreens](../procedures/harvest-chard-microgreens.md)
- **Related Bundle Standards:** [Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md), [Microgreen Water and Handling](../guides/microgreen-water-and-handling.md), and mature-stage field reference [Swiss Chard](../crops/swiss-chard.md)

[^grin_beta_vulgaris]: [GRIN-Global: Beta vulgaris L. subsp. vulgaris](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7057)
[^johnny_bright_lights]: [Johnny's Selected Seeds: Bright Lights Swiss Chard Seed (703D)](https://www.johnnyseeds.com/vegetables/swiss-chard/bright-lights-swiss-chard-seed-703D.html)
[^johnny_rainbow_sprinkles]: [Johnny's Selected Seeds: Rainbow Sprinkles Mix Organic Beet & Chard Microgreen Seeds (4106MG)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-mixes/chard-and-beet-rainbow-sprinkles-mix-organic-microgreen-seed-4106MG.html)
[^johnny_yield_trial]: [Johnny's Selected Seeds: Micro Greens Yield Trial Comparison Chart](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf)
[^psu_growing_microgreens]: [Penn State Extension: Growing Microgreens](https://extension.psu.edu/growing-microgreens)
[^umd_microgreens]: [UMD Extension: Growing Microgreens and Baby Greens Indoors](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors)
[^ufl_microgreens]: [UF/IFAS Gardening Solutions: Microgreens](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/)
[^murphy_2006_thesis]: [Murphy (2006): Greenhouse Production of Microgreens (UDel MS Thesis)](https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content)
[^udel_cercospora]: [UDel/Rutgers Weekly Crop Update: Cercospora Leaf Spot on Beet and Swiss Chard](https://sites.udel.edu/weeklycropupdate/?p=14503)
[^psu_food_safety]: [Penn State Extension: Ensuring Food Safety in Microgreens Production](https://extension.psu.edu/ensuring-food-safety-in-microgreens-production)
[^pmc9864543_review]: [Bhaswant et al. (2023): Microgreens Bioactive Molecules Review (PMC9864543)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/)
