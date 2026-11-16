---
type: Crop
title: 'Almond mushroom (Agaricus subrufescens)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  category: cultivated-fungi
  scientific_name: 'Agaricus subrufescens Peck'
  aliases:
    - 'Agaricus blazei Murrill sensu Heinemann'
    - 'Agaricus brasiliensis Wasser et al. (nom. illeg.)'
    - 'Agaricus rufotegulis'
    - Sun mushroom
    - Cogumelo do Sol
    - Himematsutake
    - Ji Song Rong
    - Almond Agaricus
    - Royal Sun Agaricus
  taxon_note: 'Cultivated saprotrophic fungus fruiting bodies rather than true plants; type Crop follows Almanac navigation convention.'
  claims:
    - id: alm-fungus-classification
      kind: descriptive
      statement: 'The almond mushroom consists of cultivated basidiomycete fungi fruiting bodies of Agaricus subrufescens Peck (commonly sold under the misapplied name Agaricus blazei sensu Heinemann or invalid later homonym A. brasiliensis) rather than true plants, living heterotrophically as a warm-weather secondary decomposer.'
      evidence:
        - source_id: pmc_subrufescens_review
          relation: supports
        - source_id: pmc_firenzuoli_abm
          relation: qualifies
        - source_id: pmc_subrufescens_biochem
          relation: supports
    - id: alm-almond-aroma-chemistry
      kind: descriptive
      statement: 'Distinctive sweet almond and marzipan aroma and flavor originate from accumulated benzoic acid and volatile benzaldehyde in fruiting bodies and spawn, contrasting with earthy eight-carbon volatiles in Agaricus bisporus.'
      evidence:
        - source_id: pmc_subrufescens_biochem
          relation: supports
        - source_id: cornell_almond_agaricus
          relation: supports
    - id: alm-warm-thermal-profile
      kind: recommendation
      statement: 'Hold spawn run compost around 28 degrees C (range 23 to 30 degrees C; about 82 degrees F) for 13 days before casing and maintain warmer fruiting compost heat near 26 degrees C (about 79 degrees F) with 20 degrees C air and 700 ppm CO2 after a transient 20 degrees C cold shock, noticeably warmer than button mushroom cropping (about 75 to 77 degrees F spawn run and 60 to 66 degrees F fruiting).'
      quantity:
        property: spawn_run_compost_temperature
        value: 28
        unit: degC
      evidence:
        - source_id: pmc_subrufescens_agronomy
          relation: supports
    - id: alm-casing-and-ruffling
      kind: recommendation
      statement: 'In commercial compost trays, apply a 4 cm limed peat casing layer 13 days after spawning and deeply hand-ruffle the casing 8 days later when mycelium surfaces, which improves gas exchange and boosts biological efficiency by 21 percent over 4 flushes; outdoor garden compost beds optionally add 1/2 inch limed peat at 60 percent myceliation or fruit uncased under moist mulch.'
      quantity:
        property: commercial_casing_depth
        value: 4
        unit: cm
      evidence:
        - source_id: pmc_subrufescens_agronomy
          relation: supports
        - source_id: cornell_almond_agaricus
          relation: qualifies
    - id: alm-outdoor-bed-option
      kind: recommendation
      statement: 'Outdoor garden or high-tunnel cultivation succeeds on 5-inch deep decomposed garden compost, spent shiitake sawdust blocks, or composted oyster straw inoculated with 5 percent spawn (1/2 lb per sq ft) on a 6 to 8 inch grid once frost risk passes for 2 to 4 months, avoiding unvalidated leaf-only composts.'
      quantity:
        property: outdoor_bed_spawn_rate
        value: 5
        unit: percent_compost_weight
      evidence:
        - source_id: cornell_almond_agaricus
          relation: supports
    - id: alm-cadmium-bioaccumulation
      kind: descriptive
      statement: 'Agaricus subrufescens hyperaccumulates cadmium strongly (measured 3.84 mg/kg vs up to 1.31 mg/kg in five other cultivated species, and 3 to 35 mg/kg dry weight in literature), concentrating nearly three times as much Cd in the cap (7.65 mg/kg) as in the stipe (2.58 mg/kg), with strong strain divergence between high-uptake J1 and lower-uptake J77.'
      quantity:
        property: comparative_fruiting_cadmium_concentration
        value: 3.84
        unit: mg/kg
      evidence:
        - source_id: pmc_cd_bioaccess
          relation: supports
        - source_id: pmc_cd_tolerance
          relation: supports
        - source_id: pmc_subrufescens_review
          relation: supports
    - id: alm-agaritine-cooking-caution
      kind: recommendation
      statement: 'Cook harvested almond mushrooms thoroughly (such as oil frying or boiling with cooking water discarded) and limit unheated raw consumption or concentrated unstandardized extracts, because dried fruiting bodies carry roughly 1.8 mg/g dry weight phenylhydrazine agaritine (comparable to A. bisporus), concentrated liquid extracts vary widely by strain, and experimental fibrinolytic activity flags caution in hypocoagulable individuals.'
      quantity:
        property: agaritine_dry_weight
        value: 1.8
        unit: mg/g_dw
      evidence:
        - source_id: pmc_subrufescens_review
          relation: supports
        - source_id: pmc_firenzuoli_abm
          relation: supports
        - source_id: vscht_agaritine_cooking
          relation: qualifies
