---
type: Crop
title: 'Agave Food Cultivars'
description: 'Long-lived xerophytic monocarpic rosettes (Agave tequilana, A. salmiana, A. americana) cultivated from cured offset pups on sharp-draining soils for thermally hydrolyzed pina fructan syrup or aguamiel sap.'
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
  category: aquatic-and-specialty
  taxon: 'Agave tequilana F.A.C. Weber, Agave salmiana Otto ex Salm-Dyck, and Agave americana L.'
  claims:
    - id: agave-taxonomy-and-roles
      kind: descriptive
      statement: 'Culinary and sweetener agaves (Asparagaceae) center on Agave tequilana for fructan-rich pina heads and cold-hardier pulque/aguamiel lineages such as A. salmiana and A. americana grown across semiarid frost-moderated sites.'
      applicability:
        conditions: 'Arid, Mediterranean, and subtropical sunlit hillsides; commercial DO labels Tequila/Mezcal remain legally tied to protected Mexican regions.'
      evidence:
        - source_id: grin_agave_tequilana
          relation: supports
          locator: 'Taxon record 1738 (Agave tequilana, Asparagaceae)'
        - source_id: grin_agave_salmiana
          relation: supports
          locator: 'Taxon record 1727 (Agave salmiana, Asparagaceae)'
        - source_id: ucdavis_agave
          relation: supports
          locator: 'California species selection and Designation of Origin labeling rules'
    - id: agave-drainage-and-frost-bounds
      kind: recommendation
      statement: 'Site agaves in full sun on sharp-draining gravelly or sandy-loam slopes with good cold-air drainage—preventing stagnant winter soil moisture—and match species to frost exposure, since A. tequilana suffers injury below ~0-2 C (32-36 F) whereas A. salmiana and A. americana tolerate down to roughly -4 to -5 C (23-24 F).'
      quantity:
        property: cold_injury_threshold_salmiana
        unit: F
        min: 23
        max: 24
        basis: 'Lower survival bound for mature A. salmiana/americana compared with ~32-36 F sensitivity in A. tequilana'
      applicability:
        conditions: 'Young nursery plants and poorly drained winter wet clay suffer frost and collar rot far earlier than established dry-crowned plants.'
      evidence:
        - source_id: rhs_agave
          relation: supports
          locator: 'Sharp drainage, gravel mulches, and winter-wet rot risk'
        - source_id: ucdavis_agave
          relation: supports
          locator: 'Species frost tolerance profiles and air-drainage site guidance'
    - id: agave-pup-curing-establishment
      kind: recommendation
      statement: 'Propagate true-to-type cultivars from vigorous rhizomatous basal offsets (hijuelos) cured in open air/sunlight for 10-30 days after severing so basal wounds callus cleanly before transplanting into bare fast-draining soil.'
      quantity:
        property: offset_curing_duration
        unit: day
        min: 10
        max: 30
        basis: 'Sun-curing interval for dug rhizome/offset cuts (10-30 d A. angustifolia, 20-30 d A. salmiana)'
      applicability:
        conditions: 'Planting uncallused wet offsets directly into damp ground invites bacterial/fungal soft rot.'
      evidence:
        - source_id: ucdavis_agave
          relation: supports
          locator: 'Offset harvesting, nursery size classes, and 10-30 day sun exposure before planting'
    - id: agave-raw-sap-oxalate-saponin-burn
      kind: descriptive
      statement: 'Raw agave sap from cut leaves, stems, and pinas contains steroidal saponins and sharp calcium oxalate raphide crystals that cause acute irritant, vesiculopapular, and purpuric contact dermatitis ("agave burn"), while rigid apical spines can inflict deep penetrating joint wounds.'
      applicability:
        conditions: 'Pruning, weeding, trimming kiotes/leaves, or carving aguamiel pockets without impermeable PPE or eye shields.'
      evidence:
        - source_id: pmc_agave_burn
          relation: supports
          locator: 'Calcium oxalate raphide crystal and saponin acute dermatitis plus spine arthrotomy case'
    - id: agave-pina-thermal-hydrolysis
      kind: descriptive
      statement: 'Harvested agave pina cores store non-digestible polymer fructans (agavins) rather than free sugar; cooking/steaming or acid/enzymatic hydrolysis cleaves these fructans into free fructose-dominant syrup (71.9-92.1% fructose), converting roughly 4.4 kg of raw pina into 1 kg of 70% total-reducing-sugar syrup.'
      quantity:
        property: syrup_fructose_fraction
        unit: percent
        min: 71.86
        max: 92.13
        basis: 'Fructose share of hydrolyzed total sugars in commercial/processed agave syrup'
      applicability:
        conditions: 'Requires cutting the emerging flower stalk (quiote) 4-7 months prior to jima harvest around year 6-8 to trap fructans inside the pina.'
      evidence:
        - source_id: pmc_agave_syrup
          relation: supports
          locator: 'Thermal/enzymatic fructan hydrolysis ratios (4.4 kg head -> 1 kg 70% TRS syrup) and fructose purity'
        - source_id: ucdavis_agave
          relation: supports
          locator: 'Quiote removal 4-7 months before year 6-8 jimado harvest'
    - id: agave-aguamiel-scraping-fermentation
      kind: descriptive
      statement: 'In mature 7-10 year pulque/aguamiel agaves (such as A. salmiana and A. americana), removing the flower meristem and scraping the central cavity (cajete/raspado) yields pooled aguamiel every 12-14 hours containing 54-147 g/L sucrose plus soluble fructans, which native Leuconostoc and yeasts ferment within hours, dropping pH from 7-9 down to 3.5-5.'
      quantity:
        property: aguamiel_sucrose_concentration
        unit: g/L
        min: 54
        max: 147
        basis: 'Fresh scraped-cavity aguamiel sucrose range prior to microbial fermentation'
      applicability:
        conditions: 'Sap must be collected hygienically every ~12 hours and boiled promptly to stabilize sweet agave honey (miel de maguey) rather than souring.'
      evidence:
        - source_id: frontiers_aguamiel
          relation: supports
          locator: '12-14 hour scraping intervals, sucrose/fructan content, and pH 7-9 to 3.5-5 fermentation'
        - source_id: ucdavis_agave
          relation: supports
          locator: 'Year 7-10 cavity carving (tlachiquero) and multi-month aguamiel yield window'
