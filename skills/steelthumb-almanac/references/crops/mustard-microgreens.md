---
type: Crop
title: Mustard microgreens
description: >-
  Taxonomic overview, growing stage separation, substrate and blackout
  management, diagnostics, and food-safety profile for Brassiceae mustard
  microgreens harvested cleanly above the substrate at cotyledon to emerging
  first true leaf.
status: draft
sources:
  - id: grin-bjuncea
    title: 'USDA-ARS GRIN-Global: Brassica juncea (L.) Czern.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7654
  - id: grin-salba
    title: 'USDA-ARS GRIN-Global: Sinapis alba L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=33963
  - id: epmc-mustard-edible
    title: 'Edible Substrates for Ready-to-Eat Microgreen Pots: Brassica juncea vs. Sinapis alba (PMC12787699)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12787699/fullTextXML
  - id: psu-microgreens
    title: 'Penn State Extension: Growing Microgreens'
    resource: https://extension.psu.edu/growing-microgreens
  - id: psu-safety
    title: 'Penn State Extension: Ensuring Food Safety in Microgreens Production'
    resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
  - id: sdsu-microgreens
    title: 'SDSU Extension: Growing Microgreens at Home'
    resource: https://extension.sdstate.edu/growing-microgreens-home
  - id: umd-microgreens
    title: 'University of Maryland Extension: Growing Microgreens and Baby Greens Indoors'
    resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
  - id: usu-microgreens
    title: 'Utah State University Extension: Grow Your Own Microgreens'
    resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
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
  - id: unh-fsma
    title: 'UNH Extension: Sprouts or Microgreens - Where Does Your Farm Fall Under FSMA?'
    resource: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
  - id: fda-psr
    title: 'FDA: FSMA Final Rule on Produce Safety'
    resource: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
  - id: epmc-white-candy
    title: 'Seeding Density and LED Spectra in Sinapis alba Microgreens (PMC10780592)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10780592/fullTextXML
  - id: epmc-light-storage
    title: 'PPFD and Postharvest Light Storage in Kale and Mustard Microgreens (PMC11428605)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11428605/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: mustard-microgreens-taxonomy-and-flavor-split
      kind: descriptive
      statement: >-
        Culinary mustard microgreens encompass two distinct Brassicaceae lineages:
        Asian and leaf mustards (Brassica juncea) delivering sharp allyl isothiocyanate
        pungency from smaller seeds (~530 seeds/g), and white or yellow mustard
        (Sinapis alba) producing larger, heavier cotyledons with milder sinalbin-derived
        p-hydroxybenzyl isothiocyanate heat.
      applicability:
        conditions: untreated food-grade mustard cultivars harvested at cotyledon to emerging true leaf
      evidence:
        - source_id: grin-bjuncea
          relation: supports
          locator: 'Taxon: Brassica juncea (L.) Czern.'
        - source_id: grin-salba
          relation: supports
          locator: 'Taxon: Sinapis alba L.'
        - source_id: umd-microgreens
          relation: supports
          locator: Brassica seed count table (~15,000 seeds/oz or ~530 seeds/g for mustard)
        - source_id: epmc-mustard-edible
          relation: supports
          locator: Abstract & Table 1 (white S. alba 63.1 mg FW vs red B. juncea 17.9 mg FW at Day 9; sinalbin profile)
    - id: mustard-microgreens-stage-vs-sprouts-and-mature
      kind: descriptive
      statement: >-
        Mustard microgreens are distinct from whole-seed sprouts (consumed with roots
        and seed coat after humid dark incubation under FDA FSMA Subpart M) and from
        field-grown mustard greens harvested later for rosettes; microgreens are sown on
        pasteurized soilless media or cellulose mats and sheared cleanly above the
        substrate at expanded cotyledon or emerging first true leaf.
      applicability:
        conditions: indoor or protected tray cultivation harvested cleanly above substrate
      evidence:
        - source_id: uf-hs1164
          relation: supports
          locator: Sprout vs microgreen vs baby green size and tissue distinction
        - source_id: unh-fsma
          relation: supports
          locator: FSMA covered produce vs Subpart M sprouts harvest-cut boundary
        - source_id: fda-psr
          relation: supports
          locator: Subpart M Sprouts historical outbreak summary and regulatory distinction
    - id: mustard-microgreens-untreated-seed-mandatory
      kind: recommendation
      statement: >-
        Sow only untreated food-grade or microgreen-tested mustard seed (or certified
        organic seed labeled pesticide-free) because mustard seed coats often cling to
        emerging cotyledons and chemically treated field seed can transfer fungicides or
        dyes directly into raw shoots.
      applicability:
        conditions: all culinary mustard microgreen trays
      evidence:
        - source_id: sdsu-microgreens
          relation: supports
          locator: Seed selection caution against fungicidal/insecticidal treatments
        - source_id: psu-microgreens
          relation: supports
          locator: Untreated/organic seed requirement because seed hulls persist at harvest
    - id: mustard-microgreens-no-presoak-density-tradeoff
      kind: recommendation
      statement: >-
        Do not presoak mustard seed before broadcasting evenly onto pre-moistened clean
        media; match sowing density to target harvest stage, using dense rates around
        12–28 g per standard 1020 flat only when harvesting fast at expanded cotyledons
        (~7–10 days) and moderating to ~8–15 g per 1020 flat when carrying trays to the
        first true leaf (10–15 days).
      applicability:
        conditions: standard 10x20 inch (25x51 cm) flat on clean soilless mix or cellulose pad
      quantity:
        property: sowing_mass_per_1020_tray
        unit: g
        min: 8
        max: 28
        basis: per 1020 flat depending on cotyledon vs first-true-leaf harvest
      evidence:
        - source_id: umd-microgreens
          relation: supports
          locator: Fast Brassica germination (~36 h at 72°F) and 10-15 g flat range
        - source_id: usu-microgreens
          relation: supports
          locator: Table 1 (no presoak for fast Brassicas; higher 28 g flat protocol for early harvest)
        - source_id: johnny-trial
          relation: qualifies
          locator: Garnet Giant 8 g/tray and Ruby Streaks 9.5 g/tray for 1st-true-leaf cut
        - source_id: johnny-trial-disc
          relation: supports
          locator: Interaction between denser seeding, early cotyledon cut, and airflow/disease risk
        - source_id: epmc-white-candy
          relation: supports
          locator: Methods & Results (unsoaked Sinapis alba on saturated cellulose; +50% high density boosted spatial productivity 37%)
    - id: mustard-microgreens-root-hair-vs-mold-check
      kind: recommendation
      statement: >-
        Verify fine translucent-white root hairs confined symmetrically to exposed surface
        radicles against cottony, dull-gray mold hyphae webbing across seed coats or climbing
        hypocotyls; remove blackout covers promptly at 2–3 days and immediately discard,
        compost, and sanitize any tray showing ascending fungal mycelium or damping-off.
      applicability:
        conditions: surface-sown mustard flats during blackout removal and transition to airflow
      evidence:
        - source_id: lsu-microgreens
          relation: supports
          locator: Diagnostic separation of symmetrical root hairs from stem-climbing mold and discard rule
        - source_id: psu-safety
          relation: supports
          locator: Two-step cleaning and sanitizing of trays to interrupt microbial carryover
    - id: mustard-microgreens-food-safety-potable-subirrigation
      kind: recommendation
      statement: >-
        Irrigate mustard flats exclusively from the bottom with generic E. coli-free potable
        water once seedlings emerge, maintain continuous gentle horizontal airflow around 65–75°F,
        and harvest raw shoots with sanitized blades strictly above the substrate without
        unnecessary postharvest washing during cold storage.
      applicability:
        conditions: post-germination cultivation and harvest under potable water supply
      evidence:
        - source_id: psu-safety
          relation: supports
          locator: Potable water, subirrigation, above-substrate cut, and dry cold-storage hygiene
        - source_id: johnny-prod
          relation: supports
          locator: 65–75°F ambient range and horizontal airflow fan guidance
        - source_id: epmc-light-storage
          relation: qualifies
          locator: 150–250 µmol/m2/s PPFD LED lighting and cold lit storage effects on mustard antioxidants
