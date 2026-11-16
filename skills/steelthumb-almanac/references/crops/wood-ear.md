---
type: Crop
title: 'Wood ear mushroom (Auricularia heimuer, A. cornea, A. auricula-judae)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  category: cultivated-fungi
  scientific_name: 'Auricularia heimuer F. Wu, B.K. Cui & Y.C. Dai / Auricularia cornea Ehrenb. / Auricularia auricula-judae (Bull.) Quel.'
  aliases:
    - Wood ear
    - Black fungus
    - Cloud ear
    - Heimuer
    - Maomuer
    - Hairy wood ear
    - Judas ear
    - Mu er
  taxon_note: 'Cultivated primary wood-decay basidiomycete fungi fruiting bodies rather than true plants; type Crop follows Almanac navigation convention.'
  claims:
    - id: wea-fungus-taxonomy-complex
      kind: descriptive
      statement: 'Cultivated wood ear mushrooms are saprotrophic basidiomycete fungi fruiting bodies (not true plants) spanning distinct species: East Asian cultivated black wood ear (Heimuer) is Auricularia heimuer, warmer hairy wood ear (Maomuer, long misnamed A. polytricha) is Auricularia cornea, and true Auricularia auricula-judae is a European wild/regional species.'
      evidence:
        - source_id: pmc_auricularia_phylogeny
          relation: supports
        - source_id: pmc_heimuer_review
          relation: supports
    - id: wea-primary-wood-decomposer
      kind: descriptive
      statement: 'Unlike secondary-decomposer Agaricus species grown on Phase II composted manure plus casing layers, Auricularia species are primary wood-decay fungi digesting sterilized supplemented hardwood sawdust (cellulose 35 to 45 percent, hemicellulose 20 to 30 percent, lignin 15 to 20 percent) or freshly cut dormant hardwood logs, shifting optimal substrate C:N ratio from 20:1 in mycelium run to 30 to 40:1 in fruiting.'
      quantity:
        property: mycelial_optimum_cn_ratio
        value: 20
        unit: carbon_to_nitrogen_ratio
      evidence:
        - source_id: pmc_heimuer_review
          relation: supports
        - source_id: pmc_cornea_bag
          relation: supports
        - source_id: fieldforest_wood_ear_log
          relation: supports
    - id: wea-sawdust-bag-pinning
      kind: recommendation
      statement: 'Autoclave supplemented hardwood sawdust bags at 121 degrees C, incubate in the dark near 28 degrees C for full colonization, cut vertical slits or V-pores ~2 cm apart, apply an optional 15 to 20 degrees C 3-day cool shock, and fruit at 22 to 28 degrees C under misty 85 to 90 percent RH, light (such as 2000 lux 12h cycles), and fresh ventilation.'
      quantity:
        property: fruiting_relative_humidity
        min: 85
        max: 90
        unit: percent_rh
      evidence:
        - source_id: pmc_cornea_bag
          relation: supports
        - source_id: pmc_hybrid_auricularia
          relation: supports
    - id: wea-hardwood-log-method
      kind: recommendation
      statement: 'For outdoor log cultivation, rest dormant-cut 3 to 8 inch diameter hardwood logs 2 to 8 weeks, drill 1-inch deep diamond-spaced holes for waxed plug or sawdust spawn without waxing cut log ends, rest off ground in shade sheltered from woodpeckers, and provide 1 inch of weekly rain or irrigation (95 percent RH if fruiting logs indoors).'
      quantity:
        property: outdoor_log_weekly_water
        value: 1
        unit: inch_per_week
      evidence:
        - source_id: fieldforest_wood_ear_log
          relation: supports
    - id: wea-bongkrekic-soaking-hazard
      kind: recommendation
      statement: 'Never soak dried wood ear mushrooms in water at room temperature for prolonged periods (more than 24 hours, overnight in warm weather, or several days), because Burkholderia gladioli pv. cocovenenans grows at 30 to 37 degrees C and generates bongkrekic acid at 22 to 30 degrees C—an odorless, heat-stable fatal toxin (up to 50 to 60 percent case fatality) that boiling cannot destroy; soak briefly before cooking or soak under refrigeration and discard questionable batches.'
      quantity:
        property: b_cocovenenans_toxin_production_temp
        min: 22
        max: 30
        unit: degC
      evidence:
        - source_id: cfs_bongkrekic_acid
          relation: supports
        - source_id: pmc_bongkrekic_case
          relation: supports
    - id: wea-gyromitra-false-morel-distinction
      kind: descriptive
      statement: 'Keep cultivated gelatinous hardwood-anchored Auricularia wood ears cleanly distinct from wild soil/duff spring false morels (Gyromitra esculenta, G. venenata, and Verpa bohemica), which form wrinkled brain-like brown ascocarps on hollow chambered stems, are not commercially wood-cultivated, and produce volatile gyromitrin (909 to 11,237 mg/kg dried in tested French isolates) metabolized to toxic monomethylhydrazine (MMH).'
      evidence:
        - source_id: fda_bad_bug_book
          relation: supports
        - source_id: pmc_gyromitra_als
          relation: supports
        - source_id: psu_preserve
          relation: qualifies