sources:
  - id: pmc_subrufescens_review
    title: 'PMC3730566: Agaricus subrufescens — A review'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3730566/'
  - id: pmc_firenzuoli_abm
    title: 'PMC2249742: The Medicinal Mushroom Agaricus blazei Murrill — Review of Literature and Pharmaco-Toxicological Problems'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2249742/'
  - id: pmc_subrufescens_agronomy
    title: 'PMC7235075: Optimization of cultivation techniques improves the agronomic behavior of Agaricus subrufescens'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7235075/'
  - id: pmc_subrufescens_biochem
    title: 'PMC9224743: Biochemical Approaches on Commercial Strains of Agaricus subrufescens Growing under Two Environmental Cultivation Conditions'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9224743/'
  - id: cornell_almond_agaricus
    title: 'Cornell Small Farms: The ABCs of Almond Agaricus Mushrooms'
    resource: 'https://smallfarms.cornell.edu/2019/07/the-abcs-of-almond-agaricus-mushrooms/'
  - id: pmc_cd_tolerance
    title: 'PMC8060259: Effects of cadmium stress on physiological and nutritional traits of Agaricus brasiliensis J1 and J77'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8060259/'
  - id: pmc_cd_bioaccess
    title: 'PMC12846066: Heavy metal accumulation and gastrointestinal bioaccessibility in six cultivated mushrooms'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12846066/'
  - id: vscht_agaritine_cooking
    title: 'Schulzova et al. (2002): Influence of storage and household processing on the agaritine content of the cultivated Agaricus mushroom'
    resource: 'https://web.vscht.cz/~hajslovj/publications/schuzlova_agaritine_fac_vol19_p853-862.pdf'
---

**Note on organism kingdom:** This Almanac profile covers cultivated **fungi fruiting bodies rather than true plants** (*Agaricus subrufescens* Peck, Phylum Basidiomycota). Using `type: Crop` follows the repository navigation convention while replacing plant root management with secondary-decomposer composting, spawn inoculation, casing humidity/ruffling, and clean-substrate contaminant screening.<a id="alm-fungus-classification"></a>[^pmc_subrufescens_review][^pmc_subrufescens_biochem]

## Overview

Known globally as **almond mushroom** (North America), **Cogumelo do Sol / Sun mushroom** (Brazil), **Himematsutake** (Japan), and **Ji Song Rong** (China), *Agaricus subrufescens* is a warm-season secondary decomposer closely related to *Agaricus bisporus* yet genetically and thermally distinct.[^pmc_subrufescens_review][^pmc_subrufescens_agronomy] North American wild-described *A. subrufescens* and Brazilian commercial isolates share `100%` ITS1+2 sequence identity and are sexually interfertile, leading mycologists to treat *Agaricus blazei* Murrill sensu Heinemann and the invalid later homonym *Agaricus brasiliensis* Wasser et al. as synonyms—though extract literature often uses those older names and *A. subrufescens* lacks standardized commercial F1 hybrid spawn comparable to button-mushroom Horst U-strains.[^pmc_subrufescens_review][^pmc_firenzuoli_abm][^pmc_subrufescens_agronomy]

Unlike white button mushrooms, both fresh mycelium and fruiting bodies carry a pronounced sweet **almond/marzipan fragrance** derived from stored **benzoic acid** and volatile **benzaldehyde**.<a id="alm-almond-aroma-chemistry"></a>[^pmc_subrufescens_biochem][^cornell_almond_agaricus]

