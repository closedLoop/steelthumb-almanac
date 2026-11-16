---
type: Procedure
title: 'Harvest cabbage microgreens: crimson-stem maturity, damping-off screen, and dry chill'
description: >-
  Pre-harvest damping-off collar & mold check, anthocyanin color and crisp
  cotyledon-to-first-true-leaf harvest timing (10–15 d), clean above-substrate
  cutting, and dry refrigerated storage for red cabbage microgreens.
status: draft
sources:
  - id: johnny-cabbage-red
    title: 'Johnny''s Selected Seeds: Red Cabbage Microgreen Seed (2230M)'
    resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/cabbage-red-microgreen-seed-2230M.html
  - id: johnny-trial
    title: 'Johnny''s Selected Seeds: Micro Greens Yield Trial Results Tech Sheet'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
  - id: johnny-prod
    title: 'Johnny''s Selected Seeds: Micro Greens Production Tech Sheet'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
  - id: psu-microgreens
    title: 'Penn State Extension: Growing Microgreens'
    resource: https://extension.psu.edu/growing-microgreens
  - id: psu-home
    title: 'Penn State Extension: A Step-By-Step Guide for Growing Microgreens at Home'
    resource: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
  - id: psu-safety
    title: 'Penn State Extension: Ensuring Food Safety in Microgreens Production'
    resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
  - id: psu-damping
    title: 'Penn State Extension: Damping Off'
    resource: https://extension.psu.edu/damping-off
  - id: sdsu-microgreens
    title: 'SDSU Extension: Growing Microgreens at Home'
    resource: https://extension.sdstate.edu/growing-microgreens-home
  - id: lsu-microgreens
    title: 'LSU AgCenter: Microgreens Root Hairs vs. Mold'
    resource: https://www.lsuagcenter.com/articles/page1625257098667
  - id: umd-microgreens
    title: 'University of Maryland Extension: Growing Microgreens and Baby Greens Indoors'
    resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
  - id: uf-hs1164
    title: 'UF/IFAS Extension EDIS HS1164: Microgreens - A New Specialty Crop'
    resource: https://journals.flvc.org/edis/en/article/download/123356/124773
  - id: unh-fsma
    title: 'UNH Extension: Sprouts or Microgreens - Where Does Your Farm Fall Under FSMA?'
    resource: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
  - id: epmc-red-cabbage-foam
    title: 'Red Cabbage Microgreen Bioactive Properties and Anthocyanins (PMC12949662)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12949662/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/cabbage-microgreens.md
    - predicate: applies_to
      target: /systems/indoor-microgreen-trays.md
  claims:
    - id: cabbage-harvest-crimson-maturity-window
      kind: recommendation
      statement: >-
        Harvest red cabbage microgreens at 10–15 days (or ~7–10 days on high-density
        cotyledon flats) once hypocotyls stand compact (~4.5–5 cm tall) with rich
        purple-crimson anthocyanin pigment and glossy dark-green cotyledons with or
        without the emerging first true leaf (typical 1020 yields ~106–241 g).
      applicability:
        conditions: indoor red/purple cabbage microgreen flats under bright light
      quantity:
        property: days_to_harvest
        unit: d
        min: 10
        max: 15
        basis: days from dry sowing to crisp first-true-leaf cut
      evidence:
        - source_id: johnny-cabbage-red
          relation: supports
          locator: 2230M glossy dark green leaves, purple stems/margins, 10–15 d window
        - source_id: johnny-trial
          relation: supports
          locator: Avg 13.5 d (10–15 d range) and 8.5 oz (~241 g) per 1020 tray
        - source_id: psu-microgreens
          relation: supports
          locator: 2-week Red Cabbage tray yield (106.1 g / 0.23 lb)
        - source_id: epmc-red-cabbage-foam
          relation: qualifies
          locator: 7–10 d compact 4.8 ± 0.9 cm crimson shoot benchmark under LEDs
        - source_id: uf-hs1164
          relation: supports
          locator: ~2 in expanded-cotyledon to emerging 1st true leaf microgreen cut stage
    - id: cabbage-harvest-collar-disease-reject-and-cut
      kind: recommendation
      statement: >-
        Before cutting, verify crisp dry purple collars against sunken water-soaked
        damping-off lesions or ascending mold mycelia—discarding the entire tray if
        found rather than salvaging around rot—wash hands, and shear cleanly 0.5–1.5 cm
        above the substrate with sanitized blades to exclude roots and media.
      applicability:
        conditions: harvest inspection and cutting step for culinary red cabbage trays
      evidence:
        - source_id: lsu-microgreens
          relation: supports
          locator: Ascending mold discard policy vs safe root hairs on surface roots
        - source_id: psu-damping
          relation: supports
          locator: Pinched mushy soil-line collar symptom of post-emergence damping-off
        - source_id: johnny-prod
          relation: supports
          locator: Visual check for legginess, washed-out color, and collar collapse
        - source_id: sdsu-microgreens
          relation: supports
          locator: Clean hands and sanitized shears/knives at harvest
        - source_id: psu-safety
          relation: supports
          locator: Keep substrate particles completely out of harvested shoots
        - source_id: unh-fsma
          relation: supports
          locator: Above-substrate cut boundary separating microgreens from whole sprouts
    - id: cabbage-harvest-unwashed-cold-hold
      kind: recommendation
      statement: >-
        Pack dry, crisp red cabbage shoots unwashed into clean covered containers near 4°C
        because postharvest washing accelerates decay and cross-contamination; rinse gently
        with cold potable water only immediately prior to eating raw if preferred.
      applicability:
        conditions: postharvest cold holding (4°C) and kitchen service of red cabbage shoots
      evidence:
        - source_id: psu-home
          relation: supports
          locator: Dry crisper storage preserves quality; wash just before consumption
        - source_id: psu-safety
          relation: supports
          locator: Commercial postharvest washing discouraged unless contamination occurred
        - source_id: umd-microgreens
          relation: qualifies
          locator: Keep refrigerated up to ~10 d and cold-rinse before eating