---

# Agave Food Cultivars

<a id="agave-taxonomy-and-roles"></a>**Food and sweetener agaves** belong to the family Asparagaceae and center on two distinct traditional harvest lineages: blue highland fructan-core crops led by *Agave tequilana* F.A.C. Weber, harvested by trimming leaves down to the swollen stem core (*piña*) after multi-year vegetative growth, and giant cool-hardy sap (*aguamiel*) agaves such as *Agave salmiana* Otto ex Salm-Dyck and *Agave americana* L.[^grin_agave_tequilana][^grin_agave_salmiana][^ucdavis_agave]. Both pathways demand long-horizon patience (6-10 years in open ground before reproductive maturity) and strict protective handling against caustic raw sap and terminal spines[^ucdavis_agave][^pmc_agave_burn].

See linked procedures for [Establishing Agave Offset Pups in Sharp-Draining Arid Beds](../procedures/establish-agave-food-cultivars.md) and [Jima Pina Hydrolysis and Aguamiel Sap Harvesting with Dermatologic PPE](../procedures/harvest-agave-food-cultivars.md), plus the source compilation in [Agave Food Cultivars Research Notes](../sources/agave-food-cultivars-research.md).

## Quick Reference

| Topic | Operational Guidance | Key Constraints / Evidence |
| --- | --- | --- |
| **Material** | Clonal basal offsets (*hijuelos*) of *A. tequilana* (fructan *piña*), *A. salmiana*, and *A. americana* (*aguamiel* sap)[^grin_agave_tequilana][^grin_agave_salmiana][^ucdavis_agave] | True-to-type clonal offsets avoid seed segregation; observe DO naming rules outside protected Mexican appellations[^ucdavis_agave] |
| **Site / Soil / Frost** | Full sun, gravelly/coarse fast-draining slopes with cold-air drainage[^rhs_agave][^ucdavis_agave] | *A. tequilana* suffers <0-2 C (32-36 F); *A. salmiana*/*americana* survive down to ~-4 to -5 C (23-24 F); winter-wet clay rots crowns[^ucdavis_agave][^rhs_agave] |
| **Planting / Curing** | Sever offset pups cleanly and air-/sun-cure fresh basal wounds **10-30 days** until dry-callused before setting into dry mineral soil[^ucdavis_agave] | Plant nursery-sized offsets shallowly so root crowns sit flush above ponding gravel; wide spacing varies by mature rosette diameter (1-3+ m)[^rhs_agave] |
| **Care / Canopy** | Drip-irrigate sparingly during establishment; prune/de-flower *quiote* flower stalks to conserve stem carbohydrates[^ucdavis_agave][^rhs_agave] | Remove *quiote* 4-7 months ahead of *jima* in year 6-8 for high-Brix *piña* cores[^ucdavis_agave] |
| **Diagnostics** | Basal mushy collapse + dark crown rot signals trapped winter wet/over-watering; sudden central stalk elongation warns of irreversible monocarpic flowering unless capped early[^rhs_agave][^ucdavis_agave] | Inspect cut surfaces cleanly; keep mulch stones clear of soft stem bases[^rhs_agave] |
| **Harvest & Processing** | **Path A (*Jima*/*Piña*):** Year 6-8 trim leaves, steam/cook & acid/enzyme-hydrolyze polymeric fructans into fructose-rich syrup (~4.4 kg head -> 1 kg 70% TRS syrup)[^pmc_agave_syrup]. **Path B (*Aguamiel*):** Year 7-10 carve *cajete*, scrape every 12-14 h (54-147 g/L sucrose), boil immediately to prevent pH drop (7-9 -> 3.5-5)[^frontiers_aguamiel] | Raw *piña* is woody and saponin-irritant until thoroughly cooked/hydrolyzed; *aguamiel* sours rapidly if left unboiled[^pmc_agave_syrup][^frontiers_aguamiel] |
| **Safety / Toxins** | **Severe "agave burn" hazard:** Raw sap carries steroidal saponins and needle-like **calcium oxalate raphide crystals** causing painful vesiculopapular/purpuric dermatitis; sharp leaf tips can injure joints[^pmc_agave_burn] | Wear impermeable chemical/rubberized gloves, long sleeves, sealed safety goggles (never power-trim unprotected!), and wash skin with soap and water immediately on exposure[^pmc_agave_burn] |
| **Sources / Gaps** | Grounded in USDA-ARS GRIN, UC Davis/UC ANR (2023), RHS, *Frontiers in Nutrition*, and PubMed Central case/processing literature[^ucdavis_agave][^pmc_agave_burn][^pmc_agave_syrup] | Exact small-plot orchard pH brackets and backyard pressure-cooker *piña* hydrolysis conversion curves lack standardized extension trials |

