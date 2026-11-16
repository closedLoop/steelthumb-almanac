---
type: Procedure
title: 'Establish cabbage microgreens: dense sow, bright color lighting, and damping-off airflow'
description: >-
  Sanitary 1020 flat prep, slightly denser dry broadcasting without presoaking,
  weighted dark germination, high-intensity Red+Blue lighting for anthocyanin
  purple-crimson stems, and horizontal airflow damping-off control.
status: draft
sources:
  - id: psu-safety
    title: 'Penn State Extension: Ensuring Food Safety in Microgreens Production'
    resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
  - id: psu-home
    title: 'Penn State Extension: A Step-By-Step Guide for Growing Microgreens at Home'
    resource: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
  - id: psu-microgreens
    title: 'Penn State Extension: Growing Microgreens'
    resource: https://extension.psu.edu/growing-microgreens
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
  - id: uf-hs1164
    title: 'UF/IFAS Extension EDIS HS1164: Microgreens - A New Specialty Crop'
    resource: https://journals.flvc.org/edis/en/article/download/123356/124773
  - id: johnny-prod
    title: 'Johnny''s Selected Seeds: Micro Greens Production Tech Sheet'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
  - id: johnny-trial
    title: 'Johnny''s Selected Seeds: Micro Greens Yield Trial Results Tech Sheet'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
  - id: johnny-trial-disc
    title: 'Johnny''s Selected Seeds: Micro Greens Yield Data Trial Summary and Discussion'
    resource: https://www.johnnyseeds.com/growers-library/vegetables/microgreens/micro-greens-yield-data-trial-summary-discussion.html
  - id: epmc-red-cabbage-foam
    title: 'Red Cabbage Microgreen Bioactive Properties and Anthocyanins (PMC12949662)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12949662/fullTextXML
  - id: epmc-kale-led
    title: 'LED Spectral Effects on Brassica oleracea var. capitata Cabbage Seedlings (PMC12694474)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12694474/fullTextXML
  - id: epmc-brassica-metab
    title: 'Light Intensity and Blue LED Effects on Brassica Microgreens (PMC12552544)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12552544/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/cabbage-microgreens.md
    - predicate: applies_to
      target: /systems/indoor-microgreen-trays.md
  claims:
    - id: cabbage-establish-sanitize-clean-media
      kind: recommendation
      statement: >-
        Clean trays thoroughly with soap and potable water, apply a food-grade sanitizer,
        and load sterile pasteurized soilless mix or fiber pads hydrated cleanly with
        generic E. coli-free water without raw animal manure.
      applicability:
        conditions: pre-sowing 1020 tray and substrate preparation for red cabbage
      evidence:
        - source_id: psu-safety
          relation: supports
          locator: Two-step soap clean + food-grade sanitizer, E. coli-free water, no manure
        - source_id: psu-home
          relation: supports
          locator: Pre-sow tray wash, bleach sanitize, sterile fine potting mix
    - id: cabbage-establish-denser-dry-sow
      kind: recommendation
      statement: >-
        Broadcast untreated food-grade or organic red cabbage seed dry (never presoaked)
        evenly across level moist substrate at 10.5–15 g per 1020 flat for 1st-true-leaf
        harvests (slightly denser than 8 g mustard flats due to compact growth), increasing
        up to 18–28 g only under continuous horizontal fans for earlier cotyledon cutting.
      applicability:
        conditions: 1020 tray seeding of compact Brassica oleracea var. capitata f. rubra
      quantity:
        property: sow_rate_per_1020_flat
        unit: g
        min: 10.5
        max: 28
        basis: dry untreated red cabbage seed per 10x20 inch flat
      evidence:
        - source_id: sdsu-microgreens
          relation: supports
          locator: Untreated/organic food-grade seed mandate
        - source_id: johnny-prod
          relation: supports
          locator: 10–12 small seeds/in² even coverage on smooth level bed
        - source_id: johnny-trial
          relation: supports
          locator: 10.5 g/1020 Red Cabbage seed rate (8.5 oz avg yield)
        - source_id: psu-microgreens
          relation: supports
          locator: 10–15 g/1020 greenhouse seeding range
        - source_id: usu-microgreens
          relation: qualifies
          locator: Dense 28 g Brassica rate without presoak
        - source_id: johnny-trial-disc
          relation: supports
          locator: Matching increased density strictly to early harvest & high airflow
    - id: cabbage-establish-weighted-blackout
      kind: recommendation
      statement: >-
        Press seeds lightly into moist media, give one clean settling mist, and cover
        under a dark weight or inverted dome for 2–3 days at 70–75°F until roots anchor
        and shoots stand upright, removing domes within 1–2 days of emergence so damp
        dense crowns never smother.
      applicability:
        conditions: germination and dark rooting phase of red cabbage trays
      quantity:
        property: blackout_duration
        unit: d
        min: 2
        max: 3
        basis: days under dark/weighted cover prior to full light
      evidence:
        - source_id: usu-microgreens
          relation: supports
          locator: Weighted cover + inverted dome sequence (2–5 lb) for Brassicas
        - source_id: epmc-red-cabbage-foam
          relation: supports
          locator: 3-day dark germination phase before red+blue LED photoperiod
        - source_id: umd-microgreens
          relation: supports
          locator: ~36 h Brassica germ speed at 72°F
        - source_id: lsu-microgreens
          relation: supports
          locator: Uncover dome within 1–2 d past germination to prevent fungal web
    - id: cabbage-establish-bright-light-and-damping-off-airflow
      kind: recommendation
      statement: >-
        Immediately upon uncovering, expose red cabbage trays to 12–18 h bright
        blue-enriched LED or intense grow light so anthocyanins color hypocotyls crimson-purple
        rather than stretching pale, keep ambient air strictly 65–75°F (never >75–77°F wet),
        run continuous gentle horizontal airflow fans, and irrigate solely from the bottom tray.
      applicability:
        conditions: post-blackout pigment induction and damping-off prevention in red cabbage
      quantity:
        property: ambient_growing_temperature
        unit: degF
        min: 65
        max: 75
        basis: post-emergence canopy air window below damping-off threshold
      evidence:
        - source_id: johnny-prod
          relation: supports
          locator: 65–75°F window (>75°F damping-off risk), bright light for color, horizontal fan, bottom water
        - source_id: psu-damping
          relation: supports
          locator: Wet dense trays above 25°C (77°F) drive Pythium/Rhizoctonia collapse
        - source_id: uf-hs1164
          relation: supports
          locator: Restrict overhead mist to germ; subirrigate post-emergence
        - source_id: epmc-red-cabbage-foam
          relation: supports
          locator: Red+Blue LEDs maintaining 240–300 mg/100 g DW anthocyanins in crisp 4.8 cm shoots
        - source_id: epmc-kale-led
          relation: supports
          locator: Red+Blue & Blue LED enhancement of B. oleracea var. capitata chlorophyll and GSLs
        - source_id: epmc-brassica-metab
          relation: supports
          locator: Higher PPFD (+69% cabbage DW) & blue light mineral gains