---

# Mustard microgreens

**Mustard microgreens** are crisp, peppery Brassica shoots harvested shortly after full cotyledon expansion—typically **7–10 days** for fast cotyledon trays or **10–15 days** when thinned slightly for emerging first true leaves—completely distinct in food-safety boundary and spatial management from both whole-consumed sprouts and mature garden [mustard greens](../crops/mustard-greens.md) (just as [broccoli microgreens](../crops/broccoli-microgreens.md) separate culinary shoots from mature heading brassicas).

## Quick reference

| Facet | Guidance |
| :--- | :--- |
| **Material** | *Brassica juncea* (e.g., `'Garnet Giant'`, `'Ruby Streaks'`, `'Wasabina'`, `'Red Rain'`; sharp horseradish-like heat)[^grin-bjuncea][^johnny-trial][^psu-microgreens] or *Sinapis alba* (white/yellow mustard; larger seed, milder heat, heavier seedling)[^grin-salba][^epmc-mustard-edible][^epmc-white-candy]. **Untreated, food-grade / microgreen-tested seed only**[^sdsu-microgreens][^psu-microgreens]. |
| **Site/Soil/pH or Substrate** | Clean, sterile fine-screened soilless seed-starting mix, coconut coir, or pre-wetted cellulose/hemp fiber pads in sanitized solid and perforated **1020 trays**; **never use raw manure or unfinished compost**[^psu-safety][^epmc-white-candy][^uf-hs1164]. Follow sanitation setup in [indoor microgreen trays](../systems/indoor-microgreen-trays.md). |
| **Planting/Spacing/Propagules** | **No pre-soak**[^usu-microgreens][^epmc-white-candy]. Surface-broadcast evenly at **10–12 seeds/in²** (`8–15 g/1020 tray` for 1st-true-leaf harvest; up to `15–28 g/1020 tray` only when cutting crisp cotyledons at `7–10 d` with strong fans)[^johnny-prod][^johnny-trial][^johnny-trial-disc][^psu-microgreens][^usu-microgreens]. Press gently into moist surface, mist once, and cover weighted for `2–3 d` blackout[^usu-microgreens][^epmc-white-candy]. |
| **Care/Pruning/Training or Sanitation** | Uncover promptly when upright/pale at `2–3 d`; transition to **potable bottom-watering only**[^psu-safety][^uf-hs1164]. Hold `65–75°F` ambient with continuous gentle horizontal airflow (`12–18 h/d` bright LED/grow light, e.g., `150–250 µmol/m²/s PPFD`)[^johnny-prod][^usu-microgreens][^epmc-light-storage]. Two-step clean (detergent wash) + sanitize reused trays[^psu-safety]. |
| **Diagnostics/Investigate** | **Crisp root hairs vs. dull mold**: healthy radicles show bright, clean, radial white fuzz hugging *only* the root surface (misting flattens hairs; fresh peppery aroma). **True mold / damping-off** shows dull gray/cobweb hyphae creeping across damp seed coats or up hypocotyls, water-soaked pinched stem bases, and musty odor—**discard entire tray immediately**[^lsu-microgreens]. |
| **Harvest & Postharvest/Preparation** | Shear cleanly **above substrate** at `7–10 d` (cotyledons flat, spicy) or `10–15 d` (1st true leaf) using sanitized scissors/knife; keep soil/fibers off cut stems[^psu-safety][^johnny-trial][^uf-hs1164]. Chill dry/unwashed (`~4°C` crisper; rinse right before raw service per kitchen preference, noting postharvest washing shortens tray-cut shelf life)[^psu-safety][^umd-microgreens][^epmc-light-storage]. |
| **Safety/Toxins/Lookalikes** | Do **not** use fungicide-treated, dyed, or cover-crop seed not cleared for food shoots (persistent seed coats carry residue directly into raw shoots)[^sdsu-microgreens][^psu-microgreens]. Separate substrate-cut microgreens from Subpart M whole-eaten sprouts while maintaining sprout-grade water/sanitation rigor[^unh-fsma][^fda-psr]. |
| **Sources/Gaps** | Strong extension + seed-trial data (`PSU`, `LSU`, `USU`, `UMD`, `SDSU`, `UF/IFAS`, `Johnny's`, `USDA GRIN`, EPMC trials). Regional gap: controlled direct comparison of *S. alba* vs. *B. juncea* optimal weighting duration (`2 d` vs. `3 d`) on soilless coir vs. cellulose pads; review [mustard microgreens research](../sources/mustard-microgreens-research.md) and shared hygiene rules in [microgreen water and handling](../guides/microgreen-water-and-handling.md). |

