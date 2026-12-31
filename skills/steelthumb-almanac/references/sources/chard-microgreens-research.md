---
type: Source
title: 'Research Notes and Source Synthesis: Chard Microgreens'
description: Source evaluation, yield comparisons across light and seeding density, seed-coat burial divergences,
  and research gaps for Swiss chard microgreens.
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
- id: johnny_production_pdf
  title: Microgreens Production Tech Sheet — Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
- id: psu_growing_microgreens
  title: Growing Microgreens — Penn State Extension
  resource: https://extension.psu.edu/growing-microgreens
- id: psu_food_safety
  title: Ensuring Food Safety in Microgreens Production — Penn State Extension
  resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
- id: umd_microgreens
  title: Growing Microgreens and Baby Greens Indoors — University of Maryland Extension
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: ufl_microgreens
  title: Microgreens — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
- id: usu_microgreens
  title: Grow Your Own Microgreens — Utah State University Extension
  resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
- id: udel_cercospora
  title: Cercospora Leaf Spot on Beet and Swiss Chard — UDel Weekly Crop Update
  resource: https://sites.udel.edu/weeklycropupdate/?p=14503
- id: murphy_2006_thesis
  title: 'Greenhouse Production of Microgreens: Growth Media, Fertilization and Seed Treatments (UDel
    MS Thesis)'
  resource: https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content
- id: purdue_foodlink
  title: Microgreens — FoodLink, Purdue Extension
  resource: https://extension.purdue.edu/foodlink/food.php?food=microgreens
- id: pmc9864543_review
  title: Microgreens—A Comprehensive Review of Bioactive Molecules and Health Benefits
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: chard-yield-gap-psu-vs-johnnys
    kind: descriptive
    statement: 'Primary yield benchmarks differ markedly by seeding rate and light intensity: PSU unlit
      greenhouse cycles seeded Ruby Red Chard at 10–15 g/flat to harvest 70.6 g (0.16 lb) in 2 weeks,
      whereas Johnny''s farm trials seeded Bright Lights (703DM) at 31.5 g/flat to average 9.5 oz (~269
      g) at 16.5 days.'
    evidence:
    - source_id: psu_growing_microgreens
      relation: supports
      locator: Estimated Yield table (Ruby Red Chard 70.6 g/tray over 2 weeks without supplemental lights)
    - source_id: johnny_yield_trial
      relation: qualifies
      locator: 703DM Bright Lights (31.5 g seed, 9.5 oz yield, 16.5 d avg)
  - id: cover-burial-emphasis-on-chard
    kind: descriptive
    statement: IFAS lists Swiss chard among crops best covered with medium; that advice does not establish
      a chard-specific cover thickness or tray weight.
    evidence:
    - source_id: ufl_microgreens
      relation: supports
      locator: 'Growing: cover categories'
---



This dossier includes reviewed passages and claims still requiring audit for [Chard Microgreens](../crops/chard-microgreens.md) (*Beta vulgaris* subsp. *vulgaris* Cicla / Flavescens cultivars harvested at the microgreen stage).

## Source Base Summary

1. **Botany & Seed Processing:** USDA GRIN-Global (`id=7057`) maps leaf beet (*var. cicla*) and Swiss chard (*var. flavescens*) directly under *Beta vulgaris* subsp. *vulgaris* [^grin_beta_vulgaris]. Johnny's `'Bright Lights'` (`703D`) specifies decorticated (`rubbed`) multigerm seed averaging `~30,400 seeds/lb` versus unrubbed `Rainbow Sprinkles Mix` (`4106MG`, `~25,700 seeds/lb`) [^johnny_bright_lights][^johnny_rainbow_sprinkles].
2. **Cultivar Trial Benchmarks:** Johnny's 2017 farm yield trial provides exact metrics for `703DM Chard, Bright Lights` (`31.5 g` seed/1020 flat -> `9.5 oz` avg yield at `16.5 d`) [^johnny_yield_trial], sharply contrasted with Penn State Extension's 14–28 cycle unlit greenhouse `'Ruby Red Chard'` runs (`10–15 g` seed -> `70.6 g/tray` in 2 weeks) [^psu_growing_microgreens].
3. **Home establishment:** The [revised task](../procedures/establish-chard-microgreens.md) selects UMD’s chard soak and general indoor care, with IFAS covered sowing and emergence cues. Mechanistic seed-treatment claims and weighted-tray schedules remain unresolved.[^umd_microgreens][^ufl_microgreens]
4. **Harvest and composition:** The [home harvest task](../procedures/harvest-chard-microgreens.md) uses general extension guidance. Chard-specific pathology, commercial storage and composition claims still require original-source inspection.

