---
type: Crop
title: Oyster leaf
description: Cold-maritime Boraginaceae shingle perennial (Mertensia maritima) prized for young oyster-flavored blue foliage, sharply drained mineral scree culture, and strict Boraginaceae pyrrolizidine-alkaloid dietary caution.
status: draft
sources:
- id: rhs-oyster-leaf
  title: 'RHS Plant Finder — Mertensia maritima (oyster plant)'
  resource: https://www.rhs.org.uk/plants/11077/mertensia-maritima/details
- id: botsoc-oyster-leaf
  title: 'Botanical Society of Scotland — Plant of the Week: Mertensia maritima (Oyster plant)'
  resource: https://botsoc.scot/2024/04/07/plant-of-the-week-april-8th-2024-mertensia-maritima-oyster-plant/
- id: grin-oyster-leaf
  title: 'USDA-ARS GRIN-Global — Mertensia maritima (L.) Gray (syn. Pneumaria maritima)'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=28887
- id: pmc10427017
  title: 'Farzana et al. (2023) — Salinity and nitrogen source affect productivity and nutritional value of edible halophytes'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10427017/
- id: pmc6540335
  title: 'Park et al. (2019) — Carotenoid, tocopherol, and fatty acid profiles and micropropagation of Mertensia maritima'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6540335/
- id: pmc7697918
  title: 'Song et al. (2020) — Screening of Bioactive Metabolites and Biological Activities of Calli, Shoots, and Seedlings of Mertensia maritima (L.) Gray'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7697918/
- id: pmc11279032
  title: 'Lis-Cieplak et al. (2024) — Pyrrolizidine Alkaloids as Hazardous Toxins in Natural Products: Current Analytical Methods and Latest Legal Regulations'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11279032/
- id: merck-pa
  title: 'Merck Veterinary Manual — Pyrrolizidine Alkaloidosis in Animals'
  resource: https://www.merckvetmanual.com/toxicology/pyrrolizidine-alkaloidosis/pyrrolizidine-alkaloidosis-in-animals
- id: pmc12829861
  title: 'Read et al. (2026) — Assessing protected areas as climate refugia for threatened plant species in Britain'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12829861/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity-and-habit
    kind: descriptive
    statement: Oyster leaf (Mertensia maritima, syn. Pneumaria maritima) is a prostrate, winter-hardy Boraginaceae coastal perennial forming spreading mats roughly 10 cm tall and 0.1 to 0.5 m wide, with glaucous blue-green succulent leaves (up to 10 cm long) bearing a distinct marine oyster aroma and cool-season pink-to-blue bell flowers.
    applicability:
      conditions: Cold temperate and subarctic coastal scree gardens or ventilated alpine houses; not adapted to hot humid summers.
    evidence:
    - source_id: rhs-oyster-leaf
      relation: supports
      locator: Plant details (size, habit, foliage)
    - source_id: grin-oyster-leaf
      relation: supports
      locator: Taxon Mertensia maritima (L.) Gray
    - source_id: botsoc-oyster-leaf
      relation: supports
      locator: Morphology & Delort et al. (2012) volatile flavor note
  - id: freshwater-scree-vs-salinity
    kind: descriptive
    statement: Although wild plants anchor into coarse 2 to 20 cm coastal storm shingle with up to 60 cm spirally twisted taproots and tolerate saline spray or substrate concentrations up to 800 mM NaCl, controlled trial biomass peaked at 0 mM NaCl (freshwater) and declined monotonically with added salt, which also depressed leaf calcium and zinc.
    quantity:
      property: biomass_peak_salinity
      value: 0
      unit: mM NaCl
    applicability:
      conditions: Cultivated gritty scree beds and container culture versus wild salt-spray shoreline survival.
    evidence:
    - source_id: pmc10427017
      relation: supports
      locator: Results Experiment 1 (0–800 mM biomass, Ca/Zn decline)
    - source_id: botsoc-oyster-leaf
      relation: supports
      locator: Coastal shingle ecology (2–20 cm stones, 60 cm taproot)
    - source_id: rhs-oyster-leaf
      relation: supports
      locator: Soil & sunlight (poor, sharply drained gritty soil)
  - id: conservation-no-forage
    kind: recommendation
    statement: Grow oyster leaf exclusively from propagated nursery stock or cold-stratified commercial seed and never harvest wild coastal shingle colonies, because southern and eastern British wild populations have contracted sharply since 2010 and climate modeling projects continuing retreat toward cool northern refugia.
    applicability:
      conditions: Wild coastal habitats in Britain, temperate Europe, and warming southern range margins.
    evidence:
    - source_id: botsoc-oyster-leaf
      relation: supports
      locator: Distribution decline & foraging prohibition
    - source_id: pmc12829861
      relation: supports
      locator: Methods Table / Plantlife focal species refugia
  - id: pa-toxin-limit
    kind: recommendation
    statement: Treat oyster leaf strictly as an occasional small culinary garnish rather than a bulk salad green and keep dried or fresh trimmings away from livestock—UHPLC-MS/MS screening detected hepatotoxic and genotoxic 1,2-unsaturated pyrrolizidine alkaloids (including intermedine/lycopsamine, N-oxides, heliotrine isomers, and echimidine/heliosupine) in shoots and seedlings, placing it under the same Boraginaceae liver-toxin precautions addressed by EFSA/EU herb limits.
    applicability:
      conditions: All edible shoots, flowers, and seedlings; avoid entirely during pregnancy, lactation, childhood, or hepatic impairment and exclude from grazing cattle, horses, and pigs.
    evidence:
    - source_id: pmc7697918
      relation: supports
      locator: Tables 5 & 6 (shoot & seedling UHPLC-ESI-MS/MS PA detections)
    - source_id: pmc11279032
      relation: supports
      locator: Sections 3–5 & Table 1 (1,2-unsaturated PA toxicity & EU 2023/915 caps)
    - source_id: merck-pa
      relation: supports
      locator: Pyrrolizidine alkaloidosis etiology & livestock susceptibility
    - source_id: pmc6540335
      relation: supports
      locator: Bioactive lipid & pigment composition (ALA, GLA, lutein)
