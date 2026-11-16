---
type: Crop
title: 'Culinary Barleygrass (Hordeum vulgare, Tray Grass Stage)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_id: barleygrass-culinary
  stage: microgreen-stage
  taxonomic_name: Hordeum vulgare L.
  common_names:
    - Barleygrass
    - Barley grass shoots
    - Young barley leaf trays
  variety_type: Food-grade whole/hulled or intact high-germ hulless barley grass tray stage
  summary: >-
    Dense indoor tray culture of young Hordeum vulgare L. blades harvested
    strictly at 7-15 days prior to stem jointing for cold-pressed juicing
    (~15-20 cm / 6-8 in, often blended with wheatgrass). Strictly separated from
    mature grain barley farming, favoring hull-on seed over mechanically
    fragile hulless seed for tray stands, using cool <=21 C (70 F) vented
    airflow against Fusarium/Alternaria mold in dense grain mats, and
    carrying strict hordein/celiac cross-contact warnings.
  claims:
    - id: barleygrass-identity-mature-separation
      kind: descriptive
      statement: >-
        Culinary barleygrass is the young indoor vegetative grass blade stage of
        Hordeum vulgare L. (Poaceae) severed cleanly above grain hulls,
        strictly isolated in seed grade, unfertilized soilless media, and cut
        height from mature field barley grain and whole-eaten sprouted barley.
      confidence: high
      evidence:
        - source_id: ars_grin_barley
          relation: supports
          note: Confirms accepted taxonomy Hordeum vulgare L. (Poaceae).
        - source_id: pmc13304514_rzeski
          relation: supports
          note: Reviews young barley leaf harvesting strictly 7-15 days post-germination before stem jointing on clean uncontaminated media.
        - source_id: sproutpeople_barley
          relation: supports
          note: Produces cut food-grade grass blades from untreated whole Montana/Nebraska barley seed on clean tray substrates.
    - id: barleygrass-hulled-vs-hulless
      kind: recommendation
      statement: >-
        Prefer untreated whole hull-on food-grade barley for dense tray grass
        mats because hulless (naked) barley (~12-15% lighter without the lemma/
        palea hull) carries an exposed protruding embryo prone to mechanical
        cracking and tray rot unless specifically germination-tested and gently
        handled.
      confidence: high
      evidence:
        - source_id: vce_424_022
          relation: supports
          note: Virginia Tech 424-022 documents hulless barley exposed germ sensitivity to threshing damage and depressed germination.
        - source_id: mumms_barley_hulless
          relation: supports
          note: Commercial vendor advises hulless barley is best grown as short sprouts rather than grass trays.
        - source_id: mumms_barley_hull
          relation: supports
          note: Uses whole hull-on barley for tray grass production (8-10 days).
        - source_id: pmc12312696_kong
          relation: qualifies
          note: Grown both hulless (Mi 105, Mi 146) and hulled cultivars in indoor studies, showing cultivar-dependent mold resistance when clean undamaged seed is selected.
    - id: barleygrass-soak-and-sprout-tail
      kind: recommendation
      statement: >-
        Pre-soak untreated food-grade barley 6-12 hours in cool water (<=21 C /
        70 F), then rinse and drain cleanly 1-2 times every 8-12 hours until a
        uniform 2-3 mm (1/16-1/8 inch) root tail forms before spreading on trays
        so viable seeds root quickly and stagnant water flushes off.
      confidence: high
      quantity:
        property: soak_duration
        min: 6
        max: 12
        unit: h
      evidence:
        - source_id: sproutpeople_barley
          relation: supports
          note: Instructs 8-12 h cool soak plus 1-2 rinse/drain cycles every 8-12 h to 1/16-1/8 inch sprout tail.
        - source_id: mumms_barley_hull
          relation: supports
          note: Uses 6-12 h soak followed by drained germination prior to flat planting.
    - id: barleygrass-density-cool-airflow-fusarium
      kind: recommendation
      statement: >-
        Spread sprouted barley thinly at ~1.5-2.5 cups (up to 4 cups only in
        strong airflow; ~250-450 g dry equivalent per 1020 tray), cover with a
        vented/holed lid 3-5 days, and maintain cool <=21 C (70 F) indoor air
        with low humidity (~45-55% RH) and vigorous fan circulation to suppress
        Fusarium cerealis and secondary mold proliferation in dense grain mats.
      confidence: high
      quantity:
        property: maximum_ambient_temp_degC
        value: 21
        unit: degC
      evidence:
        - source_id: pmc12312696_kong
          relation: supports
          note: Demonstrates seed-borne Fusarium cerealis, Alternaria, Arthroderma, and musty 3-Octanone volatiles escalate dramatically by Day 8 at 22 C / 85% RH.
        - source_id: sproutpeople_barley
          relation: supports
          note: Recommends <=70 F (21 C) cool air, holed dome 3-5 days, ample drainage, and reducing seed density whenever fungal fuzzies appear.
        - source_id: mumms_barley_hull
          relation: supports
          note: Caps sowing density at 1.5 cups per 11x21 tray to keep dense grain carpets ventilated.
        - source_id: microgreenmanager_root_mold
          relation: supports
          note: Sets ~45-55% RH target and visual root-hair vs mold criteria for dense trays.
    - id: barleygrass-pre-jointing-harvest
      kind: recommendation
      statement: >-
        Harvest barleygrass strictly between 7 and 15 days post-sowing (around
        15-20 cm / 6-8+ inches, range 10-30 cm) prior to stem jointing, when
        flavones (saponarin/lutonarin ~2-8 mg/g DW) and chlorophylls (~3-8 mg/g
        DW) peak in tender leaf blades before woody culms develop.
      confidence: high
      quantity:
        property: days_to_harvest
        min: 7
        max: 15
        unit: days
      evidence:
        - source_id: pmc13304514_rzeski
          relation: supports
          note: Establishes 7-15 day pre-jointing barley leaf window with peak saponarin/lutonarin and chlorophyll levels, cautioning against soil heavy metals/nitrate.
        - source_id: mumms_barley_hull
          relation: supports
          note: Cuts hull-on barleygrass at 8-10 days and notes earthier, less sweet profile than wheatgrass.
        - source_id: sproutpeople_barley
          relation: supports
          note: Harvests 6+ in (4-12 in) at 6-10 days, frequently blended 4:1 wheatgrass:barleygrass for palatability.
    - id: barleygrass-celiac-hordein-warning
      kind: descriptive
      statement: >-
        Barley grain carries celiac-reactive hordein prolamins and is NOT one of
        the US FDA Top 9 declarable food allergens; because attached hulls,
        unsprouted kernels, low cut heights, or late stem tissue easily contaminate
        harvested blades with hordein, Beyond Celiac classifies barley grass as
        extremely high risk for celiac disease unless batch-certified gluten-free.
      confidence: high
      evidence:
        - source_id: beyondceliac_barley
          relation: supports
          note: Explains barley hordein toxicity, non-Top-9 US labeling exemption, and extremely high celiac risk classification for barley grass.
        - source_id: glutenfreewatchdog_goodgreens
          relation: supports
          note: Confirms cereal grass bars/sprouts carrying kernel contamination fail gluten-free compliance.
        - source_id: pmc11547711_gluten
          relation: supports
          note: Reviews strict hordein avoidance in celiac disease below 20 ppm thresholds.