## Botanical identity and pungent chemistry

<a id="mustard-microgreens-taxonomy-and-flavor-split"></a>
Commercial microgreen mixes labeled "mustard" draw primarily from two genera in Brassicaceae tribe Brassiceae[^grin-bjuncea][^grin-salba]:
- **Asian / brown / red leaf mustards (*Brassica juncea*)**—including serrated/maroon `'Ruby Streaks'`, bi-color `'Garnet Giant'`, frilled `'Wasabina'`, and `'Red Rain'`—have small seeds (`~15,000 seeds/oz` or `~530 seeds/g`)[^umd-microgreens] that yield fiery, horseradish-like heat (`sinigrin` → allyl isothiocyanate) and rich anthocyanin/carotenoid contrast when brightly lit[^epmc-mustard-edible][^johnny-trial].
- **White or yellow mustard (*Sinapis alba*)** produces larger seeds (`3–4 mm`) and substantially larger cotyledons at Day 9 (`63.1 mg FW/seedling` and `43.5 mm²` cotyledon area vs. `17.9 mg FW` and `11.0 mm²` in red *B. juncea*) with milder `sinalbin`-derived *p*-hydroxybenzyl isothiocyanate bite[^epmc-mustard-edible].

## Stage separation: sprouts, microgreens, and mature mustard greens

