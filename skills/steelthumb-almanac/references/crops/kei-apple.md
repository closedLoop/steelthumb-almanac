---
type: Crop
title: Kei Apple (Dovyalis caffra)
description: 'Dioecious, fiercely spined Southern African evergreen shrub or small tree grown for coastal salt-wind barriers and aromatic golden-yellow high-acid, high-pectin fruits.'
status: draft
sources:
- id: sanbi_ka
  title: 'Dovyalis caffra (PlantZAfrica - SANBI)'
  resource: 'https://pza.sanbi.org/dovyalis-caffra'
- id: grin_ka
  title: 'Dovyalis caffra / Dovyalis afra - USDA-ARS GRIN-Global Taxonomy'
  resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=14616'
- id: icraf_ka
  title: 'Dovyalis caffra - World Agroforestry (ICRAF) Agroforestree Database 4.0'
  resource: 'https://apps.worldagroforestry.org/treedb/AFTPDFS/Dovyalis_caffra.PDF'
- id: cas1947_ka
  title: 'The Kei Apple - Dr. C. A. Schroeder (CAS Yearbook 1947)'
  resource: 'http://www.avocadosource.com/CAS_Yearbooks/CAS_32_1947/CAS_1947_PG_071-073.pdf'
- id: rfc_ka
  title: 'Dovyalis caffra (Kei Apple) - Rare Fruit Club of Western Australia'
  resource: 'https://rarefruitclub.au/wp/fruit-trees/dovyalis-caffra/'
- id: growables_ka
  title: 'Kei Apple Information Compendium (Growables / Morton)'
  resource: 'https://www.growables.org/information/TropicalFruit/KeiApple.htm'
- id: smgrowers_ka
  title: 'Dovyalis caffra Horticultural Profile - San Marcos Growers'
  resource: 'https://www.smgrowers.com/products/plants/plantdisplay.asp?plant_id=1695'
- id: nsw_ka
  title: 'Kei apple (Dovyalis afra) Biosecurity Profile - NSW WeedWise'
  resource: 'https://weeds.dpi.nsw.gov.au/Weed/KeiApple'
- id: pmc_ka_prox
  title: 'Proximate Analyses and Amino Acid Composition of Selected Wild Indigenous Fruits of Southern Africa (PMC8068051)'
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8068051/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  taxon: Dovyalis caffra (accepted Dovyalis afra)
  crop_category: fruit-and-nut
  claims:
  - id: kei-apple-dioecious-ratio
    kind: recommendation
    statement: 'Plant at least one male pollenizer (5-10-flower male clusters) windward for every 20-30 female Dovyalis caffra shrubs, or graft a male scion onto a female canopy, and propagate known female selections vegetatively to bypass the 3-5 year seedling sex wait and rare unpredictable parthenocarpy.'
    applicability:
      conditions: 'Fruit production orchards and barrier hedges outside self-fertile clonal trials'
    quantity:
      property: females_per_male_plant
      unit: ratio
      min: 20
      max: 30
    evidence:
    - source_id: cas1947_ka
      relation: supports
      locator: 'Pollination ratio (1 male per 20-30 females; 4-5 yr seedling sex delay)'
    - source_id: sanbi_ka
      relation: supports
      locator: 'Dioecious flower counts (male 5-10 clusters vs female 1-3)'
    - source_id: growables_ka
      relation: supports
      locator: 'Windward male placement and male scion grafting'
    - source_id: rfc_ka
      relation: qualifies
      locator: 'Rare isolated female fruiting as inconsistent exception'
  - id: kei-apple-soil-salt-cold
    kind: descriptive
    statement: 'Established Dovyalis caffra shrubs withstand coastal salt spray, arid drought, well-drained sandy to loamy clay soils from pH 5.5 to 8.5, and freezes down to 18-20 F (-7 to -8 C), though young plants need frost protection for the first two winters and fail in prolonged waterlogging.'
    applicability:
      conditions: 'Mediterranean, warm-temperate, and frost-mild subtropical sites'
    quantity:
      property: soil_ph_range
      unit: pH
      min: 5.5
      max: 8.5
    evidence:
    - source_id: rfc_ka
      relation: supports
      locator: 'Soil pH 5.5-8.5 and drought tolerance'
    - source_id: icraf_ka
      relation: supports
      locator: 'Sea breeze/salt spray tolerance and 2-year young frost protection'
    - source_id: cas1947_ka
      relation: supports
      locator: 'Mature survival to 20 F'
    - source_id: smgrowers_ka
      relation: supports
      locator: '18 F freeze survival in Santa Barbara'
    - source_id: nsw_ka
      relation: supports
      locator: 'Well-drained soil requirement and intolerance of waterlogging'
  - id: kei-apple-spine-allelopathy-biosecurity
    kind: recommendation
    statement: 'Protect handlers from stiff 40-70 mm stem spines by skirting lower canopies 1 m high, avoid underplanting sensitive companion crops because root exudates and soaked fruit are allelopathic, and check local biosecurity lists since bird-dispersed seeds can form invasive thorny thickets.'
    applicability:
      conditions: 'Canopy maintenance, understory planning, and non-native site selection'
    quantity:
      property: lower_canopy_skirt_height
      unit: m
      value: 1
    evidence:
    - source_id: icraf_ka
      relation: supports
      locator: '40-70 mm spines and fermented fruit herbicidal activity'
    - source_id: rfc_ka
      relation: supports
      locator: '1 m lower skirting and root allelopathy'
    - source_id: growables_ka
      relation: supports
      locator: '1 m skirt height for harvest access'
    - source_id: nsw_ka
      relation: supports
      locator: 'Dense thicket spine hazard, bird dispersal, NSW biosecurity duty'
