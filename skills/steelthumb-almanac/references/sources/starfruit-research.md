---
type: Source
title: 'Starfruit: inspected sources'
description: Synthesized botanical, extension, postharvest, and clinical toxicology evidence for Averrhoa carambola (Oxalidaceae).
status: draft
tags:
- source-catalog
- starfruit
- oxalidaceae
sources:
- id: grin-carambola
  title: 'USDA-ARS GRIN-Global — Taxon: Averrhoa carambola L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=6158
- id: morton-carambola
  title: 'Julia F. Morton — Carambola (Averrhoa carambola), Fruits of Warm Climates, 1987'
  resource: https://hort.purdue.edu/newcrop/morton/carambola.html
- id: uf-mg269
  title: 'Jonathan H. Crane — Carambola Growing in the Florida Home Landscape, UF/IFAS Extension HS12/MG269'
  resource: https://ask.ifas.ufl.edu/publication/MG269/pdf
- id: uf-gs-starfruit
  title: 'UF/IFAS Gardening Solutions — Star Fruit (Averrhoa carambola)'
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/star-fruit/
- id: nparks-carambola
  title: 'Singapore NParks Flora & Fauna Web — Averrhoa carambola L.'
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/2/7/2736
- id: icraf-carambola
  title: 'C. Orwa et al. — Agroforestree Database 4.0: Averrhoa carambola L. (World Agroforestry, 2009)'
  resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Averrhoa_carambola.PDF
- id: ctahr-car3a
  title: 'Richard A. Hamilton and Philip J. Ito — ''Kary'', An Improved Carambola for Commercial Planting, UH-CTAHR Commodity Fact Sheet CAR-3(A), 1992'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/CFS-CAR-3A.pdf
- id: ctahr-fn36
  title: 'Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
- id: pmc-6977387
  title: 'Matheo A. M. Stumpf et al. — Acute Kidney Injury with Neurological Features: Beware of the Star Fruit and its Caramboxin, Indian Journal of Nephrology (2020) via PubMed Central'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6977387/
- id: pmc-13433546
  title: 'Marcos Rosa Santana et al. — Starfruit-Induced Neurotoxicity Masked by Multiple Medical Confounders in a Hemodialysis Patient, Cureus (2026) via PubMed Central'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13433546/
- id: pmc-7958541
  title: 'Nutritional and medicinal properties of Star fruit (Averrhoa carambola): A review, Food Science & Nutrition (2020) via PubMed Central'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7958541/
steelthumb:
  ontology_version: '0.2'
  license: MIT
---

# Starfruit: inspected sources

Accessed 2026-11-14. All eleven sources returned HTTP 200 and were read directly. Applies to [starfruit](../crops/starfruit.md).