sources:
  - id: pmc_auricularia_phylogeny
    title: 'PMC8625027: Global Diversity and Updated Phylogeny of Auricularia (Auriculariales, Basidiomycota)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8625027/'
  - id: pmc_heimuer_review
    title: 'PMC9685806: Research progress of Auricularia heimuer on cultivation physiology and molecular biology'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9685806/'
  - id: pmc_cornea_bag
    title: 'PMC9942997: Modeling cultivation substrate of Auricularia cornea Native to Iran'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9942997/'
  - id: pmc_hybrid_auricularia
    title: 'PMC10643175: Interspecies hybridization between Auricularia cornea and Auricularia heimuer'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10643175/'
  - id: fieldforest_wood_ear_log
    title: 'Field and Forest Products: How to Grow Wood Ear Mushrooms on Logs'
    resource: 'https://fieldforest.net/how-to-grow-wood-ear-mushrooms-on-logs/'
  - id: cfs_bongkrekic_acid
    title: 'Hong Kong Centre for Food Safety (2024): Bongkrekic Acid — Uncommon but Fatal Toxin in Certain Foods'
    resource: 'https://www.cfs.gov.hk/english/multimedia/multimedia_pub/multimedia_pub_fsf_213_01.html'
  - id: pmc_bongkrekic_case
    title: 'PMC11661036: Fatal bongkrekic acid poisoning caused by Auricularia auricula soaked for 5 days at room temperature'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11661036/'
  - id: fda_bad_bug_book
    title: 'US FDA Bad Bug Book (2nd Ed.): Gyromitrin and Mushroom Toxins'
    resource: 'https://www.fda.gov/media/83271/download'
  - id: pmc_gyromitra_als
    title: 'PMC11103407: False morels (Gyromitra esculenta and G. venenata), gyromitrin, and NAT2 acetylation'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11103407/'
  - id: psu_preserve
    title: 'Penn State Extension: Preparing and Preserving Mushrooms'
    resource: 'https://extension.psu.edu/preparing-and-preserving-mushrooms'
---

**Note on organism kingdom:** This Almanac profile covers cultivated **fungi fruiting bodies rather than true plants** (*Auricularia* spp., Phylum Basidiomycota). Using `type: Crop` follows the repository navigation convention while replacing soil seeding and root fertilization with sterile hardwood sawdust blocks, dormant deciduous log inoculation, misted pinning humidity, and strict rehydration food safety.<a id="wea-fungus-taxonomy-complex"></a>[^pmc_auricularia_phylogeny][^pmc_heimuer_review]

## Overview

Commercial and culinary **wood ear** (black fungus, cloud ear) production centers on primary wood-decaying jelly fungi in the genus *Auricularia*:[^pmc_heimuer_review]
- ***Auricularia heimuer*** (`Heimuer`): the main commercial Chinese black wood ear (more than `7.06 million metric tons` in 2020), separated phylogenetically and microscopically from European *A. auricula-judae*.[^pmc_auricularia_phylogeny][^pmc_heimuer_review]
- ***Auricularia cornea*** (`Maomuer`): the warmer, velvety/hairy wood ear (including albino/white cultivars) misidentified as *A. polytricha* for over a century (true *A. polytricha* equals *A. nigricans*).[^pmc_auricularia_phylogeny][^pmc_cornea_bag]
- ***Auricularia auricula-judae***: strictly European species (with North American wild kin *A. angiospermarum* / *A. americana*) often used loosely in older Western supplier catalogs.[^pmc_auricularia_phylogeny][^fieldforest_wood_ear_log]

Unlike compost-loving *Agaricus bisporus* and *A. subrufescens*, *Auricularia* species are **primary lignocellulose decomposers** that grow on uncomposted hardwood sawdust (supplemented with cereal bran/corn cob and sterilized—**no manure composting and no casing layer**) or freshly cut dormant hardwood logs.[^pmc_heimuer_review][^pmc_cornea_bag][^fieldforest_wood_ear_log]

## Quick Reference Card

