---
type: Procedure
title: 'Harvest Agave Pina for Fructan Hydrolysis and Collect Aguamiel Sap'
description: 'PPE for caustic oxalate-saponin sap during leaf jima trimming, cooking-hydrolysis of pina fructans to fructose syrup, and 12-hour scraping and stabilization of aguamiel.'
status: draft
sources:
  - id: ucdavis_agave
    title: 'UC Davis / UC ANR: Guidelines for Agave Selection and Production in California (Aug 2023)'
    resource: 'https://watermanagement.ucdavis.edu/application/files/5616/9263/8368/Guidelines_for_selection_and_production_of_Agave_in_California_V5.pdf'
  - id: pmc_agave_burn
    title: 'Ontiveros & Minns (2021): Agave Sap Dermatitis and Puncture Arthrotomy (PMC8143809)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8143809/'
  - id: pmc_agave_syrup
    title: 'Saraiva et al. (2022): Agave Fructan Hydrolysis and Syrup Processing (PMC9222424)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9222424/'
  - id: frontiers_aguamiel
    title: 'Peralta-Garcia et al. (2020): Evolution of Aguamiel Sugar Profile and Fermentation (Frontiers in Nutrition)'
    resource: 'https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2020.566950/full'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/agave-food-cultivars.md
  claims:
    - id: harvest-agave-ppe-never-shred
      kind: recommendation
      statement: 'Wear waterproof gloves, sleeves, and sealed goggles throughout leaf trimming (jima) or cavity scraping (raspado), never using high-speed mechanical weed-trimmers or chippers near live foliage because atomized calcium oxalate raphide and saponin sap inflicts severe skin and eye burns.'
      applicability:
        conditions: 'Mandatory for all raw-sap operations; flush eyes immediately and wash exposed skin thoroughly with soap and water if splashed.'
      evidence:
        - source_id: pmc_agave_burn
          relation: supports
          locator: 'Agave burn mechanisms, mechanical trimmer spray hazard, and joint spine injury'
    - id: harvest-agave-pina-cook-hydrolysis
      kind: recommendation
      statement: 'Harvest mature piñas at year 6-8 (4-7 months after quiote removal), trim away bitter green leaf bases cleanly, and cook/hydrolyze extracted polymeric fructans (requiring ~4.4 kg head per 1 kg 70% TRS syrup) to yield sweet fructose-dominant syrup rather than consuming harsh raw stem fiber.'
      quantity:
        property: raw_pina_to_syrup_mass_ratio
        unit: kg/kg
        value: 4.4
        basis: 'Kilograms of agave head per kilogram of 70% total-reducing-sugar hydrolyzed syrup'
      applicability:
        conditions: 'Requires sustained thermal or mild acid/enzymatic hydrolysis to cleave unfermentable agavins.'
      evidence:
        - source_id: ucdavis_agave
          relation: supports
          locator: 'Year 6-8 jimado maturity and 4-7 mo post-quiote wait'
        - source_id: pmc_agave_syrup
          relation: supports
          locator: 'Cooking, fructan hydrolysis, 71.9-92.1% fructose profile, and 4.4 kg/kg yield benchmark'
    - id: harvest-agave-aguamiel-rapid-stabilization
      kind: recommendation
      statement: 'In mature 7-10 year A. salmiana or A. americana plants, carve the central cajete, collect accumulated aguamiel (54-147 g/L sucrose plus soluble fructans) on clean 12-14 hour morning/evening cycles while rescaping cavity walls, and boil immediately to prevent wild microbes from dropping pH from 7-9 to 3.5-5.'
      quantity:
        property: aguamiel_collection_interval
        unit: h
        min: 12
        max: 14
        basis: 'Intervals between cavity scraping and sap extraction before acidification'
      applicability:
        conditions: 'For sweet unfermented syrup (miel de maguey); keep collection vessels covered between runs and discard contaminated/slimy batches if unintended souring advances.'
      evidence:
        - source_id: frontiers_aguamiel
          relation: supports
          locator: '12-14 h accumulation cycle, sucrose range, and Leuconostoc/yeast acidification curve'
        - source_id: ucdavis_agave
          relation: supports
          locator: 'Year 7-10 tlachiquero cajete carving and extended sap yield window'
---

# Harvest Agave Pina for Fructan Hydrolysis and Collect Aguamiel Sap

Applies to: [Agave Food Cultivars](../crops/agave-food-cultivars.md).

