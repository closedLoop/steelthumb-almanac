---
type: Crop
title: Cashew
description: 'Drought-hardy tropical evergreen nut and pseudo-fruit tree (Anacardium occidentale) propagated by softwood grafting on poor, sloping, well-drained soils; yields two incompatible harvest streams—highly perishable swollen cashew apples (~90% fruit weight) and kidney-shaped raw nuts whose honeycomb shell contains caustic vesicant CNSL (anacardic acids and cardol related to urushiol) requiring outdoor ventilated high-heat roasting or steaming before safe shelling.'
status: draft
sources:
- id: grin-cashew
  title: 'USDA ARS GRIN-Global: Anacardium occidentale L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3060
- id: fao-cashew-india
  title: 'Integrated Production Practices of Cashew in India (Bhaskara Rao, FAO RAP)'
  resource: https://www.fao.org/4/ac451e/ac451e04.htm
- id: fao-minor-oil-cashew
  title: 'Cashew Processing and Thermal Shelling Specifications (FAO Minor Oil Crops)'
  resource: https://www.fao.org/4/x5043e/x5043e06.htm
- id: fao-nandi-cashew
  title: 'Cashew Nut Nutritional Quality, Vitamin C in Cashew Apple, and CNSL Composition (Nandi, FAO RAP)'
  resource: https://www.fao.org/4/ac451e/ac451e0b.htm
- id: embrapa-cnsl
  title: 'Researchers Extract Antimicrobial Substances from Cashew Nut Shell (Embrapa Tropical Agroindustry)'
  resource: https://www.embrapa.br/en/busca-de-noticias/-/noticia/43218047/researchers-extract-antimicrobial-substance-from-cashew-nut-shell
- id: pmc-cnsl-toxicity
  title: 'Acute Toxicity, Dermal Burns, and Chemical Pneumonitis from Cashew Nut Shell Liquid (PMC4759998)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC4759998/
- id: pmc-kerala-occupational
  title: 'Occupational Contact Dermatitis and Respiratory Illness Among Cashew Shelling Workers (PMC11606556)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11606556/
- id: pmc-apple-postharvest
  title: 'Postharvest Physiology, Perishability, and Cold-Storage Potential of Cashew Apple (Gutierrez-Paz et al., PMC11311269, 2024)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11311269/
