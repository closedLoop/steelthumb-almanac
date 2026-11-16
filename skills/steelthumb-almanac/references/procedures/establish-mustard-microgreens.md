---
type: Procedure
title: 'Establish mustard microgreens: un-soaked sow, weighted blackout, and airflow transition'
description: >-
  Sanitary 1020-tray setup, dry-seed dense broadcasting without presoaking, brief
  2–3 day weighted blackout, prompt uncover, and high-airflow bottom-watering
  management for Brassica juncea and Sinapis alba microgreens.
status: draft
sources:
  - id: psu-microgreens
    title: 'Penn State Extension: Growing Microgreens'
    resource: https://extension.psu.edu/growing-microgreens
  - id: psu-safety
    title: 'Penn State Extension: Ensuring Food Safety in Microgreens Production'
    resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
  - id: psu-home
    title: 'Penn State Extension: A Step-By-Step Guide for Growing Microgreens at Home'
    resource: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
  - id: psu-damping
    title: 'Penn State Extension: Damping Off'
    resource: https://extension.psu.edu/damping-off
  - id: sdsu-microgreens
    title: 'SDSU Extension: Growing Microgreens at Home'
    resource: https://extension.sdstate.edu/growing-microgreens-home
  - id: usu-microgreens
    title: 'Utah State University Extension: Grow Your Own Microgreens'
    resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
  - id: umd-microgreens
    title: 'University of Maryland Extension: Growing Microgreens and Baby Greens Indoors'
    resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
  - id: lsu-microgreens
    title: 'LSU AgCenter: Microgreens Root Hairs vs. Mold'
    resource: https://www.lsuagcenter.com/articles/page1625257098667
  - id: johnny-prod
    title: 'Johnny''s Selected Seeds: Micro Greens Production Tech Sheet'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
  - id: johnny-trial
    title: 'Johnny''s Selected Seeds: Micro Greens Yield Trial Results Tech Sheet'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
  - id: johnny-trial-disc
    title: 'Johnny''s Selected Seeds: Micro Greens Yield Data Trial Summary and Discussion'
    resource: https://www.johnnyseeds.com/growers-library/vegetables/microgreens/micro-greens-yield-data-trial-summary-discussion.html
  - id: uf-hs1164
    title: 'UF/IFAS Extension EDIS HS1164: Microgreens - A New Specialty Crop'
    resource: https://journals.flvc.org/edis/en/article/download/123356/124773
  - id: epmc-white-candy
    title: 'Seeding Density and LED Spectra in Sinapis alba Microgreens (PMC10780592)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10780592/fullTextXML
  - id: epmc-light-storage
    title: 'PPFD and Postharvest Light Storage in Kale and Mustard Microgreens (PMC11428605)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11428605/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/mustard-microgreens.md
    - predicate: applies_to
      target: /systems/indoor-microgreen-trays.md
  claims:
    - id: mustard-establish-sanitize-and-clean-media
      kind: recommendation
      statement: >-
        Two-step clean and sanitize all 1020 nesting trays before filling with clean,
        pasteurized fine soilless mix or sterile cellulose/coir mats hydrated with generic
        E. coli-free potable water, excluding raw manure or unfinished compost.
      applicability:
        conditions: pre-sowing tray and medium preparation for culinary mustard flats
      evidence:
        - source_id: psu-safety
          relation: supports
          locator: Two-step clean and sanitize protocol, potable water, and manure exclusion
        - source_id: psu-home
          relation: supports
          locator: Dish soap wash + diluted bleach tray sanitizing before sowing
    - id: mustard-establish-dry-sow-density
      kind: recommendation
      statement: >-
        Broadcast untreated mustard seed dry (never presoaked) across pre-moistened media
        at ~10–12 seeds/in²; apply 8–10 g per 1020 flat for aired 1st-true-leaf crops
        (12–15 d) or 12–28 g per 1020 flat when cutting early at expanded cotyledons
        (7–10 d) under active fan ventilation.
      applicability:
        conditions: 1020 flat surface seeding of Brassica juncea or Sinapis alba
      quantity:
        property: sow_rate_per_1020_flat
        unit: g
        min: 8
        max: 28
        basis: dry untreated seed mass per standard 10x20 inch tray
      evidence:
        - source_id: sdsu-microgreens
          relation: supports
          locator: Untreated or certified organic food-grade seed mandate
        - source_id: umd-microgreens
          relation: supports
          locator: ~36 h rapid Brassica germination and non-soak broadcasting
        - source_id: johnny-prod
          relation: supports
          locator: 10–12 small seeds/in² even coverage on smooth level surface
        - source_id: johnny-trial
          relation: qualifies
          locator: 8 g Garnet Giant and 9.5 g Ruby Streaks per 1020 flat for true-leaf cut
        - source_id: johnny-trial-disc
          relation: supports
          locator: Stage-adjusted sowing density guidance
        - source_id: usu-microgreens
          relation: qualifies
          locator: Table 1 (no presoak; 28 g intensive flat density for rapid Brassica turnover)
        - source_id: epmc-white-candy
          relation: supports
          locator: High density +50% gave +37% spatial yield without presoaking Sinapis alba
    - id: mustard-establish-weighted-blackout
      kind: recommendation
      statement: >-
        Tamp dry-sown mustard seeds lightly into the moist bed, mist once cleanly to settle
        seed coats, and hold under a dark cover with light contact weight (or stacked nesting
        flat ~2–5 lb) for 2–3 days at 70–75°F until radicles anchor and hypocotyls lift the
        cover cleanly, never leaving domes on past 1–2 days post-emergence.
      applicability:
        conditions: germination and blackout phase for mustard microgreens
      quantity:
        property: blackout_duration
        unit: d
        min: 2
        max: 3
        basis: days under weighted cover/darkness before green-up
      evidence:
        - source_id: usu-microgreens
          relation: supports
          locator: Table 1 & instructions (1–2 d cover, ~2–5 lb contact weight, 74°F germination)
        - source_id: psu-home
          relation: supports
          locator: 1–3 day darkness cover removal once shoots sprout
        - source_id: lsu-microgreens
          relation: supports
          locator: Do not keep humidity domes covered beyond 1–2 days past germination
    - id: mustard-establish-airflow-light-and-subirrigation
      kind: recommendation
      statement: >-
        Upon uncovering, place flats immediately under 12–18 h bright full-spectrum lighting
        (150–250 µmol/m²/s LED PPFD), hold ambient temperature at 65–75°F (avoiding >75–77°F
        wet conditions that trigger Pythium or Rhizoctonia damping-off), supply continuous
        gentle horizontal fan airflow, and water strictly from the bottom tray thereafter.
      applicability:
        conditions: post-blackout greening through harvest readiness
      quantity:
        property: ambient_growing_temperature
        unit: degF
        min: 65
        max: 75
        basis: post-emergence canopy air temperature window
      evidence:
        - source_id: johnny-prod
          relation: supports
          locator: 65–75°F window, >75°F disease warning, horizontal airflow fans, bottom water
        - source_id: psu-damping
          relation: supports
          locator: Overcrowding + wet foliage + >25°C (77°F) post-emergence damping-off risk
        - source_id: uf-hs1164
          relation: supports
          locator: Overhead misting restricted to germination only; subirrigate after emergence
        - source_id: epmc-light-storage
          relation: supports
          locator: 150–250 µmol/m²/s LED PPFD response in Brassica juncea microgreens