sources:
  - id: ars_grin_barley
    title: 'Hordeum vulgare L. - USDA ARS GRIN-Global Taxonomy'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=317403'
  - id: vce_424_022
    title: 'Growing Hulless Barley in the Mid-Atlantic (424-022) - Virginia Cooperative Extension'
    resource: 'https://www.pubs.ext.vt.edu/424/424-022/424-022.html'
  - id: mumms_barley_hull
    title: 'Barley, Hulls On Grass & Sprouting Guide - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/products/barley-hulls-on'
  - id: mumms_barley_hulless
    title: 'Barley, Hulless Guidance - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/products/barley-hulless'
  - id: mumms_faqs
    title: 'Sprouting & Root Hairs vs Mold FAQs - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/pages/faqs'
  - id: sproutpeople_barley
    title: 'Barley Grass Grow Guide - Sproutpeople'
    resource: 'https://sproutpeople.org/products/barley-grass'
  - id: pmc12312696_kong
    title: 'Tracking and Treating Fungal Contamination in Indoor-Growing Barley Sprouts - Kong et al. (2025)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12312696/'
  - id: pmc13304514_rzeski
    title: 'Young Barley (Hordeum vulgare L.) Preparations: Phytochemistry to Clinical Relevance - Rzeski & Rzeska (2026)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13304514/'
  - id: beyondceliac_barley
    title: 'Is Barley Gluten-Free? Hordein & Barley Grass Guidance - Beyond Celiac'
    resource: 'https://www.beyondceliac.org/gluten-free-diet/is-it-gluten-free/barley/'
  - id: glutenfreewatchdog_goodgreens
    title: 'Sprouted Cereal Kernel Gluten Contamination Alert - Gluten Free Watchdog'
    resource: 'https://www.glutenfreewatchdog.org/news/product-alert-good-greens-bars/'
  - id: pmc11547711_gluten
    title: 'Gluten Unraveled: Terminology, Diagnosis and Cross-Contact - PMC (2024)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11547711/'
  - id: johnny_8222
    title: 'Instructions for Growing Shoots (8222) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf'
  - id: microgreenmanager_root_mold
    title: 'Root Hairs vs Mold on Microgreens (Commercial Diagnostic Guide) - Microgreen Manager'
    resource: 'https://microgreenmanager.com/blog/root-hairs-vs-mold-microgreens'
  - id: purdue_home
    title: 'Grow Microgreens at Home - Purdue Extension'
    resource: 'https://extension.purdue.edu/news/county/allen/2022/02/grow-microgreens-at-home.html'
