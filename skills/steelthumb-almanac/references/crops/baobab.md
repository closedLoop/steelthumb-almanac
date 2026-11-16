---
type: Crop
title: 'Baobab (Adansonia digitata)'
description: 'Crop profile for Adansonia digitata (Malvaceae), a long-lived African pachycaul savanna tree grown on deep frost-free alluvial-loam subsoils for vitamin-C-rich dry fruit pulp and mineral-dense edible leaves.'
status: draft
sources:
  - id: grin_baobab
    title: 'USDA GRIN Taxonomy: Adansonia digitata L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=1433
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
  - id: baobab_phl_2023
    title: 'Determinants of postharvest losses along the baobab value chain in Malawi'
    resource: https://www.frontiersin.org/journals/sustainable-food-systems/articles/10.3389/fsufs.2023.1119107/full
  - id: leaf_minerals_sudan
    title: 'Macro and trace element profiles of Adansonia digitata leaves across habitats in Sudan'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11202836/
  - id: leaf_intervention_2024
    title: 'Evaluation of the nutritional impact of baobab leaves (Adansonia digitata L.) as a dietary intervention'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11677163/
  - id: cpfa_oil_2021
    title: 'Physicochemical properties, fatty acid composition, and heating reduction of cyclopropenoid fatty acids in baobab crude seed oil'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7822711/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: baobab-climate-envelope
      kind: descriptive
      statement: 'Adansonia digitata occupies arid to semi-arid savanna belts from 0–1500 m elevation with 250–1000 mm optimal annual rainfall (extremes 100–1500 mm), 4–10 dry months, 20–30 °C mean annual temperature, and extreme frost and waterlogging sensitivity (tolerating at most one frost day per year).'
      applicability:
        conditions: 'Sub-Saharan lowlands and warm frost-free subtropics'
      quantity:
        property: preferred annual rainfall
        unit: mm
        min: 250
        max: 1000
      evidence:
        - source_id: icraf_baobab
          relation: supports
          locator: 'Ecology & Biophysical Limits p.3 (0-1500 m, 250-1000 mm, <=1 frost day/yr, waterlogging sensitivity)'
        - source_id: pfaf_baobab
          relation: supports
          locator: 'Cultivation details (MAT 20-30 C, full sun)'
        - source_id: sanbi_baobab
          relation: supports
          locator: 'Grow & Distribution (frost-free requirement)'
    - id: baobab-soil-ph-conflict
      kind: descriptive
      statement: 'Established trees prefer well-drained sandy topsoils overlying loamy subsoils with accessible groundwater (avoiding deep loose sand lacking anchorage), while reported soil pH preferences conflict between acidic (pH < 6.5) in ICRAF and neutral reaction in SANBI PlantZAfrica.'
      applicability:
        conditions: 'Permanent field planting sites; soil pH requires local site match'
      evidence:
        - source_id: icraf_baobab
          relation: supports
          locator: 'Ecology & Biophysical Limits p.3 (sandy topsoils over loamy substrates, high watertable, pH < 6.5)'
        - source_id: sanbi_baobab
          relation: contradicts
          locator: 'Cultivation summary (Neutral soil pH preference)'
    - id: baobab-seed-dormancy-scarify
      kind: recommendation
      statement: 'Thick-testa baobab seeds exhibit deep physical dormancy (1% untreated germination; 2.7% after elephant gut passage) and require controlled scarification or heat—such as 70 °C hot water for 40 min (62%), wet sand at 75 °C for 40 min (72%), 5 min dry oven at 100 °C (78%), or manual nicking (74%)—while prolonged exposure at 100–125 °C for 40 min kills all embryos (0%).'
      applicability:
        conditions: 'Nursery seedling production from orthodox dried seed'
      quantity:
        property: germination rate (manual nicking or 70 °C hot water)
        unit: '%'
        min: 62
        max: 74
      evidence:
        - source_id: scarify_2020
          relation: supports
          locator: 'Tables 1-3 (untreated 1%, elephant 2.7%, nicking 74%, 70 C water 40 min 62%, 100 C 5 min 78%, 100 C 40 min 0%)'
        - source_id: saw_hilum_jarts
          relation: supports
          locator: 'Abstract (hilum-side saw scarification 61.7% emergence, 63.6% undamaged cotyledons)'
        - source_id: pretreat_2025
          relation: qualifies
          locator: 'Section 3.1.1 preprint (sequential cold soak + scarification + hot water reached 100% in 3 wk)'
    - id: baobab-dual-leaf-minerals
      kind: descriptive
      statement: 'Harvested young baobab leaves provide exceptional mineral density—reaching up to 2903 mg/100 g calcium in wetland sites and 17.17 mg/100 g iron in Kordofan samples—though heavy repeated pollarding to stimulate leaf flush can halt fruiting for at least two years.'
      applicability:
        conditions: 'Dual-purpose culinary vegetable leaves versus fruit pod orchard management'
      quantity:
        property: dry leaf calcium concentration (Sudan wetland sample)
        unit: mg/100 g
        basis: dry matter
        value: 2903
      evidence:
        - source_id: leaf_minerals_sudan
          relation: supports
          locator: 'Section 3.1-3.2 (Kordofan Fe 17.17 +/- 2.76 mg/100 g; habitat max Ca 2903 +/- 187 mg/100 g)'
        - source_id: leaf_intervention_2024
          relation: qualifies
          locator: 'Abstract & Recommendation (dietary intervention grams/day; notes phytate/oxalate bioavailability caveat)'
        - source_id: icraf_baobab
          relation: supports
          locator: 'Tree Management & Pests p.4 (pollarding promotes leaves but stopped fruiting >= 2 yr in Sudan)'
    - id: baobab-dry-pod-harvest
      kind: descriptive
      statement: 'Nocturnally bat- and bushbaby-pollinated flowers (October–December in southern Africa) mature large (>120 mm) velvety indehiscent woody capsules whose tart, ascorbic-acid-rich white pulp dries naturally inside intact pods by April–May; careful harvest and dry storage curb Malawi value-chain postharvest losses averaging 7.78%.'
      applicability:
        conditions: 'Commercial and household baobab fruit powder harvesting'
      evidence:
        - source_id: sanbi_baobab
          relation: supports
          locator: 'Description (Oct-Dec flowers pollinated by fruit bats; >120 mm woody shell with dry ascorbic-acid pulp)'
        - source_id: icraf_baobab
          relation: supports
          locator: 'Page 2 (Galago crassicaudatus pollination, Oct-Dec flowering, April-May fruiting southern Africa)'
        - source_id: baobab_phl_2023
          relation: supports
          locator: 'Results 3.4.1 (7.78% of product value lost across collectors, traders, and processors in Malawi)'
    - id: baobab-crude-oil-cpfa-risk
      kind: descriptive
      statement: 'Crude cold-pressed baobab seed oil contains 2.16–2.46% cyclopropenoid fatty acids (sterculic and dehydrosterculic acids); WHO/FAO do not classify baobab seed oil as an edible vegetable oil, and unrefined oil requires high thermal treatment (200–250 °C, e.g., 200 °C for 20 min) to substantially degrade CPFAs.'
      applicability:
        conditions: 'Dietary consumption of expressed baobab seed oil versus cosmetic/topical use'
      quantity:
        property: total cyclopropenoid fatty acids in crude seed oil
        unit: '% of total fatty acids'
        min: 2.16
        max: 2.46
      evidence:
        - source_id: cpfa_oil_2021
          relation: supports
          locator: 'Introduction, Table 3 & Section 3.3.3 (2.16-2.46% total CPFAs; WHO/FAO exclusion; 200 C 20 min degradation)'
