---
type: Crop
title: Kale microgreens
description: >-
  Species taxonomy, mild sweet tray cultivation, strict bottom-watering to keep
  hypocotyls dry, expanded-cotyledon to first-true-leaf harvest, diagnostics,
  and food-safety profile for Brassica oleracea and Brassica napus kale
  microgreens.
status: draft
sources:
  - id: grin-bnapus
    title: 'USDA-ARS GRIN-Global: Brassica napus L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7661
  - id: grin-boviridis
    title: 'USDA-ARS GRIN-Global: Brassica oleracea L. var. viridis L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7679
  - id: usu-microgreens
    title: 'Utah State University Extension: Grow Your Own Microgreens'
    resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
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
  - id: johnny-kale-redrussian
    title: 'Johnny''s Selected Seeds: Red Russian Organic Kale Microgreen Seed (363MG)'
    resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/kale-red-russian-organic-microgreen-seed-363MG.html
  - id: johnny-kale-toscano
    title: 'Johnny''s Selected Seeds: Toscano Kale Microgreen Seed (2123M)'
    resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/kale-toscano-microgreen-seed-2123M.html
  - id: uf-hs1164
    title: 'UF/IFAS Extension EDIS HS1164: Microgreens - A New Specialty Crop'
    resource: https://journals.flvc.org/edis/en/article/download/123356/124773
  - id: unh-fsma
    title: 'UNH Extension: Sprouts or Microgreens - Where Does Your Farm Fall Under FSMA?'
    resource: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
  - id: fda-psr
    title: 'FDA: FSMA Final Rule on Produce Safety'
    resource: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
  - id: epmc-gsl-review
    title: 'Glucosinolates and Isothiocyanates in Sprouts and Microgreens (PMC11750299)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11750299/fullTextXML
  - id: epmc-light-storage
    title: 'PPFD and Postharvest Light Storage in Kale and Mustard Microgreens (PMC11428605)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11428605/fullTextXML
  - id: epmc-kale-led
    title: 'LED Spectral Effects on Glucosinolates and Morphology in Leafy Brassica (PMC12694474)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12694474/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: kale-microgreens-dual-species-identity
      kind: descriptive
      statement: >-
        Culinary kale microgreens span two Brassiceae crop species: Siberian/Russian kales
        such as 'Red Russian' in Brassica napus (pinkish-purple stems, frilled leaves,
        higher tray fresh weight) and European/Tuscan kales such as 'Toscano'/'Lacinato'
        in Brassica oleracea (dark blue-green leaves, upright stems, mild earthy flavor),
        though indoor CEA studies occasionally label 'Red Russian' under B. oleracea.
      applicability:
        conditions: untreated culinary kale cultivars grown to microgreen stage
      evidence:
        - source_id: grin-bnapus
          relation: supports
          locator: 'Taxon: Brassica napus L.'
        - source_id: grin-boviridis
          relation: supports
          locator: 'Taxon: Brassica oleracea L. var. viridis L. (syn. var. acephala)'
        - source_id: johnny-kale-redrussian
          relation: supports
          locator: Brassica napus Red Russian microgreen cultivar description
        - source_id: johnny-kale-toscano
          relation: supports
          locator: Brassica oleracea Toscano microgreen cultivar description
        - source_id: epmc-light-storage
          relation: qualifies
          locator: Controlled-environment trial classifying cv. Red Russian under Brassica oleracea
    - id: kale-microgreens-stage-and-phytonutrients
      kind: descriptive
      statement: >-
        Kale microgreens are sheared cleanly above the substrate at expanded cotyledons
        to emerging first true leaf (8–15 days), occupying an intermediate developmental
        and FSMA regulatory category distinct from whole-eaten Subpart M sprouts and field
        rosette kale while accumulating higher total glucosinolates in tested spring crops
        than sprouts or mature leaves.
      applicability:
        conditions: clean soilless-tray or sterile fiber-mat indoor kale production
      evidence:
        - source_id: uf-hs1164
          relation: supports
          locator: Microgreen size and stage definition vs. sprouts and baby greens
        - source_id: unh-fsma
          relation: supports
          locator: FSMA covered produce cut boundary vs. Subpart M sprouts
        - source_id: fda-psr
          relation: supports
          locator: FSMA Final Rule on Produce Safety sprout distinction
        - source_id: epmc-gsl-review
          relation: supports
          locator: Di Bella et al. peak kale TGSL at microgreen stage & De Nicola et al. 68.5% Tuscan kale ITC conversion
    - id: kale-microgreens-density-vs-harvest-stage
      kind: recommendation
      statement: >-
        Do not presoak kale seed; sow untreated or organic food-grade seed dry at 10–15 g
        per 1020 flat when carrying trays to the 1st true leaf (10–15 days, e.g., 10 g Red
        Russian or 10.5 g Toscano), or increase up to 28 g per 1020 flat only when targeting
        dense early cotyledon harvest (8–12 days) with vigorous horizontal airflow.
      applicability:
        conditions: standard 1020 flats on sterile soilless mix or fiber mat
      quantity:
        property: sowing_mass_per_1020_flat
        unit: g
        min: 10
        max: 28
        basis: dry untreated seed per 10x20 inch flat across true-leaf and early-cut schedules
      evidence:
        - source_id: usu-microgreens
          relation: supports
          locator: Table 1 kale protocol (no presoak, 28 g/flat, 1–2 d cover, 8–12 d harvest)
        - source_id: johnny-trial
          relation: qualifies
          locator: 10 g Red Russian (11 oz yield, 13.5 d) and 10.5 g Toscano (13 d) at 1st true leaf
        - source_id: psu-microgreens
          relation: supports
          locator: 10–15 g/1020 range (Russian kale 154.6 g vs Toscano 117.9 g)
        - source_id: johnny-trial-disc
          relation: supports
          locator: Harvest-stage justification for lower vs higher sow rates
    - id: kale-microgreens-bottom-watering-dry-hypocotyls
      kind: recommendation
      statement: >-
        Restrict overhead misting strictly to initial seed wetting and germination; once
        kale seedlings anchor and blackout covers come off (1–3 days), water exclusively
        from the bottom tray with potable generic E. coli-free water to keep slender
        hypocotyls and cotyledons dry.
      applicability:
        conditions: post-emergence indoor kale flats in nesting 1020 trays
      evidence:
        - source_id: uf-hs1164
          relation: supports
          locator: Subirrigation transition after germination to keep canopy dry
        - source_id: usu-microgreens
          relation: supports
          locator: Bottom watering instructions and gentle fan post-blackout
        - source_id: psu-safety
          relation: supports
          locator: Potable E. coli-free water and avoiding overhead splash on raw greens
        - source_id: johnny-prod
          relation: supports
          locator: Bottom watering + horizontal fan disease suppression at 65–75°F
    - id: kale-microgreens-food-safety-and-diagnostics
      kind: recommendation
      statement: >-
        Source only untreated food-grade seed, sanitize nesting trays in two steps, hold
        bright light (12–18 h/d; 150–250 µmol/m²/s LEDs preserve phenolics and tocopherols),
        and distinguish uniform white root hairs confined to bare roots from stem-climbing
        fungal mold or pinched damping-off crowns, discarding and sanitizing affected trays.
      applicability:
        conditions: all culinary kale microgreen trays
      evidence:
        - source_id: sdsu-microgreens
          relation: supports
          locator: Untreated/organic seed and hand/tool hygiene
        - source_id: umd-microgreens
          relation: supports
          locator: Fast Brassica germ (~36 h at 72°F), 70–75°F grow temp, gentle fan
        - source_id: lsu-microgreens
          relation: supports
          locator: Root-hair vs ascending mold check and immediate tray discard rule
        - source_id: epmc-light-storage
          relation: supports
          locator: 150–250 µmol/m²/s PPFD effects on Red Russian kale TPC and α-tocopherol
        - source_id: epmc-kale-led
          relation: supports
          locator: Combined red and blue LED benefit on Brassica oleracea kale shoot growth
