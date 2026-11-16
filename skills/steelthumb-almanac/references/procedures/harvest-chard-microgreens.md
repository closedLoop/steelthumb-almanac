---
type: Procedure
title: 'Diagnose, Harvest, Chill, and Safely Serve Chard Microgreens'
description: 'Staggered petiole-color harvest timing (~12–25 d), preharvest diagnostics, 41 F chill storage, and oxalate/hygiene practices for Beta vulgaris Swiss chard microgreens.'
status: draft
sources:
  - id: johnny_yield_trial
    title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf'
  - id: johnny_rainbow_sprinkles
    title: 'Rainbow Sprinkles Mix — Organic Beet & Chard Microgreen Seeds (4106MG)'
    resource: 'https://www.johnnyseeds.com/vegetables/microgreens/microgreen-mixes/chard-and-beet-rainbow-sprinkles-mix-organic-microgreen-seed-4106MG.html'
  - id: psu_growing_microgreens
    title: 'Growing Microgreens — Penn State Extension'
    resource: 'https://extension.psu.edu/growing-microgreens'
  - id: psu_food_safety
    title: 'Ensuring Food Safety in Microgreens Production — Penn State Extension'
    resource: 'https://extension.psu.edu/ensuring-food-safety-in-microgreens-production'
  - id: udel_cercospora
    title: 'Cercospora Leaf Spot on Beet and Swiss Chard — UDel Weekly Crop Update'
    resource: 'https://sites.udel.edu/weeklycropupdate/?p=14503'
  - id: umd_microgreens
    title: 'Growing Microgreens and Baby Greens Indoors — University of Maryland Extension'
    resource: 'https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors'
  - id: purdue_foodlink
    title: 'Microgreens — FoodLink, Purdue Extension'
    resource: 'https://extension.purdue.edu/foodlink/food.php?food=microgreens'
  - id: pmc9864543_review
    title: 'Microgreens—A Comprehensive Review of Bioactive Molecules and Health Benefits'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/chard-microgreens.md
  claims:
    - id: chard-canopy-diagnostics
      kind: recommendation
      statement: 'Before cutting, separate mechanical seed-coat clinging (preventable by 3–6 mm cover burial and top weight) and harmless collar root hairs from Cercospora beticola (circular tan spots with dark purple borders), pinched wet damping-off stems, and cottony spreading mold webs requiring immediate whole-tray disposal.'
      evidence:
        - source_id: udel_cercospora
          relation: supports
          locator: 'Cercospora beticola symptoms on Swiss chard and splash transmission'
        - source_id: psu_food_safety
          relation: supports
          locator: 'Moldy microgreen tray disposal mandate'
        - source_id: psu_growing_microgreens
          relation: supports
          locator: 'Damping-off and iron-deficiency chlorosis indicators'
    - id: staggered-first-true-leaf-harvest
      kind: recommendation
      statement: 'Wait through minor multicolor emergence stagger to cut one-cut Swiss chard microgreens at full cotyledons to emerging first true leaf (~12–16 days warm/bright up to 16.5–25 days for full petiole coloration), expecting ~70.6 g/tray unlit (Ruby Red at 10–15 g seed) up to ~9.5 oz/1020 flat (Bright Lights at 31.5 g seed, 16.5 d average).'
      quantity:
        property: days_to_harvest
        unit: d
        min: 12
        max: 25
        basis: 'first true leaf petiole-color harvest window (Bright Lights 16.5 d avg in yield trial)'
      evidence:
        - source_id: johnny_yield_trial
          relation: supports
          locator: '703DM Chard, Bright Lights avg 16.5 d maturity and 9.5 oz yield at first true leaf'
        - source_id: johnny_rainbow_sprinkles
          relation: supports
          locator: '4106MG Rainbow Sprinkles 16–25 d commercial harvest range'
        - source_id: psu_growing_microgreens
          relation: supports
          locator: 'Ruby Red Chard 2-week unlit yield 70.6 g/tray (0.16 lb) and sharp-scissor clean cut'
    - id: postharvest-chill-storage
      kind: recommendation
      statement: 'Skip commercial pre-washing so glossy chard stems remain crisp and hold unwashed packs in dark refrigeration around 41 °F (5 °C) for 10–14 days (versus 5–7 days damp-towel-wrapped in home crisper drawers), then advise consumers to rinse gently under cool running potable water immediately before raw use.'
      quantity:
        property: postharvest_storage_temperature
        unit: degF
        value: 41
        basis: 'cold dark storage temperature for chill-tolerant chard microgreens'
      evidence:
        - source_id: psu_growing_microgreens
          relation: supports
          locator: 'Commercial unwashed packing and 41 °F dark storage yielding 10–14 d shelf life'
        - source_id: purdue_foodlink
          relation: qualifies
          locator: 'Home 5–7 day damp paper towel crisper storage and running-water pre-service rinse'
        - source_id: umd_microgreens
          relation: supports
          locator: 'Home consumer rinse immediately prior to eating'
    - id: phytochemicals-and-oxalate-caution
      kind: descriptive
      statement: 'Seventeen-day Swiss chard microgreens supply chlorophylls (0.771 mg/g), phenolics (164 ug/g), anthocyanins (11.78 ug/g), and carotenoids (0.122 ug/g), while sharing mature Beta vulgaris Cicla high-oxalate and nitrate-accumulation taxonomy requiring conservative dietary counseling for stone-forming patients.'
      evidence:
        - source_id: pmc9864543_review
          relation: supports
          locator: 'Table 2 (17-day Swiss chard chlorophyll, phenolic, anthocyanin, and sugar metrics)'
