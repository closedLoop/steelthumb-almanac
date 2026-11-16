---
type: Source
title: 'Baobab Research Synthesis (Adansonia digitata)'
description: 'Source evaluation, soil pH divergence, seed scarification benchmarks, leaf-vs-fruit trade-offs, CPFA crude oil safety rules, and evidence gaps for Adansonia digitata.'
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
---

# Baobab Research Synthesis (*Adansonia digitata*)

Knowledge for [Baobab](../crops/baobab.md) combines eleven institutional, taxonomic, and peer-reviewed/preprint open-access sources covering savanna site requirements, physical seed dormancy physiology, dual leaf/pod harvesting, and cyclopropenoid fatty acid (CPFA) food-safety chemistry.

## Source Inventory and Evidentiary Findings

- **Taxonomy & germplasm**: USDA GRIN[^grin_baobab] treats *Adansonia digitata* L. (Malvaceae; *A. kilima* synonymized per Cron et al. 2016) as the single African mainland species. ICRAF records orthodox seed behavior (2,000–3,000 seeds/kg; multi-year hermetic viability at 3 °C and 8–11% moisture content),[^icraf_baobab] while PFAF documents >=4-year ambient storage viability.[^pfaf_baobab]
- **Soil pH divergence**: ICRAF specifies sandy topsoils over loamy subsoils with accessible watertable and acidic reaction (pH `< 6.5`),[^icraf_baobab] whereas SANBI PlantZAfrica lists `Neutral` soil reaction.[^sanbi_baobab] Both sources agree trees avoid deep loose sand (poor anchorage/moisture), frost (>1 day/year), and waterlogging.[^icraf_baobab][^sanbi_baobab]
- **Scarification & heat dormancy experiments**: Across 31 experimental test setups, Lautenschläger et al. (2020) proved that elephant gut digestion reaches only 2.7% germination (versus 1% untreated controls) because dormancy is broken primarily by heat or mechanical breaching at the chalazal slit: manual nicking achieved 74%, 70 °C hot water for 40 min achieved 62%, wet sand at 75 °C for 40 min reached 72%, and 5 min dry oven at 100 °C reached 78%, whereas holding seeds at 100–125 °C for 40 min killed 100% of embryos (0%).[^scarify_2020] Jansen et al. showed precise hilum-side saw scarification achieves 61.7% emergence with 63.6% undamaged cotyledons.[^saw_hilum_jarts] A 2025 unrefereed preprint further reports 100% 3-week germination using sequential tap-water soak, mechanical scarification, and 1 h hot-water immersion (`Tr7`).[^pretreat_2025]
- **Agroforestry pests & management trade-offs**: Nocturnal flowers (Oct–Dec southern Africa) require fruit bats and bushbabies (*Galago crassicaudatus*) for pollination.[^sanbi_baobab][^icraf_baobab] Severe pollarding in Sudan stimulated leaf flushing but arrested fruiting for >=2 years, and trees near *Theobroma cacao* plantations harbor cocoa virus-vectoring mealybugs (*Pseudococcidae*) and *Distantiella theobroma* capsids; episodic "sooty baobab syndrome" reflects drought/water-table disruption.[^icraf_baobab]
- **Dual products & safety boundaries**: Dried leaves deliver high Ca (up to 2,903 mg/100 g) and Fe (17.17 mg/100 g),[^leaf_minerals_sudan] though phytate/oxalate bioavailability limits remain unquantified.[^leaf_intervention_2024] Intact dry pods (>120 mm) supply dry ascorbic-acid-rich pulp, with Malawi value chains incurring 7.78% postharvest value losses.[^baobab_phl_2023] Conversely, Tanzania crude seed oil contains 2.16–2.46% carcinogenic/mutagenic CPFAs (sterculic and dehydrosterculic acids), WHO/FAO do not approve baobab oil as an edible oil, and heating at 200 °C (20 min) to 250 °C is required to break down CPFAs (at the expense of polyunsaturated fatty acid degradation).[^cpfa_oil_2021]

## Remaining Knowledge Gaps

- **Clonal orchard grafting benchmarks**: Top-cleft versus side-veneer grafting survival rates and rootstock caliper standards are missing from open-access primary literature (needed to replicate elite sweet-pulp or high-vitamin-C mother trees).
- **Leaf-garden pruning spacing & harvest intervals**: Quantified high-density spacing (`m × m`) and sustainable leaf-plucking intervals that avoid stunting woody rootstocks or interrupting flowering remain undocumented in open-access trials.
- **Leaf antinutrient bioavailability**: Phytate-to-iron and oxalate-to-calcium molar ratios in cooked vs raw dried baobab leaf sauces require direct bioaccessibility assays.[^leaf_intervention_2024]

[^grin_baobab]: USDA GRIN Taxonomy (Taxon ID 1433): *Adansonia digitata* L. accepted taxonomy.
[^icraf_baobab]: ICRAF Agroforestree Database 4.0 (*Adansonia digitata*): ecology, biophysical limits, pH <6.5, germplasm storage, pollarding effect, cocoa pests, and sooty baobab syndrome.
[^sanbi_baobab]: SANBI PlantZAfrica (*Adansonia digitata*): Neutral pH, bat pollination, >120 mm dry woody pods.
[^pfaf_baobab]: PFAF *Adansonia digitata*: MAT 20–30 °C, nursery shading transitions, and 40–50 cm transplant size.
[^scarify_2020]: PMC7297922 (2020): 31 germination trials covering untreated, elephant passage, nicking, hot water, dry heat, wet sand, and lethal heat limits.
[^pretreat_2025]: Research Square preprint (rs-5610988/v1): sequential tap-water soak + scarify + hot water immersion (`Tr7`, 100%).
[^saw_hilum_jarts]: JARTS 4509 abstract: hilum-side saw scarification (61.7% emergence, 63.6% undamaged cotyledons).
[^baobab_phl_2023]: Frontiers in Sustainable Food Systems (2023, doi:10.3389/fsufs.2023.1119107): Malawi baobab postharvest losses (7.78%).
[^leaf_minerals_sudan]: PMC11202836 (2024): Sudan leaf calcium and iron contents across ecological habitats.
[^leaf_intervention_2024]: PMC11677163 (2024): Sudanese baobab leaf intake protocol and phytate/oxalate caveat.
[^cpfa_oil_2021]: PMC7822711 (2021): crude seed oil CPFAs (2.16–2.46%), WHO/FAO exclusion, and 200–250 °C heating breakdown.