---

# Kale microgreens

**Kale microgreens** offer a mild, sweet-nutty *Brassica* flavor without the sharp pungency of [mustard microgreens](../crops/mustard-microgreens.md) or the thicker stems of mature [kale](../crops/kale.md), pairing clean texture at **8–15 days** with compact cotyledons and ruffled early true leaves. Cultivated cleanly in dual nesting flats—see [indoor microgreen trays](../systems/indoor-microgreen-trays.md) and [broccoli microgreens](../crops/broccoli-microgreens.md) for comparable *Brassica* management—kale rewards strict bottom watering so delicate hypocotyls never sit wet.

## Quick reference

| Facet | Guidance |
| :--- | :--- |
| **Material** | Spans *Brassica napus* (`'Red Russian'`, pink-violet stems, oak-cut leaves, highest biomass)[^grin-bnapus][^johnny-kale-redrussian][^psu-microgreens] and *Brassica oleracea* (`'Toscano'`/`'Lacinato'`, deep blue-green strap cotyledons, Mild sweet-earthy bite)[^grin-boviridis][^johnny-kale-toscano]. **Untreated food-grade / organic microgreen seed only**[^sdsu-microgreens]. |
| **Site/Soil/pH or Substrate** | Fresh pasteurized fine soilless mix, coir, or sterile cellulose/hemp mat hydrated with potable *E. coli*-free water in two-step cleaned + sanitized `1020` trays; **no raw manure**[^psu-safety][^uf-hs1164]. |
| **Planting/Spacing/Propagules** | **No pre-soak**[^usu-microgreens]. Broadcast dry evenly at `10–15 g/1020` flat for 1st-true-leaf harvest (`10–15 d`, e.g., `10 g` `'Red Russian'`, `10.5 g` `'Toscano'`) or up to `28 g/1020` flat under intense airflow for denser `8–12 d` early cuts[^johnny-trial][^psu-microgreens][^usu-microgreens][^johnny-trial-disc]. Blackout/weight `1–3 d` at `~72–74°F`[^usu-microgreens][^umd-microgreens]. |
| **Care/Pruning/Training or Sanitation** | Remove dome/weight promptly once anchored (`1–3 d`, never leave dome >`1–2 d` past germ)[^lsu-microgreens]. Shift strictly to **bottom watering** so hypocotyls stay dry[^usu-microgreens][^uf-hs1164]. Supply continuous horizontal fan + `12–18 h/d` bright LED/rack light (`150–250 µmol/m²/s`, Red+Blue spectrum) at `65–75°F`[^johnny-prod][^epmc-light-storage][^epmc-kale-led]. |
| **Diagnostics/Investigate** | **Dry-collar check & root hairs vs. mold**: healthy exposed roots carry crisp white radial root hairs that flatten under a light mist; overhead splash or saturated mix causes pinched dark collar rot (*Pythium*/*Rhizoctonia* damping-off) or gray cobwebby mold climbing stems—**discard and sanitize entire tray immediately**[^lsu-microgreens][^johnny-prod]. |
| **Harvest & Postharvest/Preparation** | Shear cleanly **`0.5–1.5 cm` above substrate** at fully expanded cotyledons to emerging 1st true leaf (`8–15 d`, `~5–8 cm` / `2–3 in` tall) with sanitized shears[^uf-hs1164][^psu-safety][^johnny-trial]. Refrigerate dry/unwashed (`~4°C`); rinse only just before raw plating if desired[^psu-safety][^umd-microgreens]. |
| **Safety/Toxins/Lookalikes** | Reject fungicide-dyed/pelleted seed coats (hulls cling to shoots eaten raw)[^sdsu-microgreens][^psu-microgreens]. Keep soil particles and roots completely out of cut product so microgreens remain cleanly distinct from whole-eaten Subpart M sprouts[^unh-fsma][^fda-psr]. |
| **Sources/Gaps** | Strong coverage from `USU`, `PSU`, `Johnny's`, `UF/IFAS`, `UMD`, `SDSU`, `LSU`, `FDA`/`UNH`, `GRIN-Global`, and EPMC LED studies; gap on direct `Lacinato` vs. `'Red Russian'` PPFD stem-color thresholds (review [kale microgreens research](../sources/kale-microgreens-research.md)). |

## Species split and culinary stage distinction

<a id="kale-microgreens-dual-species-identity"></a>
Unlike cabbage or cauliflower, commercial kale microgreens come from two separate *Brassica* species: **'Red Russian'** belongs to Siberian rape-kale (*Brassica napus*, GRIN `id=7661`)[^grin-bnapus][^johnny-kale-redrussian], forming vigorous rose-violet stems and high tray yields (`11 oz/tray` in Johnny's trials; `154.6 g` / `0.34 lb` in Penn State's greenhouse)[^johnny-trial][^psu-microgreens], whereas **'Toscano' / 'Lacinato'** and curly Scotch types belong to *Brassica oleracea* (GRIN `id=7679`, var. *viridis* / *acephala* group)[^grin-boviridis][^johnny-kale-toscano] with mild, slightly earthy dark-green cotyledons (`117.9 g` / `0.26 lb` in Penn State trials)[^psu-microgreens]. Note that some controlled-environment studies loosely cite `'Red Russian'` under *B. oleracea* in methods sections (`PMC11428605`), making cultivar tracking essential when comparing lighting responses.[^epmc-light-storage]

<a id="kale-microgreens-stage-and-phytonutrients"></a>
Harvested cleanly above the root line once cotyledons flatten and the first serrated true leaf peeks out (`8–15 d`), kale microgreens sit safely outside **FSMA Subpart M sprouts** (which germinate unlit and are consumed roots-and-all) and mature field kale[^uf-hs1164][^unh-fsma][^fda-psr]. Comparative seasonal research cited in `PMC11750299` (`Di Bella et al.`) measured peak total glucosinolates in kale specifically at the **microgreen stage** rather than sprouts or young/mature leaves, with Tuscan black kale converting `~68.5%` of glucosinolates into active isothiocyanates (`De Nicola et al.`).[^epmc-gsl-review]

## Density schedules, bottom watering, and lighting

<a id="kale-microgreens-density-vs-harvest-stage"></a>
Published kale sowing rates reflect two distinct harvest targets:
- **Airy first-true-leaf cut (`10–15 d`):** Johnny's trials sowed **`10 g`** (`'Red Russian'`, `13.5 d` avg) to **`10.5 g`** (`'Toscano'`, `13 d` avg) per `1020` tray (`10–15 g` in Penn State trials) so jagged emerging true leaves stay ventilated.[^johnny-trial][^psu-microgreens][^johnny-trial-disc]
- **Dense fast cotyledon cut (`8–12 d`):** Utah State's intensive protocol (`28 g/1020` tray, no presoak, `1–2 d` cover with `2–5 lb` contact weight on the first half) generates rapid tray volume but demands steady fan airflow and crisp early harvest before lower stems damp off.[^usu-microgreens]

<a id="kale-microgreens-bottom-watering-dry-hypocotyls"></a>
Once seeds crack (`~36 h` at `72°F`) and the blackout cover comes off, **stop all overhead misting and irrigate exclusively from the bottom reservoir tray** using potable *E. coli*-free water.[^umd-microgreens][^uf-hs1164][^psu-safety] Wetting emerged kale cotyledons cools and clumps the canopy, creating stagnant moisture collars around fragile hypocotyls. Run a continuous gentle fan at `65–75°F` ambient air (`74°F` germ / `72°F` day / `68°F` night in USU racks)[^usu-microgreens][^johnny-prod]—see [Establish kale microgreens](../procedures/establish-kale-microgreens.md).

## Lighting quality, diagnostics, and sanitary harvest

<a id="kale-microgreens-food-safety-and-diagnostics"></a>
Pair `12–18 h/d` bright light (`150–250 µmol/m²/s` Red+Blue LEDs) with strict food-safety hygiene: Red+Blue light drives compact stems and leaf/root vigor in *B. oleracea* kale (`PMC12694474`),[^epmc-kale-led] while higher PPFD (`200–250 µmol/m²/s`) raises postharvest phenolics (`TPC`) and α-tocopherol retention in `'Red Russian'` (`PMC11428605`).[^epmc-light-storage] Inspect exposed roots for symmetrical white root hairs vs. ascending mold mycelia, discard any compromised flat rather than salvaging,[^lsu-microgreens] and follow [Harvest kale microgreens](../procedures/harvest-kale-microgreens.md) plus [microgreen water and handling](../guides/microgreen-water-and-handling.md) to keep raw shoots clean from shear cut to table.[^sdsu-microgreens][^psu-safety]

[^grin-bnapus]: USDA-ARS GRIN-Global taxon record for *Brassica napus* L.: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7661
[^grin-boviridis]: USDA-ARS GRIN-Global taxon record for *Brassica oleracea* L. var. *viridis* L. (syn. var. *acephala*): https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7679
[^usu-microgreens]: Utah State University Extension, *Grow Your Own Microgreens* (Table 1 kale 28 g/flat, weighted blackout, fan, bottom water): https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
[^psu-microgreens]: Penn State Extension, *Growing Microgreens* (Russian kale 154.6 g vs. Toscano kale 117.9 g per 1020 flat): https://extension.psu.edu/growing-microgreens
[^psu-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^sdsu-microgreens]: South Dakota State University Extension, *Growing Microgreens at Home*: https://extension.sdstate.edu/growing-microgreens-home
[^umd-microgreens]: University of Maryland Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^lsu-microgreens]: LSU AgCenter, *Microgreens Root Hairs vs. Mold*: https://www.lsuagcenter.com/articles/page1625257098667
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production Tech Sheet*: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-trial]: Johnny's Selected Seeds, *Micro Greens Yield Trial Results Tech Sheet* (Red Russian 10 g / 11 oz / 13.5 d; Toscano 10.5 g / 13 d): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
[^johnny-trial-disc]: Johnny's Selected Seeds, *Micro Greens Yield Data Trial Summary and Discussion*: https://www.johnnyseeds.com/growers-library/vegetables/microgreens/micro-greens-yield-data-trial-summary-discussion.html
[^johnny-kale-redrussian]: Johnny's Selected Seeds, *Red Russian Organic Kale Microgreen Seed (363MG)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/kale-red-russian-organic-microgreen-seed-363MG.html
[^johnny-kale-toscano]: Johnny's Selected Seeds, *Toscano Kale Microgreen Seed (2123M)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/kale-toscano-microgreen-seed-2123M.html
[^uf-hs1164]: UF/IFAS Extension EDIS HS1164, *Microgreens: A New Specialty Crop*: https://journals.flvc.org/edis/en/article/download/123356/124773
[^unh-fsma]: UNH Extension, *Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA?*: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
[^fda-psr]: FDA, *FSMA Final Rule on Produce Safety*: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
[^epmc-gsl-review]: Glucosinolates in Brassicaceae sprouts and microgreens (PMC11750299): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11750299/fullTextXML
[^epmc-light-storage]: Gudžinskaitė et al. (2024), LED PPFD and 4°C storage light on Red Russian kale microgreens (PMC11428605): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11428605/fullTextXML
[^epmc-kale-led]: LED red, blue, and red-blue spectral effects on kale, collard, and cabbage growth and GSLs (PMC12694474): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12694474/fullTextXML