---

# Oyster leaf

<a id="identity-and-habit"></a>
Oyster leaf (*Mertensia maritima*, syn. *Pneumaria maritima*) is a prostrate, winter-hardy Boraginaceae coastal perennial forming spreading mats roughly 10 cm tall and 0.1 to 0.5 m wide,[^rhs-oyster-leaf][^grin-oyster-leaf] with glaucous blue-green succulent leaves (up to 10 cm long) bearing a distinct marine oyster aroma and cool-season pink-to-blue bell flowers.[^botsoc-oyster-leaf]

<a id="freshwater-scree-vs-salinity"></a>
Although wild plants anchor into coarse 2 to 20 cm coastal storm shingle with up to 60 cm spirally twisted taproots[^botsoc-oyster-leaf] and tolerate saline spray or substrate concentrations up to 800 mM NaCl, controlled trial biomass peaked at 0 mM NaCl (freshwater) and declined monotonically with added salt, which also depressed leaf calcium and zinc.[^pmc10427017][^rhs-oyster-leaf]

<a id="conservation-no-forage"></a>
Grow oyster leaf exclusively from propagated nursery stock or cold-stratified commercial seed and never harvest wild coastal shingle colonies, because southern and eastern British wild populations have contracted sharply since 2010[^botsoc-oyster-leaf] and climate modeling projects continuing retreat toward cool northern refugia.[^pmc12829861]

