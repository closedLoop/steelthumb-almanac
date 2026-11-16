---
id: /crops/water-bamboo-zizania-latifolia.md
title: 'Water Bamboo / Jiaobai (Zizania latifolia with Ustilago esculenta)'
type: Crop
status: draft
taxonomy:
  kingdom: Plantae
  family: Poaceae
  genus: Zizania
  species: Zizania latifolia
common_names:
  - water bamboo
  - jiaobai
  - makomo-dake
  - Manchurian wild rice
  - gau sun
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_group: aquatic-and-specialty
  links:
    establish: /procedures/establish-water-bamboo-zizania-latifolia.md
    harvest: /procedures/harvest-water-bamboo-zizania-latifolia.md
    research: /sources/water-bamboo-zizania-latifolia-research.md
  claims:
    - id: wb-ustilago-esculenta-symbiosis-and-strains
      kind: descriptive
      statement: >-
        Edible water bamboo (Zizania latifolia) only swells into a tender,
        edible white stem gall when colonized systemically by a cultivated
        non-sporulating MT strain of the smut endophyte Ustilago esculenta;
        plants lacking the fungus bolt and flower normally without swelling
        ("male jiaobai"), while T-type strains or stress-triggered sporulation
        fill stems with inedible dark black teliospores ("grey jiaobai").
      evidence:
        - source_id: usda-grin-zizania-latifolia
          relation: supports
          note: Establishes Zizania latifolia (Griseb.) Turcz. ex Stapf in Poaceae.
        - source_id: pmc-ustilago-genome
          relation: supports
          note: Documents obligate ~2000-year domestication with U. esculenta and breakdown into grey or male jiaobai under environmental or fungicide stress.
        - source_id: pmc-mt-vs-t-strains
          relation: supports
          note: Separates sporulation-defective MT strains (producing clean white jiaobai galls) from T strains (producing black teliospore grey jiaobai).
    - id: wb-never-hot-water-treat-vegetative-only
      kind: recommendation
      statement: >-
        Propagate culinary jiaobai strictly by dividing verified
        MT-symbiotic vegetative rhizomes and tillers (selecting single-season
        lines like 'Tangxiajiao' or double-season 'Zhejiao' cultivars), and
        NEVER apply hot-water thermotherapy, prolonged heat > 30 °C, or
        systemic fungicides to stock: gall swelling requires 21–27 °C, whereas
        temperatures above 30 °C or below 15 °C disrupt the Ustilago esculenta
        endophyte and revert clones into non-swelling flowering plants.
      quantity:
        property: gall_initiation_temperature
        min: 21
        max: 27
        unit: degC
      evidence:
        - source_id: pmc-temp-symbiotic-loss
          relation: supports
          note: Proves optimal 21–27 °C gall formation and shows > 30 °C or < 15 °C interrupts endophyte development into non-swelling male jiaobai.
        - source_id: pmc-ustilago-genome
          relation: supports
          note: Confirms temperature extremes, drought, high radiation, or unsuitable fungicides destabilize symbiosis.
        - source_id: pmc-jiaobai-cultivars-harvest
          relation: supports
          note: Documents vegetatively maintained single-season ('Tangxiajiao') and double-season ('Zhejiao 1/3/7/8') commercial lines.
    - id: wb-invasive-bans-and-quarantine
      kind: recommendation
      statement: >-
        Treat Zizania latifolia as a high-risk invasive wetland perennial and
        obey strict national quarantine bans before importing, planting, or
        moving rhizomes: US importation of Z. latifolia stems is prohibited to
        protect native North American wild rice (Z. aquatica, Z. palustris)
        and California's > 16,000-acre wild rice crop from Ustilago esculenta
        smut, while escaping rhizome mats reach 3.5–4 m tall, uproot into
        floating islands in deep water, and choke shallow freshwater ecosystems.
      evidence:
        - source_id: cdfa-zizania-rating
          relation: supports
          note: Documents US stem import prohibition protecting > 16,000 acres of CA wild rice, 1991 Modesto plot destruction, and 2017 Riverside interception.
        - source_id: eppo-zizania-pra
          relation: supports
          note: Assesses rapid rhizome spread, 4 m monoculture canopies, and aquatic ecosystem displacement risks.
        - source_id: iucn-gisd-zizania
          relation: supports
          note: Profiles invasive wetland spread via persistent rhizome fragments.
        - source_id: ufl-ifas-zizania
          relation: supports
          note: Evaluates high ecological invasion risk in warm wetlands.
        - source_id: plantpono-zizania
          relation: supports
          note: Rates invasive weed risk and confirms full-sun sensitivity (shade suppression).
        - source_id: riparias-zizania
          relation: supports
          note: Confirms up to 4 m shallow-water clonal mats, frost tolerance, shade sensitivity, and confusion with Typha spp.
        - source_id: pmc-floating-mat-uprooting
          relation: supports
          note: Documents buoyancy uprooting and floating-mat raft dispersal under overly deep water.
    - id: wb-harvest-before-spores-and-chill
      kind: recommendation
      statement: >-
        Harvest swollen culms promptly as outer leaf sheaths crack to expose
        roughly 1 cm of clean bright-white swollen stem tissue—before internal
        smut hyphae differentiate into black teliospores—pre-cool promptly to
        4 °C core temperature in polyethylene bags (avoiding -1.8 °C freezing
        injury), cull unopened grey-spore stems intact, and cook stems grown
        in open pond water thoroughly to eliminate waterborne parasite risk.
      quantity:
        property: exposed_white_stem_harvest_cue
        value: 1
        unit: cm
      evidence:
        - source_id: pmc-jiaobai-cultivars-harvest
          relation: supports
          note: Defines maturity index where fresh culms expose ~1 cm of white tissue from the outer sheath (91.0–94.6% moisture, 4.0–7.3% TSS).
        - source_id: pmc-jiaobai-cooling-storage
          relation: supports
          note: Shows room-temp lignification in 2–3 days, preservation at 4 °C in polyethylene bags, and cellular freeze damage at -1.8 °C.
        - source_id: pmc-mt-vs-t-strains
          relation: supports
          note: Distinguishes edible clean white MT culms from inedible black-spore grey jiaobai.
        - source_id: pmc-fasciolopsis-review
          relation: supports
          note: Grounds thermal cooking precautions for wetland crops harvested from open snail-bearing ponds.