---

# Establish cabbage microgreens

This establishment procedure covers sanitary flat prep, slightly denser un-soaked sowing, weighted dark anchoring, bright blue-enriched lighting for purple-crimson anthocyanins, and strict damping-off airflow control for [Cabbage microgreens](../crops/cabbage-microgreens.md) using [indoor microgreen trays](../systems/indoor-microgreen-trays.md).

## 1. Two-step tray sanitation and clean substrate

<a id="cabbage-establish-sanitize-clean-media"></a>
1. Wash all solid bottom trays, perforated mesh trays, blackout lids, and weights thoroughly with warm detergent water, then apply a food-grade sanitizer per label and air-dry cleanly.[^psu-safety][^psu-home]
2. Load perforated flats evenly (`2–4 cm` / `~1–1.5 in`) with sterile fine soilless mix, coir, or a fresh fiber mat moistened with potable generic *E. coli*-free water (never raw manure or unfinished compost), leveling smooth to eliminate puddle depressions.[^psu-safety][^psu-home]

## 2. Slightly denser dry sow without presoaking

<a id="cabbage-establish-denser-dry-sow"></a>
1. Source strictly **untreated food-grade or certified organic red/purple cabbage seed** (`Brassica oleracea` var. *capitata* f. *rubra*)—never fungicide-treated nursery seed.[^sdsu-microgreens][^psu-microgreens]
2. Weigh dry seed matched to your harvest age and fan capacity (never presoak small *Brassica* seed):[^usu-microgreens]
   - **`10.5–15 g` per `1020` flat** (`~10–12 seeds/in²`, `10.5 g` Johnny's 1st-true-leaf trial; `10–15 g` PSU greenhouse range)—slightly higher dry seed weight than `8 g` broad-leaved mustard (`'Garnet Giant'`) because compact red cabbage shoots pack upright without sprawling early.[^johnny-prod][^johnny-trial][^psu-microgreens]
   - **`18–28 g` per `1020` flat** only if cutting dense cotyledons early before true-leaf crowding traps humidity under continuous horizontal fan airflow.[^usu-microgreens][^johnny-trial-disc]
3. Broadcast evenly over the level moist surface, press gently with a clean flat tamper, and give one light potable mist just to settle seed coats.[^johnny-prod][^uf-hs1164]

## 3. Weighted dark germination (`2–3 days`)

<a id="cabbage-establish-weighted-blackout"></a>
1. Cover tightly with a nested dark `1020` tray (`~2–5 lb` weight for initial radicle anchoring, flipping to an inverted dome once stems push) at `70–75°F` for **`2–3 days`** (seedling cracks appear ~`36 h` at `72°F`).[^usu-microgreens][^umd-microgreens][^epmc-red-cabbage-foam]
2. Uncover immediately once cotyledon hooks push up evenly—**never leave domes closed past `1–2 days` after sprouting**, since trapped condensation in dense cabbage flats triggers webby mold and stem collapse.[^lsu-microgreens] Check white radial root hairs on roots against ascending mycelium before moving trays to racks.

## 4. High-intensity Red+Blue light and damping-off airflow control

<a id="cabbage-establish-bright-light-and-damping-off-airflow"></a>
1. **Maximize light intensity & blue fraction immediately (`12–18 h/d`):** place trays close under full-spectrum or Red+Blue LED fixtures (`150–600 µmol/m²/s` raises cabbage dry weight `+69%`, `PMC12552544`; Red+Blue LEDs drive vibrant **`240–300 mg/100 g DW` anthocyanin crimson-purple stems** and higher leaf chlorophyll/glucoraphanin, `PMC12949662` & `PMC12694474`), avoiding dim ambient shelves that cause leggy, washed-out stems.[^johnny-prod][^epmc-red-cabbage-foam][^epmc-kale-led][^epmc-brassica-metab]
2. **Damping-off temperature & airflow ceiling:** run continuous gentle horizontal fan airflow across trays and hold **`65–75°F` (`18–24°C`)** strictly—**do not allow wet dense flats to exceed `75–77°F` (`>25°C`)**, where *Pythium*, *Rhizoctonia*, and *Fusarium* rapidly pinch seedlings at the collar.[^johnny-prod][^psu-damping]
3. **Bottom-water exclusively:** irrigate only via the lower reservoir tray (`5–15 min` soak, drain standing water cleanly) so compact purple stems and glossy cotyledons stay dry right up to [Harvest cabbage microgreens](../procedures/harvest-cabbage-microgreens.md).[^uf-hs1164][^psu-safety]

[^psu-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^psu-home]: Penn State Extension, *A Step-By-Step Guide for Growing Microgreens at Home*: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
[^psu-microgreens]: Penn State Extension, *Growing Microgreens*: https://extension.psu.edu/growing-microgreens
[^psu-damping]: Penn State Extension, *Damping Off*: https://extension.psu.edu/damping-off
[^sdsu-microgreens]: SDSU Extension, *Growing Microgreens at Home*: https://extension.sdstate.edu/growing-microgreens-home
[^usu-microgreens]: USU Extension, *Grow Your Own Microgreens* (Table 1 dense Brassica schedule & weight): https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
[^umd-microgreens]: UMD Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^lsu-microgreens]: LSU AgCenter, *Microgreens Root Hairs vs. Mold*: https://www.lsuagcenter.com/articles/page1625257098667
[^uf-hs1164]: UF/IFAS Extension EDIS HS1164, *Microgreens: A New Specialty Crop*: https://journals.flvc.org/edis/en/article/download/123356/124773
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production Tech Sheet*: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-trial]: Johnny's Selected Seeds, *Micro Greens Yield Trial Results Tech Sheet* (Red Cabbage 10.5 g): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
[^johnny-trial-disc]: Johnny's Selected Seeds, *Micro Greens Yield Data Trial Summary and Discussion*: https://www.johnnyseeds.com/growers-library/vegetables/microgreens/micro-greens-yield-data-trial-summary-discussion.html
[^epmc-red-cabbage-foam]: Red cabbage microgreen bioactive & anthocyanin profile (`PMC12949662`): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12949662/fullTextXML
[^epmc-kale-led]: LED Red+Blue spectral effects on *B. oleracea* var. *capitata* (`PMC12694474`): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12694474/fullTextXML
[^epmc-brassica-metab]: High PPFD & blue light nutrient effects in Brassica microgreens (`PMC12552544`): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12552544/fullTextXML