| Field | Guidance | Procedures & Notes |
| --- | --- | --- |
| **Material** | Cultivated basidiomycete fruiting bodies (*Auricularia heimuer*, *A. cornea*, *A. auricula-judae*), not true plants; propagated via sterilized sawdust/plug spawn; no manure compost or peat casing needed | [Establish Bags & Logs](../procedures/establish-wood-ear.md), [Source Research](../sources/wood-ear-research.md) |
| **Substrate & Logs** | Primary decomposer of hardwood (`35–45%` cellulose, `20–30%` hemicellulose, `15–20%` lignin); bag model `70%` beech sawdust + `30%` wheat bran (`1%` CaCO3, `pH 6.5–7.0`, `58–70%` water, `121 C` autoclave); C:N `20:1` spawn run -> `30–40:1` fruiting | [Establish Procedure](../procedures/establish-wood-ear.md) |
| **Spawn Run & Pinning** | Sawdust bags: dark run `~28 C` (`19.7 d`), cut slits / `V`-pores `~2 cm` apart, optional `15–20 C` 3-day cool shock, fruit at `22–28 C`, `85–90% RH` misting + `2000 lux` 12h light + ventilation; Logs: dormant hardwood `3–8 in`, `1 in/wk` water (`95% RH` indoor forcing) | [Establish Procedure](../procedures/establish-wood-ear.md), [Care & Pinning](../procedures/care-for-wood-ear.md) |
| **Care & Sanitation** | Autoclaving (`121 C`) is primary defense against *Trichoderma*, *Penicillium*, *Aspergillus*, *Neurospora*, *Alternaria*, and *Mucor*; shed-type hanging bags give cleaner fruit than open ground beds; screen woodpeckers on outdoor logs | [Care & Pinning](../procedures/care-for-wood-ear.md) |
| **Diagnostics / Investigate** | Competitor green/pink/black molds in bags (sterilization/seal breach); distorted, red, or rotten ears (stagnant water/temperature stress); dry stalled logs in drought (resume after rain/soak); toxic brain-capped wild *Gyromitra* false morel lookalike check | [Care & Pinning](../procedures/care-for-wood-ear.md), [Harvest & Safety](../procedures/harvest-wood-ear.md) |
| **Harvest & Storage** | Twist mature gelatinous ear clusters from base (`7–9 d` post-slitting pin emergence), brush debris, cook fresh sliced or thoroughly dehydrate for dry sealed storage | [Harvest & Safety](../procedures/harvest-wood-ear.md) |
| **Safety, Bongkrekic Acid & Gyromitra** | **CRITICAL:** NEVER soak dried wood ear >24h or overnight at room temp (*Burkholderia cocovenenans* makes **heat-stable fatal bongkrekic acid** at `22–30 C` that boiling CANNOT destroy—soak briefly or inside refrigerator); never forage wild brain-capped spring *Gyromitra* false morels (volatile gyromitrin -> MMH) | [Harvest & Safety](../procedures/harvest-wood-ear.md) |
| **Sources & Key Gaps** | Anchored in multi-gene phylogeny, peer-reviewed bag cultivation trials, Field & Forest log guide, Hong Kong CFS / fatal BA case report, FDA *Bad Bug Book*, and French *Gyromitra* LC/MS analysis; strain-specific *A. heimuer* cold/warm climate yield curves remain thin in English literature | [Source Research](../sources/wood-ear-research.md) |

## Primary-Decomposer Biology & Dual Growing Systems

As primary white-rot wood decomposers, *Auricularia* hyphae secrete ligninolytic and cellulolytic enzymes directly into **sterilized hardwood sawdust + bran substrates** (`C:N 20:1` mycelial phase / `30–40:1` fruiting phase)<a id="wea-primary-wood-decomposer"></a>[^pmc_heimuer_review][^pmc_cornea_bag] or dormant deciduous bolts.<a id="wea-hardwood-log-method"></a>[^fieldforest_wood_ear_log] Because nutrient-rich grain/bran bags lack selective compost microbes, **steam sterilization at `121 C` (`90–120 min`)** and clean pore slitting replace *Agaricus* Phase I/II pasteurization.[^pmc_heimuer_review][^pmc_cornea_bag][^pmc_hybrid_auricularia] At pinning, fruiting bodies are thin, exposed gelatinous structures that depend on **continuous high misted humidity (`85–90% RH` in bag rooms; `95% RH` for indoor logs)** balanced by fresh air exchange and light (`~2000 lux` `12 h/day`) so ears neither desiccate nor rot cleanly.<a id="wea-sawdust-bag-pinning"></a>[^pmc_cornea_bag][^pmc_hybrid_auricularia][^fieldforest_wood_ear_log]

## Food Safety & Lookalike Safeguards