---

# Culinary Barleygrass (*Hordeum vulgare*, Tray Grass Stage)

> **Stage & safety isolation:** This hub documents short-cycle **indoor tray culture of young barley grass blades** (*Hordeum vulgare* L.) harvested strictly at `7-15 days` *before* stem jointing. It is completely distinct from mature grain farming ([Barley](../crops/barley.md)) and sprouted whole-grain eating. Because barley carries **hordein** (gluten) inside hulls/kernels and is excluded from US FDA Top 9 allergen labels, treat home barleygrass trays as high risk for celiac disease[^beyondceliac_barley][^pmc13304514_rzeski].

<a id="barleygrass-identity-mature-separation"></a>
Barleygrass is the lush pre-jointing vegetative shoot crop of *Hordeum vulgare* L. (Poaceae) raised indoors on clean soilless media from untreated food-grade barley and cold-juiced—commonly blended with wheatgrass for smoother flavor[^ars_grin_barley][^sproutpeople_barley][^pmc13304514_rzeski].

## Quick Reference

| Topic | Operational guidance & critical numbers | Where to act |
| :--- | :--- | :--- |
| **Seed Form (Hulled vs Hulless)** | Prefer **whole hull-on food-grade barley** over hulless lots: naked barley (`~12-15%` lighter) has an exposed germ vulnerable to cracking & tray mold, though clean undamaged hulless lots can sprout when gently handled[^vce_424_022][^mumms_barley_hulless][^pmc12312696_kong]. | [Establish procedure](../procedures/establish-barleygrass-culinary.md) |
| **Pre-Soak & Sprout Tail** | Rinse well; soak **`6-12 h` (`8-12 h`)** in cool clean water (`<=70 F` / `21 C`), then drain & rinse **`1-2` times every `8-12 h`** until a crisp **`1/16-1/8 in` (`2-3 mm`) root tail** emerges[^sproutpeople_barley][^mumms_barley_hull]. | [Establish procedure](../procedures/establish-barleygrass-culinary.md) |
| **Site / Substrate / Temp** | `1-2 in` (`2.5-5 cm`) fresh sterile unfertilized coir or seed mix over drained `10x20` catch trays (avoid heavy-metal soils or excess-N composts); grow cool-to-moderate **`<=70 F` (`<=21 C`)**, `45-55% RH`[^johnny_8222][^sproutpeople_barley][^pmc13304514_rzeski]. | [Indoor trays](../systems/indoor-microgreen-trays.md) |
| **Mat Density & Airflow Mold Control** | Single even layer (**`~1.5-2.5 cups` / `~250-350 g`** safe indoor rate; up to `2-4 cups` high airflow); vented/holed dome `3-5 d`, **bottom water + drain cleanly**, and run steady fan airflow against ***Fusarium cerealis*** / grain mold[^mumms_barley_hull][^sproutpeople_barley][^pmc12312696_kong]. | [Establish procedure](../procedures/establish-barleygrass-culinary.md) |
| **Diagnostics (Mold & 3-Octanone)** | **Root hairs:** bright white radial fibers strictly on roots, odorless, disappear when wetted. **Fusarium / grain mold:** white/pink/grey/reddish mycelium crossing kernels & stems with musty `3-Octanone` smell (`85% RH` flare) -> **discard entire tray**[^pmc12312696_kong][^mumms_faqs][^microgreenmanager_root_mold]. | [Water & handling](../guides/microgreen-water-and-handling.md) |
| **Harvest Window (Pre-Jointing!)** | **`7-15 d`** (`8-10 d` standard indoor cut at **`~6-8 in` / `15-20 cm`**), strictly **before stem jointing** where flavones (`saponarin/lutonarin 2-8 mg/g DW`) and chlorophyll (`3-8 mg/g DW`) peak[^pmc13304514_rzeski][^mumms_barley_hull][^sproutpeople_barley]. | [Harvest procedure](../procedures/harvest-barleygrass-culinary.md) |
| **Culinary Extraction** | Cut `~1 cm` cleanly above hulls/kernels; slow auger juice fresh blades alone or blended **`4:1` wheatgrass:barleygrass** since pure barleygrass tastes earthier/less sweet[^sproutpeople_barley][^mumms_barley_hull]. | [Harvest procedure](../procedures/harvest-barleygrass-culinary.md) |
| **CRITICAL Safety (Hordein / Non-Top-9)** | **EXTREMELY HIGH CELIAC RISK** unless certified `<20 ppm`: attached kernels/hulls & low or late cuts carry hordein; note barley is **NOT an FDA Top 9 allergen** on US labels[^beyondceliac_barley][^glutenfreewatchdog_goodgreens][^pmc11547711_gluten]. | [Harvest procedure](../procedures/harvest-barleygrass-culinary.md) |
| **Sources & Gaps** | Strong indoor *Fusarium* mycobiome study (`PMC12312696`), phytonutrient review (`PMC13304514`), VCE hulless anatomy (`424-022`), celiac guidance; open gap in side-by-side home tray yield (`oz juice/1020`) of hull-on cultivars. | [Research inventory](../sources/barleygrass-culinary-research.md) |