---

Follow this inspection, harvest, and handling protocol for [Chard Microgreens](../crops/chard-microgreens.md) alongside sanitation benchmarks in [Microgreen Water and Handling](../guides/microgreen-water-and-handling.md).

<a id="chard-canopy-diagnostics"></a>
## 1. Pre-Harvest Diagnostic Triage

| Observed Symptom | Likely Cause | Response |
| :--- | :--- | :--- |
| Corky multigerm husks clamped onto emerging green blades | Insufficient cover burial depth (`<3 mm`) or missing stacked weight | Avoid misting near harvest (wet husks stick tighter); discard heavy-clad clusters cleanly at cut or increase burial cover on next flat. |
| Small circular tan spots circled by purple-red rims | Seed-borne *Cercospora beticola* activated by splashed leaves and warm nights (`>60 °F`) | Pull affected flat out of production immediately, stop all overhead wetting, switch seed lots, and sanitize bench surfaces [^udel_cercospora]. |
| Pinched, waterlogged hypocotyl collapse at substrate | Damping-off (*Pythium*/*Rhizoctonia*) | Discard collapsing flat, scrub catch trays, increase fan movement, and reduce seed rate slightly on next sowing [^psu_growing_microgreens]. |
| Fuzzy white/gray webs threading across upper stems | Saprophytic or pathogenic canopy mold | Discard whole flat immediately per fresh-produce safety standards — do not salvage adjacent corners [^psu_food_safety]. (Root hairs sit strictly on exposed root collars in damp gaps, never crawling across leaf blades.) |

<a id="staggered-first-true-leaf-harvest"></a>
## 2. Harvest Window (`~12–25 Days`) & Yield Expectations

- **Wait through initial stagger for true-leaf pigment:** Multicolor Swiss chard lots (`'Bright Lights'`, `'Rainbow Sprinkles'`) intentionally show minor stagger between gold, pink, crimson, and white lines; holding until the first pair of true leaves emerges (`~12–16 d` in warm indoor shelves; `16.5 d` mean in Johnny's `'Bright Lights'` yield trial; `16–25 d` commercial label range) maximizes colorful petiole contrast [^johnny_yield_trial][^johnny_rainbow_sprinkles].
- **Yield scaling:** Expect roughly `70.6 g` (`0.16 lb`) per `12×20 in` flat from unlit 2-week greenhouse `'Ruby Red'` runs seeded at `10–15 g` (`Penn State`), scaling up toward `9.5 oz` (`~269 g`) per 1020 tray when densely seeded (`31.5 g`) under full summer/tunnel light (`Johnny's` `'Bright Lights'`) [^psu_growing_microgreens][^johnny_yield_trial].
- **One-cut clean scissor technique:** Cut dry shoots cleanly just above the medium with sanitized sharp stainless scissors (`longer postharvest life than tearing electric shears` per Penn State) while holding trays level so peat/vermiculite grit stays out of cut stems [^psu_growing_microgreens]. Chard microgreens do not regrow cleanly after clear-cutting.

<a id="postharvest-chill-storage"></a>
## 3. Packing, Cold Storage (`41 °F`) & Raw Service Rinse

- **Commercial cold storage:** Pack freshly cut, unwashed shoots dry into vented clamshells and chill promptly in dark `41 °F (5 °C)` storage with steady humidity (no warm-cold temperature cycling that condenses droplets inside lids) for `10–14 days` shelf life versus `2–4 days` ambient [^psu_growing_microgreens].
- **Home storage & rinse before use:** Wrap unwashed home cuts lightly in a damp paper towel inside a crisper bag for `5–7 days` [^purdue_foodlink], and instruct end consumers to rinse gently under clean running potable water (away from raw meat prep surfaces) and pat/spin dry right before eating raw [^umd_microgreens][^purdue_foodlink][^psu_food_safety].

<a id="phytochemicals-and-oxalate-caution"></a>
## 4. Phytochemicals & Conservative Oxalate Context

- Published microgreen composition summaries report 17-day Swiss chard shoots contain `0.771 mg/g` chlorophylls, `164 µg/g` phenolics, `11.78 µg/g` anthocyanins, `0.122 µg/g` carotenoids, and `2.2 mg/g` total sugars (`PMC9864543` Table 2) [^pmc9864543_review].
- **Oxalate / nitrate caution:** Because *Beta vulgaris* Cicla foliage concentrates high levels of soluble oxalates and nitrates at maturity (see [Swiss Chard](../crops/swiss-chard.md)), and quantitative microgreen oxalate levels across color cultivars and N-fertilization regimes remain under-reported, patients managing calcium-oxalate kidney stones should verify serving limits with a clinician even when eating small garnish quantities.

[^johnny_yield_trial]: [Johnny's Selected Seeds: Micro Greens Yield Trial Comparison Chart](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf)
[^johnny_rainbow_sprinkles]: [Johnny's Selected Seeds: Rainbow Sprinkles Mix Organic Beet & Chard Microgreen Seeds (4106MG)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-mixes/chard-and-beet-rainbow-sprinkles-mix-organic-microgreen-seed-4106MG.html)
[^psu_growing_microgreens]: [Penn State Extension: Growing Microgreens](https://extension.psu.edu/growing-microgreens)
[^psu_food_safety]: [Penn State Extension: Ensuring Food Safety in Microgreens Production](https://extension.psu.edu/ensuring-food-safety-in-microgreens-production)
[^udel_cercospora]: [UDel/Rutgers Weekly Crop Update: Cercospora Leaf Spot on Beet and Swiss Chard](https://sites.udel.edu/weeklycropupdate/?p=14503)
[^umd_microgreens]: [UMD Extension: Growing Microgreens and Baby Greens Indoors](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors)
[^purdue_foodlink]: [Purdue Extension FoodLink: Microgreens](https://extension.purdue.edu/foodlink/food.php?food=microgreens)
[^pmc9864543_review]: [Bhaswant et al. (2023): Microgreens Bioactive Molecules Review (PMC9864543)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/)
