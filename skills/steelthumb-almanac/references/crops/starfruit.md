---
type: Crop
title: Starfruit
description: 'Averrhoa carambola (carambola), a wind-sensitive tropical-subtropical Oxalidaceae tree with sweet vs. sour types, high-pH iron chlorosis sensitivity, crisp yellow-rib harvest, and critical caramboxin/oxalate renal neurotoxicity warnings.'
status: draft
tags:
- crop
- fruit-and-nut
- oxalidaceae
- averrhoa
- perennial
- tropical
- subtropical
- oxalate-hazard
- neurotoxin-hazard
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
  claims:
  - id: identity-carambola
    kind: descriptive
    statement: 'Starfruit or carambola (Averrhoa carambola L., Oxalidaceae) is a slow-to-moderate growing, short-trunked evergreen tropical/warm-subtropical tree bearing 5-winged berries that slice into five-pointed stars.'
    applicability:
      conditions: 'Cultivated across Southeast Asia, Taiwan, Hawaii, South Florida, and the tropical Americas; close relative of bilimbi.'
    evidence:
    - source_id: grin-carambola
      relation: supports
      locator: Nomenclature and Common Names
    - source_id: uf-mg269
      relation: supports
      locator: Page 1 and Description, pp. 1–2
  - id: sweet-vs-tart-types
    kind: recommendation
    statement: 'Plant grafted named cultivars rather than variable seedlings, separating sweet low-oxalate dessert selections (such as ''Arkin'', ''Kary'', ''Fwang Tung'', ''Dah Pon'', ''Tean Ma'', or fully golden ''Golden Star'') from tart high-oxalic-acid types reserved for cooking or pickles.'
    applicability:
      conditions: 'Seedlings commonly turn out sour and take 3–8 years to bear vs. 10–24 months on grafted trees; ''Golden Star'' requires full golden ripening for sweetness.'
    evidence:
    - source_id: uf-mg269
      relation: supports
      locator: Varieties and Propagation, pp. 2–3
    - source_id: morton-carambola
      relation: supports
      locator: Varieties and Food Value
    - source_id: ctahr-car3a
      relation: supports
      locator: Description ('Kary', 17% TSS)
  - id: wind-and-chlorosis-sensitivity
    kind: recommendation
    statement: 'Site carambola in full sun on well-drained soil (optimal pH 4.5–7.0) with strong wind shelter and annual size-control pruning to <=3.6 m (12 ft); on calcareous soils above pH 7, prevent severe interveinal iron, magnesium, and manganese chlorosis using chelated iron soil drenches formulated for calcareous soils, foliar Zn/Mn sprays, and ''Golden Star'' seedling rootstocks.'
    applicability:
      conditions: 'Best growth occurs at 20–35 °C (68–95 °F); young leaves freeze at -1.1 to 0 °C (30–32 °F), twigs at -2.8 to -1.7 °C; trees are intolerant of salt and steady wind.'
    evidence:
    - source_id: uf-mg269
      relation: supports
      locator: Environmental Conditions, High-pH Soils, Propagation, and Fertilizer, pp. 2–5
    - source_id: icraf-carambola
      relation: supports
      locator: Biophysical Limits, p. 2
  - id: crisp-yellow-rib-harvest
    kind: recommendation
    statement: 'Harvest starfruit 60–75 days after fruit set once skin turns mostly yellow with 10–20% green remaining along the rib edges—before fruit reaches soft dark orange—and pack single-layer stem-end down with foam cushions for prompt cooling.'
    applicability:
      conditions: 'Early pale-green/slight-yellow commercial pick holds up to 4 weeks at 10 °C; over-orange fruit bruises easily and loses shelf life.'
    evidence:
    - source_id: ctahr-fn36
      relation: supports
      locator: Carambola (Starfruit), p. 3
    - source_id: uf-mg269
      relation: supports
      locator: Description (Fruit), p. 2
    - source_id: morton-carambola
      relation: supports
      locator: Harvesting and Yield and Keeping Quality
    quantity:
      property: bloom_to_ripeness_days
      unit: d
      min: 60
      max: 75
  - id: renal-caramboxin-oxalate-hazard
    kind: recommendation
    statement: 'DO NOT consume starfruit or starfruit juice in any form if diagnosed with chronic kidney disease (CKD), end-stage renal disease (ESRD), or impaired renal function: starfruit contains both soluble oxalic acid (~0.5 g/100 mL juice, elevated in sour types) and caramboxin (a dialyzable glutamatergic/GABA-inhibiting neurotoxin), causing intractable hiccups, confusion, seizures, status epilepticus, and fatal encephalopathy.'
    applicability:
      conditions: 'Strict contraindication across sweet and sour cultivars; prior uneventful intake does not protect CKD/ESRD patients, peritoneal dialysis fails to clear caramboxin, and urgent intensive hemodialysis or hemoperfusion is required if toxicity occurs.'
    evidence:
    - source_id: pmc-6977387
      relation: supports
      locator: Introduction and Discussion
    - source_id: pmc-13433546
      relation: supports
      locator: Abstract, Case presentation, and Conclusions
    - source_id: uf-mg269
      relation: supports
      locator: Warning, p. 2
    - source_id: morton-carambola
      relation: supports
      locator: Food Value
  - id: healthy-kidney-overdose-caution
    kind: recommendation
    statement: 'Even individuals with normal kidney function must avoid heavy starfruit intake, undiluted/sour juice, dehydration during consumption, or eating on an empty stomach, which trigger acute calcium-oxalate nephropathy (acute kidney injury) and secondary caramboxin neurotoxicity.'
    applicability:
      conditions: 'Clinical cases document acute renal failure after 3–50 fruits or 200–3,000 mL juice, especially while fasting; peeling off wing edges removes much of the oxalic acid.'
    evidence:
    - source_id: pmc-6977387
      relation: supports
      locator: Table 2 and Discussion
    - source_id: pmc-7958541
      relation: supports
      locator: Abstract (predisposing risk factors)
    - source_id: icraf-carambola
      relation: supports
      locator: Food products, p. 3
