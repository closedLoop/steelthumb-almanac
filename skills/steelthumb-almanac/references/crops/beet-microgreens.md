---
type: Crop
title: 'Beet Microgreens (Beta vulgaris — Microgreen Stage)'
description: 'Indoor and greenhouse production hub for table beet microgreens grown from corky multigerm Beta vulgaris seed balls through first true leaf harvest.'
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
  - id: johnny_yield_trial
    title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf'
  - id: johnny_bulls_blood
    title: 'Beet, Bull''s Blood — Microgreen Seed (2912M)'
    resource: 'https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/beet-bulls-blood-microgreen-seed-2912M.html'
  - id: udel_cercospora
    title: 'Cercospora Leaf Spot on Beet and Swiss Chard — UDel Weekly Crop Update'
    resource: 'https://sites.udel.edu/weeklycropupdate/?p=14503'
  - id: psu_food_safety
    title: 'Ensuring Food Safety in Microgreens Production — Penn State Extension'
    resource: 'https://extension.psu.edu/ensuring-food-safety-in-microgreens-production'
  - id: psu_growing_microgreens
    title: 'Growing Microgreens — Penn State Extension'
    resource: 'https://extension.psu.edu/growing-microgreens'
  - id: pmc9864543_review
    title: 'Microgreens—A Comprehensive Review of Bioactive Molecules and Health Benefits'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  identity:
    preferred_common_name: Beet Microgreens
    scientific_name: 'Beta vulgaris L. subsp. vulgaris'
    cultivar_group: Table Beet / Garden Beet (Conditiva Group, microgreen stage)
  claims:
    - id: taxonomy-and-stage
      kind: descriptive
      statement: 'Beet microgreens are young shoots of table beet (Beta vulgaris subsp. vulgaris, family Amaranthaceae) harvested above the growing medium at full cotyledon expansion through the emerging first true leaf pair (~14–25 days after planting), botanically and food-safety distinct from rootless dark-grown sprouts and from mature 50–65 day root-and-greens beet crops.'
      evidence:
        - source_id: grin_beta_vulgaris
          relation: supports
          locator: 'Taxon detail for Beta vulgaris L. subsp. vulgaris'
        - source_id: murphy_2006_thesis
          relation: supports
          locator: 'Ch. 1.2–3.2 (Table Beet microgreen harvest definition)'
        - source_id: psu_food_safety
          relation: supports
          locator: 'Microgreens vs. sprouts food-safety distinction'
    - id: multigerm-seed-ball-morphology
      kind: descriptive
      statement: 'Table beet planting units are corky multigerm glomerules (seed balls) averaging ~53–56 seed balls/g (~1,500/oz; 27,700–32,000/lb), each containing one to several compressed achenes that can yield 3–5 shoots per seed ball along with water-soluble phenolic germination inhibitors and a tight operculum.'
      quantity:
        property: seed_count_per_gram
        unit: count/g
        min: 53
        max: 56
        basis: 'multigerm table beet seed balls (UMD ~53/g; Murphy 2006 56 +/- 0.1/g)'
      evidence:
        - source_id: murphy_2006_thesis
          relation: supports
          locator: 'Sec. 1.2 & Sec. 2.3 Table 2.1 (56 +/- 0.1 seeds/g; Taylor et al. 2003; McDonald & Copeland 1997)'
        - source_id: umd_microgreens
          relation: supports
          locator: 'Beet seed count (~1,500 seeds/oz / 53 seeds/g)'
    - id: asynchronous-germination-and-cap-clinging
      kind: descriptive
      statement: 'Because multiple achenes sit at different orientations inside a tough corky pericarp that releases phenolics and blocks gas exchange, table beet germination is asynchronous (G10-90 spanning ~2.1–2.7 days even from 15 to 25 °C) and woody husks frequently remain clamped on emerging cotyledons without shallow burial and top weight.'
      quantity:
        property: germination_spread_window
        unit: d
        min: 2.1
        max: 2.7
        basis: 'G10-90 window across 15–25 °C incubation on blotters'
      evidence:
        - source_id: murphy_2006_thesis
          relation: supports
          locator: 'Sec. 2.3 & Table 2.2 (G50 = 5.1 d at 15 °C vs 2.1 d at 25 °C; G10-90 2.1–2.7 d)'
    - id: bulls-blood-yield-benchmark
      kind: descriptive
      statement: 'In replicated 2017 farm trials harvested at the first true-leaf stage in 1020 flats, Bull''s Blood beet sown at an average of 23 g per tray matured in an average of 17 days (listed range 16–25 days) and yielded an average of 7.5 oz (213 g) of cut shoots per tray.'
      quantity:
        property: fresh_yield_per_1020_tray
        unit: oz/tray
        value: 7.5
        basis: 'Bull''s Blood beet seeded at 23 g/tray, 17-day mean maturity at first true leaf'
      evidence:
        - source_id: johnny_yield_trial
          relation: supports
          locator: 'Table row 2912M Beet, Bull''s Blood (23 g seed, 7.5 oz yield, 17 d)'
        - source_id: johnny_bulls_blood
          relation: supports
          locator: '2912M product specs and 16–25 days to maturity range'
    - id: beet-slow-crop-protocol
      kind: recommendation
      statement: 'Treat beet microgreens as a slow-growing Amaranthaceae tray crop rather than a fast brassica: use untreated or organic clean seed, pre-soak and rinse corky glomerules (or vermiculite-pregerminate in commercial settings), sow into fresh 1–1.5 in peat-lite or coir, apply thin 2–5 mm media cover under weighted blackout, then switch strictly to sub-irrigation with continuous horizontal airflow.'
      evidence:
        - source_id: umd_microgreens
          relation: supports
          locator: 'Amaranthaceae slow-growing group, 6–12 h soak, media depth, bottom watering, airflow'
        - source_id: ufl_microgreens
          relation: qualifies
          locator: 'Prescribes 24 h soak and light cover for beet seed'
        - source_id: psu_growing_microgreens
          relation: supports
          locator: 'Untreated seed requirement and sub-irrigation against damping-off'
    - id: cercospora-and-damping-off-risk
      kind: recommendation
      statement: 'Avoid overhead watering after emergence and never sow untreated field-save seed with unknown disease history: Cercospora beticola (seed-borne leaf spot favored at 77–90 °F day and splashy foliage) and substrate-line damping-off ruin dense Amaranthaceae canopies.'
      evidence:
        - source_id: udel_cercospora
          relation: supports
          locator: 'Seed-borne Cercospora beticola symptoms and overhead irrigation warning'
        - source_id: psu_growing_microgreens
          relation: supports
          locator: 'Damping-off control via clean media and bottom watering'
    - id: postharvest-chill-and-bioactives
      kind: descriptive
      statement: 'Red beet microgreens concentrate betalains (reported at ~432.7 mg betaxanthins and ~226.7 mg betacyanins per 100 g in 10-day shoots) and phylloquinone; chill-tolerant Beta vulgaris microgreens hold 10–14 days in dark cold storage at 41 °F (5 °C) when harvested dry with clean scissors, while commercial product should not be pre-washed and home harvests should be rinsed immediately before raw service.'
      evidence:
        - source_id: pmc9864543_review
          relation: supports
          locator: 'Table 2 (Red Beets 10-day betalains/polyphenols) & Sec. 5.2 (Xiao et al. 2015 Bull''s Blood phylloquinone)'
        - source_id: psu_growing_microgreens
          relation: supports
          locator: '41 °F dark storage shelf life and unwashed commercial rule'
        - source_id: psu_food_safety
          relation: supports
          locator: 'Potable water, scissor sanitation, and consumer raw-produce handling'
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
- **Staggered emergence:** because achenes sit at varying angles inside each glomerule, the `10%`-to-`90%` germination spread (`G10–90`) still spans `2.1–2.7 days` across `15–25 °C` even when final germination reaches `97–99%` [^murphy_2006_thesis].
- **Clinging "helmet head" hulls:** without a light `2–5 mm` media covering and firm weighted contact during blackout, shoots carry hard corky clusters aloft on their cotyledons instead of shedding them below the media line.

