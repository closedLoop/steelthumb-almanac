---
type: Procedure
title: 'Establish Baobab from Dormant Seed to Field Sapling'
description: 'Safe physical and hot-water seed scarification, lethal thermal thresholds, seedling shade acclimatization, and frost/drainage site establishment for baobab (Adansonia digitata).'
status: draft
sources:
  - id: icraf_baobab
    title: 'ICRAF Agroforestree Database 4.0: Adansonia digitata'
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Adansonia_digitata.PDF
  - id: sanbi_baobab
    title: 'SANBI PlantZAfrica: Adansonia digitata'
    resource: https://pza.sanbi.org/adansonia-digitata
  - id: pfaf_baobab
    title: 'Plants For A Future: Adansonia digitata'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Adansonia+digitata
  - id: scarify_2020
    title: 'Seed dormancy breaking in Adansonia digitata across 31 experimental setups'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7297922/
  - id: pretreat_2025
    title: 'Germination response and seedling growth performance of Adansonia digitata seeds under innocuous pre-treatments'
    resource: https://www.researchsquare.com/article/rs-5610988/v1
  - id: saw_hilum_jarts
    title: 'Effect of mechanical seed scarification methods on germination and emergence dynamics of baobab'
    resource: https://jarts.info/index.php/jarts/article/view/4509
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/baobab.md
  claims:
    - id: baobab-proc-scarify-safely
      kind: recommendation
      statement: 'Never sow untreated baobab seed (~1% germination); break the 700 um testa using manual nicking (74% emergence), a small saw cut on the hilum side (61.7% emergence, 63.6% intact cotyledons), 70 °C hot water for 40 min (62%), or 5 min dry oven heat at 100 °C (78%).'
      applicability:
        conditions: 'Nursery seed pretreatment avoiding acid burns and embryo overheating'
      quantity:
        property: germination rate (5 min 100 °C dry oven or manual nicking)
        unit: '%'
        min: 74
        max: 78
      evidence:
        - source_id: scarify_2020
          relation: supports
          locator: 'Tables 1 & 3 (nicking 74%, 70 C water 40 min 62%, 5 min 100 C oven 78%, 40 min 75 C wet sand 72%)'
        - source_id: saw_hilum_jarts
          relation: supports
          locator: 'Abstract (hilum-side saw scarification 61.7% emergence, 63.6% undamaged cotyledons)'
        - source_id: pretreat_2025
          relation: qualifies
          locator: 'Section 3.1.1 preprint (24 h cold soak + scarify + 1 h hot water reached 100% in 3 wk)'
    - id: baobab-proc-heat-kill-limit
      kind: recommendation
      statement: 'Avoid prolonged boiling or ≥100 °C soaking/baking for 40 minutes, which kills 100% of baobab embryos (0% germination at 100 °C or 125 °C for 40 min).'
      applicability:
        conditions: 'Hot-water or dry-heat dormancy breaking'
      quantity:
        property: lethal prolonged heat duration at >=100 °C
        unit: min
        value: 40
      evidence:
        - source_id: scarify_2020
          relation: supports
          locator: 'Table 3 (100 C 40 min dry or wet sand = 0% vs 5 min 100 C = 78%)'
    - id: baobab-proc-shade-acclimatize
      kind: recommendation
      statement: 'Shade emerging baobab seedlings completely for 8 days after emergence, step to half-shade for 4–7 days, then move to full sun and grow 3–4 months to 40–50 cm tall before field transplanting.'
      applicability:
        conditions: 'Container nursery to field planting transition'
      quantity:
        property: target sapling height at field transplant
        unit: cm
        min: 40
        max: 50
      evidence:
        - source_id: pfaf_baobab
          relation: supports
          locator: 'Plant Propagation (8 d shade -> 4-7 d half shade -> full sun; 3-4 mo / 40-50 cm transplant)'
    - id: baobab-proc-site-anchorage
      kind: recommendation
      statement: 'Plant saplings in strictly frost-free (<=1 frost day/yr), non-waterlogged sandy topsoil over loamy subsoil with groundwater access, avoiding deep loose sand where trunks fail to anchor and keeping well clear of cocoa groves because baobab hosts cocoa mealybug vectors and Distantiella capsids.'
      applicability:
        conditions: 'Permanent field siting and agroforestry companion design'
      evidence:
        - source_id: icraf_baobab
          relation: supports
          locator: 'Ecology, Biophysical Limits & Pests p.3-4 (deep sand avoidance, waterlogging/frost sensitivity, cocoa pest host)'
        - source_id: sanbi_baobab
          relation: supports
          locator: 'Grow & Distribution (frost-free requirement, Neutral pH report)'
---

# Establish Baobab from Dormant Seed to Field Sapling

