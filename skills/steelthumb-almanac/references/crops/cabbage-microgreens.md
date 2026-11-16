---
type: Crop
title: Cabbage microgreens
description: >-
  Botanical group, slightly denser sow rate, bright blue-enriched lighting for
  anthocyanin purple-crimson stem color, damping-off airflow control, and raw
  food-safety profile for red and purple Brassica oleracea var. capitata
  microgreens.
status: draft
sources:
  - id: grin-bocapitata
    title: 'USDA-ARS GRIN-Global: Brassica oleracea L. var. capitata L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7672
  - id: johnny-cabbage-red
    title: 'Johnny''s Selected Seeds: Red Cabbage Microgreen Seed (2230M)'
    resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/cabbage-red-microgreen-seed-2230M.html
  - id: johnny-prod
    title: 'Johnny''s Selected Seeds: Micro Greens Production Tech Sheet'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
  - id: johnny-trial
    title: 'Johnny''s Selected Seeds: Micro Greens Yield Trial Results Tech Sheet'
    resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
  - id: johnny-trial-disc
    title: 'Johnny''s Selected Seeds: Micro Greens Yield Data Trial Summary and Discussion'
    resource: https://www.johnnyseeds.com/growers-library/vegetables/microgreens/micro-greens-yield-data-trial-summary-discussion.html
  - id: psu-microgreens
    title: 'Penn State Extension: Growing Microgreens'
    resource: https://extension.psu.edu/growing-microgreens
  - id: psu-safety
    title: 'Penn State Extension: Ensuring Food Safety in Microgreens Production'
    resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
  - id: psu-damping
    title: 'Penn State Extension: Damping Off'
    resource: https://extension.psu.edu/damping-off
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
  - id: uf-hs1164
    title: 'UF/IFAS Extension EDIS HS1164: Microgreens - A New Specialty Crop'
    resource: https://journals.flvc.org/edis/en/article/download/123356/124773
  - id: unh-fsma
    title: 'UNH Extension: Sprouts or Microgreens - Where Does Your Farm Fall Under FSMA?'
    resource: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
  - id: fda-psr
    title: 'FDA: FSMA Final Rule on Produce Safety'
    resource: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
  - id: epmc-red-cabbage-foam
    title: 'Red Cabbage Microgreen Bioactive Properties and Anthocyanins (PMC12949662)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12949662/fullTextXML
  - id: epmc-gsl-review
    title: 'Glucosinolates in Red Cabbage Microgreens vs. Mature Heads (PMC11750299)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11750299/fullTextXML
  - id: epmc-microgreens-rev
    title: 'Microgreens Nutritional Density and Microbial Recalls Review (PMC12662059)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12662059/fullTextXML
  - id: epmc-brassica-metab
    title: 'Light Intensity and Blue LED Effects on Brassica Microgreens (PMC12552544)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12552544/fullTextXML
  - id: epmc-kale-led
    title: 'LED Spectral Effects on Brassica oleracea var. capitata Cabbage Seedlings (PMC12694474)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12694474/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: cabbage-microgreens-taxonomy-and-stage-separation
      kind: descriptive
      statement: >-
        Red cabbage microgreens are culinary seedlings of Brassica oleracea var. capitata
        (Red Cabbage Group) harvested strictly above the substrate at expanded glossy
        cotyledons to emerging first true leaf (10–15 days), distinct from unlit whole-eaten
        Subpart M sprouts and months-long heading field cabbage while concentrating over
        twice the total glucosinolates (17.2 vs. 8.3 µmol/g DW) and higher β-carotene
        and anthocyanins (240–300 mg/100 g DW) than mature heads.
      applicability:
        conditions: untreated red/purple cabbage microgreen cultivars grown indoors on clean substrates
      evidence:
        - source_id: grin-bocapitata
          relation: supports
          locator: 'Taxon: Brassica oleracea L. var. capitata L. (Red Cabbage Group)'
        - source_id: unh-fsma
          relation: supports
          locator: Substrate-cut microgreens vs. whole-consumed Subpart M sprouts
        - source_id: fda-psr
          relation: supports
          locator: FSMA Final Rule on Produce Safety covered-produce scope
        - source_id: epmc-gsl-review
          relation: supports
          locator: Huang et al. (2016) 17.2 vs. 8.3 µmol GSL/g DW and 4.8 vs. 0.9 glucoraphanin
        - source_id: epmc-red-cabbage-foam
          relation: supports
          locator: De Freitas (2020) anthocyanins 240–300 mg/100 g DW & compact ~4.8 cm stature
        - source_id: epmc-microgreens-rev
          relation: supports
          locator: Ebert (2022) red cabbage β-carotene 11.5 vs. 0.044 mg/100 g FW mature
    - id: cabbage-microgreens-denser-sow-for-compact-canopy
      kind: recommendation
      statement: >-
        Broadcast untreated red cabbage seed dry without presoaking slightly more densely
        by mass than large-cotyledon or tall open mustards—using ~10.5–15 g per 1020 flat
        for 10–15 day first-true-leaf harvests (yield ~106–241 g/tray) and increasing up
        to ~18–28 g per 1020 flat only for vigorous-airflow cotyledon cuts before lower
        crowns stagnate.
      applicability:
        conditions: standard 1020 flat cultivation of compact red cabbage cultivars
      quantity:
        property: sowing_mass_per_1020_flat
        unit: g
        min: 10.5
        max: 28
        basis: dry untreated seed per 10x20 inch flat matched to true-leaf vs cotyledon stage
      evidence:
        - source_id: johnny-cabbage-red
          relation: supports
          locator: 2230M Red Cabbage mild flavor, purple stems, compact habit (10–15 d)
        - source_id: johnny-trial
          relation: supports
          locator: 10.5 g/1020 tray averaging 8.5 oz (~241 g) at 13.5 d (vs 8 g Garnet Giant mustard)
        - source_id: psu-microgreens
          relation: supports
          locator: 10–15 g/1020 rate (Red Cabbage 106.1 g / 0.23 lb over 2 wk)
        - source_id: usu-microgreens
          relation: qualifies
          locator: Table 1 dense 28 g Brassica protocol for early harvest
        - source_id: johnny-trial-disc
          relation: supports
          locator: Balancing dense sow rates against disease pressure and harvest age
    - id: cabbage-microgreens-bright-light-anthocyanin-color
      kind: recommendation
      statement: >-
        Supply strong photosynthetic light intensity and blue-rich Red+Blue LED spectra
        (12–18 h/d; moving above dim low-light shelves) immediately after uncovering so
        red cabbage hypocotyls and cotyledon margins develop deep anthocyanin purple-crimson
        pigmentation and sturdy biomass instead of stretching pale and washed-out.
      applicability:
        conditions: post-blackout greening and pigment development in red cabbage flats
      evidence:
        - source_id: johnny-prod
          relation: supports
          locator: Insufficient light intensity warning causing legginess and washed-out crop color
        - source_id: epmc-red-cabbage-foam
          relation: supports
          locator: Red and blue LED cultivation sustaining 240–300 mg/100 g DW anthocyanins
        - source_id: epmc-kale-led
          relation: supports
          locator: Red+Blue and Blue LED enhancement of B. oleracea var. capitata leaf traits and glucosinolates
        - source_id: epmc-brassica-metab
          relation: supports
          locator: Jones-Baumgardt et al. (2019) +69% cabbage dry weight from 100→600 µmol/m²/s PPFD
    - id: cabbage-microgreens-damping-off-airflow-control
      kind: recommendation
      statement: >-
        Protect dense red cabbage trays from pre- and post-emergence Pythium, Rhizoctonia,
        and Fusarium damping-off by uncovering blackout domes within 1–2 days of germination,
        keeping post-emergence ambient temperatures at 65–75°F (strictly below 75–77°F),
        running continuous horizontal airflow fans, and bottom-watering exclusively with
        potable generic E. coli-free water.
      applicability:
        conditions: dense-sown red cabbage flats from uncover through harvest
      quantity:
        property: ambient_growing_temperature
        unit: degF
        min: 65
        max: 75
        basis: post-emergence canopy air temperature window to suppress damping-off
      evidence:
        - source_id: johnny-prod
          relation: supports
          locator: 65–75°F optimum, >75°F damping-off risk, horizontal airflow fans, bottom water
        - source_id: psu-damping
          relation: supports
          locator: Overcrowded wet flats above 25°C (77°F) trigger Pythium/Rhizoctonia collapse
        - source_id: lsu-microgreens
          relation: supports
          locator: Root-hair vs ascending mold check, dome timing, and immediate tray discard
        - source_id: uf-hs1164
          relation: supports
          locator: Post-germination subirrigation to keep tender stems dry
        - source_id: psu-safety
          relation: supports
          locator: Clean/sanitized trays, potable water, raw manure exclusion
    - id: cabbage-microgreens-untreated-seed-and-sanitation
      kind: recommendation
      statement: >-
        Use exclusively untreated food-grade or certified organic microgreen seed (never
        fungicide-treated nursery seed despite damping-off susceptibility), shear stems
        cleanly above the substrate without media carryover, and store unwashed under
        refrigeration.
      applicability:
        conditions: seed sourcing, harvest cutting, and raw cold handling
      evidence:
        - source_id: sdsu-microgreens
          relation: supports
          locator: Treated field seed prohibition for edible shoots
        - source_id: psu-microgreens
          relation: supports
          locator: Non-treated/organic seed mandate because hulls persist at harvest
        - source_id: psu-damping
          relation: contradicts
          locator: General nursery ornamentals page recommends fungicide-treated seed—unsafe for raw microgreens
        - source_id: psu-safety
          relation: supports
          locator: Above-substrate cut hygiene and dry unwashed cold-chain holding
        - source_id: umd-microgreens
          relation: qualifies
          locator: Pre-eating cold rinse advice vs dry storage guidance
        - source_id: usu-microgreens
          relation: supports
          locator: Fast un-soaked Brassica flat sanitation and harvest handling