- id: usda-mattison-2017
  title: 'Cashew Allergen Persistence Across Heat and Enzymatic Processing (Mattison, USDA ARS, 2017)'
  resource: https://www.ars.usda.gov/research/publications/publication/?seqNo115=338604
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cashew-site-propagation
    kind: recommendation
    statement: 'Establish drought-hardy Anacardium occidentale on sunny, deep, well-drained poor or sloping soils (avoiding waterlogging) using clonal softwood grafts (~70% success) rather than shallow-anchored air-layers; space trees 7.5 x 7.5 m or 8 x 8 m (or 4 x 4 m thinned later to 8 x 8 m; 10 x 5 m hedgerows) in 60 x 60 x 60 cm pits with the graft union kept >=5 cm above ground.'
    applicability:
      conditions: 'Frost-free dry-season tropics with distinct rain-free flowering/fruiting periods'
    quantity:
      property: softwood graft union clearance above finished soil grade
      value: 5
      unit: cm
      basis: 'FAO India minimum planting clearance to avoid scion rooting and collar rot'
    evidence:
    - source_id: grin-cashew
      relation: supports
      locator: 'Accepted taxon Anacardium occidentale L. (Anacardiaceae)'
    - source_id: fao-cashew-india
      relation: supports
      locator: '70% softwood grafting vs weak air-layer anchorage; 7.5-8 m / 4x4->8x8 / 10x5 m layouts; 60 cm pits; >=5 cm union height'
  - id: cashew-canopy-pests
    kind: recommendation
    statement: 'Train young grafted trees to a single clear trunk of 0.75-1.0 m height (topping canopies at 4-5 m), fertilize mature bearing trees near FAO India benchmarks (~500:125:125 g NPK/tree/year), treat pruning wounds with 10% Bordeaux paste, and scout flushes and bark for tea mosquito bug (Helopeltis antonii) and cashew stem/root borer (Plocaederus ferrugineus).'
    applicability:
      conditions: 'Young-tree framework training and bearing orchard protection'
    quantity:
      property: target mature canopy topping height for accessible management
      min: 4.0
      max: 5.0
      unit: m
      basis: 'FAO India clear-trunk (0.75-1.0 m) + compact topping range'
    evidence:
    - source_id: fao-cashew-india
      relation: supports
      locator: '0.75-1.0 m clear trunk, 4-5 m canopy height, 10% Bordeaux paste, 500:125:125 g NPK, Helopeltis & Plocaederus control'
  - id: cashew-dual-harvest-perishability
    kind: descriptive
    statement: 'Cashew produces two physiologically opposite harvest organs on one pedicel: the non-climacteric juicy swollen cashew apple (~90% of fresh fruit weight, >80% moisture, ~240 mg/100 g vitamin C) that rots within hours on warm soil (~90% field waste unless picked daily from the tree and cooled near 0-5 C for ~14-20 days), and the true kidney-shaped nut collected weekly off dry ground once mature (water-sink maturity check) and sun-dried from ~25% moisture down to <=8-9% for stable inshell storage.'
    applicability:
      conditions: 'Split harvesting and cooling for edible cashew apple vs raw inshell nut preservation'
    quantity:
      property: target raw inshell nut storage moisture ceiling after drying
      value: 8
      unit: '%'
      basis: 'FAO Minor Oil Crops (~8% moisture; FAO India <=9%) storage standard prior to roasting'
    evidence:
    - source_id: fao-cashew-india
      relation: supports
      locator: 'Daily apple harvest vs weekly fallen-nut pickup, water-float check, and <9% nut drying'
    - source_id: fao-minor-oil-cashew
      relation: supports
      locator: 'Sun-drying inshell nuts to ~8% moisture prior to processing'
    - source_id: fao-nandi-cashew
      relation: supports
      locator: 'Cashew apple ~240 mg/100 g vitamin C vs kernel protein/lipid profile'
    - source_id: pmc-apple-postharvest
      relation: supports
      locator: 'Non-climacteric apple (~90% weight, >80% water, ~90% loss rate) extending to 15-20 d @ 5 C or ~2 wk @ 0-1.7 C'
  - id: cashew-cnsl-critical-hazard
    kind: recommendation
    statement: 'CRITICAL CHEMICAL BURN AND FUME HAZARD: Raw cashew nut honeycomb shells contain caustic/vesicant cashew nutshell liquid (CNSL—~60%+ anacardic acids plus cardol/cardanol structurally related to poison-ivy urushiol) that causes severe dermal burns, mucosal blistering, occupational dermatitis, and toxic fume chemical pneumonitis; NEVER bite, crack, or shell raw cashews with bare hands, NEVER roast or burn shells indoors without outdoor industrial containment and fume exhaust, and clearly separate the safe eaten raw/juiced cashew apple from heat-processed/steamed kernels—noting heat-processed kernels retain systemic IgE tree-nut allergens.'
    applicability:
      conditions: 'All home, farmstead, and commercial nut handling, thermal CNSL neutralization, shelling, and consumption'
    quantity:
      property: industrial drum/oil high-heat roasting temperature freeing and carbonizing caustic CNSL
      min: 180
      max: 185
      unit: '°C'
      basis: 'FAO Minor Oil Crops oil-bath / thermal roasting temperature (outdoor ventilated equipment only)'
    evidence:
    - source_id: pmc-cnsl-toxicity
      relation: supports
      locator: 'Severe dermal/mucosal caustic burns and chemical pneumonitis from raw CNSL and indoor smoke inhalation'
    - source_id: pmc-kerala-occupational
      relation: supports
      locator: 'Hand/forearm corrosive dermatitis and lung toxicity among unprotected shellers'
    - source_id: embrapa-cnsl
      relation: supports
      locator: 'Anacardic acid shell composition and toxic smoke release during uncontrolled burning'
    - source_id: fao-nandi-cashew
      relation: supports
      locator: '~60%+ anacardic acid + cardol CNSL fraction vs safe kernel and apple pulp'
    - source_id: fao-minor-oil-cashew
      relation: supports
      locator: '180-185 C controlled thermal roasting and steaming prior to kernel extraction'
    - source_id: usda-mattison-2017
      relation: supports
      locator: 'Thermal-resistant IgE cashew kernel allergens (distinct from caustic shell CNSL)'
---

Cashew (*Anacardium occidentale* L.) is a sprawling tropical evergreen tree in Anacardiaceae—the same family as mango, pistachio, and poison ivy—renowned for drought hardiness on poor soils and an extraordinary dual harvest of swollen accessory **cashew apples** and kidney-shaped **inshell nuts**[^grin-cashew][^fao-cashew-india][^pmc-cnsl-toxicity].

## Drought-Hardy Establishment and Softwood Grafting

