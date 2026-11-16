---
type: Procedure
title: Harvest, pack, and safely prepare starfruit
description: Color-break crisp harvest (yellow with 10–20% green ribs), single-layer stem-down padded packing, cool-storage curves, wing-trimming, and mandatory CKD caramboxin/oxalate contraindications for Averrhoa carambola.
status: draft
tags:
- procedure
- harvest
- postharvest
- starfruit
- food-safety
- kidney-hazard
sources:
- id: ctahr-fn36
  title: 'Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
- id: uf-mg269
  title: 'Jonathan H. Crane — Carambola Growing in the Florida Home Landscape, UF/IFAS Extension HS12/MG269'
  resource: https://ask.ifas.ufl.edu/publication/MG269/pdf
- id: uf-gs-starfruit
  title: 'UF/IFAS Gardening Solutions — Star Fruit (Averrhoa carambola)'
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/star-fruit/
- id: morton-carambola
  title: 'Julia F. Morton — Carambola (Averrhoa carambola), Fruits of Warm Climates, 1987'
  resource: https://hort.purdue.edu/newcrop/morton/carambola.html
- id: icraf-carambola
  title: 'C. Orwa et al. — Agroforestree Database 4.0: Averrhoa carambola L. (World Agroforestry, 2009)'
  resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Averrhoa_carambola.PDF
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
  relations:
  - predicate: applies_to
    target: /crops/starfruit.md
  claims:
  - id: yellow-rib-green-pick
    kind: recommendation
    statement: 'Harvest sweet cultivars 60–75 days after fruit set when skins have turned mostly yellow with 10–20% green still visible along the rib edges—before turning soft orange (market/shipping) or pale-green color-break for long transit.'
    applicability:
      conditions: 'Fruits too green lack soluble sugar; fruit left until dark orange bruises on impact and loses storage life.'
    evidence:
    - source_id: ctahr-fn36
      relation: supports
      locator: Carambola (Starfruit), p. 3
    - source_id: uf-gs-starfruit
      relation: supports
      locator: Planting and Care
    - source_id: uf-mg269
      relation: supports
      locator: Description (Fruit), p. 2
    - source_id: morton-carambola
      relation: qualifies
      locator: Harvesting and Yield (shipping pale-green with touch of yellow)
  - id: stem-down-cooling
    kind: recommendation
    statement: 'Inspect and cull insect-stung or bruised ribs (any break invites Ceratocystis, Colletotrichum, or Phomopsis rot), pack intact fruit single-layer stem-end down in padded trays or individual foam sleeves, and chill quickly to hold ~4 weeks at 10 °C (50 °F), 3 weeks at 15.6 °C (60 °F), or 2 weeks at 21.1 °C (70 °F).'
    applicability:
      conditions: 'Interlocking flanges at a 45° angle stem-down in cushioned lugs prevent rib bruising; waxing further slows desiccation.'
    evidence:
    - source_id: ctahr-fn36
      relation: supports
      locator: Carambola (Starfruit), p. 3
    - source_id: morton-carambola
      relation: supports
      locator: Keeping Quality
    - source_id: icraf-carambola
      relation: supports
      locator: Pests and Diseases, p. 4
    quantity:
      property: cool_storage_days_at_10c
      unit: d
      value: 28
  - id: renal-and-fasting-safety
    kind: recommendation
    statement: 'Exclude all starfruit and starfruit juice strictly for people with CKD, ESRD, or reduced kidney function (caramboxin + oxalate emergency risk); for healthy-kidney consumers, eat ripe sweet cultivars in modest fed-state portions, trim brown/acid rib edges to cut oxalic acid, and never drink concentrated/sour juice or eat volumes on an empty stomach or while dehydrated.'
    applicability:
      conditions: 'Cooking, drying, or prior tolerated exposure does NOT make starfruit safe for kidney patients; clinical warning covers fresh fruit, cooked dishes, pickles, and bottled juice.'
    evidence:
    - source_id: pmc-6977387
      relation: supports
      locator: Abstract, Table 2, and Discussion
    - source_id: pmc-13433546
      relation: supports
      locator: Abstract and Conclusions
    - source_id: pmc-7958541
      relation: supports
      locator: Abstract
    - source_id: icraf-carambola
      relation: supports
      locator: Food products (peeling wing edges), p. 3
---

# Harvest, pack, and safely prepare starfruit

Applies to [starfruit](../crops/starfruit.md) (*Averrhoa carambola*).

## 1. Crisp harvest stage: yellow with 10–20% green on rib edges