<a id="mustard-microgreens-stage-vs-sprouts-and-mature"></a>
Unlike mature [mustard greens](../crops/mustard-greens.md) grown outdoors for 4–8 weeks to full rosette leaves, or **sprouts** tumbled unlit in warm water drums and eaten whole (root + seed hull + shoot) under **FSMA Produce Safety Rule Subpart M**, **microgreens** root into a porous medium, photosynthesize under intense light, and are harvested by cutting cleanly above the root zone[^uf-hs1164][^unh-fsma][^fda-psr]. That physical separation keeps substrate-borne microbes out of the edible portion—provided growers enforce dry-canopy bottom watering and clean cutting[^psu-safety].

## Seed safety, un-soaked sowing, and stage-matched density

<a id="mustard-microgreens-untreated-seed-mandatory"></a>
Because mustard seed hulls occasionally ride up on expanding cotyledons and microgreens receive no heat kill step, sow **only untreated food-grade, organic, or pathogen-tested microgreen seed**—never pesticide-treated, coated, or farm-bin seed[^sdsu-microgreens][^psu-microgreens].

<a id="mustard-microgreens-no-presoak-density-tradeoff"></a>
Do **not** presoak mustard seed[^usu-microgreens][^epmc-white-candy]: Brassica seed coats release mucilage quickly upon wetting (`~36 h` emergence near `72°F`), so soaked mustard clumps unevenly into suffocating mats[^umd-microgreens]. Sow dry seed evenly onto pre-moistened medium (`10–12 seeds/in²` baseline)[^johnny-prod], dialing total flat weight strictly to intended harvest stage[^johnny-trial-disc]:
- **Cotyledon harvest (`7–10 days`)**: denser flat loads (`12–15 g/1020 tray`, or up to `28 g` in aggressive forced-air commercial protocols) build rapid canopy yield before lower stems stagnate, provided airflow is strong[^usu-microgreens][^johnny-trial-disc][^epmc-white-candy].
- **First true leaf (`10–15 days`)**: Johnny's trials use lighter **`8 g`** (`'Garnet Giant'`, `~9.5 oz/tray` at `12.5 d`) to **`9.5 g`** (`'Ruby Streaks'`, `~9 oz/tray` at `14.5 d`) per 1020 flat so stems remain airy through leaf expansion[^johnny-trial]. Penn State greenhouse trials seeded `10–15 g` (`'Red Rain'`, `201 g / 0.44 lb` per 1020 tray over 2 weeks)[^psu-microgreens].

For step-by-step weighted blackout and lighting setup, see [Establish mustard microgreens](../procedures/establish-mustard-microgreens.md).

## Airflow, watering, and the root-hair vs. mold diagnostic