<a id="cashew-site-propagation"></a>
Cashew sends deep taproots through infertile, rocky, or sloping sandy laterites in seasonally dry frost-free tropics, though roots decline rapidly under standing waterlogging[^fao-cashew-india]. Commercial groves rely on **softwood-grafted clonal cultivars** (~70% propagation success and strong taproot anchorage, avoiding wind-prone shallow air-layers) planted in **60 × 60 × 60 cm** pits at **7.5 × 7.5 m** or **8 × 8 m** (or **4 × 4 m** thinned later to 8 × 8 m, and **10 × 5 m** hedge rows) with the **graft union held >=5 cm above finished soil grade**[^fao-cashew-india].

## Canopy Shaping, Fertility, and Stem Borer Watch

<a id="cashew-canopy-pests"></a>
Train young grafted canopies to a **single clean trunk of 0.75–1.0 m** below primary scaffolds and top mature trees at **4–5 m** for manageable picking and spray access, brushing pruning cuts with **10% Bordeaux paste**[^fao-cashew-india]. Bearing orchards typically step nutrition toward **500 g N : 125 g P₂O₅ : 125 g K₂O/tree/year** while scouting flushes and panicles for **tea mosquito bug** (*Helopeltis antonii*) necrosis and basal bark/collar frass from **cashew stem and root borer** (*Plocaederus ferrugineus*)[^fao-cashew-india].

## Opposing Harvest Timelines: Daily Apple vs. Dry Nut

<a id="cashew-dual-harvest-perishability"></a>
*Anacardium occidentale* links two products with completely opposite perishability on a single fruit stalk[^fao-cashew-india][^pmc-apple-postharvest]:
- **Cashew apple (swollen pedicel, ~90% fresh weight)**: Non-climacteric, >80% moisture, and rich in vitamin C (~240 mg/100 g), yet extremely delicate and bruised upon dropping (~90% postharvest waste where unchilled)[^fao-nandi-cashew][^pmc-apple-postharvest]. Pick firm fresh apples **daily** directly from the canopy (twisting the dry nut cleanly off) for immediate eating, tannin-clarified juicing, or refrigerated holding (`15–20 days at 5 °C`, or `~2 weeks at 0–1.7 °C`)[^fao-cashew-india][^pmc-apple-postharvest].
- **Raw inshell cashew nut**: Mature nuts drop naturally onto clear ground; gather **weekly** in dry season (more often if rain starts), verify full kernel fill by water-sink maturity testing, and sun-dry inshell nuts from ~25% down to **<=8–9% moisture** for stable dry storage[^fao-cashew-india][^fao-minor-oil-cashew].

## CRITICAL SAFETY: Caustic CNSL in Raw Shells vs. Safe Apples & Roasted Kernels

<a id="cashew-cnsl-critical-hazard"></a>
Treat **raw, unroasted cashew shells as hazardous caustic material**:
- The spongy outer mesocarp ("honeycomb shell") contains **cashew nutshell liquid (CNSL)** composed largely of **anacardic acids (~60%+) and cardol/cardanol**—vesicant alkylphenols structurally related to **poison-ivy urushiol**[^fao-nandi-cashew][^pmc-cnsl-toxicity][^embrapa-cnsl].
- **NEVER bite, crack, or peel a raw cashew shell with teeth or bare hands**, and **NEVER roast or burn raw shells indoors** without industrial outdoor containment and local exhaust ventilation: direct contact inflicts severe chemical skin and mucosal burns plus painful dermatitis blisters, while uncontrolled shell smoke produces toxic aerosol fumes causing **chemical pneumonitis**[^pmc-cnsl-toxicity][^pmc-kerala-occupational][^embrapa-cnsl].
- **Processing contrast**: Safe edible **"raw" commercial cashews are never truly unheated out of the shell**—true raw inshell nuts require **controlled outdoor high-heat oil/drum roasting (~180–185 °C)** or commercial **steam-roasting + centrifugation**, hand/glove protection (or calcium hydroxide/ash barrier work with closed nitrile/heavy PPE in small-scale runs), and kernel heating/peeling before kernels touch food[^fao-minor-oil-cashew][^pmc-kerala-occupational]. By contrast, the **juicy swollen cashew apple above the shell does not contain caustic CNSL** and is eaten fresh or pressed safely once separated cleanly from the nut stalk[^fao-nandi-cashew][^pmc-apple-postharvest].
- **Persistent tree-nut allergy caveat**: Unlike phenolic shell CNSL removed by roasting/steaming, **cashew kernel proteins remain potent IgE food allergens** even after heat roasting and industrial processing[^usda-mattison-2017].

## Quick Reference