This procedure applies to [Baobab (*Adansonia digitata*)](../crops/baobab.md) grown from orthodox dried seeds (2,000–3,000 seeds/kg, stored hermetically at 3 °C and 8–11% moisture or ambiently for 4+ years).[^icraf_baobab][^pfaf_baobab]

## 1. Break Physical Seed-Coat Dormancy Safely

Untreated baobab seeds have a tough ~700 µm testa that limits untreated emergence to ~1% (and only 2.7% even after elephant digestive passage).[^scarify_2020] Select a non-acid scarification method matched to batch scale:

1. <a id="baobab-proc-scarify-safely"></a>**Preferred physical or thermal pretreatments**:
   - **Controlled hot-water bath (bulk nursery)**: Submerge clean dried seeds in insulated water held at **70 °C for 40 min** (62% emergence) or bury in wet sand heated to **75 °C for 40 min** (72% emergence).[^scarify_2020]
   - **Flash dry heat (5 min only)**: Expose dry seeds in an oven at **100 °C for strictly 5 minutes** (78% emergence).[^scarify_2020]
   - **Mechanical nicking or hilum-side sawing (high uniformity)**: Nick the coat manually (74% emergence)[^scarify_2020] or score cleanly with a fine saw on the **hilum side** (61.7% emergence, preserving 63.6% undamaged cotyledons versus worse cotyledon injury on other faces).[^saw_hilum_jarts]
   - **Combined multi-step option (preprint benchmark)**: Unrefereed 2025 preprint trials reached 100% 3-week germination by soaking in ambient tap water, nicking, and soaking 1 h in hot water (`Tr7`) until seed coats swell dark brown.[^pretreat_2025]
2. <a id="baobab-proc-heat-kill-limit"></a>**Never hold seeds near boiling for extended periods**: Holding baobab seeds at **100 °C or 125 °C for 40 minutes kills 100% of embryos (0% germination)** in both dry air and wet sand.[^scarify_2020]

## 2. Germinate, Step Down Shade, and Harden Off

1. Sow scarified seeds directly into deep, free-draining nursery containers or prepared beds around 21 °C; expect emergence across 6–40 days (up to 1–3 months in cool spots).[^pfaf_baobab]
2. <a id="baobab-proc-shade-acclimatize"></a>**Three-stage light transition**: Keep emerging seedlings shaded for **8 days**, move to **half-shade for 4–7 days**, then expose to **full sun** once first true digitate leaves harden.[^pfaf_baobab]
3. Grow saplings in nursery beds or deep root-trainers for **3–4 months until reaching 40–50 cm height** before transplanting out.[^pfaf_baobab]

## 3. Select Permanent Soil Profile and Protect Field Trees

1. <a id="baobab-proc-site-anchorage"></a>**Site on firm subsoil, never waterlogged clay or bottomless dune sand**: Choose full-sun, frost-free ground (<=1 light frost day/year) with sandy topsoil overlying cohesive loam subsoil and deeper groundwater access. Avoid deep unanchored sand (trees topple/struggle for moisture) and seasonal waterlogging. Test local pH: ICRAF documents acidic preference (`pH < 6.5`), whereas SANBI records neutral tolerance.[^icraf_baobab][^sanbi_baobab]
2. **Respect agroforestry pest and elephant boundaries**: Do **not** interplant baobab alongside *Theobroma cacao* plantations in West Africa because baobab harbors cocoa virus-vectoring mealybugs (*Pseudococcidae*) and *Distantiella theobroma* capsids.[^icraf_baobab] Fence young pachycaul trunks securely where wild elephants or browsing livestock occur, because elephants gouge stored water from baobab boles.[^icraf_baobab]

[^icraf_baobab]: ICRAF Agroforestree Database 4.0 (*Adansonia digitata*): 8–11% mc orthodox seed, subsoil anchorage, waterlogging/frost sensitivity, cocoa pest vector host, elephant damage.
[^sanbi_baobab]: SANBI PlantZAfrica (*Adansonia digitata*): frost-free site requirement and Neutral soil pH listing.
[^pfaf_baobab]: PFAF *Adansonia digitata*: 21 °C germination timing, 8-day shade + 4–7-day half-shade acclimatization, 40–50 cm transplant stage.
[^scarify_2020]: PMC7297922 (2020): quantitative germination rates across 31 physical, acid, digestive, and heat-shock setups including lethal 40 min >=100 °C threshold.
[^pretreat_2025]: Research Square preprint (rs-5610988/v1): sequential tap-water soak + scarification + hot water (`Tr7`, 100%).
[^saw_hilum_jarts]: JARTS 4509 abstract: hilum-side saw scarification for emergence and minimal cotyledon injury.