sources:
  - id: usda-grin-zizania-latifolia
    title: 'GRIN-Global: Zizania latifolia (Griseb.) Turcz. ex Stapf taxonomy (#42268)'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=42268
  - id: cdfa-zizania-rating
    title: 'California Dept. of Food and Agriculture (CDFA): Zizania latifolia pest rating profile'
    resource: https://blogs.cdfa.ca.gov/Section3162/?tag=zizania-latifolia
  - id: eppo-zizania-pra
    title: 'EPPO Pest Risk Analysis: Zizania latifolia'
    resource: https://pra.eppo.int/pra/798afcdd-a12a-40bb-9859-1d0f1b4c8172
  - id: iucn-gisd-zizania
    title: 'IUCN Global Invasive Species Database: Zizania latifolia'
    resource: https://www.iucngisd.org/gisd/pdf.php?sc=866
  - id: ufl-ifas-zizania
    title: 'UF/IFAS Assessment of Non-Native Plants: Zizania latifolia'
    resource: https://assessment.ifas.ufl.edu/assessments/zizania-latifolia/
  - id: plantpono-zizania
    title: 'Plant Pono (HPWRA): Zizania latifolia risk assessment'
    resource: https://plantpono.org/hpwra/zizania-latifolia/
  - id: riparias-zizania
    title: 'RIPARIAS Invasive Species Factsheet: Zizania latifolia'
    resource: https://www.riparias.be/964/download
  - id: pmc-floating-mat-uprooting
    title: 'PMC (2023): Water depth uprooting and floating-mat formation in Zizania latifolia'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10007199/
  - id: pmc-ustilago-genome
    title: 'Ye et al. (2017): Genome and symbiotic domestication of Ustilago esculenta in jiaobai'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5726479/
  - id: pmc-mt-vs-t-strains
    title: 'Zhang et al. (2017): MT vs T strains of Ustilago esculenta in white vs grey jiaobai'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5719756/
  - id: pmc-temp-symbiotic-loss
    title: 'Wang et al. (2021): Temperature limits (21–27 °C vs > 30 °C) breaking Zizania-Ustilago symbiosis'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8199642/
  - id: pmc-jiaobai-cultivars-harvest
    title: 'Hu et al. (2024): Single vs double-season jiaobai cultivars and ~1 cm harvest index'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10778467/
  - id: pmc-jiaobai-cooling-storage
    title: 'Tang et al. (2024): Pre-cooling (4 °C) and postharvest shelf life of water bamboo'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11510961/
  - id: pmc-fasciolopsis-review
    title: 'Wu et al. (2020): Fasciolopsis buski transmission on freshwater vegetables'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7695077/