---

# Establish mustard microgreens

This establishment procedure covers sanitary flat setup, un-soaked broadcasting, weighted blackout, and airflow control for [Mustard microgreens](../crops/mustard-microgreens.md) using the dual-tray architecture documented in [indoor microgreen trays](../systems/indoor-microgreen-trays.md).

## 1. Two-step tray sanitation and substrate prep

<a id="mustard-establish-sanitize-and-clean-media"></a>
1. Scrub all perforated inner trays, solid reservoir trays, blackout lids/weights, and mister bottles with soap and warm potable water to remove soil and biofilm ("you cannot sanitize dirt"), then immerse or spray with a labeled food-grade sanitizer (such as diluted household chlorine bleach or peroxyacetic acid per label) and let air-dry.[^psu-safety][^psu-home]
2. Fill the inner tray evenly (`2–4 cm` / `~1–1.5 in` shallow bed) with fresh pasteurized fine seed-starting mix, coco coir, or a pre-cut sterile cellulose/hemp fiber mat; **never add raw animal manure or unfinished compost**.[^psu-safety][^epmc-white-candy]
3. Hydrate the substrate thoroughly with generic *E. coli*-free potable water until evenly moist like a wrung sponge (damp, never pooled or waterlogged) and level smooth with a clean tamper.[^psu-safety][^psu-home][^johnny-prod]

## 2. Un-soaked dense sow (stage-matched rate)

<a id="mustard-establish-dry-sow-density"></a>
1. Weigh **untreated, food-grade / organic microgreen mustard seed**—never fungicide-coated or field cover-crop seed:[^sdsu-microgreens]
   - **Cotyledon target (`7–10 d` harvest):** `12–15 g` (`~0.4–0.5 oz`) per `1020` flat for home/rack airflow, scaling up to `20–28 g` only under strong horizontal fans and strict `7–9 d` harvest[^usu-microgreens][^johnny-trial-disc][^epmc-white-candy].
   - **First true leaf target (`10–15 d` harvest):** lighter `8–10 g` per `1020` flat (`8 g` `'Garnet Giant'`, `9.5 g` `'Ruby Streaks'`) so stems stay dry between expanded leaves[^johnny-trial][^psu-microgreens].
