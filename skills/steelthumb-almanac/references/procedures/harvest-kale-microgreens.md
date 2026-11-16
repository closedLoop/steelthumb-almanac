---
type: Procedure
title: 'Harvest kale microgreens: clean cotyledon-to-first-true-leaf cut and cold storage'
description: >-
  Pre-cut mold vs root-hair verification, expanded-cotyledon to emerging
  first-true-leaf harvest timing (8–15 d), above-substrate dry cutting, and cold
  storage hygiene for kale microgreens.
status: draft
sources:
  - id: usu-microgreens
    title: 'Utah State University Extension: Grow Your Own Microgreens'
    resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
  - id: psu-microgreens
    title: 'Penn State Extension: Growing Microgreens'
    resource: https://extension.psu.edu/growing-microgreens
  - id: psu-home
    title: 'Penn State Extension: A Step-By-Step Guide for Growing Microgreens at Home'
    resource: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
  - id: psu-safety
    title: 'Penn State Extension: Ensuring Food Safety in Microgreens Production'
    resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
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
  - id: johnny-trial
    title: 'Johnny''s Selected Seeds: Micro Greens Yield Trial Results Tech Sheet'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
  - id: epmc-light-storage
    title: 'PPFD and Postharvest Light Storage in Kale and Mustard Microgreens (PMC11428605)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11428605/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/kale-microgreens.md
    - predicate: applies_to
      target: /systems/indoor-microgreen-trays.md
  claims:
    - id: kale-harvest-stage-and-yield-window
      kind: recommendation
      statement: >-
        Harvest kale microgreens once cotyledons are fully flat and the first tiny
        true leaf begins emerging (8–12 days on intensive dense trays, or 10–15 days at
        10–10.5 g/1020 flat for mild, sweet-earthy shoots yielding ~118–312 g per flat
        depending on cultivar).
      applicability:
        conditions: indoor Red Russian and Toscano/Lacinato kale trays
      quantity:
        property: days_to_harvest
        unit: d
        min: 8
        max: 15
        basis: days from dry sowing across dense cotyledon and 1st-true-leaf schedules
      evidence:
        - source_id: usu-microgreens
          relation: qualifies
          locator: Table 1 kale harvest (8–12 d on dense 28 g trays)
        - source_id: johnny-trial
          relation: supports
          locator: Red Russian 13.5 d avg (11 oz/tray) and Toscano 13 d avg at 1st true leaf
        - source_id: psu-microgreens
          relation: supports
          locator: Russian kale 154.6 g (0.34 lb) and Toscano 117.9 g (0.26 lb) 2-wk yields
        - source_id: uf-hs1164
          relation: supports
          locator: ~2 in stem + cotyledons + 1st true leaf harvest stage
    - id: kale-harvest-sanitary-above-substrate-cut
      kind: recommendation
      statement: >-
        Pause irrigation briefly so stems are dry, verify zero stem-climbing mold or
        collapsed damping-off collars, wash hands, and cut cleanly just above the substrate
        line with sanitized blades so soil particles, seed coats, and roots stay excluded.
      applicability:
        conditions: pre-cut inspection and harvest of raw kale microgreens
      evidence:
        - source_id: lsu-microgreens
          relation: supports
          locator: Ascending mold discard gate vs harmless surface root hairs
        - source_id: sdsu-microgreens
          relation: supports
          locator: Pre-harvest handwashing and clean shears/knife requirement
        - source_id: psu-safety
          relation: supports
          locator: Keep substrate completely out of cut product
        - source_id: unh-fsma
          relation: supports
          locator: Above-medium cut defines covered microgreens vs whole sprouts
    - id: kale-harvest-unwashed-chill-storage
      kind: recommendation
      statement: >-
        Store dry-cut kale microgreens unwashed in clean covered containers near 4°C
        to slow senescence and limit cross-contamination, rinsing only right before raw
        consumption if desired; low-level refrigerated display light can further help
        maintain phenolics and α-tocopherol in Red Russian kale grown at 150–250 µmol/m²/s.
      applicability:
        conditions: postharvest chilled storage (4°C) of clean-cut kale shoots
      evidence:
        - source_id: psu-home
          relation: supports
          locator: Dry unwashed crisper storage and pre-eating rinse advice
        - source_id: psu-safety
          relation: supports
          locator: Commercial postharvest wash avoidance
        - source_id: umd-microgreens
          relation: qualifies
          locator: Up to 10 d refrigerated keeping and rinse before eating
        - source_id: epmc-light-storage
          relation: supports
          locator: 4°C 5-day light storage sustaining TPC/antioxidants in Red Russian kale
