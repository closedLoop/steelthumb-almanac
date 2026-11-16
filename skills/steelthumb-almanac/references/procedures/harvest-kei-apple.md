---
type: Procedure
title: 'Harvest, Diagnose & Process Kei Apple: Pollination Triage, Spine-Safe Picking, Ripening Windows, and High-Pectin Preserves'
description: 'How to diagnose barren Dovyalis caffra trees by flower cluster dimorphism and manage fruit flies, harvest thorny crops safely at green-tinged or full-gold maturity, and turn tart pectin-rich pulp into preserves or pickles.'
status: draft
sources:
- id: sanbi_ka
  title: 'Dovyalis caffra (PlantZAfrica - SANBI)'
  resource: 'https://pza.sanbi.org/dovyalis-caffra'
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
- id: pmc_ka_yogurt
  title: 'Effect of Different Formulations and Storage on Dovyalis caffra Fruit Yogurt (PMC11675328)'
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11675328/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/kei-apple.md
  claims:
  - id: kei-harv-diagnostic-sex-pests
    kind: descriptive
    statement: 'Diagnose barren mature Dovyalis caffra trees at bloom by checking flower clusters (5-10 clustered 3 mm pollen flowers identify a male tree, whereas solitary to 3-flowered clusters on 4-10 mm stalks mark unpollinated females), distinguish fruit-fly maggot drop from African leopard butterfly (Phalanta phalanta) defoliation, and differentiate Kei apple fruit (5-15 hairy seeds) from D. zeyheri (1-3 seeds).'
    applicability:
      conditions: 'Trees flowering 3+ years after planting without fruit set, or mid-season fruit/leaf damage'
    quantity:
      property: seeds_per_fruit
      unit: count
      min: 5
      max: 15
    evidence:
    - source_id: sanbi_ka
      relation: supports
      locator: 'Male (5-10 clustered 3 mm blooms) vs female (1-3 on 4-10 mm stalks)'
    - source_id: cas1947_ka
      relation: supports
      locator: '5-15 seeds and dioecious pollen limitation'
    - source_id: icraf_ka
      relation: supports
      locator: 'Fruit fly, Phalanta phalanta caterpillar, and 12-seed D. caffra vs 1-3-seed D. zeyheri'
    - source_id: rfc_ka
      relation: supports
      locator: 'Fruit fly pest impact on ripening berries'
  - id: kei-harv-timing-and-ripening
    kind: recommendation
    statement: 'Harvest Kei apple berries approximately 4 months after bloom either just as skin turns bright yellow tinged with green (allowing ~2 weeks room-temperature after-ripening) or fully deep golden-yellow (up to 40-60 mm wide) using thick gauntlet gloves or ground collection beneath a 1 m skirted canopy.'
    applicability:
      conditions: 'Late summer to autumn ripening window (e.g. Oct-Nov in California)'
    quantity:
      property: fruit_development_period
      unit: months
      value: 4
    evidence:
    - source_id: icraf_ka
      relation: supports
      locator: '4 months fruit development after pollination'
    - source_id: growables_ka
      relation: supports
      locator: 'Bright-yellow green-tinged harvest + ~2 wk room-temp ripening; bruise resistance'
    - source_id: sanbi_ka
      relation: supports
      locator: 'Yellow-orange velvety fruit up to 60 mm'
    - source_id: cas1947_ka
      relation: supports
      locator: 'California Oct-Nov harvest after April-May bloom; 16 lb early bush yield'
    - source_id: rfc_ka
      relation: supports
      locator: 'Acid drops while sugar rises to 10-15% at maturity; ground drop & thick gloves'
  - id: kei-harv-processing-safety
    kind: recommendation
    statement: 'Pick immature green berries for acidic pickles, or use fully ripe golden pulp (high vitamin C, natural pectin, and sharp malic/citric acidity; seed-screened and pasteurized at 95 C for 15 min for dairy or bottled sauces) to set firm jams and jellies, discarding pulp/fermented rinse away from desirable seedlings.'
    applicability:
      conditions: 'Kitchen preserve processing and pulp residue disposal'
    quantity:
      property: pulp_pasteurization_temp
      unit: degC
      value: 95
    evidence:
    - source_id: cas1947_ka
      relation: supports
      locator: 'Immature fruit pickling, apricot-like aroma, high jellying/pectin power'
    - source_id: pmc_ka_yogurt
      relation: supports
      locator: 'Seed-free pulper extraction and 95 C 15 min pasteurization'
    - source_id: rfc_ka
      relation: supports
      locator: 'High vitamin C (~2x orange) and strong jellying/acid profile'
    - source_id: icraf_ka
      relation: supports
      locator: 'Herbicidal/inhibitory action of soaked fermented fruit rinse'
---
This procedure covers bloom-stage sex diagnostics, pest checks, spine-safe harvest timing, and preserve processing for [Kei apple](../crops/kei-apple.md).

## 1. Field Diagnostics at Bloom & Mid-Season