1. **Bongkrekic acid prevention (`rehydration hygiene`):** Dried wood ear (`Auricularia`) implicated in fatal outbreaks of *Burkholderia gladioli* pv. *cocovenenans* poisoning had been **left soaking at ambient temperatures for more than 1–2 days (up to 5 days)**.<a id="wea-bongkrekic-soaking-hazard"></a>[^cfs_bongkrekic_acid][^pmc_bongkrekic_case] Because *B. cocovenenans* synthesizes **bongkrekic acid** optimally at `22–30 C` and the toxin is **tasteless, odorless, and heat-stable** (withstanding thorough boiling and stir-frying), prevention hinges strictly on short pre-cook soaking in clean water, **refrigerated overnight soaking**, and discarding any soaked batch held at room temperature or turning slimy.[^cfs_bongkrekic_acid][^pmc_bongkrekic_case]
2. **Absolute separation from wild *Gyromitra* false morels:** Cultivated *Auricularia* ears grow anchored laterally on hardwood logs or sawdust bags as smooth-to-veined rubbery cups/ear flaps.[^pmc_cornea_bag][^fieldforest_wood_ear_log] Wild spring **false morels** (*Gyromitra esculenta*, *G. venenata*, *Verpa bohemica*) are uncultivated terrestrial/duff spring ascomycetes bearing **wrinkled, brain-lobed reddish-brown caps over hollow/chambered stems**.<a id="wea-gyromitra-false-morel-distinction"></a>[^fda_bad_bug_book][^pmc_gyromitra_als] Toxic *Gyromitra* species carry `909–11,237 mg/kg` DW **gyromitrin** (hydrazine metabolized to monomethylhydrazine `MMH`, causing gastrointestinal onset at `~6 h`, hepatic/CNS seizure toxicity, `2–4%` acute lethality in FDA records, and potential genotoxicity)—never confuse wild terrestrial morel/false-morel lookalikes with cultivated wood ears, and do not trust casual home cooking or air-drying to detoxify foraged wild *Gyromitra*.[^fda_bad_bug_book][^pmc_gyromitra_als][^psu_preserve]

## Key Procedures

- **[Establish Wood Ear on Sawdust Bags & Hardwood Logs](../procedures/establish-wood-ear.md)** — Covers sterile supplemented sawdust bag formulation (`70:30` sawdust:bran vs commercial mixed formulas, `121 C` autoclave, `28 C` run, `V`-pores & cool shock) and dormant `3–8 in` deciduous log drilling/waxing (`2–8 wk` rest).
- **[Care, Misting Humidity & Contamination Control](../procedures/care-for-wood-ear.md)** — Covers `85–90% RH` misting/ventilation/light (`2000 lux`), shed-hanging vs open-ground modes, bag mold exclusion (*Trichoderma*, *Neurospora*, etc.), red/rotten ear prevention, and weekly log watering (`1 in/wk`).
- **[Harvest, Drying, Safe Rehydration & *Gyromitra* Separation](../procedures/harvest-wood-ear.md)** — Covers harvest twist/trim, thorough dehydration, zero-exception cold/quick rehydration rules against **bongkrekic acid**, thorough cooking, and morphological/toxin separation from wild *Gyromitra*.

## Footnotes

[^pmc_auricularia_phylogeny]: Wu et al. (2021) — *Global Diversity and Updated Phylogeny of Auricularia (Auriculariales, Basidiomycota)* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC8625027/`).
[^pmc_heimuer_review]: Zhang & Wang (2022) — *Research progress of Auricularia heimuer on cultivation physiology and molecular biology* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC9685806/`).
[^pmc_cornea_bag]: Jahedi et al. (2023) — *Modeling cultivation substrate of Auricularia cornea Native to Iran* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC9942997/`).
[^pmc_hybrid_auricularia]: Qian et al. (2023) — *Interspecies hybridization between Auricularia cornea and Auricularia heimuer* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC10643175/`).
[^fieldforest_wood_ear_log]: Field & Forest Products — *How to Grow Wood Ear Mushrooms on Logs* (`https://fieldforest.net/how-to-grow-wood-ear-mushrooms-on-logs/`).
[^cfs_bongkrekic_acid]: Hong Kong Centre for Food Safety (2024) — *Bongkrekic Acid — Uncommon but Fatal Toxin in Certain Foods* (`https://www.cfs.gov.hk/english/multimedia/multimedia_pub/multimedia_pub_fsf_213_01.html`).
[^pmc_bongkrekic_case]: Shi et al. (2024) — *Fatal bongkrekic acid poisoning caused by Auricularia auricula soaked for 5 days at room temperature* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC11661036/`).
[^fda_bad_bug_book]: US FDA *Bad Bug Book* (2nd Ed.) — *Gyromitrin and Mushroom Toxins* (`https://www.fda.gov/media/83271/download`).
[^pmc_gyromitra_als]: Lagrange et al. (2024) — *False morels (Gyromitra esculenta and G. venenata), gyromitrin, and NAT2 acetylation* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC11103407/`).
[^psu_preserve]: Penn State Extension — *Preparing and Preserving Mushrooms* (`https://extension.psu.edu/preparing-and-preserving-mushrooms`).
