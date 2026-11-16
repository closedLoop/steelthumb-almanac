---
type: Procedure
title: 'Diagnose, Harvest, Postharvest Cool, and Safely Serve Beet Microgreens'
description: 'Canopy diagnostics, first-true-leaf one-cut harvest, 41 F chill storage, and culinary oxalate/sanitation protocol for Beta vulgaris table beet microgreens.'
status: draft
sources:
  - id: udel_cercospora
    title: 'Cercospora Leaf Spot on Beet and Swiss Chard — UDel Weekly Crop Update'
    resource: 'https://sites.udel.edu/weeklycropupdate/?p=14503'
  - id: psu_food_safety
    title: 'Ensuring Food Safety in Microgreens Production — Penn State Extension'
    resource: 'https://extension.psu.edu/ensuring-food-safety-in-microgreens-production'
  - id: psu_growing_microgreens
    title: 'Growing Microgreens — Penn State Extension'
    resource: 'https://extension.psu.edu/growing-microgreens'
  - id: johnny_yield_trial
    title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf'
  - id: johnny_production_pdf
    title: 'Microgreens Production Tech Sheet — Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf'
  - id: umd_microgreens
    title: 'Growing Microgreens and Baby Greens Indoors — University of Maryland Extension'
    resource: 'https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors'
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
  relations:
    - predicate: applies_to
      target: /crops/beet-microgreens.md
  claims:
    - id: preharvest-diagnostics-triage
      kind: recommendation
      statement: 'Before cutting, separate clinging dry corky glomerule coats (a physical burial/weight defect) and fine fuzzy root hairs near the media line from pinched-stem damping-off, moldy webs (requiring full-tray disposal), and circular tan leaf spots with dark purple-red borders indicating seed-borne Cercospora beticola under overhead moisture.'
      evidence:
        - source_id: udel_cercospora
          relation: supports
          locator: 'Cercospora beticola tan necrotic spots with purple borders and overhead splash spread'
        - source_id: psu_food_safety
          relation: supports
          locator: 'Moldy microgreen tray disposal rule'
        - source_id: psu_growing_microgreens
          relation: supports
          locator: 'Damping-off symptoms and iron deficiency chlorosis on unfertilized water-only flats'
    - id: harvest-timing-and-one-cut-method
      kind: recommendation
      statement: 'Harvest beet microgreens as a one-cut crop when cotyledons are fully open and the first pair of true leaves emerges (typically 14–25 days; Johnny''s ''Bull''s Blood'' averaged 17 days and 7.5 oz per 1020 flat), cutting cleanly just above the substrate with sanitized sharp scissors or knives to exclude peat, vermiculite, or perlite grit.'
      quantity:
        property: days_to_harvest
        unit: d
        min: 14
        max: 25
        basis: 'first true leaf emergence window (17-day mean in Johnny''s 2017 Bull''s Blood trial)'
      evidence:
        - source_id: johnny_yield_trial
          relation: supports
          locator: '2912M Beet, Bull''s Blood 17 d average maturity at first true-leaf stage, 7.5 oz yield'
        - source_id: johnny_production_pdf
          relation: supports
          locator: 'One-cut harvest at first true leaf (~1–2 in height) without substrate contamination'
        - source_id: psu_growing_microgreens
          relation: supports
          locator: 'Sharp scissors preserve postharvest life better than tearing electric clippers'
    - id: chill-tolerant-cold-storage
      kind: recommendation
      statement: 'Skip commercial pre-wash baths that hasten decay and hold dry-packed beet microgreens (like other chill-tolerant Beta vulgaris trays) in ventilated dark cold storage around 41 °F (5 °C), extending usable shelf life to 10–14 days versus 2–4 days at ambient temperatures or 5–7 days wrapped in damp paper towel in home refrigerator crispers.'
      quantity:
        property: postharvest_storage_temperature
        unit: degF
        value: 41
        basis: 'optimal dark cold storage temperature for chill-tolerant microgreens'
      evidence:
        - source_id: psu_growing_microgreens
          relation: supports
          locator: 'Commercial non-wash practice and 41 °F (5 °C) dark cold storage giving 10–14 d shelf life'
        - source_id: purdue_foodlink
          relation: qualifies
          locator: 'Home short-term crisper storage (5–7 d wrapped in damp paper towel)'
    - id: consumer-rinse-and-oxalate-safety
      kind: recommendation
      statement: 'Instruct consumers to gently rinse fresh beet microgreens under clean running potable water right before raw service away from raw meat juices; highlight abundant betalains and vitamin C while preserving a conservative medical caution that Beta vulgaris belongs to the high-oxalate Amaranthaceae family and can accumulate dietary nitrates under heavy nitrogen feeding.'
      evidence:
        - source_id: umd_microgreens
          relation: supports
          locator: 'Home wash immediately prior to raw consumption'
        - source_id: purdue_foodlink
          relation: supports
          locator: 'Running water rinse before eating and raw meat separation'
        - source_id: pmc9864543_review
          relation: supports
          locator: 'Red beet 10-day microgreen betaxanthins (432.7 mg/100 g), betacyanins (226.7 mg/100 g), polyphenols (313.8 mg/100 g)'
        - source_id: pmc11842852_nutrition
          relation: supports
          locator: 'Red beet microgreen ascorbic acid (32.72 mg/100 g FW), citric acid, and minerals'