## Quick Reference Card

| Field | Guidance | Procedures & Notes |
| --- | --- | --- |
| **Material** | Cultivated basidiomycete fruiting bodies (*Agaricus subrufescens* Peck; syn. *A. blazei* ss. Heinemann), not true plants; secondary-decomposer grain spawn; variable wild-derived strains (no true bred hybrids) | [Establish & Case](../procedures/establish-almond-mushroom.md), [Source Research](../sources/almond-mushroom-research.md) |
| **Substrate & Toxicity Guard** | Commercial ammonia-free cereal straw/poultry manure/gypsum Phase II compost OR outdoor finished garden compost / spent *shiitake* blocks / composted oyster straw; **strictly source low-Cd raw materials** | [Establish Procedure](../procedures/establish-almond-mushroom.md), [Care & Cadmium Hygiene](../procedures/care-for-almond-mushroom.md) |
| **Thermal Window** | Warm-fruiting *Agaricus*: spawn run compost `28 C` (`23–30 C` / `~73–86 F`); brief `20 C` priming shock; harvest/fruiting maintained near **`26 C` (`~79 F`) compost / `20 C` air** (`700 ppm` CO2); frost-free `2–4 mo` outdoors | [Establish Procedure](../procedures/establish-almond-mushroom.md), [Care & Cadmium Hygiene](../procedures/care-for-almond-mushroom.md) |
| **Casing & Ruffling** | Commercial: `4 cm` limed peat casing (`d13`) + deep **hand-ruffling** (`d8` post-casing) boosts BE `+21%`; Outdoor garden beds: optional `1/2 in` hydrated-lime peat casing (`<1% Mg`) at `60%` run or mulch directly | [Establish Procedure](../procedures/establish-almond-mushroom.md) |
| **Diagnostics / Investigate** | Ammonia sensitivity (`NH3` residue kills spawn); wild-strain flush instability / bare casing crusting (resolved via ruffling); dry-cap stalling in sun/wind; high-Cd compost risk (cap stores `3×` more Cd than stipe) | [Care & Cadmium Hygiene](../procedures/care-for-almond-mushroom.md) |
| **Harvest & Storage** | Commercial `~27–29 days` after casing (`85 d` / 4 flushes); outdoor `2–3 wk` rain-triggered flushes; pick small closed buttons (20–70 mm) for firmer keeping or open flat caps (60–150 mm) for grilling/stuffing | [Harvest & Safety](../procedures/harvest-almond-mushroom.md) |
| **Safety, Cd & Agaritine** | Hyperaccumulates **cadmium** (`3.84 mg/kg` vs `<=1.31` in 5 species; literature `3–35 mg/kg DW`); contains **agaritine** (`~1.8 mg/g DW`); cook thoroughly & discard boiling liquid; avoid heavy extract use if hypocoagulable | [Care & Cadmium Hygiene](../procedures/care-for-almond-mushroom.md), [Harvest & Safety](../procedures/harvest-almond-mushroom.md) |
| **Sources & Key Gaps** | Grounded in 7 peer-reviewed PMC reviews/trials plus Cornell Small Farms field guide; lacks standardized spawn-house hybrid catalogs and quantified home-bed soil-Cd transfer budgets | [Source Research](../sources/almond-mushroom-research.md) |

## Thermal Ecology, Cultivation Pathways & Chemical Cautions

