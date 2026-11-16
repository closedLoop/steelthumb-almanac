---
type: Source
title: 'Agave Food Cultivars Research Notes and Source Appraisal'
description: 'Verified botanical, frost-physiology, sap-toxicology, and carbohydrate-hydrolysis literature supporting edible Agave production.'
status: draft
sources:
  - id: grin_agave_tequilana
    title: 'USDA-ARS GRIN-Global: Agave tequilana F.A.C. Weber'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=1738'
  - id: grin_agave_salmiana
    title: 'USDA-ARS GRIN-Global: Agave salmiana Otto ex Salm-Dyck'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=1727'
  - id: ucdavis_agave
    title: 'UC Davis / UC ANR: Guidelines for Agave Selection and Production in California (Aug 2023)'
    resource: 'https://watermanagement.ucdavis.edu/application/files/5616/9263/8368/Guidelines_for_selection_and_production_of_Agave_in_California_V5.pdf'
  - id: rhs_agave
    title: 'Royal Horticultural Society (RHS): How to Grow Agave'
    resource: 'https://www.rhs.org.uk/plants/agave'
  - id: pmc_agave_burn
    title: 'Ontiveros & Minns (2021): Agave Sap Dermatitis and Puncture Arthrotomy (PMC8143809)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8143809/'
  - id: frontiers_aguamiel
    title: 'Peralta-Garcia et al. (2020): Evolution of Aguamiel Sugar Profile and Fermentation (Frontiers in Nutrition)'
    resource: 'https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2020.566950/full'
  - id: pmc_agave_syrup
    title: 'Saraiva et al. (2022): Agave Fructan Hydrolysis and Syrup Processing (PMC9222424)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9222424/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
---

# Agave Food Cultivars Research Notes

Source synthesis supporting [Agave Food Cultivars](../crops/agave-food-cultivars.md), [Establishing Agave Offset Pups](../procedures/establish-agave-food-cultivars.md), and [Harvesting Agave Pina and Aguamiel](../procedures/harvest-agave-food-cultivars.md).

## Source Matrix

| Source ID | Origin & Scope | Primary Contributions |
| --- | --- | --- |
| `grin_agave_tequilana` | USDA-ARS GRIN-Global taxonomy | Accepted taxonomy for blue tequila agave (*Agave tequilana*, Asparagaceae)[^grin_agave_tequilana] |
| `grin_agave_salmiana` | USDA-ARS GRIN-Global taxonomy | Accepted taxonomy for giant pulque agave (*Agave salmiana*, Asparagaceae)[^grin_agave_salmiana] |
| `ucdavis_agave` | UC Davis Water Management / UC ANR (2023) | Species frost tolerances (*tequilana* <32-36 F vs *salmiana*/*americana* 23-24 F), 10-30 d offset wound callusing, year 6-8 *quiote* removal & *jima*, year 7-10 *cajete* sap harvest, DO naming law[^ucdavis_agave] |
| `rhs_agave` | Royal Horticultural Society cultivation guide | Full sun, sharp mineral drainage, gravel mulching away from crowns, winter-wet collar rot prevention[^rhs_agave] |
| `pmc_agave_burn` | Peer-reviewed clinical case & toxicology (PMC8143809) | Mechanism of "agave burn" dermatitis via calcium oxalate raphides + steroidal saponins in sap, trimmer aerosol danger, spine joint puncture arthrotomy risk[^pmc_agave_burn] |
| `frontiers_aguamiel` | *Frontiers in Nutrition* (Peralta-Garcia et al. 2020) | 12-14 h scraping intervals, fresh sucrose 54-147 g/L + fructans, native *Leuconostoc*/yeast fermentation lowering pH 7-9 -> 3.5-5[^frontiers_aguamiel] |
| `pmc_agave_syrup` | Peer-reviewed syrup engineering review (PMC9222424) | Thermal/acid/enzymatic cleavage of agavins (71.86-92.13% fructose) and ~4.4 kg head per 1 kg 70% TRS syrup[^pmc_agave_syrup] |

## Physiological & Legal Distinctions

- **Fructan *piña* vs. sucrose *aguamiel*:** *A. tequilana* harvests store non-sweet polymers (*agavins*) demanding sustained heat/acid hydrolysis to liberate fructose, whereas *A. salmiana* sap (*aguamiel*) oozes pre-mobilized soluble sucrose alongside fructans but turns acidic within hours unless boiled[^pmc_agave_syrup][^frontiers_aguamiel].
- **Appellation vs. crop identity:** UC Davis stresses that Tequila, Mezcal, and Bacanora are protected geographic Designations of Origin in Mexico; non-Mexican harvests produce agave syrup, *aguamiel* honey, or "Agave Spirits" rather than legally bearing protected regional spirit names[^ucdavis_agave].

## Evidence Gaps

- **Backyard pressure-cooker *piña* conversion protocols:** Exact small-batch acid/temperature schedules for home hydrolysis (avoiding burnt off-flavors/HMF formation) without industrial autoclaves or exogenous inulinase remain under-documented in open extension guides.
- **Exact soil pH & planting-density ranges:** UC Davis specifies coarse drainage, pup sizes, and frost limits cleanly, while standardized orchard spacing and pH tolerances across all California soil classes need quantitative extension field trials.

## References

[^grin_agave_tequilana]: [USDA-ARS GRIN-Global Taxonomy Detail: Agave tequilana F.A.C. Weber](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=1738)
[^grin_agave_salmiana]: [USDA-ARS GRIN-Global Taxonomy Detail: Agave salmiana Otto ex Salm-Dyck](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=1727)
[^ucdavis_agave]: [UC Davis / UC ANR: Guidelines for Agave Selection and Production in California (August 2023)](https://watermanagement.ucdavis.edu/application/files/5616/9263/8368/Guidelines_for_selection_and_production_of_Agave_in_California_V5.pdf)
[^rhs_agave]: [Royal Horticultural Society (RHS): How to Grow Agave](https://www.rhs.org.uk/plants/agave)
[^pmc_agave_burn]: [Ontiveros & Minns (2021): Agave Sap Dermatitis and Arthrotomy (PMC8143809)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8143809/)
[^frontiers_aguamiel]: [Peralta-Garcia et al. (2020): Evolution of Aguamiel Sugar Profile During Fermentation (Frontiers in Nutrition)](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2020.566950/full)
[^pmc_agave_syrup]: [Saraiva et al. (2022): Agave Fructan Hydrolysis and Syrup Processing (PMC9222424)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9222424/)