---

# Harvest cabbage microgreens

This harvest procedure covers stem color readiness, pre-cut damping-off and mold inspection, clean above-substrate cutting, and refrigerated storage for [Cabbage microgreens](../crops/cabbage-microgreens.md) cultivated in [indoor microgreen trays](../systems/indoor-microgreen-trays.md).

## 1. Pre-harvest color, collar, and mold screen

<a id="cabbage-harvest-collar-disease-reject-and-cut"></a>
1. **Dry the lower canopy (`8–12 h`):** stop bottom-tray soaking long enough before harvest that crisp stems stand dry and turgid without surface moisture.[^psu-safety]
2. **Damping-off & mold vs. root-hair check:** inspect dense tray edges and centers near the substrate line. Healthy exposed roots carry clean white radial root hairs hugging only the roots; pinched dark water-soaked stem bases (damping-off) or gray cobwebby mold climbing purple stems mean **discard the entire flat and clean/sanitize the tray** before resetting—never salvage "clean spots" from an infected tray.[^psu-damping][^lsu-microgreens][^johnny-prod]
3. **Hand & blade sanitation:** wash hands well and sanitize harvest scissors/knives and clean food-grade totes before slicing.[^sdsu-microgreens][^psu-safety]

## 2. Purple-crimson cotyledon to first-true-leaf cut (`10–15 d`)

<a id="cabbage-harvest-crimson-maturity-window"></a>
1. **Assess pigment and stature:** cut red cabbage microgreens once stems display rich purple-crimson anthocyanins (`~4.5–5 cm` / `2 in` tall) and glossy dark-green cotyledons have shed hulls and flattened with the first tiny true leaf emerging—typically **`10–15 days`** on `10.5–15 g/1020` flats (`13.5 d` / `8.5 oz` Johnny's average; `106.1 g` / `0.23 lb` in PSU's 2-week trial) or **`~7–10 d`** on intense LED cotyledon runs.[^johnny-cabbage-red][^johnny-trial][^psu-microgreens][^epmc-red-cabbage-foam][^uf-hs1164] Pale green, stretched stems signal too little light intensity during growth rather than over-maturity.[^johnny-prod]
2. **Cut cleanly above the substrate:** pinch gentle upright bundles and shear evenly **`0.5–1.5 cm` (`~0.25–0.5 in`) above the substrate/pad surface** so zero potting mix, coir fibers, or roots mix into cut stems; Brassica trays do not regrow for a second harvest.[^psu-safety][^unh-fsma]

## 3. Unwashed refrigerated holding (`~4°C`) and kitchen rinse

<a id="cabbage-harvest-unwashed-cold-hold"></a>
1. Transfer dry, intact red cabbage shoots loosely into sanitized clamshells or paper-lined covered containers at **`~4°C` (`39°F`)**—**do not pre-wash before storage**, because wet leaves bruise quickly and risk spreading surface bacteria across the batch.[^psu-home][^psu-safety]
2. Clean dry-cut cabbage shoots keep up to `~5–10 days` refrigerated; if home rinsing is desired, wash gently in cold potable water immediately before plating raw.[^umd-microgreens][^psu-home] Review cross-crop washing cautions in [microgreen water and handling](../guides/microgreen-water-and-handling.md).

[^johnny-cabbage-red]: Johnny's Selected Seeds, *Red Cabbage Microgreen Seed (2230M)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/cabbage-red-microgreen-seed-2230M.html
[^johnny-trial]: Johnny's Selected Seeds, *Micro Greens Yield Trial Results Tech Sheet* (Red Cabbage 13.5 d / 8.5 oz): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production Tech Sheet*: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^psu-microgreens]: Penn State Extension, *Growing Microgreens* (Red Cabbage 106.1 g / 0.23 lb): https://extension.psu.edu/growing-microgreens
[^psu-home]: Penn State Extension, *A Step-By-Step Guide for Growing Microgreens at Home*: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
[^psu-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^psu-damping]: Penn State Extension, *Damping Off*: https://extension.psu.edu/damping-off
[^sdsu-microgreens]: SDSU Extension, *Growing Microgreens at Home*: https://extension.sdstate.edu/growing-microgreens-home
[^lsu-microgreens]: LSU AgCenter, *Microgreens Root Hairs vs. Mold*: https://www.lsuagcenter.com/articles/page1625257098667
[^umd-microgreens]: UMD Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^uf-hs1164]: UF/IFAS Extension EDIS HS1164, *Microgreens: A New Specialty Crop*: https://journals.flvc.org/edis/en/article/download/123356/124773
[^unh-fsma]: UNH Extension, *Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA?*: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
[^epmc-red-cabbage-foam]: Red cabbage microgreen shoot size and LED anthocyanins (`PMC12949662`): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12949662/fullTextXML