1. **Warmer crop cycle than *Agaricus bisporus*:** In controlled chamber trials, *A. subrufescens* runs fastest at **`28 C` (`~82 F`) compost** for `13 days`, responds to a **primordia cold shock down to `20 C`** (a rapid 1-day drop held 4 days finished the crop 3 days faster than gradual `2 C/day` cooling), and then fruits across four flushes over `85 days` with **`26 C` (`~79 F`) compost**, `20 C` air, and `700 ppm` CO2.<a id="alm-warm-thermal-profile"></a>[^pmc_subrufescens_agronomy]
2. **Mandatory commercial casing + ruffling vs optional outdoor bed casing:** Controlled indoor production applies a `4 cm` limed peat casing 13 days after spawning and deeply **hand-ruffles** it once mycelium reaches the surface (`+21%` biological efficiency across flushes 2 and 4 by opening gas exchange).<a id="alm-casing-and-ruffling"></a>[^pmc_subrufescens_agronomy] By contrast, Cornell outdoor/high-tunnel beds (`5 in` deep garden compost or spent shiitake/oyster substrate inoculated at `5%` spawn, planted in `2–4 months` frost-free summer heat under leafy vegetable shade and wet cardboard) can fruit without casing if daily watering holds the compost moist, or add a thin `1/2 in` peat-hydrated lime casing (`<1% Mg`) at `60%` colonization.<a id="alm-outdoor-bed-option"></a>[^cornell_almond_agaricus]
3. **Cadmium bioaccumulation & agaritine:** *A. subrufescens* absorbs and concentrates soil/compost cadmium far more aggressively than *Lentinula* or *Pleurotus* (`3.84 mg/kg` in comparative screening; up to `35 mg/kg DW` in literature), packing `7.65 mg/kg` in caps versus `2.58 mg/kg` in stipes (`~3×` ratio), with brown strain `J1` accumulating markedly more than white strain `J77`.<a id="alm-cadmium-bioaccumulation"></a>[^pmc_cd_bioaccess][^pmc_cd_tolerance][^pmc_subrufescens_review] Meanwhile, fresh-to-dry tissue retains **`~1.8 mg/g` DW agaritine** (on par with button mushrooms), underscoring the value of cooking rather than heavy raw ingestion or unstandardized high-dose medicinal extracts.<a id="alm-agaritine-cooking-caution"></a>[^pmc_subrufescens_review][^pmc_firenzuoli_abm][^vscht_agaritine_cooking]

## Key Procedures

- **[Establish & Case Almond Mushroom](../procedures/establish-almond-mushroom.md)** — Covers both commercial ammonia-free Phase II tray protocols (`28 C` run, protein supplementation, `4 cm` peat + `d8` ruffling, `20 C` induction) and Cornell Small Farms outdoor/high-tunnel summer beds (`5 in` depth, `5%` spawn, spent shiitake/oyster composting).
- **[Care, Ammonia & Heavy-Metal Stewardship](../procedures/care-for-almond-mushroom.md)** — Covers `26 C` warm fruiting airflow (`700 ppm` CO2), mulch hydration (`1–2 drops` squeeze test), strain instability checks, and mandatory clean-substrate cadmium sourcing (`J1` vs `J77`).
- **[Harvest, Benzaldehyde Flavor & Cooking Safety](../procedures/harvest-almond-mushroom.md)** — Picking closed buttons (`20–70 mm`) vs wide caps (`60–150 mm`), managing ~`89–91%` water content, protecting benzaldehyde aroma, and reducing agaritine through cooking.

## Footnotes

[^pmc_subrufescens_review]: Wisitrassameewong et al. (2012) — *Agaricus subrufescens: A review*, *Saudi Journal of Biological Sciences* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC3730566/`).
[^pmc_firenzuoli_abm]: Firenzuoli, Gori & Lombardo (2008) — *The Medicinal Mushroom Agaricus blazei Murrill: Review of Literature and Pharmaco-Toxicological Problems* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC2249742/`).
[^pmc_subrufescens_agronomy]: Pardo-Giménez et al. (2020) — *Optimization of cultivation techniques improves the agronomic behavior of Agaricus subrufescens*, *Scientific Reports* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC7235075/`).
[^pmc_subrufescens_biochem]: Almeida et al. (2022) — *Biochemical Approaches on Commercial Strains of Agaricus subrufescens Growing under Two Environmental Cultivation Conditions*, *Foods* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC9224743/`).
[^cornell_almond_agaricus]: Mary Ellen Kozak, Cornell Small Farms Program — *The ABC's of Almond Agaricus Mushrooms* (`https://smallfarms.cornell.edu/2019/07/the-abcs-of-almond-agaricus-mushrooms/`).
[^pmc_cd_tolerance]: Liu et al. (2021) — *Effects of Cd stress on physiological and agronomic traits of Agaricus brasiliensis J1 and J77*, *Scientific Reports* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC8060259/`).
[^pmc_cd_bioaccess]: Liu et al. (2026) — *Cadmium accumulation and gastrointestinal bioaccessibility across six cultivated mushrooms* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC12846066/`).
[^vscht_agaritine_cooking]: Schulzova et al. (2002) — *Influence of storage and household processing on the agaritine content of the cultivated Agaricus mushroom*, *Food Additives & Contaminants* 19(9):853–862 (`https://web.vscht.cz/~hajslovj/publications/schuzlova_agaritine_fac_vol19_p853-862.pdf`).