<a id="pa-toxin-limit"></a>
Treat oyster leaf strictly as an occasional small culinary garnish rather than a bulk salad green and keep dried or fresh trimmings away from livestock: UHPLC-MS/MS screening detected hepatotoxic and genotoxic 1,2-unsaturated pyrrolizidine alkaloids (including intermedine/lycopsamine, *N*-oxides, heliotrine isomers, and echimidine/heliosupine) in shoots and seedlings,[^pmc7697918] placing it under the same Boraginaceae liver-toxin precautions addressed by EFSA/EU herb limits[^pmc11279032] and veterinary guidance[^merck-pa] despite its omega-3, gamma-linolenic acid, and lutein content.[^pmc6540335]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Cold-stratified commercial seed (`<= 2 °C` 16 d or `4 °C` damp sand 2 wk) or young nursery plugs; never dig wild beach plants or sow in warm stagnant trays in [Establish oyster leaf](../procedures/establish-oyster-leaf.md) |
| Site / Soil / pH | Full sun with midday relief in hot microclimates; lean mineral grit/gravel scree (`2–20 cm` stone mulch mimicry or coarse perlite/sand) irrigated with freshwater (`0 mM` NaCl yields highest) in [Establish oyster leaf](../procedures/establish-oyster-leaf.md) |
| Planting / Spacing / Propagules | Direct-sow into final gravel trough or plant undisturbed young plugs ~`0.1–0.5 m` wide to protect deep brittle taproots; wrap pots or frames against slugs and snails in [Establish oyster leaf](../procedures/establish-oyster-leaf.md) |
| Care / Moisture / Airflow | Keep root zone fast-draining and cool with dry surface collar gravel and strong air circulation; avoid rich organic beds, overhead stagnant warmth, and unnecessary salt dosing in [Establish oyster leaf](../procedures/establish-oyster-leaf.md) |
| Diagnostics / Investigate | Separate brown slimy crown/root collapse in warm stagnant humidity from chewing trails/shot-holed fleshy leaves by slugs or snails, and distinguish physiological nutrient decline (low Ca/Zn) if salinized in [Harvest oyster leaf](../procedures/harvest-oyster-leaf.md) |
| Harvest & Postharvest | Pinch isolated young crisp blue leaves pre-flowering (`<= 10 cm`, ~80 DAS from stratified start); rinse cold and use fresh in tiny single-leaf garnish portions rather than bulk drying/steeping in [Harvest oyster leaf](../procedures/harvest-oyster-leaf.md) |
| Safety / Toxins / Lookalikes | Contains 1,2-unsaturated pyrrolizidine alkaloids (chronic cumulative hepatotoxin/genotoxin, heat- and drying-stable); avoid high or daily intake, pregnancy/infancy/liver illness, and livestock exposure (`cattle, horses, pigs`)[^pmc7697918][^pmc11279032][^merck-pa] |
| Sources / Gaps | [Source inspection](../sources/oyster-leaf-research.md) records RHS, BotSoc Scotland, Farzana salinity data, Song PA detection, and unquantified PA mg/kg variation across mature garden leaves |

In vitro tissue-culture micropropagation (`2 uM 6-BA + 4 uM 6-KN` or `TDZ` warnings for hyperhydricity) and traditional Alaskan root/leaf preparations lie outside standard home food-garden scope.[^pmc6540335][^pmc7697918] No supplied field report is attached.

[^rhs-oyster-leaf]: [RHS Plant Finder — Mertensia maritima (oyster plant)](https://www.rhs.org.uk/plants/11077/mertensia-maritima/details).
[^botsoc-oyster-leaf]: [Botanical Society of Scotland — Plant of the Week: Mertensia maritima (Oyster plant)](https://botsoc.scot/2024/04/07/plant-of-the-week-april-8th-2024-mertensia-maritima-oyster-plant/).
[^grin-oyster-leaf]: [USDA-ARS GRIN-Global — Mertensia maritima (L.) Gray (syn. Pneumaria maritima)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=28887).
[^pmc10427017]: [Farzana et al. (2023) — Salinity and nitrogen source affect productivity and nutritional value of edible halophytes](https://pmc.ncbi.nlm.nih.gov/articles/PMC10427017/).
[^pmc6540335]: [Park et al. (2019) — Carotenoid, tocopherol, and fatty acid profiles and micropropagation of Mertensia maritima](https://pmc.ncbi.nlm.nih.gov/articles/PMC6540335/).
[^pmc7697918]: [Song et al. (2020) — Screening of Bioactive Metabolites and Biological Activities of Calli, Shoots, and Seedlings of Mertensia maritima (L.) Gray](https://pmc.ncbi.nlm.nih.gov/articles/PMC7697918/).
[^pmc11279032]: [Lis-Cieplak et al. (2024) — Pyrrolizidine Alkaloids as Hazardous Toxins in Natural Products: Current Analytical Methods and Latest Legal Regulations](https://pmc.ncbi.nlm.nih.gov/articles/PMC11279032/).
[^merck-pa]: [Merck Veterinary Manual — Pyrrolizidine Alkaloidosis in Animals](https://www.merckvetmanual.com/toxicology/pyrrolizidine-alkaloidosis/pyrrolizidine-alkaloidosis-in-animals).
[^pmc12829861]: [Read et al. (2026) — Assessing protected areas as climate refugia for threatened plant species in Britain](https://pmc.ncbi.nlm.nih.gov/articles/PMC12829861/).