2. **Do not presoak mustard seed**—Brassica coats swell with mucilage on contact and clump into mold-prone pockets if wetted before spreading[^umd-microgreens][^usu-microgreens]. Shake dry seed evenly across the damp surface (`~10–12 seeds/in²`)[^johnny-prod], press lightly for uniform moisture contact, and give a single clean top mist to anchor coats[^epmc-white-candy].

## 3. Brief weighted blackout (`2–3 days`)

<a id="mustard-establish-weighted-blackout"></a>
1. Stack an empty sanitized `1020` tray flat over the sown seed with a clean `~2–5 lb` (`1–2 kg`) weight (such as a wrapped brick or water jug) inside an unlit `~70–75°F` spot (`74°F` ideal germination) for roughly `1.5–2 d`, or cover tightly under an opaque inverted dome to trap dark humidity while radicles drive downward into the substrate.[^usu-microgreens][^umd-microgreens]
2. Check daily: once seeds crack evenly (`~36 h` at `72°F`) and pale yellow stems press upward together (`2–3 d` total), flip/remove weight cleanly and **remove blackout domes promptly—never leave domes closed past `1–2 d` after germination**, when stagnant humidity triggers fuzzy stem mold.[^umd-microgreens][^psu-home][^lsu-microgreens]
3. Verify the root zone at uncover: fine translucent white radial fuzz strictly hugging exposed roots is harmless **root hairs**; gray webby hyphae climbing stems or bridging seed coats is **mold** (discard entire tray if present).[^lsu-microgreens]

## 4. High airflow, bright light, and bottom-watering

<a id="mustard-establish-airflow-light-and-subirrigation"></a>
1. Move uncovered trays immediately under `12–18 h/d` bright full-spectrum LED or shop-style grow lights (`~150–250 µmol/m²/s PPFD` in controlled racks optimizes antioxidant retention and stocky dark stems)[^psu-home][^usu-microgreens][^epmc-light-storage].
2. Hold ambient air temperature at **`65–75°F` (`18–24°C`)**—avoid letting damp canopies run above `75–77°F`, where *Pythium*, *Rhizoctonia*, and *Fusarium* damping-off accelerates[^johnny-prod][^psu-damping].
3. Run a **gentle continuous horizontal airflow fan** across tray surfaces to sweep away boundary-layer moisture[^johnny-prod][^usu-microgreens], and water **exclusively from the bottom reservoir tray** (`5–15 min` soak, draining excess standing water) so hypocotyls and cotyledons stay bone-dry until [Harvest mustard microgreens](../procedures/harvest-mustard-microgreens.md)[^psu-safety][^uf-hs1164].

[^psu-microgreens]: Penn State Extension, *Growing Microgreens*: https://extension.psu.edu/growing-microgreens
[^psu-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^psu-home]: Penn State Extension, *A Step-By-Step Guide for Growing Microgreens at Home*: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
[^psu-damping]: Penn State Extension, *Damping Off*: https://extension.psu.edu/damping-off
[^sdsu-microgreens]: SDSU Extension, *Growing Microgreens at Home*: https://extension.sdstate.edu/growing-microgreens-home
[^usu-microgreens]: USU Extension, *Grow Your Own Microgreens* (Table 1 weighted blackout, 28 g intensive density, fan): https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
[^umd-microgreens]: UMD Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^lsu-microgreens]: LSU AgCenter, *Microgreens Root Hairs vs. Mold*: https://www.lsuagcenter.com/articles/page1625257098667
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production Tech Sheet*: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-trial]: Johnny's Selected Seeds, *Micro Greens Yield Trial Results Tech Sheet*: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
[^johnny-trial-disc]: Johnny's Selected Seeds, *Micro Greens Yield Data Trial Summary and Discussion*: https://www.johnnyseeds.com/growers-library/vegetables/microgreens/micro-greens-yield-data-trial-summary-discussion.html
[^uf-hs1164]: UF/IFAS Extension EDIS HS1164, *Microgreens: A New Specialty Crop*: https://journals.flvc.org/edis/en/article/download/123356/124773
[^epmc-white-candy]: Seeding density and LED spectra in *Sinapis alba* cv. 'White Candy' (PMC10780592): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10780592/fullTextXML
[^epmc-light-storage]: Gudžinskaitė et al. (2024), LED PPFD 150–250 µmol/m²/s in mustard & kale microgreens (PMC11428605): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11428605/fullTextXML