---

# Cabbage microgreens

**Cabbage microgreens**—predominantly **red/purple cabbage** (*Brassica oleracea* var. *capitata* f. *rubra*) grown for ruby-crimson hypocotyls, glossy dark-green cotyledons, and mild peppery-sweet *Brassica* crunch—share botanical lineage with heading [cabbage](../crops/cabbage.md) and sibling cole-crop [broccoli microgreens](../crops/broccoli-microgreens.md) / [kale microgreens](../crops/kale-microgreens.md), yet demand tighter light and damping-off discipline in **10–15 day** indoor flats ([indoor microgreen trays](../systems/indoor-microgreen-trays.md)).

## Quick reference

| Facet | Guidance |
| :--- | :--- |
| **Material** | Red/purple *Brassica oleracea* var. *capitata* (`f. rubra`, e.g., `'Red Cabbage 2230M'`, `'Krishna'`)[^grin-bocapitata][^johnny-cabbage-red][^epmc-red-cabbage-foam]. **Untreated food-grade / organic microgreen seed ONLY**—never fungicide-dressed nursery cabbage seed[^sdsu-microgreens][^psu-microgreens][^psu-damping]. |
| **Site/Soil/pH or Substrate** | Two-step cleaned + sanitized solid and perforated `1020` trays loaded with pasteurized fine soilless mix, coir, or sterile fiber mat hydrated with potable generic *E. coli*-free water; **zero raw manure or uncomposted compost**[^psu-safety][^uf-hs1164]. |
| **Planting/Spacing/Propagules** | **No pre-soak**[^usu-microgreens]. Compact cabbage tolerates slightly denser mass than `8 g` broad-leaved mustards: sow **`10.5–15 g/1020`** (`~10–12 seeds/in²`) for `10–15 d` 1st-true-leaf cuts (`8.5 oz` / `~241 g` Johnny's avg; `106.1 g` PSU), up to **`18–28 g`** only for fast cotyledon trays with strong fans[^johnny-trial][^psu-microgreens][^usu-microgreens][^johnny-trial-disc]. Blackout/weight `2–3 d`[^usu-microgreens]. |
| **Care/Pruning/Training or Sanitation** | Uncover promptly (`<=1–2 d` past germ)[^lsu-microgreens], switch to **exclusive bottom watering**[^uf-hs1164], and place under **bright Red+Blue / high-PPFD light (`12–18 h/d`)** so purple-crimson anthocyanins color strongly instead of stretching pale[^johnny-prod][^epmc-red-cabbage-foam][^epmc-brassica-metab]. Hold **`65–75°F`** (`<77°F`) with continuous horizontal fans[^johnny-prod][^psu-damping]. |
| **Diagnostics/Investigate** | **Washed-out stems & damping-off vs. root hairs**: pale green/straw-colored stretched hypocotyls signal insufficient light intensity[^johnny-prod]; pinched dark mushy collar rot or cobwebby gray hyphae climbing stems (especially above `75–77°F` in damp dense mats) signal *Pythium*/*Rhizoctonia* damping-off/mold—**discard entire tray** rather than confusing with symmetrical surface root hairs[^psu-damping][^lsu-microgreens]. |
| **Harvest & Postharvest/Preparation** | Shear cleanly **`0.5–1.5 cm` above substrate** at bright purple-stemmed expanded cotyledons to 1st emerging true leaf (`10–15 d`, `~4.8 cm` / `2 in` tall) with sanitized shears[^johnny-cabbage-red][^epmc-red-cabbage-foam][^psu-safety]. Keep dry/unwashed in `~4°C` crisper; rinse just before raw use if desired[^psu-safety][^umd-microgreens]. |
| **Safety/Toxins/Lookalikes** | Reject treated nursery cabbage seed (coat residues eat raw)[^sdsu-microgreens][^psu-damping]; separate cut microgreens cleanly from whole-eaten Subpart M sprouts (`FDA`/`UNH`) and guard against harvest-tray cross-contamination linked to fresh-cut recalls[^unh-fsma][^fda-psr][^epmc-microgreens-rev]. |
| **Sources/Gaps** | Anchored by `USDA GRIN`, `Johnny's`, `PSU`, `LSU`, `USU`, `UMD`, `SDSU`, `UF/IFAS`, `FDA`/`UNH`, and 5 `Europe PMC` studies; open gap on exact home-rack PPFD threshold curve (`100` vs. `250` vs. `400 µmol/m²/s`) for anthocyanin stem saturation (see [cabbage microgreens research](../sources/cabbage-microgreens-research.md)). |

## Botanical identity, phytonutrient concentration, and stage separation

<a id="cabbage-microgreens-taxonomy-and-stage-separation"></a>
All red and green heading cabbages sit within *Brassica oleracea* L. var. *capitata* L. (GRIN `id=7672`)[^grin-bocapitata], but microgreen growers favor red/purple `f. rubra` cultivars for ornamental ruby stems and elevated anthocyanins (`240–300 mg/100 g DW` alongside `406–628 mg/100 g DW` ascorbic acid and `396–407 mg/100 g DW` quercetin per `De Freitas 2020`, `PMC12949662`)[^epmc-red-cabbage-foam]. Compared to mature red cabbage heads from the garden ([cabbage](../crops/cabbage.md)), microgreen-stage shoots pack over twice the total glucosinolates (`17.2 vs. 8.3 µmol/g DW` and `4.8 vs. 0.9 µmol/g DW` glucoraphanin per `Huang et al. 2016`, `PMC11750299`)[^epmc-gsl-review] and dramatically higher β-carotene (`11.5 vs. 0.044 mg/100 g FW` per `Ebert 2022`, `PMC12662059`)[^epmc-microgreens-rev], while staying outside **FSMA Subpart M sprouts** because shoots are cut cleanly above the root substrate.[^unh-fsma][^fda-psr]

## Slightly denser sow rate suited to compact habit

<a id="cabbage-microgreens-denser-sow-for-compact-canopy"></a>
Unlike wide, sprawling `'Garnet Giant'` mustard (`8 g/1020` flat) or tall `'Red Russian'` kale (`10 g/1020`), compact red cabbage seedlings (`~4.8 ± 0.9 cm` hypocotyl+cotyledon height in `PMC12949662`) tolerate modestly tighter horizontal packing without early flopping.[^epmc-red-cabbage-foam][^johnny-cabbage-red] Dry-sow untreated seed without presoaking[^usu-microgreens] at **`10.5–15 g` per `1020` flat** (`10.5 g` yielding `8.5 oz` / `~241 g` at `13.5 d` in Johnny's trial; `10–15 g` yielding `106.1 g / 0.23 lb` in Penn State's greenhouse)[^johnny-trial][^psu-microgreens], pushing toward **`18–28 g`** only when harvesting dense cotyledons early under vigorous fan exchange (`johnny-trial-disc`, `USU Table 1`).[^johnny-trial-disc][^usu-microgreens] See [Establish cabbage microgreens](../procedures/establish-cabbage-microgreens.md) for weighted germination steps.

## Bright blue-enriched light for purple-crimson color

<a id="cabbage-microgreens-bright-light-anthocyanin-color"></a>
Dim windowsills produce pale green, elongated stems rather than vibrant crimson-purple red cabbage microgreens: Johnny's Production Tech Sheet flags low light intensity directly as a cause of **washed-out color and weak legginess**.[^johnny-prod] Peer-reviewed LED trials corroborate this: Red+Blue light sustains high anthocyanin levels (`240–300 mg/100 g DW` in `PMC12949662`)[^epmc-red-cabbage-foam] and improves *B. oleracea* var. *capitata* leaf count and chlorophyll index—with blue light elevating cabbage glucoraphanin and gluconasturtiin (`PMC12694474`)[^epmc-kale-led]—while raising PPFD (`100→600 µmol/m²/s`) lifted cabbage microgreen dry weight by **`+69%`** (`Jones-Baumgardt et al. 2019`, `PMC12552544`).[^epmc-brassica-metab]

## Damping-off airflow control, raw seed hygiene, and harvest

<a id="cabbage-microgreens-damping-off-airflow-control"></a>
Because tighter red cabbage carpets hold boundary moisture longer than sparse trays, they are unforgiving of warm stagnant air: Penn State plant pathology links *Pythium*, *Rhizoctonia*, and *Fusarium* damping-off directly to **overcrowded wet flats above `25°C` (`77°F`)**, matching Johnny's **`>75°F` disease warning**.[^psu-damping][^johnny-prod] Hold `65–75°F`, remove blackout covers promptly (`<=1–2 d` post-germ),[^lsu-microgreens] run continuous horizontal airflow fans,[^johnny-prod] water strictly from the bottom tray with potable water,[^uf-hs1164][^psu-safety] and verify white surface root hairs against stem-climbing fungal mold (discarding any infected flat).[^lsu-microgreens]

<a id="cabbage-microgreens-untreated-seed-and-sanitation"></a>
Critically, **do not apply PSU's mature-transplant fungicide seed recommendation (`psu-damping`) to microgreens**—edible shoot extensions (`SDSU`, `PSU Microgreens`) require untreated/organic seed because seed hulls remain on young cotyledons consumed raw.[^psu-damping][^sdsu-microgreens][^psu-microgreens] Follow [Harvest cabbage microgreens](../procedures/harvest-cabbage-microgreens.md) and [microgreen water and handling](../guides/microgreen-water-and-handling.md) for dry-canopy cutting and `~4°C` cold holding.[^psu-safety][^umd-microgreens]

[^grin-bocapitata]: USDA-ARS GRIN-Global taxon record for *Brassica oleracea* L. var. *capitata* L.: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7672
[^johnny-cabbage-red]: Johnny's Selected Seeds, *Red Cabbage Microgreen Seed (2230M)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/cabbage-red-microgreen-seed-2230M.html
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production Tech Sheet* (light intensity/washed-out color, >75°F damping-off, horizontal fan): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-trial]: Johnny's Selected Seeds, *Micro Greens Yield Trial Results Tech Sheet* (Red Cabbage 10.5 g/1020, 8.5 oz, 13.5 d): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
[^johnny-trial-disc]: Johnny's Selected Seeds, *Micro Greens Yield Data Trial Summary and Discussion*: https://www.johnnyseeds.com/growers-library/vegetables/microgreens/micro-greens-yield-data-trial-summary-discussion.html
[^psu-microgreens]: Penn State Extension, *Growing Microgreens* (Red Cabbage 106.1 g / 0.23 lb per 1020 flat; non-treated seed): https://extension.psu.edu/growing-microgreens
[^psu-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^psu-damping]: Penn State Extension, *Damping Off* (>25°C / 77°F + moist crowding conditions; contrast with nursery fungicide note): https://extension.psu.edu/damping-off
[^sdsu-microgreens]: SDSU Extension, *Growing Microgreens at Home*: https://extension.sdstate.edu/growing-microgreens-home
[^umd-microgreens]: UMD Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^usu-microgreens]: USU Extension, *Grow Your Own Microgreens*: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
[^lsu-microgreens]: LSU AgCenter, *Microgreens Root Hairs vs. Mold*: https://www.lsuagcenter.com/articles/page1625257098667
[^uf-hs1164]: UF/IFAS Extension EDIS HS1164, *Microgreens: A New Specialty Crop*: https://journals.flvc.org/edis/en/article/download/123356/124773
[^unh-fsma]: UNH Extension, *Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA?*: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
[^fda-psr]: FDA, *FSMA Final Rule on Produce Safety*: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
[^epmc-red-cabbage-foam]: Red cabbage microgreen bioactive characterization (`PMC12949662`): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12949662/fullTextXML
[^epmc-gsl-review]: Glucosinolates in red cabbage microgreens vs. mature heads (`PMC11750299`): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11750299/fullTextXML
[^epmc-microgreens-rev]: Microgreens nutrition & microbial food safety review (`PMC12662059`): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12662059/fullTextXML
[^epmc-brassica-metab]: Light intensity & blue light mineral effects in Brassica microgreens (`PMC12552544`): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12552544/fullTextXML
[^epmc-kale-led]: LED Red, Blue, and Red+Blue effects on *B. oleracea* var. *capitata* (`PMC12694474`): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12694474/fullTextXML