## Dermatologic and Mechanical Hazard Controls

1. <a id="harvest-agave-ppe-never-shred"></a>**Full chemical-barrier PPE:** Before pruning spiky outer leaves, performing *jima*, or carving sap bowls, put on thick waterproof nitrile/rubberized work gloves, forearm covers, durable footwear, and sealed safety goggles[^pmc_agave_burn]. Never cut green agave foliage with high-speed line trimmers or chippers that aerosolize raw sap droplets—microscopic **calcium oxalate raphide needles** drive toxic **steroidal saponins** into damp skin, inducing rapid burning blisters and purpuric contact dermatitis ("agave burn"), while intact spine tips can puncture synovial joints[^pmc_agave_burn].
2. **Immediate decontamination:** If sap touches bare skin or clothing, step back and scrub thoroughly with cool soap and water right away and change soaked sleeves before rash blisters develop[^pmc_agave_burn].

## Pathway A: Pina Harvest (*Jima*) and Thermal Fructan Hydrolysis

1. **Harvest readiness (years 6-8):** Wait **4-7 months after removing the emerging *quiote* flower stalk** on mature plants (*A. tequilana* and *piña* crops) so soluble storage carbohydrates peak inside the heart[^ucdavis_agave].
2. **Trimming (*jimado*):** Using a flat-edged trimming spade (*coa*), slice every succulent leaf cleanly right down against the swollen stem core, discarding acrid green leaf stubs whose bitter saponin cuticle ruins flavor[^ucdavis_agave][^pmc_agave_burn].
3. <a id="harvest-agave-pina-cook-hydrolysis"></a>**Cooking & hydrolysis:** Raw *piña* pulp tastes fibrous and contains indigestible polymer fructans (*agavins*) rather than free sugar[^pmc_agave_syrup]. Quarter and steam-cook or pressure-cook shredded/chopped hearts thoroughly, press out sweet dark juice, and apply thermal/acid or enzymatic hydrolysis and evaporation to cleave fructans into sweet fructose syrup (**71.9-92.1% fructose fraction** commercially, averaging roughly **4.4 kg of harvested head per 1 kg of 70% TRS syrup**)[^pmc_agave_syrup].

## Pathway B: Central Cavity Carving (*Cajete*) and Aguamiel Sap Stabilization

1. **Cavity preparation (years 7-10):** On robust *A. salmiana* or *A. americana* approaching maturity, remove emerging center heart leaves/meristem and carve a smooth clean cup (*cajete*) inside the apex, letting the cut wound seal briefly before initiating scraping[^ucdavis_agave].
2. <a id="harvest-agave-aguamiel-rapid-stabilization"></a>**Twelve-hour scraping & boiling:** Using sanitized stainless steel scraping spoons and clean food-grade collection siphons/pitchers, remove pooled **aguamiel** (**54-147 g/L sucrose** plus scraped tissue fructans) every **12-14 hours**—gently shaving a thin clean layer (*raspado*) from the cavity interior after each pickup and covering the cavity tightly between visits against flies and rain[^frontiers_aguamiel][^ucdavis_agave].
3. **Prevent wild acidification:** Native *Leuconostoc* and *Zymomonas* microbes colonize *cajetes* naturally and ferment sweet sap rapidly, dropping pH from **7-9 down to pH 3.5-5** within hours[^frontiers_aguamiel]. When producing unfermented agave honey (*miel de maguey*), strain collected sap immediately through fine food-grade cloth and boil/evaporate promptly rather than holding lukewarm batches outdoors[^frontiers_aguamiel].

## References

[^ucdavis_agave]: [UC Davis / UC ANR: Guidelines for Agave Selection and Production in California (August 2023)](https://watermanagement.ucdavis.edu/application/files/5616/9263/8368/Guidelines_for_selection_and_production_of_Agave_in_California_V5.pdf)
[^pmc_agave_burn]: [Ontiveros & Minns (2021): Agave Sap Dermatitis and Arthrotomy (PMC8143809)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8143809/)
[^pmc_agave_syrup]: [Saraiva et al. (2022): Agave Fructan Hydrolysis and Syrup Processing (PMC9222424)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9222424/)
[^frontiers_aguamiel]: [Peralta-Garcia et al. (2020): Evolution of Aguamiel Sugar Profile During Fermentation (Frontiers in Nutrition)](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2020.566950/full)
