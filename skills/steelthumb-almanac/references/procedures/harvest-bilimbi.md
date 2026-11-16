---
type: Procedure
title: Harvest, dry, and safely prepare bilimbi
description: Dark-green harvest timing, <=2–3 layer clamshell field-cooling, slice-dehydration, culinary pickling/chutney workflows, and mandatory renal/oxalate safety for Averrhoa bilimbi.
status: draft
tags:
- procedure
- harvest
- postharvest
- bilimbi
- food-safety
- kidney-hazard
sources:
- id: ctahr-fn36
  title: 'Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
- id: morton-bilimbi
  title: 'Julia F. Morton — Bilimbi (Averrhoa bilimbi), Fruits of Warm Climates, 1987'
  resource: https://hort.purdue.edu/newcrop/morton/bilimbi.html
- id: icraf-bilimbi
  title: 'C. Orwa et al. — Agroforestree Database 4.0: Averrhoa bilimbi L. (World Agroforestry, 2009)'
  resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Averrhoa_bilimbi.PDF
- id: pmc-8728385
  title: 'Koh-Wei Wong and Meryl Grace Lansing — Case of acute kidney injury due to bilimbi fruit ingestion, BMJ Case Reports (2021) via PubMed Central'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8728385/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/bilimbi.md
  claims:
  - id: dark-green-harvest
    kind: recommendation
    statement: 'Harvest bilimbis carefully by hand (individually or in trunk clusters) at the darker green crisp stage for fresh market or slicing; although edible at any growth stage, fully ripe yellowish-ivory berries soften abruptly, drop, and crush on contact.'
    applicability:
      conditions: 'Flowering and fruiting extend continuously across February–December in India and Florida.'
    evidence:
    - source_id: ctahr-fn36
      relation: supports
      locator: Bilimbi, p. 3
    - source_id: morton-bilimbi
      relation: supports
      locator: Description and Season, Harvesting and Keeping Quality
  - id: clamshell-and-dehydration
    kind: recommendation
    statement: 'Do not stack thin-skinned bilimbis more than 2–3 layers deep; field-pack in vented clamshells inside portable coolers to stretch fresh life by ~1 week (beyond a few unrefrigerated days), or slice and dehydrate for long-term dry pantry storage.'
    applicability:
      conditions: 'Dehydrated bilimbi retains characteristic tartness when reconstituted in soups, curries, or hot water.'
    evidence:
    - source_id: ctahr-fn36
      relation: supports
      locator: Bilimbi, p. 3
    - source_id: morton-bilimbi
      relation: supports
      locator: Season, Harvesting and Keeping Quality
    quantity:
      property: maximum_clamshell_pack_layers
      unit: count
      min: 2
      max: 3
  - id: soaking-pickling-and-cooking
    kind: recommendation
    statement: 'Process bilimbis as a small-portion souring condiment: prick and soak overnight in water (or shorter salted soak) before cooking into sugar preserves/chutney, steep green slices for relishes or curries, or sun-salt half-ripe fruits into brine pickles holding ~3 months (vs. 4–5 days for quick hot-water salt pickles).'
    applicability:
      conditions: '44.2% juice pH ~4.47; extreme sourness suits condiment proportions rather than bulk eating.'
    evidence:
    - source_id: morton-bilimbi
      relation: supports
      locator: Food Uses
    - source_id: icraf-bilimbi
      relation: supports
      locator: Food products, p. 3
  - id: oxalate-renal-warning
    kind: recommendation
    statement: 'Strictly exclude bilimbi (fresh, juice, dried, cooked, or pickled) for people with CKD or dialysis dependence (risk of intractable hiccups and status epilepticus from caramboxin), and caution healthy individuals never to consume concentrated bilimbi juice (used for cholesterol/diabetes folk remedies), dried bulk doses, ~1 kg fresh loads, or empty-stomach servings that drive acute calcium-oxalate nephropathy (AKI).'
    applicability:
      conditions: 'Oxalic acid reaches 0.8–7.3 mg/g; empty stomach removes dietary Ca/Mg oxalate binding, precipitating renal crystal obstruction.'
    evidence:
    - source_id: pmc-8728385
      relation: supports
      locator: Abstract, Case report, Discussion, and Learning points