<a id="yellow-rib-green-pick"></a>
Fruits take **60–75 days** from fruit set to maturity, yielding ~4.5–18 kg/tree in years 2–3, ~45–68 kg by years 5–6, and ~112–160+ kg/tree at ages 7–12 (or up to 900 kg in large 10-year tropical orchards).[^uf-mg269][^uf-gs-starfruit][^icraf-carambola]
- **Optimal crisp harvest:** Pick when the body is golden-yellow while **10–20% green still rims the 5 rib edges**.[^ctahr-fn36][^uf-gs-starfruit] (Long-distance shippers sometimes pick slightly earlier at pale-green color-break, whereas home eaters wanting top sweetness wait until bright yellow before deep orange softening.)[^morton-carambola][^ctahr-fn36]
- **Do not wait for dark orange:** Over-orange fruits soften rapidly, crush at rib tips during handling, and invite immediate postharvest fungal decay.[^ctahr-fn36]

## 2. Stem-down single-layer packing and storage temperatures

<a id="stem-down-cooling"></a>
The five sharp longitudinal ribs bruise easily, and even tiny surface breaks let *Ceratocystis*, *Colletotrichum* (anthracnose), *Dothiorella*, or *Phomopsis* rot spoil whole boxes.[^icraf-carambola]
- **Cull before packing:** Set aside fruit with bird pecks, stinkbug dry spots, or fruit-fly stings.[^ctahr-fn36][^uf-mg269]
- **Pack stem-end down, 1 layer deep:** Stand each fruit **stem-end down** (interlocking ribs at ~45° if snugged in cushioned lugs) **no more than one layer deep**, cushioned bottom-and-between rows with soft foam or individual netted foam sleeves.[^ctahr-fn36][^morton-carambola]
- **Pre-cool immediately:** Prompt cooling holds early-yellow fruit for **~4 weeks at 10 °C (50 °F)**, **3 weeks at 15.6 °C (60 °F)**, or **2 weeks at 21.1 °C (70 °F)**; food-grade waxing stretches display life further.[^ctahr-fn36][^morton-carambola]

## 3. Culinary preparation and non-negotiable renal precautions

<a id="renal-and-fasting-safety"></a>
- **Absolute CKD/ESRD exclusion:** **Never serve or gift starfruit (fresh, sliced, cooked, pickled, dried, or juiced) to anyone with chronic kidney disease, reduced GFR, or on dialysis.** Caramboxin cannot be cleared without functional kidneys, peritoneal dialysis does not filter it, and even small servings (or prior tolerated servings) can rapidly escalate from hiccups and vomiting to confusion, seizures, coma, and death.[^pmc-6977387][^pmc-13433546][^uf-mg269]
- **Safe handling for healthy-kidney consumers:** Prefer sweet low-oxalate cultivars, trim the thin outer edge of each rib/wing (concentrated oxalic acid) when slicing stars, avoid sour types as raw undiluted juice, stay hydrated, and **do not ingest large quantities or concentrated juice on an empty stomach** (where dietary Ca/Mg is absent to bind gut oxalate against acute oxalate nephropathy).[^icraf-carambola][^pmc-6977387][^pmc-7958541] Seek urgent medical/nephrology care if intractable hiccups, flank pain, oliguria, or confusion follow heavy ingestion.[^pmc-6977387]

[^ctahr-fn36]: [Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf).
[^uf-mg269]: [Jonathan H. Crane — Carambola Growing in the Florida Home Landscape, UF/IFAS Extension HS12/MG269](https://ask.ifas.ufl.edu/publication/MG269/pdf).
[^uf-gs-starfruit]: [UF/IFAS Gardening Solutions — Star Fruit (Averrhoa carambola)](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/star-fruit/).
[^morton-carambola]: [Julia F. Morton — Carambola (Averrhoa carambola), Fruits of Warm Climates, 1987](https://hort.purdue.edu/newcrop/morton/carambola.html).
[^icraf-carambola]: [C. Orwa et al. — Agroforestree Database 4.0: Averrhoa carambola L. (World Agroforestry, 2009)](https://apps.worldagroforestry.org/treedb/AFTPDFS/Averrhoa_carambola.PDF).
[^pmc-6977387]: [Matheo A. M. Stumpf et al. — Acute Kidney Injury with Neurological Features: Beware of the Star Fruit and its Caramboxin, Indian Journal of Nephrology (2020) via PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC6977387/).
[^pmc-13433546]: [Marcos Rosa Santana et al. — Starfruit-Induced Neurotoxicity Masked by Multiple Medical Confounders in a Hemodialysis Patient, Cureus (2026) via PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC13433546/).
[^pmc-7958541]: [Nutritional and medicinal properties of Star fruit (Averrhoa carambola): A review, Food Science & Nutrition (2020) via PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC7958541/).