---

Before harvesting [Beet Microgreens](../crops/beet-microgreens.md), inspect trays under the hygiene rules in [Microgreen Water and Handling](../guides/microgreen-water-and-handling.md) to separate harmless physical defects from seed-borne or substrate-borne pathogens.

<a id="preharvest-diagnostics-triage"></a>
## 1. Canopy Diagnostics Before Cutting

| Symptom in Flat | Likely Cause | Action |
| :--- | :--- | :--- |
| Hard woody capsules gripping cotyledon tips | Shallow burial / skipped top weight on multigerm glomerules | Keep foliage dry; brush gently only after firm emergence or hand-pick stray shells; adjust top-dressing depth on next batch. |
| Fuzzy white tufts tightly hugging wet root crown just above media | Normal oxygen-seeking root hairs vs early mold | Check smell & persistence: normal root hairs hug the lower root/collar dry-down zone and vanish when bottom-misted; spiderweb/gray mats spreading up stems are **mold -> discard whole tray** [^psu_food_safety]. |
| Pinched, waterlogged brown stems falling over in patches | Damping-off (*Pythium* / *Rhizoctonia*) | Discard affected flat, clean tools/trays, lower seeding density, water only from below, and boost horizontal airflow [^psu_growing_microgreens]. |
| Small tan leaf spots bordered by dark purple-red halos | Seed-borne *Cercospora beticola* (favored by splash + `>60 °F` nights) | Remove tray, stop all overhead wetting, source tested/clean seed, and sanitize bench surfaces [^udel_cercospora]. |
| Uniform pale interveinal yellowing on plain water after day 10 | Nutrient / iron depletion in low-fertility mix | Cut immediately if true leaves are open, or add `50–100 ppm N` balanced feed on the next cycle [^psu_growing_microgreens]. |

<a id="harvest-timing-and-one-cut-method"></a>
## 2. One-Cut Harvest Protocol