---

# Starfruit

<a id="identity-carambola"></a>
**Starfruit** (*Averrhoa carambola* L., Oxalidaceae; **carambola**) is a short-trunked, bushy tropical to warm-subtropical evergreen tree growing 6–10 m (occasionally to 14 m) unpruned, with touch-sensitive pinnate foliage and 5-ribbed waxy berries (5–15 cm long) forming five-pointed stars in slice cross-section.[^grin-carambola][^uf-mg269][^morton-carambola] See also its intensely sour cauliflorous sibling [bilimbi](bilimbi.md).

## Critical safety: caramboxin & soluble oxalate renal toxicity

<a id="renal-caramboxin-oxalate-hazard"></a>
**MANDATORY RENAL WARNING — STRICTLY HAZARDOUS IN KIDNEY DISEASE:** Starfruit contains **two distinct systemic toxins**:
1. **Caramboxin (CBX)**, a water-soluble non-protein amino acid neurotoxin that stimulates NMDA/AMPA glutamate receptors and inhibits GABA receptors; because CBX is cleared solely by the kidneys, any impaired renal function allows it to cross the blood-brain barrier.[^pmc-6977387][^pmc-13433546]
2. **Soluble oxalic acid**, averaging roughly **0.5 g per 100 mL of juice** in ripe assays (even higher in sour cultivars and along the rib/wing edges), forming calcium-oxalate crystals that obstruct renal tubules and trigger epithelial apoptosis.[^morton-carambola][^pmc-6977387][^icraf-carambola]

People with **chronic kidney disease (CKD), end-stage renal disease (ESRD), or dialysis dependence must strictly avoid starfruit in all forms (fresh, cooked, or juice)** unless explicitly cleared by their nephrologist: even modest amounts—or eating it again after a single prior uneventful serving—have caused intractable hiccups (94%), vomiting (69%), insomnia, limb numbness, mental confusion (42% mortality), seizures/status epilepticus (22%; 61% mortality), coma, and death.[^uf-mg269][^pmc-6977387][^pmc-13433546] Standard peritoneal dialysis does **not** remove CBX; emergency intensive hemodialysis or charcoal hemoperfusion is required.[^pmc-6977387][^pmc-13433546]

<a id="healthy-kidney-overdose-caution"></a>
**Even with previously healthy kidneys:** Acute oxalate nephropathy (acute kidney injury) and secondary caramboxin neurotoxicity have struck healthy adults after binge consumption (~10–50 fruits), large servings of undiluted sour juice (200–3,000 mL), dehydration, or eating fruit on an empty stomach (where gut calcium/magnesium cannot bind soluble oxalate).[^pmc-6977387][^pmc-7958541] Trimming off the 5 rib/wing edges removes the highest-oxalate tissue for culinary use in healthy consumers—**never** as a workaround for CKD.[^icraf-carambola]

## Sweet vs. tart cultivars, wind shelter, and soil pH

<a id="sweet-vs-tart-types"></a>
Growers divide cultivars into **sweet low-oxalate fresh types**—including **`'Arkin'`**, **`'Kary'`** (~17% soluble solids, firm flesh, matures ~60 days from bloom, needs cluster thinning), **`'Fwang Tung'`**, **`'Dah Pon'`**, and **`'Tean Ma'`**—and **tart higher-oxalate types** used in cooking/preserves (plus **`'Golden Star'`**, a large subacid-sweet release if allowed to ripen completely golden, which notably resists calcareous chlorosis and fruits self-fertile).[^morton-carambola][^uf-mg269][^ctahr-car3a]

<a id="wind-and-chlorosis-sensitivity"></a>
Carambola grows fastest in warm sheltered full sun at **20–35 °C (68–95 °F)** and well-drained **pH 4.5–7.0** soils.[^icraf-carambola][^uf-mg269] Constant wind scars fruit, strips leaves, and breaks brittle limbs, requiring windbreaks and light annual pruning below **3.6 m (12 ft)**; soil pH above 7 induces sharp interveinal **iron, magnesium, and manganese chlorosis**, managed via calcareous-formulated chelated iron soil drenches (4–6×/yr) and foliar Zn/Mn sprays.[^uf-mg269]