<a id="mustard-microgreens-root-hair-vs-mold-check"></a>
<a id="mustard-microgreens-food-safety-potable-subirrigation"></a>
Mustard roots throw dense, showy root hairs on surface-sown trays—often panicking new growers after a `2–3 d` weighted blackout[^lsu-microgreens]. Distinguish them cleanly before taking action:
- **Healthy root hairs**: bright white, uniform, radial fuzz anchored *strictly* along exposed root axes above the moist medium, flattening smoothly when touched with a drop of clean mist, with upright, snapping-crisp pale-to-green hypocotyls and clean mustard aroma[^lsu-microgreens].
- **Fungal mold / *Pythium–Rhizoctonia* damping-off**: dull gray, cottony, or cobwebby mycelium bridging across seed coats, damp substrate crowns, or climbing up stems—especially if domes stayed on past `1–2 days` after emergence, temperatures rose above `75–77°F` while wet, or stagnant humidity pooled in dense sowings[^lsu-microgreens][^johnny-prod]. If hyphae ascend stems or seedlings pinch/collapse at the base, **discard the entire tray immediately** and clean + sanitize all equipment before restarting[^lsu-microgreens][^psu-safety].

Uncover trays promptly once anchored (`~2–3 d`), shift strictly to **potable, generic *E. coli*-free bottom watering**, run gentle continuous horizontal fans at `65–75°F`, and follow [Harvest mustard microgreens](../procedures/harvest-mustard-microgreens.md) for above-substrate cutting and storage.[^psu-safety][^johnny-prod][^uf-hs1164][^epmc-light-storage]

[^grin-bjuncea]: USDA-ARS GRIN-Global taxon record for *Brassica juncea* (L.) Czern.: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7654
[^grin-salba]: USDA-ARS GRIN-Global taxon record for *Sinapis alba* L.: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=33963
[^epmc-mustard-edible]: Martínez-Hernández et al. (2026), comparison of *Sinapis alba* vs. red and green *Brassica juncea* microgreens on sterile gellan gum substrates (PMC12787699): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12787699/fullTextXML
[^psu-microgreens]: Penn State Extension, *Growing Microgreens* (yields, untreated/organic seed caution, 10–15 g flat range): https://extension.psu.edu/growing-microgreens
[^psu-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production* (water quality, 2-step clean & sanitize, subirrigation, dry storage): https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^sdsu-microgreens]: South Dakota State University Extension, *Growing Microgreens at Home* (untreated/organic seed, hand and tool hygiene): https://extension.sdstate.edu/growing-microgreens-home
[^umd-microgreens]: University of Maryland Extension, *Growing Microgreens and Baby Greens Indoors* (Brassica seed counts ~15,000/oz, 36 h germination at 72°F): https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^usu-microgreens]: Utah State University Extension, *Grow Your Own Microgreens* (Table 1 no presoak, weighted cover, fan, 28 g intensive flat schedule): https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
[^lsu-microgreens]: LSU AgCenter, *Microgreens* (root hairs vs. ascending mold diagnostic, dome removal timing, discard protocol): https://www.lsuagcenter.com/articles/page1625257098667
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production Tech Sheet* (10–12 seeds/in², 65–75°F ambient limit, horizontal airflow): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-trial]: Johnny's Selected Seeds, *Micro Greens Yield Trial Results Tech Sheet* (Garnet Giant 8 g/tray, Ruby Streaks 9.5 g/tray 1st true leaf data): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
[^johnny-trial-disc]: Johnny's Selected Seeds, *Micro Greens Yield Data Trial Summary and Discussion* (seeding density vs. harvest stage trade-offs): https://www.johnnyseeds.com/growers-library/vegetables/microgreens/micro-greens-yield-data-trial-summary-discussion.html
[^uf-hs1164]: UF/IFAS Extension EDIS HS1164, *Microgreens: A New Specialty Crop* (germination misting vs. post-emergence subirrigation): https://journals.flvc.org/edis/en/article/download/123356/124773
[^unh-fsma]: UNH Extension, *Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA?* (Subpart M sprouts vs. cut microgreens): https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
[^fda-psr]: FDA, *FSMA Final Rule on Produce Safety* (covered produce & Subpart M sprout definitions and outbreak history): https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
[^epmc-white-candy]: Seeding density and LED light recipe trial on *Sinapis alba* cv. 'White Candy' and other Brassicas (PMC10780592): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10780592/fullTextXML
[^epmc-light-storage]: Gudžinskaitė et al. (2024), LED PPFD (150–250 µmol/m²/s) and postharvest storage light in kale and *Brassica juncea* mustard microgreens (PMC11428605): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11428605/fullTextXML
