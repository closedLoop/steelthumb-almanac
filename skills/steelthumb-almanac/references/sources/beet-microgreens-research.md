---
type: Source
title: 'Research Notes and Source Synthesis: Beet Microgreens'
description: 'Source synthesis, cross-source disagreements, and remaining evidence gaps for Beta vulgaris table beet microgreens.'
status: draft
sources:
  - id: grin_beta_vulgaris
    title: 'GRIN-Global Taxonomy: Beta vulgaris L. subsp. vulgaris'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7057'
  - id: murphy_2006_thesis
    title: 'Greenhouse Production of Microgreens: Growth Media, Fertilization and Seed Treatments (UDel MS Thesis)'
    resource: 'https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content'
  - id: umd_microgreens
    title: 'Growing Microgreens and Baby Greens Indoors — University of Maryland Extension'
    resource: 'https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors'
  - id: ufl_microgreens
    title: 'Microgreens — UF/IFAS Gardening Solutions'
    resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/'
  - id: johnny_production_pdf
    title: 'Microgreens Production Tech Sheet — Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf'
  - id: johnny_yield_trial
    title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf'
  - id: johnny_bulls_blood
    title: 'Beet, Bull''s Blood — Microgreen Seed (2912M)'
    resource: 'https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/beet-bulls-blood-microgreen-seed-2912M.html'
  - id: johnny_red_beet
    title: 'Beet, Red Beet Organic Microgreen Seed (4544MG)'
    resource: 'https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/beet-red-beet-organic-microgreen-seed-4544MG.html'
  - id: psu_growing_microgreens
    title: 'Growing Microgreens — Penn State Extension'
    resource: 'https://extension.psu.edu/growing-microgreens'
  - id: psu_food_safety
    title: 'Ensuring Food Safety in Microgreens Production — Penn State Extension'
    resource: 'https://extension.psu.edu/ensuring-food-safety-in-microgreens-production'
  - id: udel_cercospora
    title: 'Cercospora Leaf Spot on Beet and Swiss Chard — UDel Weekly Crop Update'
    resource: 'https://sites.udel.edu/weeklycropupdate/?p=14503'
  - id: usu_microgreens
    title: 'Grow Your Own Microgreens — Utah State University Extension'
    resource: 'https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf'
  - id: purdue_foodlink
    title: 'Microgreens — FoodLink, Purdue Extension'
    resource: 'https://extension.purdue.edu/foodlink/food.php?food=microgreens'
  - id: pmc9864543_review
    title: 'Microgreens—A Comprehensive Review of Bioactive Molecules and Health Benefits'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/'
  - id: pmc11842852_nutrition
    title: 'Nutritional Quality Profiles of Six Microgreens'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11842852/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: soak-versus-vermiculite-divergence
      kind: descriptive
      statement: 'Primary extension and empirical sources disagree on pre-sowing hydration for corky table beet glomerules: UMD advises 6–12 h soaking, UF/IFAS advises 24 h soaking, whereas UDel trials (Murphy 2006; Lee et al. 2004) showed water/H2O2 soaks underperformed 4.5-day moist vermiculite pre-germination at 20 °C (+18% 15-DAP yield).'
      evidence:
        - source_id: umd_microgreens
          relation: supports
          locator: '6–12 h pre-soak'
        - source_id: ufl_microgreens
          relation: contradicts
          locator: '24 h beet soak'
        - source_id: murphy_2006_thesis
          relation: qualifies
          locator: 'Ch. 7 & Ch. 9 vermiculite pre-germination results'
    - id: fertility-response-tradeoff
      kind: descriptive
      statement: 'Home extension guides emphasize clear potable water over standard peat-lite for 2–3 week microgreens, whereas greenhouse trials in peat-lite demonstrate +52% commercial table beet yield from preplant 1000 mg N/L Ca(NO3)2 plus daily 100 mg N/L (21-5-20) solution feeding, turning salt-toxic at 1000 + 150 mg N/L.'
      evidence:
        - source_id: psu_growing_microgreens
          relation: qualifies
          locator: 'Zero-fertilizer sufficiency vs 50–100 ppm N supplement when iron chlorosis appears'
        - source_id: murphy_2006_thesis
          relation: supports
          locator: 'Ch. 9 Table 9.4 (1574 vs 2398 vs 1738 g/m2)'
---

This synthesis records primary evidence reviewed for [Beet Microgreens](../crops/beet-microgreens.md) (`Beta vulgaris` subsp. `vulgaris`, table/garden beet cultivars harvested at the expanded cotyledon to first-true-leaf stage).

## Primary Source Inventory