<a id="bulls-blood-yield-benchmark"></a>
## Quick Reference

| Attribute | Microgreen Guidance |
| :--- | :--- |
| **Material** | Untreated or organic multigerm *Beta vulgaris* microgreen seed lots (`'Bull's Blood'` burgundy foliage/stems; `'Early Wonder Tall Top'` / `'Red Beet'` green blades with red stems; `'Yellow'` golden stems). Never sow fungicide/pesticide-treated field seed because persistent corky hulls can carry residue into harvest [^johnny_bulls_blood][^psu_growing_microgreens]. |
| **Site / Substrate / pH** | Clean, single-use `1–1.5 in` (`2.5–3.8 cm`) peat-lite or coir-vermiculite mix (`Jiffy Mix 921` baseline `CEC ~74.5 meq/L`, `pH ~5.7`) rather than high-C:N wood or paper fiber mulches; target `65–75 °F (18–24 °C)` (`~16 h` light after blackout, `DLI < 20 mol/m²/day`, constant gentle horizontal airflow) [^murphy_2006_thesis][^umd_microgreens][^psu_growing_microgreens]. |
| **Planting / Spacing / Propagules** | Extension methods diverge cleanly: `UMD` recommends a `6–12 h` cool-water pre-soak [^umd_microgreens]; `UF/IFAS` prescribes `24 h` soaking [^ufl_microgreens]; UDel trials (`Murphy 2006`) achieved `+18%` faster/heavier 15-DAP harvest by pre-germinating seed balls `4.5–5 days` at `20 °C` in fine grade-5 vermiculite (`150–200% w/w` water) [^murphy_2006_thesis]. Sow densely (`6–8 seed balls/sq in`, `~23 g/1020 tray` for `'Bull's Blood'`, or `~200 g/m²` commercial 1X rate), cover lightly (`2–5 mm` fine mix/vermiculite), and press under weighted blackout (`4–5 d`) [^ufl_microgreens][^johnny_yield_trial][^murphy_2006_thesis]. |
| **Care / Sanitation** | Mist gently only to settle seed/top-dressing, then **bottom-water** via nested/ebb-and-flow trays without leaving standing water; vent humidity domes promptly at emergence and maintain horizontal fan movement [^umd_microgreens][^psu_growing_microgreens]. Peat-lite supports 14-day growth on plain water (`UMD`), whereas supplemental dilute feed (`50–100 ppm N` from `20-10-20`, or preplant `1000 mg N/L Ca(NO3)2 + 100 mg N/L` daily per UDel commercial trial) boosts fresh yield `+52%` while avoiding `1000 + 150 mg N/L` salt toxicity [^psu_growing_microgreens][^murphy_2006_thesis]. |
| **Diagnostics / Investigate** | **Clinging corky hulls ("helmet heads"):** benign physical coat retention from surface sowing without cover/weight—do not splash overhead; increase dry air movement or improve top-dressing depth on the next flat. **Fuzzy white/gray mold webs:** discard whole tray rather than spot-harvesting [^psu_food_safety] (distinguish true mycelial webs from fine fuzz around individual root crowns). **Tan leaf spots with purple-red halos:** suspect seed-borne *Cercospora beticola* exacerbated by overhead splash and warm nights (`>60 °F`) [^udel_cercospora]. **Pinched brown hypocotyl collapse at soil line:** damping-off favored by wet surface media and weak airflow [^psu_growing_microgreens]. |
| **Harvest & Postharvest / Preparation** | Cut **one-cut** cleanly above media at expanded cotyledons to 1st true leaf (`~14–25 d`; Johnny's `'Bull's Blood'` trial mean `17 d`, `7.5 oz` yield from `23 g` seed) using sanitized sharp scissors so perlite/peat never contaminates pack-outs [^johnny_yield_trial][^psu_growing_microgreens]. Do not wash commercial cuts before packing; chill dark at `41 °F (5 °C)` (`10–14 d` commercial life vs `2–4 d` ambient). Home growers rinse gently under cool running potable water immediately before raw consumption [^psu_growing_microgreens][^umd_microgreens]. |
| **Safety / Nutrition / Lookalikes** | High betalains (`432.7 mg` betaxanthins & `226.7 mg` betacyanins per `100 g` in 10-day red beet) and phylloquinone (`~2.1–4 µg/g` across *Xiao et al.* microgreen surveys) [^pmc9864543_review]. Caution: mature *Beta vulgaris* greens are high-oxalate and nitrate-accumulating, while cultivar-level soluble oxalate and nitrate data across N-fertilized microgreen harvests remain limited; treat severe calcium-oxalate stone diets conservatively. Distinguish beet microgreens (succulent crimson/burgundy or bright red stems, sweet earthy flavor) from crimson-stemmed amaranth (smaller smooth oval leaves, tiny seeds) and brassicas. |
| **Sources / Gaps** | See [Beet Microgreens Research Sources](../sources/beet-microgreens-research.md). Evidence is strong for propagation, fertility, and betalain pigments; quantitative soluble-oxalate ranges across cultivar × N-rate microgreen harvests and *Cercospora* transmission thresholds in 14–21 day indoor flats remain priority gaps. |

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