- <a id="kei-harv-diagnostic-sex-pests"></a>**Why isn't my mature tree fruiting?** Inspect spring/early-summer blooms (`April–May` in California; `November–December` in South Africa) before blame falls on soil or fertility:[^cas1947_ka][^sanbi_ka]
  - **Male tree (`no fruit possible`):** Clusters of **`5–10` small `~3 mm` stamens-only blooms** with no central green swelling ovary.[^sanbi_ka]
  - **Unpollinated female tree:** Solitary or clusters of **up to `3` flowers on `4–10 mm` stalks** dropping cleanly after petal fall without swelling; graft a male branch onto the crown or plant an upwind male (`1` per `20–30` females).[^sanbi_ka][^cas1947_ka][^growables_ka]
- **Fruit & foliage troubleshooting:**
  - **Soft premature drop with larval tunnels:** Tephritid **fruit flies** (`Ceratitis` / local fruit flies) sting softening golden berries; harvest slightly early or hang bait traps.[^icraf_ka][^rfc_ka]
  - **Leaf skeletonizing / defoliation:** Check for orange-brown spiny caterpillars of the **African leopard butterfly (*Phalanta phalanta*)** in warm African/subtropical ranges.[^icraf_ka]
  - **Seed check against close wild lookalike:** True *D. caffra* fruits carry **`5–15` flat, hairy seeds** arranged in two circles inside orange-yellow velvety skin, separating it from wild *Dovyalis zeyheri* (`1–3` seeds).[^icraf_ka][^cas1947_ka]

## 2. Harvest Spine-Safe & Finish Indoors (If Picked Firm)

- <a id="kei-harv-timing-and-ripening"></a>**Ripening chemistry:** Fruits mature **~4 months after pollination** (e.g., `Oct–Nov` in California).[^icraf_ka][^cas1947_ka] As fruit shifts from firm green to **velvety bright golden-yellow (`25–60 mm` across)**, sugars rise toward `10–15%` and sharp acidity softens noticeably.[^rfc_ka][^sanbi_ka]
- **Two clean harvest methods (wear thick leather gauntlets + long sleeves):**
  1. **Early firm pick (reduces fruit-fly & thorn reach):** Pick berries as skin turns **bright yellow still tinged slightly green** and hold at room temperature for **~2 weeks** until fragrant and yielding; mature sound berries resist bruising and decay remarkably well.[^growables_ka]
  2. **Ripe drop collection:** Spread clean tarps under your **`1 m`-skirted tree** and collect freshly dropped deep-gold berries daily rather than reaching deep between **`40–70 mm` spines**.[^rfc_ka][^icraf_ka] Even small `5 ft` fruiting shrubs have yielded **`~16 lb`** per tree in early orchard trials.[^cas1947_ka]

## 3. Process Pectin-Rich Pulp & Dispose Rinse Safely

- <a id="kei-harv-processing-safety"></a>**Culinary splits by maturity:**
  - **Immature green berries:** Slice and brine/vinegar-cure as crisp tart **pickles**.[^cas1947_ka]
  - **Ripe apricot-aroma fruit:** Halve or run washed ripe fruit through a food mill/pulper to remove the **`5–15` tough flat seeds and bitter/chewy skin**; naturally **high pectin and organic acids** set stiff jellies, jams, and fruit curds easily, while heating strained pulp at **`95 °C` for `15 min`** produces a bright-yellow, shelf-stable yogurt/dessert puree rich in vitamin C (~twice orange concentrations).[^cas1947_ka][^rfc_ka][^pmc_ka_yogurt]
- **Garden waste caution:** Discard fermented fruit pulp and soaking water away from seedbeds or desirable seedlings—fermented Kei apple liquid acts as a natural **herbicide / germination inhibitor**.[^icraf_ka][^rfc_ka]

[^sanbi_ka]: SANBI PlantZAfrica, *Dovyalis caffra* (`https://pza.sanbi.org/dovyalis-caffra`).
[^icraf_ka]: World Agroforestry (ICRAF) Agroforestree Database 4.0, *Dovyalis caffra* (`https://apps.worldagroforestry.org/treedb/AFTPDFS/Dovyalis_caffra.PDF`).
[^cas1947_ka]: C. A. Schroeder, *The Kei Apple*, California Avocado Society 1947 Yearbook, pp. 71–73 (`http://www.avocadosource.com/CAS_Yearbooks/CAS_32_1947/CAS_1947_PG_071-073.pdf`).
[^rfc_ka]: Rare Fruit Club of Western Australia, *Dovyalis caffra* (`https://rarefruitclub.au/wp/fruit-trees/dovyalis-caffra/`).
[^growables_ka]: Growables (compiling Morton *Fruits of Warm Climates* and Fairchild sources), *Kei Apple* (`https://www.growables.org/information/TropicalFruit/KeiApple.htm`).
[^pmc_ka_yogurt]: D. M. Waweru et al., *Effect of Different Formulations and Storage on the Physicochemical, Microbiological, and Organoleptic Characteristics of Dovyalis caffra Fruit Yogurt*, *Foods* / `PMC11675328` (2024) (`https://pmc.ncbi.nlm.nih.gov/articles/PMC11675328/`).