<a id="chard-yield-gap-psu-vs-johnnys"></a>
<a id="cover-burial-emphasis-on-chard"></a>
## Explicit Disagreements & Remaining Evidence Gaps

- **Seeding-rate & light-driven yield span (`70.6 g` vs `269 g`):** Rather than averaging away a ~`3.8×` yield difference between PSU unlit greenhouse flats (`10–15 g` seed -> `70.6 g`) and Johnny's lit/outdoor 1020 flats (`31.5 g` seed -> `9.5 oz` / `269 g`), both figures are preserved with their exact seed rates and lighting regimes [^psu_growing_microgreens][^johnny_yield_trial].
- **Remaining Gaps:** Cultivar-level germination stagger distributions across individual `'Bright Lights'` color segregates (yellow/gold vs crimson vs white), replicated soluble-oxalate (`mg/100 g FW`) measurements specifically on chard microgreens, and formal *Cercospora beticola* seed-lot thresholds in 16-day indoor flats.

[^grin_beta_vulgaris]: [GRIN-Global: Beta vulgaris L. subsp. vulgaris](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7057)
[^johnny_bright_lights]: [Johnny's Selected Seeds: Bright Lights Swiss Chard Seed (703D)](https://www.johnnyseeds.com/vegetables/swiss-chard/bright-lights-swiss-chard-seed-703D.html)
[^johnny_rainbow_sprinkles]: [Johnny's Selected Seeds: Rainbow Sprinkles Mix Organic Beet & Chard Microgreen Seeds (4106MG)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-mixes/chard-and-beet-rainbow-sprinkles-mix-organic-microgreen-seed-4106MG.html)
[^johnny_yield_trial]: [Johnny's Selected Seeds: Micro Greens Yield Trial Comparison Chart](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf)
[^johnny_production_pdf]: [Johnny's Selected Seeds: Microgreens Production Tech Sheet](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf)
[^psu_growing_microgreens]: [Penn State Extension: Growing Microgreens](https://extension.psu.edu/growing-microgreens)
[^psu_food_safety]: [Penn State Extension: Ensuring Food Safety in Microgreens Production](https://extension.psu.edu/ensuring-food-safety-in-microgreens-production)
[^umd_microgreens]: [UMD Extension: Growing Microgreens and Baby Greens Indoors](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors)
[^ufl_microgreens]: [UF/IFAS Gardening Solutions: Microgreens](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/)
[^usu_microgreens]: [USU Extension: Grow Your Own Microgreens](https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf)
[^udel_cercospora]: [UDel/Rutgers Weekly Crop Update: Cercospora Leaf Spot on Beet and Swiss Chard](https://sites.udel.edu/weeklycropupdate/?p=14503)
[^murphy_2006_thesis]: [Murphy (2006): Greenhouse Production of Microgreens (UDel MS Thesis)](https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content)
[^purdue_foodlink]: [Purdue Extension FoodLink: Microgreens](https://extension.purdue.edu/foodlink/food.php?food=microgreens)
[^pmc9864543_review]: [Bhaswant et al. (2023): Microgreens Bioactive Molecules Review (PMC9864543)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/)

<a id="home-storage-scope"></a>
## Home storage scope

The [harvest procedure](../procedures/harvest-chard-microgreens.md#postharvest-chill-storage) selects Purdue’s general unwashed refrigerator route.[^purdue_foodlink] UMD instead describes rinsing and drying before immediate use or refrigeration.[^umd_microgreens] These differently described routes do not prove a washing effect on chard shelf life. Obtain a cultivar- and package-specific study with explicit rejection criteria before a commercial holding recommendation.