| Aspect | Specification / Key Action |
| --- | --- |
| Material | Clonal softwood-grafted ***Anacardium occidentale*** (~70% take, deep taproot anchorage; avoid shallow-rooted air-layers); select cultivars adapted to dry-season fruiting. |
| Site / Soil / Climate | Frost-free seasonally dry tropics; deep **well-drained sandy/lateritic or sloping poor soils**, zero standing waterlogging. |
| Planting / Spacing | `60 × 60 × 60 cm` pits; space **7.5 × 7.5 m** or **8 × 8 m** (or `4 × 4 m -> 8 × 8 m` thin-out; `10 × 5 m` hedges); maintain graft union **>=5 cm** above grade. |
| Care / Pruning / Nutrition | Train **0.75–1.0 m** single clean trunk, cap height at **4–5 m**, dress wounds with **10% Bordeaux paste**; mature feed **~500:125:125 g NPK/tree/yr**. |
| Diagnostics / Investigate | **Black necrotic shoot tips & blossom dieback** = tea mosquito bug (*Helopeltis antonii*); **oozing gum & wood frass at basal collar** = lethal cashew stem/root borer (*Plocaederus ferrugineus*); **floating dry inshell nuts in water test** = immature/hollow kernels; **sudden collapse after soggy monsoon** = waterlogged root rot / low-set graft union. |
| Harvest & Postharvest | Pick **daily off tree** for fragile non-climacteric **cashew apples** (chill **0–5 °C** immediately for up to 2–3 wk, or press fresh); pick **fallen nuts weekly**, sun-dry to **<=8–9% moisture**. |
| CRITICAL SAFETY / Toxins | **DO NOT crack raw shells with bare hands/teeth or roast indoors!** Honeycomb shell holds caustic/vesicant **CNSL** (anacardic acids/cardol -> chemical burns, blistering dermatitis, toxic fume pneumonitis). Process shells ONLY via ventilated **outdoor ~180–185 °C roasting or steam extraction** with full PPE; note **cashew apples are CNSL-free**, whereas **roasted kernels still trigger severe IgE cashew nut allergy**. |
| Sources / Gaps | Grounded in GRIN, FAO (`ac451e04`, `x5043e06`, `ac451e0b`), Embrapa CNSL research, USDA ARS allergen study (Mattison 2017), Gutiérrez-Paz et al. 2024, and clinical/occupational CNSL toxicology (`PMC4759998`, `PMC11606556`); exact soil pH micronutrient maps and small-farm steam-boiler pressure specs remain light. See [Cashew Research Sources](../sources/cashew-research.md). |

## Procedures

- [Establishing Grafted Cashew Orchards on Drought-Prone Uplands](../procedures/establish-cashew.md)
- [Dual Harvest of Perishable Cashew Apples and Dry Inshell Nuts, plus Pest Diagnostics](../procedures/harvest-cashew.md)
- [Safe Outdoor High-Heat CNSL Roasting, Shelling PPE, and Allergen Separation in Cashew](../procedures/process-cashew-cnsl.md)

[^grin-cashew]: [USDA ARS GRIN-Global: Anacardium occidentale L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3060)
[^fao-cashew-india]: [Integrated Production Practices of Cashew in India (Bhaskara Rao, FAO RAP)](https://www.fao.org/4/ac451e/ac451e04.htm)
[^fao-minor-oil-cashew]: [Cashew Processing and Thermal Shelling Specifications (FAO Minor Oil Crops)](https://www.fao.org/4/x5043e/x5043e06.htm)
[^fao-nandi-cashew]: [Cashew Nut Nutritional Quality, Vitamin C in Cashew Apple, and CNSL Composition (Nandi, FAO RAP)](https://www.fao.org/4/ac451e/ac451e0b.htm)
[^embrapa-cnsl]: [Researchers Extract Antimicrobial Substances from Cashew Nut Shell (Embrapa Tropical Agroindustry)](https://www.embrapa.br/en/busca-de-noticias/-/noticia/43218047/researchers-extract-antimicrobial-substance-from-cashew-nut-shell)
[^pmc-cnsl-toxicity]: [Acute Toxicity, Dermal Burns, and Chemical Pneumonitis from Cashew Nut Shell Liquid (PMC4759998)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4759998/)
[^pmc-kerala-occupational]: [Occupational Contact Dermatitis and Respiratory Illness Among Cashew Shelling Workers (PMC11606556)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11606556/)
[^pmc-apple-postharvest]: [Postharvest Physiology, Perishability, and Cold-Storage Potential of Cashew Apple (Gutierrez-Paz et al., PMC11311269, 2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11311269/)
[^usda-mattison-2017]: [Cashew Allergen Persistence Across Heat and Enzymatic Processing (Mattison, USDA ARS, 2017)](https://www.ars.usda.gov/research/publications/publication/?seqNo115=338604)