---

# Baobab (*Adansonia digitata*)

*Adansonia digitata* L. (family Malvaceae, subfamily Bombacoideae; GRIN treats *A. kilima* as a synonym) is an iconic, massive-boled deciduous savanna tree capable of storing water in fibrous trunks and supplying two distinct food crops from the same canopy: iron- and calcium-dense young culinary leaves and naturally dry, tart, Vitamin-C-rich fruit pulp sealed inside hard woody pods.[^grin_baobab][^sanbi_baobab][^leaf_minerals_sudan]

Managing baobab intentionally requires balancing **two opposing harvests**: severe pollarding or heavy defoliation stimulates tender leafy-shoot harvests but suppresses flowering and halts pod fruiting for at least two years.[^icraf_baobab] For dormancy-breaking seed treatments and juvenile shading before field transplanting, follow [Establishing Baobab](../procedures/establish-baobab.md); for dual leaf harvesting, mature intact dry pod collection, and seed-oil CPFA safety controls, follow [Harvesting & Processing Baobab Leaves, Pulp, and Seeds](../procedures/harvest-baobab.md).

## Quick Reference

| Decision Domain | Operational Summary | Primary Evidence & Gaps |
| --- | --- | --- |
| Material & Taxonomy | *Adansonia digitata* L. (Malvaceae, subfam. Bombacoideae); orthodox dried seed (2,000–3,000 seeds/kg) retains viability for years hermetically at 3 °C (8–11% mc) or ≥4 years ambient. | GRIN accepted species & *A. kilima* synonymy[^grin_baobab]; seed storage limits in ICRAF & PFAF.[^icraf_baobab][^pfaf_baobab] |
| Site, Soil & Climate | <a id="baobab-climate-envelope"></a>Arid–semi-arid lowland savannas (0–1500 m, 250–1000 mm rain, 4–10 dry months, 20–30 °C, frost ≤1 d/yr). <a id="baobab-soil-ph-conflict"></a>Well-drained sandy topsoils over loamy subsoil with watertable; **pH conflict:** ICRAF specifies `<6.5` acidic vs SANBI `Neutral`. | ICRAF biophysical limits[^icraf_baobab] vs SANBI pH reaction[^sanbi_baobab] and PFAF temp envelope.[^pfaf_baobab] |
| Planting, Spacing & Propagules | <a id="baobab-seed-dormancy-scarify"></a>Untreated seed dormancy (1% germ); apply 70 °C water 40 min (62%), wet sand 75 °C 40 min (72%), nicking (74%), hilum-side saw scarifying (61.7%), or soak+scarify+hot water (100% in preprint). Never hold seed at ≥100 °C for 40 min (0%). | 31-test trial (2020)[^scarify_2020], JARTS hilum saw[^saw_hilum_jarts], Research Square preprint.[^pretreat_2025] **Gap:** open-access orchard spacing & grafting take %. |
| Care, Pruning & Intercrops | Fast early height (2 m in 2 yr; 7 m in 10 yr); shade emerging seedlings 8 days then half-shade 4–7 days before sun; transplant at 40–50 cm (3–4 mo). Pollarding for leaves stops fruiting ≥2 yr. Avoid siting near cocoa because trees host cocoa virus mealybugs & capsids. | Growth/management & cocoa pest host notes in ICRAF[^icraf_baobab]; nursery shading/transplanting in PFAF.[^pfaf_baobab] |
| Diagnostics & Investigate | Check for **"sooty baobab syndrome"** (blackened, dying/collapsed trunk surface) -> episodic drought/hydrological soil stress; **bark wounds & bole gouges** -> elephant debarking; **girdled twigs/sapling stems** -> *Aneleptes trifasciata* longhorn beetle; **no fruiting** -> prior pollarding or missing nocturnal fruit bats/*Galago* pollinators. | Drought syndrome, elephants, *Aneleptes*, & nocturnal pollinators documented in ICRAF & SANBI.[^icraf_baobab][^sanbi_baobab] |
| Harvest & Postharvest | <a id="baobab-dual-leaf-minerals"></a>Pick tender spring/summer leaves (up to 2903 mg/100 g Ca; 17.17 mg/100 g Fe DM) without stripping fruiting crowns. <a id="baobab-dry-pod-harvest"></a>Harvest >120 mm intact woody pods once dry (Apr–May southern Africa) to extract dry powdery cream-of-tartar pulp; store dry to avoid Malawi's 7.78% value PHLs. | Leaf minerals Sudan[^leaf_minerals_sudan][^leaf_intervention_2024]; pod maturity SANBI/ICRAF[^sanbi_baobab][^icraf_baobab]; Malawi PHLs.[^baobab_phl_2023] |
| Safety & Toxins | <a id="baobab-crude-oil-cpfa-risk"></a>**Crude baobab seed oil is NOT recommended as raw dietary cooking oil:** contains 2.16–2.46% carcinogenic/mutagenic cyclopropenoid fatty acids (sterculic + dehydrosterculic); WHO/FAO exclude it from edible vegetable oils unless heat-refined (200 °C for 20 min / 200–250 °C degrades CPFAs). Leaf phytates/oxalates may also limit mineral absorption. | CPFA toxicity & 200–250 °C thermal breakdown (2021)[^cpfa_oil_2021]; leaf antinutrient research need (2024).[^leaf_intervention_2024] |
| Sources & Key Gaps | 11 primary sources verified. **Unresolved:** field-grafting survival rates (cleft/veneer) and intensive vegetable leaf-garden spacing/pruning intervals. | Detailed in [Baobab Research Synthesis](../sources/baobab-research.md). |

[^grin_baobab]: USDA GRIN Taxonomy (Taxon ID 1433): accepted *Adansonia digitata* L. and *A. kilima* synonymy.
[^icraf_baobab]: ICRAF Agroforestree Database 4.0 (*Adansonia digitata*): 0–1500 m, 250–1000 mm, pH <6.5, orthodox seed 3 °C 8–11% mc, pollarding fruiting arrest, cocoa pest host, and sooty baobab syndrome.
[^sanbi_baobab]: SANBI PlantZAfrica (*Adansonia digitata*): Neutral pH divergence, frost-free zone, nocturnal bat pollination Oct–Dec, >120 mm dry woody pods.
[^pfaf_baobab]: PFAF *Adansonia digitata*: 20–30 °C MAT, 8-day full shade -> 4–7-day half-shade nursery acclimatization, 40–50 cm transplant size, >=4-year ambient seed longevity.
[^scarify_2020]: Lautenschläger et al. (2020, PMC7297922): 31 germination trials comparing untreated (1%), elephant digestion (2.7%), nicking (74%), 70 °C water (62%), 5 min 100 °C dry (78%), 40 min 75 °C wet sand (72%), and lethal 40 min 100–125 °C (0%).
[^pretreat_2025]: Research Square preprint (rs-5610988/v1): sequential tap-water soak + scarification + 1 h hot water (Tr7) achieving 100% emergence within 3 weeks.
[^saw_hilum_jarts]: Jansen et al. (JARTS 4509): hilum-side saw scarification achieved 61.7% emergence and 63.6% undamaged cotyledons.
[^baobab_phl_2023]: Frontiers in Sustainable Food Systems (2023, doi:10.3389/fsufs.2023.1119107): 7.78% total value postharvest losses across Malawi baobab supply chains.
[^leaf_minerals_sudan]: PMC11202836 (2024): Sudan leaf calcium (up to 2903 mg/100 g) and iron (17.17 mg/100 g Kordofan) across habitats.
[^leaf_intervention_2024]: Ahmed et al. (2024, PMC11677163): Sudan dried baobab leaf intake modeling noting phytate/oxalate bioavailability gaps.
[^cpfa_oil_2021]: Msalilwa et al. (2021, PMC7822711): Tanzania baobab seed oil CPFA concentrations (2.16–2.46%), WHO/FAO exclusion, and 200–250 °C thermal CPFA reduction.