## Site Drainage, Frost Thresholds, and Offset Curing

<a id="agave-drainage-and-frost-bounds"></a>Across both RHS horticultural trials and UC Davis's California production guidelines, **sharp drainage and frost avoidance outweigh almost every fertility input**[^rhs_agave][^ucdavis_agave]. Coarse sandy, gravelly, or stony mineral slopes keep water away from stem collars during cool winters when wet roots fail rapidly[^rhs_agave]. Even brief frost events wipe out years of investment: *Agave tequilana* experiences foliar and meristem damage below roughly 0-2 C (32-36 F, with severe freeze destruction below 25-32 F), whereas *A. salmiana* and *A. americana* endure down to approximately -4 to -5 C (23-24 F) once dry and well-anchored outside frost pockets[^ucdavis_agave].

<a id="agave-pup-curing-establishment"></a>Rather than burying fresh wet divisions immediately, commercial growers dig vigorous rhizomatous basal pups (*hijuelos* across 5-16 in nursery sizes up to 31-42 in *maguey* transplants) and leave severed basal cuts exposed to dry air and sunlight for **10-30 days** (often 20-30 days for larger *salmiana* cuts) until a protective suberized callus forms before planting into dry soil[^ucdavis_agave].

## Raw Sap Dermatitis ("Agave Burn") and Mechanical Hazards