1. **Botanical Identity & Trait Group:** USDA-ARS GRIN-Global (`id=7057`) anchors *Beta vulgaris* L. subsp. *vulgaris* in Amaranthaceae, separating red/table beet (`Conditiva` group) cleanly from leaf beet / Swiss chard varieties (`cicla` / `flavescens`) while noting shared multigerm fruit biology [^grin_beta_vulgaris].
2. **Seed-Ball Biology, Substrate, Fertility & Pregermination Data:** Murphy (2006) M.S. thesis at the University of Delaware provides replicated laboratory and commercial greenhouse datasets directly on *Beta vulgaris* `'Early Wonder Tall Top'`, covering glomerule seed weight (`56/g`, 3–5 achenes/glomerule), germination speed across `15–25 °C` (`G50` `5.1–2.1 d`, `G10–90` `2.1–2.7 d`), seeding rate trade-offs (`50–201 g/m²`), thin `2–5 mm` mix cover, wood/paper mulch nitrogen immobilization vs peat-lite (`CEC 74.5 meq/L`), EC tolerance (`4–6 dS/m` Maas 1986), vermiculite pre-germination (`+18%`), and `Ca(NO3)2` + `21-5-20` fertigation (`+52%`, salt burn threshold at `1000+150 mg N/L`) [^murphy_2006_thesis].
3. **Seed-House & Home/Commercial Extension Benchmarks:** Johnny's Selected Seeds Tech Sheet (`8079`), Yield Trial (`2912M` `'Bull's Blood'`, `23 g` seed/tray -> `7.5 oz` in `17 d`), and `'Red Beet'` (`4544MG`) quantify commercial sowing rates and cultivar appearance [^johnny_production_pdf][^johnny_yield_trial][^johnny_bulls_blood][^johnny_red_beet]. UMD Extension, UF/IFAS, USU Extension (weighted blackout cap `2–5 lb`), Penn State Extension (home + FSMA food safety + `41 °F` dark cold storage), and Purdue FoodLink supply home/small-commercial sanitation and handling protocols [^umd_microgreens][^ufl_microgreens][^usu_microgreens][^psu_growing_microgreens][^psu_food_safety][^purdue_foodlink].
4. **Pathology & Phytochemistry:** UDel/Rutgers Weekly Crop Update documents seed-borne *Cercospora beticola* epidemiology and overhead-splash risk on beet foliage [^udel_cercospora]. Two peer-reviewed open-access papers (`PMC9864543` and `PMC11842852`) supply red beet microgreen betalain (`betaxanthins 432.7 mg/100 g`, `betacyanins 226.7 mg/100 g`), polyphenol, ascorbic acid (`32.72 mg/100 g FW`), organic acid, and vitamin K data [^pmc9864543_review][^pmc11842852_nutrition].

<a id="soak-versus-vermiculite-divergence"></a>
<a id="fertility-response-tradeoff"></a>
## Explicit Disagreements & Gaps

- **Soak timing vs dry vs pre-germinated vermiculite:** Home extension pages conflict (`UMD` `6–12 h` vs `UF/IFAS` `24 h`), while University of Delaware trials favored rinsing phenolic inhibitors combined with aerated moist vermiculite pre-germination (`4.5–5 d`) over static water/peroxide soaks [^umd_microgreens][^ufl_microgreens][^murphy_2006_thesis]. We preserve all three options scoped by grower context.
- **Fertigation vs unfertilized peat-lite:** Extension guides treat fertigation as optional in rich peat-lite over short 2–3 week cycles (`50–100 ppm N` only for clear deficiency), whereas commercial trials show clear biomass boosts (`+52%`) with calcium nitrate + soluble NPK up to the `1000+150 mg N/L` toxicity ceiling [^psu_growing_microgreens][^murphy_2006_thesis].
- **Remaining Gaps:** Replicated soluble **oxalate** (`mg/100 g FW`) and tissue **nitrate** benchmarks specifically for red/bull's-blood beet microgreens across zero- vs high-nitrate fertilization regimes, plus direct seed-lot testing thresholds for *Cercospora beticola* transmission in 14–21 day indoor microgreen trays.

[^grin_beta_vulgaris]: [GRIN-Global: Beta vulgaris L. subsp. vulgaris](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7057)
[^murphy_2006_thesis]: [Murphy (2006): Greenhouse Production of Microgreens (UDel MS Thesis)](https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content)
[^umd_microgreens]: [UMD Extension: Growing Microgreens and Baby Greens Indoors](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors)
[^ufl_microgreens]: [UF/IFAS Gardening Solutions: Microgreens](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/)
[^johnny_production_pdf]: [Johnny's Selected Seeds: Microgreens Production Tech Sheet](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf)
[^johnny_yield_trial]: [Johnny's Selected Seeds: Micro Greens Yield Trial Comparison Chart](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf)
[^johnny_bulls_blood]: [Johnny's Selected Seeds: Beet, Bull's Blood Microgreen Seed (2912M)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/beet-bulls-blood-microgreen-seed-2912M.html)
[^johnny_red_beet]: [Johnny's Selected Seeds: Red Beet Organic Microgreen Seed (4544MG)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/beet-red-beet-organic-microgreen-seed-4544MG.html)
[^psu_growing_microgreens]: [Penn State Extension: Growing Microgreens](https://extension.psu.edu/growing-microgreens)
[^psu_food_safety]: [Penn State Extension: Ensuring Food Safety in Microgreens Production](https://extension.psu.edu/ensuring-food-safety-in-microgreens-production)
[^udel_cercospora]: [UDel/Rutgers Weekly Crop Update: Cercospora Leaf Spot on Beet and Swiss Chard](https://sites.udel.edu/weeklycropupdate/?p=14503)
[^usu_microgreens]: [USU Extension: Grow Your Own Microgreens](https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf)
[^purdue_foodlink]: [Purdue Extension FoodLink: Microgreens](https://extension.purdue.edu/foodlink/food.php?food=microgreens)
[^pmc9864543_review]: [Bhaswant et al. (2023): Microgreens Bioactive Molecules Review (PMC9864543)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/)
[^pmc11842852_nutrition]: [Balik et al. (2025): Nutritional Quality Profiles of Six Microgreens (PMC11842852)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11842852/)
