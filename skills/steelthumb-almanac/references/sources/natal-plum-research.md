---
type: Source
title: 'Natal Plum Research Notes: Latex Safety Conflict, Floral Dimorphism, and Knowledge Gaps'
description: 'Source ledger for Carissa macrocarpa synthesizing GRIN-Global, SANBI, NCSU Extension, NParks Singapore, Julia Morton Fruits of Warm Climates, UF/IFAS Sarasota & Assessment, Florida 4-H, and PMC phytochemical reviews.'
status: draft
sources:
- id: grin_np
  title: 'Carissa macrocarpa (Eckl.) A. DC. - USDA-ARS GRIN-Global Taxonomy'
  resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=9163'
- id: sanbi_np
  title: 'Carissa macrocarpa (PlantZAfrica - SANBI)'
  resource: 'https://pza.sanbi.org/carissa-macrocarpa'
- id: ncsu_np
  title: 'Carissa macrocarpa - North Carolina State Extension Plant Toolbox'
  resource: 'https://plants.ces.ncsu.edu/plants/carissa-macrocarpa/'
- id: nparks_np
  title: 'Carissa macrocarpa - NParks Flora & Fauna Web'
  resource: 'https://www.nparks.gov.sg/florafaunaweb/flora/3/6/3661'
- id: morton_np
  title: 'Carissa (Carissa macrocarpa / C. grandiflora) - Julia Morton, Fruits of Warm Climates'
  resource: 'https://www.growables.org/information/TropicalFruit/CarissaJuliaMorton.htm'
- id: uf_assess_np
  title: 'Carissa macrocarpa Assessment - UF/IFAS Assessment of Non-Native Plants'
  resource: 'https://assessment.ifas.ufl.edu/assessments/carissa-macrocarpa/'
- id: uf_sarasota_np
  title: 'Low-Maintenance Landscaping Shrubs: Natal Plum - UF/IFAS Extension Sarasota County'
  resource: 'https://blogs.ifas.ufl.edu/sarasotaco/2024/04/30/low-maintenance-landscaping-shrubs/'
- id: uf_4h_np
  title: 'Carissa macrocarpa Ornamental Identification - Florida 4-H Horticulture ID'
  resource: 'https://florida4h.ifas.ufl.edu/media/florida4hifasufledu/docs/event-files/scienceanimal-science-/horticulture-id/Study%2D%2D%2DOrnamentals.pdf'
- id: pmc_np_chem
  title: 'Phenolic Profile and Bioactive Properties of Carissa macrocarpa Leaves, Stems, and Flowers (PMC6539727)'
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6539727/'
- id: pmc_np_gen
  title: 'The Genus Carissa: Ethnopharmacological, Phytochemical and Pharmacological Review (PMC5397391)'
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5397391/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: np-src-latex-safety-disagreement
    kind: descriptive
    statement: 'SANBI PlantZAfrica characterizes Carissa macrocarpa white latex as non-toxic, whereas NCSU Extension, NParks Singapore, and UF/IFAS Sarasota classify sap-bearing vegetative tissues and unripe green fruit as low-to-moderate ingestion/skin irritants while confirming only fully ripe crimson berries are safe to eat.'
    applicability:
      conditions: 'Evaluating edibility and toxicology guidance across global botanical and extension databases'
    evidence:
    - source_id: sanbi_np
      relation: supports
      locator: 'States plant exudes white milky non-toxic latex'
    - source_id: ncsu_np
      relation: contradicts
      locator: 'Poison Part: Sap/Juice; low-severity vomiting/diarrhea; Contact Dermatitis: No'
    - source_id: uf_sarasota_np
      relation: contradicts
      locator: 'Notes sap may be irritating to skin'
    - source_id: nparks_np
      relation: contradicts
      locator: 'Spines and Toxic Upon Ingestion hazard; green latex unripe vs dark crimson ripe'
    - source_id: pmc_np_gen
      relation: qualifies
      locator: 'Isolates triterpenes in C. macrocarpa vs cardiac glycosides in C. spinarum/ovata/lanceolata'
  - id: np-src-zone-and-unripe-use
    kind: descriptive
    statement: 'UF/IFAS Sarasota lists Natal plum for Zones 8A-11 while NCSU specifies Zones 9a-10b matching Morton 25 F mature / 29 F young freeze boundaries, and Morton notes historical cooked use of underripe berries for jelly pectin whereas modern safety sources advise discarding unripe latex-bearing fruit.'
    applicability:
      conditions: 'Borderline frost-zone siting and underripe fruit safety rules'
    evidence:
    - source_id: uf_sarasota_np
      relation: supports
      locator: 'Zone 8A-11 listing'
    - source_id: ncsu_np
      relation: qualifies
      locator: 'USDA Zones 9a-10b (indoors elsewhere)'
    - source_id: morton_np
      relation: qualifies
      locator: '25 F mature / 29 F young limits and historical underripe jelly boiling note'
---
This source ledger compiles 10 verified HTTP 200 primary sources supporting [Natal plum](../crops/natal-plum.md) (*Carissa macrocarpa*).

## Inspected Primary Sources