---

# Harvest, dry, and safely prepare bilimbi

Applies to [bilimbi](../crops/bilimbi.md) (*Averrhoa bilimbi*).

## 1. Pick crisp darker-green berries before jelly-soft drop

<a id="dark-green-harvest"></a>
Trees set clusters continuously from spring through late autumn (roughly February–December in warm tropics/Florida).[^morton-bilimbi] Even though bilimbi can be cooked at nearly any size, **pick once full-sized and darker green**—once fruit shifts to pale yellowish-green or ivory-white, its tissue-thin skin ruptures effortlessly and pulp liquefies.[^ctahr-fn36][^morton-bilimbi] Pick gently one by one or snip intact clusters straight off the trunk without gouging bark buds.[^morton-bilimbi]

## 2. <=2–3 layer vented clamshells, field cooling, and dehydration

<a id="clamshell-and-dehydration"></a>
Unchilled bilimbis hold only a few days.[^morton-bilimbi]
- **Field-pack shallow & chilled:** Never pile fruit deeper than **2–3 layers** in picking containers; pack straight into **vented clamshells** and place directly into a field cooler to add roughly **1 week** of fresh storage life.[^ctahr-fn36]
- **Slice & dehydrate:** For long-term dry preservation beyond fresh kitchen demand, slice firm green fruit evenly and dehydrate cleanly—dried bilimbi keeps months and rehydrates well in hot broths, fish curries, or lentil soups.[^ctahr-fn36]

## 3. Traditional condiment processing vs. non-negotiable kidney safety

<a id="soaking-pickling-and-cooking"></a>
- **Condiment workflows:** Grate or chop crisp green fruit sparingly into acidic table relishes (paired with rice, beans, fish, or meat), simmer small portions in curries, or prick whole bilimbis and **soak overnight in water** (or briefer salt brine) to leach surplus surface acidity before boiling into chutney or spiced jam.[^morton-bilimbi][^icraf-bilimbi] Half-ripe salted fruits cured in the sun hold **~3 months** in brine pickles (versus only **4–5 days** for quick boiled salt-water pickles).[^morton-bilimbi]

<a id="oxalate-renal-warning"></a>
- **CRITICAL KIDNEY & OXALATE SAFETY WARNING:** Bilimbi holds **more oxalic acid (`0.8–7.3 mg/g`)** than [starfruit](../crops/starfruit.md) and triggers **both acute oxalate nephropathy and caramboxin CKD neurotoxicity**:[^pmc-8728385]
  - **NEVER give bilimbi in any form (fresh, dried, juice, pickle, or curry) to anyone with chronic kidney disease or on dialysis**—caramboxin cannot clear via damaged kidneys or peritoneal dialysis and causes intractable hiccups, encephalopathy, and status epilepticus.[^pmc-8728385]
  - **NEVER drink concentrated bilimbi juice as an herbal remedy or binge on raw/dried fruit (especially on an empty stomach):** Without mealtime calcium and magnesium binding oxalate in the gut, even adults with healthy baseline kidneys have suffered severe **acute kidney injury (AKI)** requiring emergency hemodialysis after juicing bilimbis or eating ~40 fruits (~1 kg) over 24 hours.[^pmc-8728385]

[^ctahr-fn36]: [Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf).
[^morton-bilimbi]: [Julia F. Morton — Bilimbi (Averrhoa bilimbi), Fruits of Warm Climates, 1987](https://hort.purdue.edu/newcrop/morton/bilimbi.html).
[^icraf-bilimbi]: [C. Orwa et al. — Agroforestree Database 4.0: Averrhoa bilimbi L. (World Agroforestry, 2009)](https://apps.worldagroforestry.org/treedb/AFTPDFS/Averrhoa_bilimbi.PDF).
[^pmc-8728385]: [Koh-Wei Wong and Meryl Grace Lansing — Case of acute kidney injury due to bilimbi fruit ingestion, BMJ Case Reports (2021) via PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC8728385/).