- **Stage target:** Cut when cotyledons are fully open and the first true leaves are emerging or partially expanded (`~1–2 in` / `2.5–8 cm` tall) — typically `14–25 days` after seeding (`Bull's Blood` averaged `17 days` and `7.5 oz` per `23 g` 1020 flat in Johnny's trials) [^johnny_yield_trial][^johnny_production_pdf]. Beet microgreens are strictly **one-cut** and do not regrow cleanly after harvesting [^johnny_production_pdf].
- **Clean cut:** Wait until leaf surfaces are dry, then clip straight across with sanitized sharp stainless scissors or a razor-sharp knife just above the substrate line without scooping up perlite or peat fibers [^psu_growing_microgreens]. Sharp scissors minimize cellular stem crushing compared with dull electric hedge shears and preserve pack shelf life [^psu_growing_microgreens].

<a id="chill-tolerant-cold-storage"></a>
## 3. Packing & Chill-Tolerant Cold Chain

- **Do not wash commercial harvests:** Pre-harvest or packhouse washing saturates delicate cotyledons and shortens marketable shelf life [^psu_growing_microgreens]. Keep commercial cuts dry in food-grade clamshells or breathable vented bags.
- **Cold storage target (`41 °F` / `5 °C`):** Unlike tropical basil microgreens (which chill-injure below `~54 °F`), *Beta vulgaris* beet microgreens tolerate refrigeration well and store `10–14 days` in dark cold storage at `41 °F (5 °C)` with steady high humidity (avoiding temperature cycling that condenses droplets inside packs), versus `2–4 days` at room temperature [^psu_growing_microgreens]. For small home harvests, wrap unwashed cuts lightly in a damp paper towel inside a crisper bag for `5–7 days` [^purdue_foodlink].

<a id="consumer-rinse-and-oxalate-safety"></a>
## 4. Consumer Washing, Bioactives & Oxalate Context

- **Preparation hygiene:** Rinse harvested microgreens gently under clean running potable water (never standing bathwater contaminated by raw meat prep) and spin or pat dry right before serving raw [^umd_microgreens][^purdue_foodlink][^psu_food_safety].
- **Nutritional profile:** Analyzed red beet microgreens provide abundant antioxidant **betalains** (reported at `432.7 mg` betaxanthins and `226.7 mg` betacyanins per `100 g`, plus `313.8 mg/100 g` polyphenols at 10 days) [^pmc9864543_review], vitamin C (`32.72 mg/100 g FW`), high citric acid, essential minerals (`K, Mg, Ca, Fe`), and phylloquinone (`vitamin K`) [^pmc11842852_nutrition][^pmc9864543_review].
- **Conservative oxalate / nitrate advisory:** Mature *Beta vulgaris* leaves belong to high-oxalate Amaranthaceae and naturally accumulate nitrates under heavy N fertilization. Although microgreens are typically consumed in small raw garnish portions (`10–30 g`) rather than boiled platefuls, quantitative soluble-oxalate measurements across *Beta vulgaris* microgreen cultivars remain sparse; individuals on strict calcium-oxalate kidney stone diets should consult clinical dietary guidance before heavy daily intake.

[^udel_cercospora]: [UDel/Rutgers Weekly Crop Update: Cercospora Leaf Spot on Beet and Swiss Chard](https://sites.udel.edu/weeklycropupdate/?p=14503)
[^psu_food_safety]: [Penn State Extension: Ensuring Food Safety in Microgreens Production](https://extension.psu.edu/ensuring-food-safety-in-microgreens-production)
[^psu_growing_microgreens]: [Penn State Extension: Growing Microgreens](https://extension.psu.edu/growing-microgreens)
[^johnny_yield_trial]: [Johnny's Selected Seeds: Micro Greens Yield Trial Comparison Chart](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf)
[^johnny_production_pdf]: [Johnny's Selected Seeds: Microgreens Production Tech Sheet](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf)
[^umd_microgreens]: [UMD Extension: Growing Microgreens and Baby Greens Indoors](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors)
[^purdue_foodlink]: [Purdue Extension FoodLink: Microgreens](https://extension.purdue.edu/foodlink/food.php?food=microgreens)
[^pmc9864543_review]: [Bhaswant et al. (2023): Microgreens Bioactive Molecules Review (PMC9864543)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/)
[^pmc11842852_nutrition]: [Balik et al. (2025): Nutritional Quality Profiles of Six Microgreens (PMC11842852)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11842852/)