---
# Kei Apple (*Dovyalis caffra*)

**Botanical & Nomenclature Note:** Historically cataloged worldwide as *Dovyalis caffra* (Hook. f. & Harv.) Warb. (Salicaceae, formerly Flacourtiaceae), USDA-ARS GRIN-Global and SANBI now treat *Dovyalis caffra* as an orthographic variant / synonym of ***Dovyalis afra*** due to the offensive origin of the older epithet.[^grin_ka][^sanbi_ka] Native from South Africa's Kei River north to Zimbabwe, Kenya, and Malawi, this evergreen 3–5 m (occasionally 6–8 m) armed shrub serves equally as a salt-hardy living barrier fence and an aromatic preserve fruit crop.[^sanbi_ka][^icraf_ka]

## Seed-Packet Quick Reference

| Aspect | Summary Guidance | Reference |
| --- | --- | --- |
| **Material** | Evergreen dioecious thorny shrub/small tree (`3–8 m`, `Salicaceae`). Known female clones (e.g., `'Arcadian zulufruit'`) or hormone-rooted cuttings bear in `2–3 yr` vs. `3–5 yr` unknown-sex seedlings; 1 male serves `20–30` females windward. | [`#kei-apple-dioecious-ratio`](#kei-apple-dioecious-ratio), [Establish Kei Apple](../procedures/establish-kei-apple.md) |
| **Site, Soil & pH** | Full sun to light shade; deep well-drained sandy to loamy clay **pH `5.5–8.5`**; **salt-spray and drought tolerant**; avoids prolonged waterlogging. Mature shrubs tolerate **`18–20 °F` (`-7` to `-8 °C`)** freezes; shield young plants first 2 winters. | [`#kei-apple-soil-salt-cold`](#kei-apple-soil-salt-cold) |
| **Planting & Spacing** | Defensive/coastal clipped hedge: **`3–5 ft` (`1–1.5 m`)** apart. Orchard fruit access: **`12–15 ft` (`3.5–4.5 m`)** apart with windward males (~`1:20–30` ratio) or grafted male scion. | [Establish Kei Apple](../procedures/establish-kei-apple.md) |
| **Care, Training & Companions** | Skirt lower trunk **`1 m`** off ground and thin interior wood for spine-safe entry; trim hedges regularly. **Do not underplant companions** beneath root zone due to allelopathic inhibition. | [`#kei-apple-spine-allelopathy-biosecurity`](#kei-apple-spine-allelopathy-biosecurity), [Establish Kei Apple](../procedures/establish-kei-apple.md) |
| **Diagnostics & Investigate** | **Zero fruit at year 4–5 despite healthy bloom?** Check flower clusters: `5–10` small pollen-only blooms = male plant; `1–3` blooms with swelling ovary = unpollinated female. **Premature fruit drop / tunnels?** Check fruit fly larvae or *Phalanta phalanta* caterpillars. | [Harvest Kei Apple](../procedures/harvest-kei-apple.md) |
| **Harvest & Utilization** | Fruit matures ~4 mo post-bloom (`25–60 mm`, velvety golden-yellow, `5–15` flat seeds). Pick bright-yellow green-tinged to ripen `~2 wk` indoors, or harvest full gold into thick gloves. High vitamin C (~2× orange), tart apricot-scented pulp (`14.2%` carbs, `0.003%` fat dry/analytical basis in comparative screen) rich in natural pectin for jams, jellies, pickles (green), and dairy toppings. | [Harvest Kei Apple](../procedures/harvest-kei-apple.md) |
| **Safety & Biosecurity** | **Fierce `40–70 mm` (`1.5–2.5 in`) needle spines** require heavy leather gloves and eye caution during pruning/picking. Birds spread thousands of seeds; regulated environmental weed in parts of Australia (e.g., NSW Greater Sydney, North Coast, South East). | [`#kei-apple-spine-allelopathy-biosecurity`](#kei-apple-spine-allelopathy-biosecurity) |
| **Sources & Gaps** | 9 verified institutional/peer-reviewed sources (`SANBI`, `GRIN-Global`, `ICRAF`, `CAS 1947`, `Rare Fruit Club WA`, `NSW WeedWise`, `PMC8068051`). Gaps: replicated `°Brix`/parthenocarpy stability trials across named cultivars and exact frost thresholds (`-7 °C` vs. `-4 °C`) for green tender flushes. | [Kei Apple Research](../sources/kei-apple-research.md) |

## Core Botanical & Management Evidence

- <a id="kei-apple-dioecious-ratio"></a>**Dioecious pairing & juvenility shortcut:** Male plants produce clusters of 5–10 creamy-green `3 mm` flowers while female trees bear 1–3 stalked flowers; insects and birds (and potentially wind on petal-less blooms) transfer pollen across plants.[^sanbi_ka][^rfc_ka] One vigorous male tree placed windward supplies ample pollen for **20–30 females**, or growers graft a single male scion high onto an isolated female.[^cas1947_ka][^growables_ka] Seedling lots often skew male and take **3–5 years** to disclose sex, whereas cuttings or layered female selections fruit in **2–3 years**; rare isolated females occasionally set fruit parthenocarpically, but orchard yields depend on cross-pollination.[^cas1947_ka][^icraf_ka][^rfc_ka]
- <a id="kei-apple-soil-salt-cold"></a>**Arid, coastal & freeze boundaries:** *Dovyalis caffra* tolerates sea spray, limestone or neutral sands (**pH `5.5–8.5`**), and sustained drought once roots anchor deeply, failing primarily where heavy clay remains waterlogged.[^icraf_ka][^rfc_ka][^nsw_ka] California and Florida observations record mature survival down to **`18–20 °F` (`-7` to `-8 °C`)**, though seedlings require frost protection during their first **2 years**.[^cas1947_ka][^smgrowers_ka][^growables_ka][^icraf_ka]
- <a id="kei-apple-spine-allelopathy-biosecurity"></a>**Thorns, allelopathy & escape prevention:** Young shoots carry razor-stiff **`40–70 mm` spines** capable of deep puncture wounds; clearing lower limbs **`1 m`** off the soil keeps weeding and picking safer.[^icraf_ka][^growables_ka][^nsw_ka] Both living roots and soaked fermented fruit leach **allelopathic compounds** that inhibit surrounding weeds and intercrops, while bird-eaten berries disperse thousands of viable seeds capable of forming impenetrable wild thickets outside managed sites.[^rfc_ka][^icraf_ka][^nsw_ka] Comparative proximate screening shows negligible fruit fat (`0.003 g/100 g`) and high natural acidity alongside substantial carbohydrates (`14.20 g/100 g`).[^pmc_ka_prox]

## Linked Procedures & Research

- [Establish Kei Apple](../procedures/establish-kei-apple.md) — seed pulp washing vs. hormone cuttings, windward male layout, orchard vs. barrier hedge spacing, and understory allelopathy clearance.
- [Harvest & Process Kei Apple](../procedures/harvest-kei-apple.md) — spine-safe skirting/picking windows, green-tinged indoor after-ripening, sex-diagnostic flower checks, fruit-fly control, and high-pectin jelly/pickle preparation.
- [Kei Apple Research Ledger](../sources/kei-apple-research.md) — inspected sources, parthenocarpy and pollination notes, and remaining horticultural research gaps.

[^sanbi_ka]: SANBI PlantZAfrica, *Dovyalis caffra* (`https://pza.sanbi.org/dovyalis-caffra`).
[^grin_ka]: USDA-ARS GRIN-Global Taxonomy, *Dovyalis afra* / *Dovyalis caffra* Taxon `#14616` (`https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=14616`).
[^icraf_ka]: World Agroforestry (ICRAF) Agroforestree Database 4.0, *Dovyalis caffra* (`https://apps.worldagroforestry.org/treedb/AFTPDFS/Dovyalis_caffra.PDF`).
[^cas1947_ka]: C. A. Schroeder, *The Kei Apple*, California Avocado Society 1947 Yearbook, pp. 71–73 (`http://www.avocadosource.com/CAS_Yearbooks/CAS_32_1947/CAS_1947_PG_071-073.pdf`).
[^rfc_ka]: Rare Fruit Club of Western Australia, *Dovyalis caffra* (`https://rarefruitclub.au/wp/fruit-trees/dovyalis-caffra/`).
[^growables_ka]: Growables (compiling Morton *Fruits of Warm Climates* and Fairchild sources), *Kei Apple* (`https://www.growables.org/information/TropicalFruit/KeiApple.htm`).
[^smgrowers_ka]: San Marcos Growers, *Dovyalis caffra* (`https://www.smgrowers.com/products/plants/plantdisplay.asp?plant_id=1695`).
[^nsw_ka]: NSW Department of Primary Industries WeedWise, *Kei apple (Dovyalis afra)* (`https://weeds.dpi.nsw.gov.au/Weed/KeiApple`).
[^pmc_ka_prox]: N. P. Sibiya, E. Kayitesi, and A. N. Moteetee, *Proximate Analyses and Amino Acid Composition of Selected Wild Indigenous Fruits of Southern Africa*, Foods 10(4) / `PMC8068051` (2021) (`https://pmc.ncbi.nlm.nih.gov/articles/PMC8068051/`).