1. **Botany, Taxonomy & Assessment (`grin_np`, `sanbi_np`, `uf_assess_np`, `uf_4h_np`):** Confirm *C. macrocarpa* (syn. *C. grandiflora*, Apocynaceae) native coastal dune ecology, forked Y-spines (`up to 2 in`), `1 m` hedge spacing, cv. `'Green Carpet'`, and UF/IFAS **non-invasive** status in Florida.[^grin_np][^sanbi_np][^uf_assess_np][^uf_4h_np]
2. **Cultivation, Floral Dimorphism, Cold & Cookery (`morton_np`, `ncsu_np`, `uf_sarasota_np`, `nparks_np`):** Document **`25 °F`** mature / **`29 °F`** young freeze thresholds, coastal salt & limestone trace-element needs, `pH 6.0–8.0`, functional floral dimorphism requiring night hawkmoths or pollinator `'Torrey Pines'`/`'Frank'`, **tip-notched 2-month callus cutting method**, dwarf reversion shoots, *Rhizoctonia*/*Phytophthora* diseases, deep-crimson soft berry harvest (`1.5–5 cm`, `3–10` seeds), non-aluminum cookware, and oil cleanup of boiled latex.[^morton_np][^ncsu_np][^uf_sarasota_np][^nparks_np]
3. **Phytochemistry & Family Toxicology (`pmc_np_chem`, `pmc_np_gen`):** Characterize `30` polyphenols across leaves/stems/flowers (`PMC6539727`) and compare triterpenes isolated from *C. macrocarpa* against cardiac glycosides (`evomonoside`, `odoroside H`) found in related *C. spinarum*, *C. ovata*, and *C. lanceolata* (`PMC5397391`), explaining precautionary extension toxicology labeling.[^pmc_np_chem][^pmc_np_gen]

## Preserved Divergences & Knowledge Gaps

- <a id="np-src-latex-safety-disagreement"></a>**Latex toxicity disagreement (`SANBI` vs. `NCSU/NParks/UF`):** SANBI calls *C. macrocarpa* latex non-toxic while NCSU warns of ingestion-induced vomiting/diarrhea (`and no contact dermatitis`), UF Sarasota notes potential skin irritation, and NParks flags green unripe sap as hazardous. Our guidance follows the safer precautionary line: harvest and eat **only dark-crimson soft ripe fruit**, wear gloves when pruning, and discard unripe green berries, leaves, stems, and seeds.[^sanbi_np][^ncsu_np][^uf_sarasota_np][^nparks_np][^pmc_np_gen]
- <a id="np-src-zone-and-unripe-use"></a>**USDA Zone edge & cooked underripe jelly note:** Sarasota coastal warmth lets protected sites reach Zone `8A`, whereas NCSU caps reliable survival at `9a–10b` matching Morton's `25 °F` lethal bound. Similarly, Morton records historical Florida cooking of slightly unripe berries for pectin/color, superseded today by eating only fully crimson fruit.[^uf_sarasota_np][^ncsu_np][^morton_np]
- **Unresolved gaps:** Exact chemical identity of the GI-irritant/suspected minor glycoside in *C. macrocarpa* vegetative latex and quantitative Brix/titratable-acid benchmarks comparing `'Fancy'`, `'Tomlinson'`, and `'Boxwood Beauty'` remain undocumented in open primary literature.

[^grin_np]: USDA-ARS GRIN-Global Taxonomy, *Carissa macrocarpa* Taxon `#9163` (`https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=9163`).
[^sanbi_np]: SANBI PlantZAfrica, *Carissa macrocarpa* (`https://pza.sanbi.org/carissa-macrocarpa`).
[^ncsu_np]: North Carolina State Extension Plant Toolbox, *Carissa macrocarpa* (`https://plants.ces.ncsu.edu/plants/carissa-macrocarpa/`).
[^nparks_np]: NParks Flora & Fauna Web, *Carissa macrocarpa* (`https://www.nparks.gov.sg/florafaunaweb/flora/3/6/3661`).
[^morton_np]: Julia F. Morton, *Carissa (Carissa macrocarpa)*, *Fruits of Warm Climates* hosted at Growables (`https://www.growables.org/information/TropicalFruit/CarissaJuliaMorton.htm`).
[^uf_assess_np]: UF/IFAS Assessment of Non-Native Plants in Florida's Natural Areas, *Carissa macrocarpa* (`https://assessment.ifas.ufl.edu/assessments/carissa-macrocarpa/`).
[^uf_sarasota_np]: UF/IFAS Extension Sarasota County, *Low-Maintenance Landscaping Shrubs: Natal Plum* (`https://blogs.ifas.ufl.edu/sarasotaco/2024/04/30/low-maintenance-landscaping-shrubs/`).
[^uf_4h_np]: Florida 4-H Horticulture Identification Study Guide, *Carissa macrocarpa* (`https://florida4h.ifas.ufl.edu/media/florida4hifasufledu/docs/event-files/scienceanimal-science-/horticulture-id/Study---Ornamentals.pdf`).
[^pmc_np_chem]: F. Souilem et al., *Phenolic Profile and Bioactive Properties of Carissa macrocarpa Leaves, Stems, and Flowers*, *Molecules* / `PMC6539727` (2019) (`https://pmc.ncbi.nlm.nih.gov/articles/PMC6539727/`).
[^pmc_np_gen]: J. S. Kaunda and Y.-J. Zhang, *The Genus Carissa: An Ethnopharmacological, Phytochemical and Pharmacological Review*, *Nat. Prod. Bioprospect.* / `PMC5397391` (2017) (`https://pmc.ncbi.nlm.nih.gov/articles/PMC5397391/`).