---

# Harvest kale microgreens

This harvest procedure covers stage selection (expanded cotyledon to first emerging true leaf), pre-cut collar checks, clean shearing, and cold storage for [Kale microgreens](../crops/kale-microgreens.md) grown in [indoor microgreen trays](../systems/indoor-microgreen-trays.md).

## 1. Pre-harvest dry-collar & mold inspection

<a id="kale-harvest-sanitary-above-substrate-cut"></a>
1. **Confirm dry stems:** allow `8–12 h` after the final bottom-tray drink so hypocotyls feel crisp and dry to the touch before cutting.[^psu-safety]
2. **Root-hair vs. mold screen:** inspect the lower canopy along the substrate. Tight radial white root hairs hugging exposed roots are normal; mushy pinched stems (damping-off) or webby gray mycelium climbing hypocotyls mean **discard the entire flat and sanitize equipment** rather than trimming around rot.[^lsu-microgreens]
3. **Wash and sanitize tools:** scrub hands thoroughly and sanitize shears, sharp knives, and collection bins before making the first cut.[^sdsu-microgreens][^psu-safety]

## 2. Expanded cotyledons to emerging first true leaf (`8–15 d`)

<a id="kale-harvest-stage-and-yield-window"></a>
1. **Target phenotype (`~5–8 cm` / `2–3 in` tall):** harvest `'Red Russian'` or `'Toscano'` as soon as flat heart-shaped cotyledons reach full color and the tiny serrated first true leaf begins unfolding (`8–12 d` on dense `28 g` USU flats, or `10–15 d` at `10–10.5 g` Johnny's / Penn State spacing)—cutting before true leaves coarsen keeps stems tender, sweet, and mild.[^usu-microgreens][^johnny-trial][^uf-hs1164] Expect `'Red Russian'` to cut noticeably heavier (`~155–312 g/1020`) than `'Toscano'` (`~118 g/1020` in PSU trials) due to thicker hypocotyls and faster vigor.[^psu-microgreens][^johnny-trial]
2. **Cut cleanly above the substrate:** hold a small handful lightly upright and slice **`0.5–1.5 cm` above the soil/mat line**, leaving all roots, stray seed coats, and substrate media behind; do not re-grow Brassicas for a second cut.[^psu-safety][^unh-fsma]

## 3. Unwashed cold storage (`~4°C`) and rinsing

<a id="kale-harvest-unwashed-chill-storage"></a>
1. Pack dry shoots lightly into clean, ventilated clamshells or paper-lined crispers near **`4°C` (`39°F`)**—avoid washing prior to cold storage, since wet Brassica leaves bruise easily and wash water spreads microbes.[^psu-home][^psu-safety]
2. Where retail/CEA refrigeration uses gentle white LED illumination (`~10 µmol/m²/s`), lit cold storage (`5 d` at `4°C`) helps preserve total phenolics (`TPC`) and α-tocopherol in `'Red Russian'` kale previously grown at `150–250 µmol/m²/s`.[^epmc-light-storage] Rinse gently in cold potable water immediately before eating raw if home washing is preferred (`5–10 d` total chilled life).[^umd-microgreens][^psu-home] Cross-check sanitation rules in [microgreen water and handling](../guides/microgreen-water-and-handling.md).

[^usu-microgreens]: USU Extension, *Grow Your Own Microgreens* (Table 1 kale 8–12 d window): https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
[^psu-microgreens]: Penn State Extension, *Growing Microgreens* (Russian & Toscano tray yields): https://extension.psu.edu/growing-microgreens
[^psu-home]: Penn State Extension, *A Step-By-Step Guide for Growing Microgreens at Home*: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
[^psu-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^sdsu-microgreens]: SDSU Extension, *Growing Microgreens at Home*: https://extension.sdstate.edu/growing-microgreens-home
[^lsu-microgreens]: LSU AgCenter, *Microgreens Root Hairs vs. Mold*: https://www.lsuagcenter.com/articles/page1625257098667
[^umd-microgreens]: UMD Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^uf-hs1164]: UF/IFAS Extension EDIS HS1164, *Microgreens: A New Specialty Crop*: https://journals.flvc.org/edis/en/article/download/123356/124773
[^unh-fsma]: UNH Extension, *Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA?*: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
[^johnny-trial]: Johnny's Selected Seeds, *Micro Greens Yield Trial Results Tech Sheet*: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
[^epmc-light-storage]: Gudžinskaitė et al. (2024), LED PPFD & 4°C lit storage in Red Russian kale microgreens (PMC11428605): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11428605/fullTextXML