<a id="crisp-yellow-rib-harvest"></a>
Pick **mostly yellow fruit with 10–20% green along the rib edges**—never wait for soft dark orange—and handle one layer deep stem-end down for crisp sweet-tart quality and multi-week cool storage.[^ctahr-fn36][^morton-carambola]

## Quick reference

| Decision | Initial guidance |
| --- | --- |
| Material and pollination | Buy **grafted clones** (`'Arkin'`, `'Kary'`, `'Fwang Tung'`, `'Golden Star'`); avoid sour/slow seedlings (`3–8 yr`); [interplant opposing short-/long-style cultivars unless solid-blocking `'Arkin'`/`'Golden Star'`/`'Fwang Tung'`](../procedures/establish-starfruit.md#grafting-and-heterostyly) |
| Site, wind, and pH | Full sun, **windbreaks / calm microsite**, zero coastal salt; **pH 4.5–7.0** ideal (mound 0.9–1.2 m on high water tables); [use calcareous-grade chelated iron drenches if pH > 7](../procedures/establish-starfruit.md#windbreak-and-high-ph-chlorosis) |
| Planting and spacing | Space **6–9 m (20–30 ft)** from trees/buildings; dig 3–4× pot diameter; hold graft union high; [prune annually to <=3.6 m (12 ft) to withstand storms](../procedures/establish-starfruit.md#spacing-planting-pruning) |
| Water and feeding | Irrigate continuously bloom-to-harvest (avoid lawn-sprinkler overwatering root rot); light frequent young N-P-K-Mg (6-8% N, 3–4% Mg) [plus 4–6×/yr foliar Zn/Mn on limestone](../procedures/establish-starfruit.md#irrigation-and-nutrition) |
| Diagnostics / investigate | Interveinal yellow new leaflets with green veins = [calcareous iron chlorosis (`pH > 7`)](../procedures/establish-starfruit.md#diagnostics-chlorosis-pests); daytime leaflet folding without disturbance = drought/heat stress; puncture craters + soft rot = [stink bugs / fruit flies](../procedures/establish-starfruit.md#diagnostics-chlorosis-pests) |
| Harvest and postharvest | Harvest 60–75 d post-set **yellow with 10–20% green on rib edges**; pack **single-layer stem-end down** in foam sleeves; [chill promptly (up to 4 wk at 10 °C)](../procedures/harvest-starfruit.md#stem-down-cooling) |
| Safety (**CRITICAL**) | **Contraindicated in CKD/ESRD/dialysis (caramboxin + oxalate fatalities)**; avoid large/fasting/pure-juice loads even with normal kidneys; [trim rib wings to lower culinary oxalate](../procedures/harvest-starfruit.md#renal-and-fasting-safety) |
| Sources and gaps | Florida, Hawaii, Singapore, GRIN, ICRAF, and 3 peer-reviewed clinical PMC toxicology papers; regional `Diaprepes` thresholds and greenhouse pot yields stay open — see [sources](../sources/starfruit-research.md) |

[Establishment & care procedure](../procedures/establish-starfruit.md) · [Harvest & postharvest procedure](../procedures/harvest-starfruit.md) · [Sources & synthesis](../sources/starfruit-research.md).

[^grin-carambola]: [USDA-ARS GRIN-Global — Taxon: Averrhoa carambola L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=6158).
[^morton-carambola]: [Julia F. Morton — Carambola (Averrhoa carambola), Fruits of Warm Climates, 1987](https://hort.purdue.edu/newcrop/morton/carambola.html).
[^uf-mg269]: [Jonathan H. Crane — Carambola Growing in the Florida Home Landscape, UF/IFAS Extension HS12/MG269](https://ask.ifas.ufl.edu/publication/MG269/pdf).
[^uf-gs-starfruit]: [UF/IFAS Gardening Solutions — Star Fruit (Averrhoa carambola)](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/star-fruit/).
[^icraf-carambola]: [C. Orwa et al. — Agroforestree Database 4.0: Averrhoa carambola L. (World Agroforestry, 2009)](https://apps.worldagroforestry.org/treedb/AFTPDFS/Averrhoa_carambola.PDF).
[^ctahr-car3a]: [Richard A. Hamilton and Philip J. Ito — 'Kary', An Improved Carambola for Commercial Planting, UH-CTAHR Commodity Fact Sheet CAR-3(A), 1992](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/CFS-CAR-3A.pdf).
[^ctahr-fn36]: [Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf).
[^pmc-6977387]: [Matheo A. M. Stumpf et al. — Acute Kidney Injury with Neurological Features: Beware of the Star Fruit and its Caramboxin, Indian Journal of Nephrology (2020) via PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC6977387/).
[^pmc-13433546]: [Marcos Rosa Santana et al. — Starfruit-Induced Neurotoxicity Masked by Multiple Medical Confounders in a Hemodialysis Patient, Cureus (2026) via PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC13433546/).
[^pmc-7958541]: [Nutritional and medicinal properties of Star fruit (Averrhoa carambola): A review, Food Science & Nutrition (2020) via PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC7958541/).