---

# Water Bamboo / *Jiaobai* (*Zizania latifolia* with *Ustilago esculenta*)

Water bamboo (*Zizania latifolia* [Griseb.] Turcz. ex Stapf, Poaceae) is a tall perennial wetland grass domesticated across East Asia for tender white swollen stem galls induced by a benign non-sporulating fungal endophyte (*Ustilago esculenta* MT strain)[^usda-grin-zizania-latifolia][^pmc-ustilago-genome][^pmc-mt-vs-t-strains]. Because it carries a grass smut capable of threatening native North American wild rice (*Zizania* spp.) and spreads aggressively via 3.5–4 m clonal rhizome mats, it is subject to **strict US import prohibitions and quarantine bans**[^cdfa-zizania-rating][^riparias-zizania].

## Quick Reference

| Topic | Operational Guidance | Linked Docs & Notes |
|---|---|---|
| **Material** | Verified **MT-infected vegetative rhizome divisions** from proven cultivars (e.g., single-season `'Tangxiajiao'`; double-season `'Zhejiao 1'`, `'Zhejiao 3'`, `'Zhejiao 7'`, `'Zhejiao 8'`); NEVER grow from seed (`male jiaobai` loses fungus) | [Symbiosis claim](#wb-ustilago-esculenta-symbiosis-and-strains); [Research notes](../sources/water-bamboo-zizania-latifolia-research.md) |
| **Site / Soil / Substrate** | Permitted locations only: full-sun, shallow, calm watertight basins or lined paddies with rich silt/loam bed; keep shallow enough to anchor rhizomes cleanly against floating-mat uprooting; avoid heavy shade | Frost-tolerant rhizomes once dormant, but gall initiation requires `21–27 °C`[^pmc-temp-symbiotic-loss][^riparias-zizania] |
| **Planting / Spacing / Propagules** | Divide dormant vegetative rhizomes with healthy tillers; **NEVER hot-water treat or fungicide-drench propagules** (`> 30 °C` breaks symbiosis!); maintain stable water and avoid drought/heat shock | Full workflow in [Establish water bamboo](../procedures/establish-water-bamboo-zizania-latifolia.md) |
| **Care / Sanitation / Containment** | Enforce impenetrable rhizome liners and zero wetland outflow; pull tall weeds shading basal stools; monitor water depth so heavy stools do not buoyantly uproot | Avoid excessive nitrogen/stress shifting MT endophyte into dark *grey jiaobai*[^pmc-ustilago-genome] |
| **Diagnostics / Investigate** | Tall sterile flowering clumps with thin woody stems -> lost symbiosis (`male jiaobai` from `> 30 °C` heat, fungicide, or seed stock—rogue out); cut culms streaked with black powdery spores -> T-strain/stress *grey jiaobai* (cull intact without dispersing spores); creeping cattail-like pond escapes -> lookalike check against *Typha* spp. | Temperature & strain guide below[^pmc-temp-symbiotic-loss][^pmc-mt-vs-t-strains] |
| **Harvest & Postharvest / Preparation** | Harvest when outer leaf sheath splits to expose **~1 cm of swollen white culm**; room-temp quality drops within `2–3` days via lignification—pre-cool immediately to `4 °C` in polyethylene bags (do NOT freeze at `-1.8 °C`) | Full workflow in [Harvest water bamboo](../procedures/harvest-water-bamboo-zizania-latifolia.md) |
| **Safety / Biosecurity / Food Prep** | **QUARANTINE**: US import/possession of live smut-infected stems banned (`Z. aquatica` / `Z. palustris` protection); peel outer sheaths, wash well, and cook shoots from open ponds against *Fasciolopsis buski*; discard powdery black *grey jiaobai* gently outdoors | [Quarantine claim](#wb-invasive-bans-and-quarantine); open-pond fluke caution[^cdfa-zizania-rating][^pmc-fasciolopsis-review] |
| **Sources & Gaps** | Strong USDA/CDFA/EPPO/IUCN quarantine data, fungal genomics, `21–27 °C` thermal breakdown thresholds, `~1 cm` harvest cue, and `4 °C` cooling kinetics; missing open-access exact hill spacing (cm), fertilizer kg/ha rates, and inaccessible PubMed clinical pneumonitis case text | [Water bamboo research](../sources/water-bamboo-zizania-latifolia-research.md) |

## *Ustilago esculenta* Symbiosis and Phenotype Split

<a id="wb-ustilago-esculenta-symbiosis-and-strains"></a>
Edible water bamboo (*Zizania latifolia*) only swells into a tender, edible white stem gall when colonized systemically by a cultivated non-sporulating MT strain of the smut endophyte *Ustilago esculenta*; plants lacking the fungus bolt and flower normally without swelling (`"male jiaobai"`), while T-type strains or stress-triggered sporulation fill stems with inedible dark black teliospores (`"grey jiaobai"`)[^usda-grin-zizania-latifolia][^pmc-ustilago-genome][^pmc-mt-vs-t-strains].

## Propagule Rules: Vegetative Divisions Only, Zero Heat Treatment

<a id="wb-never-hot-water-treat-vegetative-only"></a>
Propagate culinary *jiaobai* strictly by dividing verified MT-symbiotic vegetative rhizomes and tillers (selecting single-season lines like `'Tangxiajiao'` or double-season `'Zhejiao'` cultivars), and **NEVER apply hot-water thermotherapy, prolonged heat `> 30 °C`, or systemic fungicides to stock**: gall swelling requires `21–27 °C`, whereas temperatures above `30 °C` or below `15 °C` disrupt the *Ustilago esculenta* endophyte and revert clones into non-swelling flowering plants[^pmc-temp-symbiotic-loss][^pmc-ustilago-genome][^pmc-jiaobai-cultivars-harvest].

| Phenotype | Cause | Stem Appearance & Culinary Value | Grower Action |
|---|---|---|---|
| **White *Jiaobai* (MT strain)** | Healthy symbiotic MT-type *U. esculenta* + `21–27 °C` calm water | Crisp, uniform, bright white swollen culm (`~1 cm` exposed at harvest); premium culinary texture | Divide and vegetatively maintain best stools[^pmc-mt-vs-t-strains][^pmc-jiaobai-cultivars-harvest] |
| **Grey *Jiaobai* (T strain / stress)** | T-type fungal lineage or environmental stress switching hyphae into teliospores | Cross-section marbled or packed with black smut powder; gritty/inedible | Rogue affected tillers intact; seal and discard away from wild grasses[^pmc-mt-vs-t-strains][^pmc-ustilago-genome] |
| **Male *Jiaobai* (uninfected)** | Seed-raised plant, `> 30 °C` heat shock, or fungicide loss of endophyte | Slender non-swollen stem that bolts into tall sterile or fertile panicles | Rogue immediately; cannot swell in future cycles[^pmc-ustilago-genome][^pmc-temp-symbiotic-loss] |

## Quarantine Prohibitions & Wetland Containment

<a id="wb-invasive-bans-and-quarantine"></a>
Treat *Zizania latifolia* as a high-risk invasive wetland perennial and obey strict national quarantine bans before importing, planting, or moving rhizomes: US importation of *Z. latifolia* stems is prohibited to protect native North American wild rice (*Z. aquatica*, *Z. palustris*) and California's `> 16,000-acre` wild rice crop from *Ustilago esculenta* smut, while escaping rhizome mats reach `3.5–4 m` tall, uproot into floating islands in deep water, and choke shallow freshwater ecosystems[^cdfa-zizania-rating][^eppo-zizania-pra][^iucn-gisd-zizania][^ufl-ifas-zizania][^plantpono-zizania][^riparias-zizania][^pmc-floating-mat-uprooting].

## Harvest Window & Postharvest Cooling

<a id="wb-harvest-before-spores-and-chill"></a>
Harvest swollen culms promptly as outer leaf sheaths crack to expose roughly `1 cm` of clean bright-white swollen stem tissue—before internal smut hyphae differentiate into black teliospores—pre-cool promptly to `4 °C` core temperature in polyethylene bags (avoiding `-1.8 °C` freezing injury), cull unopened grey-spore stems intact, and cook stems grown in open pond water thoroughly to eliminate waterborne parasite risk[^pmc-jiaobai-cultivars-harvest][^pmc-jiaobai-cooling-storage][^pmc-mt-vs-t-strains][^pmc-fasciolopsis-review].

For lawful container/paddy setup and protecting the fungal symbiosis, follow [Establish water bamboo](../procedures/establish-water-bamboo-zizania-latifolia.md); for harvest cueing and `4 °C` cold-chain handling, follow [Harvest water bamboo](../procedures/harvest-water-bamboo-zizania-latifolia.md).

[^usda-grin-zizania-latifolia]: USDA-ARS GRIN-Global Taxon #42268 (*Zizania latifolia*) — https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=42268
[^cdfa-zizania-rating]: CDFA Pest Rating Profile (*Zizania latifolia*) — https://blogs.cdfa.ca.gov/Section3162/?tag=zizania-latifolia
[^eppo-zizania-pra]: EPPO Pest Risk Analysis (*Zizania latifolia*) — https://pra.eppo.int/pra/798afcdd-a12a-40bb-9859-1d0f1b4c8172
[^iucn-gisd-zizania]: IUCN Global Invasive Species Database (*Zizania latifolia*) — https://www.iucngisd.org/gisd/pdf.php?sc=866
[^ufl-ifas-zizania]: UF/IFAS Assessment (*Zizania latifolia*) — https://assessment.ifas.ufl.edu/assessments/zizania-latifolia/
[^plantpono-zizania]: Plant Pono HPWRA (*Zizania latifolia*) — https://plantpono.org/hpwra/zizania-latifolia/
[^riparias-zizania]: RIPARIAS Invasive Factsheet (*Zizania latifolia*) — https://www.riparias.be/964/download
[^pmc-floating-mat-uprooting]: PMC10007199 (2023) Water depth uprooting & floating mats — https://pmc.ncbi.nlm.nih.gov/articles/PMC10007199/
[^pmc-ustilago-genome]: Ye et al. (2017), PMC5726479 — https://pmc.ncbi.nlm.nih.gov/articles/PMC5726479/
[^pmc-mt-vs-t-strains]: Zhang et al. (2017), PMC5719756 — https://pmc.ncbi.nlm.nih.gov/articles/PMC5719756/
[^pmc-temp-symbiotic-loss]: Wang et al. (2021), PMC8199642 — https://pmc.ncbi.nlm.nih.gov/articles/PMC8199642/
[^pmc-jiaobai-cultivars-harvest]: Hu et al. (2024), PMC10778467 — https://pmc.ncbi.nlm.nih.gov/articles/PMC10778467/
[^pmc-jiaobai-cooling-storage]: Tang et al. (2024), PMC11510961 — https://pmc.ncbi.nlm.nih.gov/articles/PMC11510961/
[^pmc-fasciolopsis-review]: Wu et al. (2020), PMC7695077 — https://pmc.ncbi.nlm.nih.gov/articles/PMC7695077/