## Hull Choice, Grain-Mat Mycobiome & Safety Specifics

<a id="barleygrass-hulled-vs-hulless"></a>
**Hulled vs hulless barley trade-off (genuine disagreement):** Unlike wheat whose chaff threshes cleanly away from a sturdy caryopsis, barley exhibits sharp structural contrast between hulled and hulless lines. Virginia Tech (`424-022`) documents that hulless barley sheds its tightly fused hull—making kernels `12-15%` lighter—and exposes an unprotected embryo/germ directly to combining injury and lower field/tray germination unless carefully germination-tested[^vce_424_022]. Consequently, Mumm's sells hulless barley strictly for short sprouts (*"not meant for grass"*) while steering grass growers to **hull-on barley**[^mumms_barley_hulless][^mumms_barley_hull], and Sproutpeople uses **whole hull-on Montana/Nebraska grain**[^sproutpeople_barley]. Although Kong et al. successfully sprouted clean hulless (`Mi 105`, `Mi 146`) alongside hulled lines in controlled sterile chambers[^pmc12312696_kong], everyday home growers get fewer rotting embryos with **whole hull-on food-grade seed**.

<a id="barleygrass-soak-and-sprout-tail"></a>
**Pre-soak + rinsed sprout-tail density control:** Soak rinsed hull-on barley for **`6-12 hours`** (`8-12 h`) in cool water (`<=70 F / 21 C`), then rinse and drain thoroughly **`1-2` times every `8-12 h`** until a clean **`2-3 mm` (`1/16-1/8 in`) sprout tail** protrudes[^sproutpeople_barley][^mumms_barley_hull]. Pre-sprouting verifies vigor before berries hit soil, flushes fermentation dust, and cuts dense-mat tray residence. Spread single-layer carpets conservatively (**`~1.5 cups` per `11x21"` tray** per Mumm's up to `2-4 cups / 10x20"` only with crisp cool fan air per Sproutpeople) so warm metabolic respiration can vent[^mumms_barley_hull][^sproutpeople_barley].

<a id="barleygrass-density-cool-airflow-fusarium"></a>
**Cool airflow vs *Fusarium cerealis* in dense grain mats:** Kong et al. (2025) tracked the indoor mycobiome across 10 barley cultivars grown at `22 C` and **`85% RH`** (3 d dark + 5 d light), showing seed-borne *Alternaria alternata* and ***Fusarium cerealis*** rapidly multiplied by Day 8 alongside *Arthroderma vanbreuseghemii*, *Candida quercitrusa*, and foul **`3-Octanone`** fungal volatiles—with significant variation across cultivars[^pmc12312696_kong]. Keep ambient air **at or below `21 C` (`70 F`)**, use vented/holed blackout domes (`3-5 d`) instead of airtight lids, bottom-water only cleanly after roots anchor, target `45-55% RH`, and aim steady horizontal fan breeze across canopies[^sproutpeople_barley][^microgreenmanager_root_mold][^johnny_8222]. Discard any tray showing fuzzy kernel-bridging mold or musty odor immediately rather than trimming around rot[^mumms_faqs][^pmc12312696_kong].

<a id="barleygrass-pre-jointing-harvest"></a>
**Pre-jointing window & substrate purity (`7-15 d`):** Rzeski & Rzeska (2026) anchor young barley leaf harvesting strictly to **`7-15 days` post-germination before stem jointing**, when antioxidant flavones (`saponarin` and `lutonarin`, `~2-8 mg/g DW`) and chlorophylls (`~3-8 mg/g DW`) peak cleanly while stems remain crisp and hollow[^pmc13304514_rzeski]. Commercial mats typically finish at `8-10 days` (`~6-8 in` / `15-20 cm`) and are often mixed `4:1 wheatgrass:barleygrass` when juiced to balance barleygrass's earthier taste[^mumms_barley_hull][^sproutpeople_barley]. Always grow barleygrass on clean unfertilized soilless coir or potting mix (`never polluted outdoor soils or heavy N-rich slurries`), because barley seedlings hyper-accumulate trace heavy metals and excess nitrates[^pmc13304514_rzeski].

<a id="barleygrass-celiac-hordein-warning"></a>
**Hordein & celiac safety warning:** Barley endosperm stores **hordein**—a celiac-toxic prolamin—and **barley is NOT one of US FDA's Top 9 declarable food allergens**, meaning blended powders or green drinks sometimes carry hidden barley hazard[^beyondceliac_barley]. Beyond Celiac classifies **barley grass as extremely high risk for celiac disease** unless third-party certified `<20 ppm` gluten-free, since clinging hulls/kernels, low blade cuts, or late stem tissue easily cross-contaminate juice or chopped blades[^beyondceliac_barley][^glutenfreewatchdog_goodgreens][^pmc11547711_gluten].

## Related Documents

- [Barley (mature field grain profile)](../crops/barley.md)
- [Procedure: Establish Culinary Barleygrass](../procedures/establish-barleygrass-culinary.md)
- [Procedure: Harvest & Juice Culinary Barleygrass](../procedures/harvest-barleygrass-culinary.md)
- [Indoor Microgreen Trays System](../systems/indoor-microgreen-trays.md)
- [Microgreen Water & Handling Guide](../guides/microgreen-water-and-handling.md)
- [Culinary Barleygrass Research Sources](../sources/barleygrass-culinary-research.md)

## Footnotes

[^ars_grin_barley]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=317403
[^vce_424_022]: https://www.pubs.ext.vt.edu/424/424-022/424-022.html
[^mumms_barley_hull]: https://sprouting.com/products/barley-hulls-on
[^mumms_barley_hulless]: https://sprouting.com/products/barley-hulless
[^mumms_faqs]: https://sprouting.com/pages/faqs
[^sproutpeople_barley]: https://sproutpeople.org/products/barley-grass
[^pmc12312696_kong]: https://pmc.ncbi.nlm.nih.gov/articles/PMC12312696/
[^pmc13304514_rzeski]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13304514/
[^beyondceliac_barley]: https://www.beyondceliac.org/gluten-free-diet/is-it-gluten-free/barley/
[^glutenfreewatchdog_goodgreens]: https://www.glutenfreewatchdog.org/news/product-alert-good-greens-bars/
[^pmc11547711_gluten]: https://pmc.ncbi.nlm.nih.gov/articles/PMC11547711/
[^johnny_8222]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf
[^microgreenmanager_root_mold]: https://microgreenmanager.com/blog/root-hairs-vs-mold-microgreens
[^purdue_home]: https://extension.purdue.edu/news/county/allen/2022/02/grow-microgreens-at-home.html