<a id="agave-raw-sap-oxalate-saponin-burn"></a>Unheated raw agave tissue is both chemically caustic and physically armed[^pmc_agave_burn]. Clinical dermatology and emergency-medicine evidence confirms that cutting, bruising, or chainsaw-/trimmer-shredding live leaves and stems sprays juicy sap loaded with detergent-like **steroidal saponins** alongside microscopic needle-shaped **calcium oxalate raphide crystals**[^pmc_agave_burn]. Penetration of raphide crystals into damp skin drives saponins into the dermis, provoking immediate stinging, burning erythema, vesicles, and purpuric contact dermatitis ("agave burn"), while rigid apical leaf spines can puncture deeply into tendon sheaths and joints causing severe aseptic synovitis[^pmc_agave_burn]. Always clip rigid terminal spines prior to close work, wear thick waterproof gloves, protective sleeves, and splash goggles, and wash exposed skin promptly with soap and water[^pmc_agave_burn].

## Dual Sweetener Pathways: Piña Fructan Hydrolysis vs. Aguamiel Sap

<a id="agave-pina-thermal-hydrolysis"></a>Monocarpic agaves hoard massive carbohydrate reserves inside their barrel-like central stem (*piña*) over 6-10 years to power a single giant terminal flower stalk (*quiote*). For fructan-syrup harvest (*A. tequilana* and related species), cutting off the emerging *quiote* 4-7 months before *jima* traps carbohydrates inside the heart at year 6-8[^ucdavis_agave]. Raw *piña* reserves consist primarily of polymeric **fructans (agavins)** rather than simple table sugar; commercial processing therefore cooks/steams shredded hearts and runs acid or enzymatic hydrolysis to cleave fructans into concentrated fructose-rich syrup (71.86-92.13% fructose), requiring roughly **4.4 kg of raw agave head to yield 1 kg of 70% total-reducing-sugar syrup**[^pmc_agave_syrup].

<a id="agave-aguamiel-scraping-fermentation"></a>By contrast, large pulque/syrup varieties (*A. salmiana*, *A. americana*) at years 7-10 are castrated at bud initiation by carving a central bowl (*cajete*) inside the heart and rhythmically scraping the wet cavity wall (*raspado*) twice daily[^ucdavis_agave][^frontiers_aguamiel]. Every 12-14 hours, oozing **aguamiel** pools inside the cavity—rich in direct sucrose (**54-147 g/L**) alongside soluble fructans—over campaigns lasting up to 6 months[^ucdavis_agave][^frontiers_aguamiel]. Because native bacteria and yeasts (*Leuconostoc*, *Zymomonas*) ferment fresh *aguamiel* rapidly after pooling, lowering pH from **7-9 down to pH 3.5-5** within hours, growers seeking unfermented sweet *miel de maguey* collect covered sap twice daily and evaporate/boil it promptly[^frontiers_aguamiel].

## References

[^grin_agave_tequilana]: [USDA-ARS GRIN-Global Taxonomy Detail: Agave tequilana F.A.C. Weber](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=1738)
[^grin_agave_salmiana]: [USDA-ARS GRIN-Global Taxonomy Detail: Agave salmiana Otto ex Salm-Dyck](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=1727)
[^ucdavis_agave]: [UC Davis / UC ANR: Guidelines for Agave Selection and Production in California (August 2023)](https://watermanagement.ucdavis.edu/application/files/5616/9263/8368/Guidelines_for_selection_and_production_of_Agave_in_California_V5.pdf)
[^rhs_agave]: [Royal Horticultural Society (RHS): How to Grow Agave](https://www.rhs.org.uk/plants/agave)
[^pmc_agave_burn]: [Ontiveros & Minns (2021): Agave Sap Dermatitis and Arthrotomy (PMC8143809)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8143809/)
[^frontiers_aguamiel]: [Peralta-Garcia et al. (2020): Evolution of Aguamiel Sugar Profile During Fermentation (Frontiers in Nutrition)](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2020.566950/full)
[^pmc_agave_syrup]: [Saraiva et al. (2022): Agave Fructan Hydrolysis and Syrup Processing (PMC9222424)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9222424/)