- **USDA-ARS GRIN-Global (`Averrhoa carambola`)**: verifies accepted taxonomy, Oxalidaceae placement, and pan-tropical cultivation status.[^grin-carambola]
- **UF/IFAS Extension HS12/MG269 (`Averrhoa carambola`)**: comprehensive Florida extension manual specifying sweet vs. tart cultivars (`'Arkin'`, `'Golden Star'`, `'Fwang Tung'`), heterostyly vs. solid-block pollination, cold thresholds (-1.1 to -4.4 °C), wind fragility & <=12 ft annual storm pruning, **high-pH >7 iron/Mg/Mn chlorosis treated with calcareous chelated iron soil drenches & foliar Zn/Mn sprays**, `'Golden Star'` alkaline rootstock superiority over `'Arkin'`, 6–9 m spacing, mound planting, NPK-Mg fertilization rates, Diaprepes/stinkbug/blotch miner diagnostics, and kidney-disease contraindication.[^uf-mg269]
- **UF/IFAS Gardening Solutions**: summarizes crisp harvest cues, yield progression (`10–40 -> 350 lb/tree`), and renal warning.[^uf-gs-starfruit]
- **Morton, *Fruits of Warm Climates* (1987)**: documents `'Golden Star'`, `'Dah Pon'`, `'Tean Ma'`, `'Mih Tao'`, side-veneer/cleft grafting, **10 °C (4 wk) / 15.6 °C (3 wk) / 21.1 °C (2 wk)** storage trials, Lake Alfred/Winter Haven organic-acid assays, and Puerto Rico `0.5 g/100 mL` free oxalic acid warnings.[^morton-carambola]
- **Singapore NParks Flora & Fauna Web & World Agroforestry 4.0**: NParks provides moisture/drainage limits (flagging flooding intolerance that qualifies UF/IFAS's 2–10 day flood survival claim); ICRAF supplies 20–35 °C / 1,800 mm limits, 12.3% MC 5 °C seed storage, postharvest rots (`Ceratocystis`, `Colletotrichum`, `Phomopsis`), and wing-edge peeling to reduce dietary oxalic acid.[^nparks-carambola][^icraf-carambola]
- **UH-CTAHR `CFS-CAR-3(A)` (1992) & `F_N-36` (2014)**: details Hawaii sweet cultivar `'Kary'` (60 d bloom-to-ripe, 17% TSS, cluster thinning) and single-layer stem-down foam-sleeve packing at yellow with **10–20% green rib edges**.[^ctahr-car3a][^ctahr-fn36]
- **Clinical Toxicology Literature (`PMC6977387`, `PMC13433546`, `PMC7958541`)**: establishes dual toxicity of **caramboxin** (dialyzable across 500 Da membranes, NMDA/AMPA agonist & GABA inhibitor; 61% CKD seizure mortality; peritoneal dialysis ineffective) and **soluble oxalate** (acute oxalate nephropathy even in previously healthy kidneys under large doses, concentrated juice, dehydration, or fasting; prior tolerated exposure not protective in ESRD).[^pmc-6977387][^pmc-13433546][^pmc-7958541]

## Open evidence gaps

1. **Exact quantitative CBX concentration by cultivar & ripeness**: while oxalate varies widely across sweet vs. sour clones, standardized caramboxin mg/kg assays across named sweet cultivars (`'Arkin'`, `'Kary'`) and cooked products remain absent, requiring blanket CKD avoidance.
2. **Threshold dose for healthy consumers**: clinical reviews explicitly state a safe threshold ingestion limit in healthy individuals has not been established.

[^grin-carambola]: [USDA-ARS GRIN-Global — Taxon: Averrhoa carambola L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=6158).
[^morton-carambola]: [Julia F. Morton — Carambola (Averrhoa carambola), Fruits of Warm Climates, 1987](https://hort.purdue.edu/newcrop/morton/carambola.html).
[^uf-mg269]: [Jonathan H. Crane — Carambola Growing in the Florida Home Landscape, UF/IFAS Extension HS12/MG269](https://ask.ifas.ufl.edu/publication/MG269/pdf).
[^uf-gs-starfruit]: [UF/IFAS Gardening Solutions — Star Fruit (Averrhoa carambola)](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/star-fruit/).
[^nparks-carambola]: [Singapore NParks Flora & Fauna Web — Averrhoa carambola L.](https://www.nparks.gov.sg/florafaunaweb/flora/2/7/2736).
[^icraf-carambola]: [C. Orwa et al. — Agroforestree Database 4.0: Averrhoa carambola L. (World Agroforestry, 2009)](https://apps.worldagroforestry.org/treedb/AFTPDFS/Averrhoa_carambola.PDF).
[^ctahr-car3a]: [Richard A. Hamilton and Philip J. Ito — 'Kary', An Improved Carambola for Commercial Planting, UH-CTAHR Commodity Fact Sheet CAR-3(A), 1992](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/CFS-CAR-3A.pdf).
[^ctahr-fn36]: [Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf).
[^pmc-6977387]: [Matheo A. M. Stumpf et al. — Acute Kidney Injury with Neurological Features: Beware of the Star Fruit and its Caramboxin, Indian Journal of Nephrology (2020) via PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC6977387/).
[^pmc-13433546]: [Marcos Rosa Santana et al. — Starfruit-Induced Neurotoxicity Masked by Multiple Medical Confounders in a Hemodialysis Patient, Cureus (2026) via PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC13433546/).
[^pmc-7958541]: [Nutritional and medicinal properties of Star fruit (Averrhoa carambola): A review, Food Science & Nutrition (2020) via PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC7958541/).
