---
type: Source
title: 'Dragon Fruit (Pitaya) Research Notes: Sources, Maturity & Storage Contrasts, and Knowledge Gaps'
description: 'Source ledger for Selenicereus undatus, S. costaricensis, and S. megalanthus synthesizing UH-CTAHR guides, Florida FSHS postharvest/anthracnose papers, GRIN-Global taxonomy, NParks, and 2026 Frontiers trials.'
status: draft
sources:
- id: grin_df_undatus
  title: 'Selenicereus undatus (Haw.) D. R. Hunt - USDA-ARS GRIN-Global Taxonomy'
  resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=490920'
- id: grin_df_megalanthus
  title: 'Selenicereus megalanthus (K. Schum. ex Vaupel) Moran - USDA-ARS GRIN-Global Taxonomy'
  resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=410976'
- id: nparks_df
  title: 'Selenicereus undatus (Haw.) D.R.Hunt - NParks Flora & Fauna Web'
  resource: 'https://www.nparks.gov.sg/florafaunaweb/flora/1/4/1419'
- id: ctahr_fn9
  title: 'Pitaya (Dragon Fruit, Strawberry Pear) (UH-CTAHR F&N-9)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-9.pdf'
- id: ctahr_fn28
  title: 'Dragon Fruit: Postharvest Quality-Maintenance Guidelines (UH-CTAHR F&N-28)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-28.pdf'
- id: fshs_114264
  title: 'Harvest Maturity Affects Fruit Quality and Postharvest Behavior of Red-fleshed Pitaya Fruit (Proc. Fla. State Hort. Soc. 130:185-190)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/114264/109577'
- id: fshs_106060
  title: 'Postharvest Storage Temperature and Coating Effects on Fruit Quality of Red-fleshed Pitaya (Proc. Fla. State Hort. Soc. 129:190-194)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/106060/101712'
- id: fshs_86079
  title: 'Anthracnose of Pitahaya: A New Disease on a New Crop in South Florida (Proc. Fla. State Hort. Soc. 119:50-51)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/86079/82995'
- id: frontiers_df_2026
  title: 'Phenological and agronomic behavior of dragon fruit under concrete post training (Frontiers in Plant Science 2026)'
  resource: 'https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1901632/full'
- id: frontiers_med_2026
  title: 'Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps (Frontiers in Plant Science 2026)'
  resource: 'https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: df-src-nomenclature-merge
    kind: descriptive
    statement: 'Phylogenetic revision accepted in GRIN-Global (following Korotkova et al. 2017) merges Hylocereus into Selenicereus (S. undatus, S. megalanthus), while applied Florida FSHS and 2026 Mediterranean horticulture papers still retain Hylocereus costaricensis / H. undatus naming.'
    applicability:
      conditions: 'Taxonomic cross-referencing across extension and journal papers'
    evidence:
    - source_id: grin_df_undatus
      relation: supports
      locator: 'Taxon #490920 syn. Hylocereus undatus'
    - source_id: grin_df_megalanthus
      relation: supports
      locator: 'Taxon #410976 Selenicereus megalanthus'
    - source_id: nparks_df
      relation: supports
      locator: 'Selenicereus undatus synonymy'
    - source_id: fshs_106060
      relation: qualifies
      locator: 'Uses Hylocereus costarricenses in postharvest trials'
  - id: df-src-harvest-storage-nuance
    kind: descriptive
    statement: 'UH-CTAHR guides recommend harvesting near full red peel with yellowing scales and storing near 10 C (50 F), whereas Florida red-fleshed cv. Lisa trials found 3/4-red harvest maximized sugar:acid ratio (52.43) and 10-day shelf life (vs. 8 d at full red) and successfully used 7 C with carnauba coating above <=4-6 C chilling injury.'
    applicability:
      conditions: 'Arid/island vs. humid subtropical postharvest management'
    evidence:
    - source_id: ctahr_fn9
      relation: supports
      locator: 'Full red color + scale tip yellowing maturity index'
    - source_id: ctahr_fn28
      relation: supports
      locator: '10 C (50 F) postharvest guideline'
    - source_id: fshs_114264
      relation: qualifies
      locator: '3/4-red vs. full-red maturity trial in humid Florida'
    - source_id: fshs_106060
      relation: qualifies
      locator: '7 C + carnauba wax storage trial'
---
This source ledger documents the 10 verified HTTP 200 primary sources supporting [dragon fruit](../crops/dragon-fruit.md) and records where horticultural evidence shows genuine regional or cultivar variation.

## Inspected Primary Sources

1. **USDA-ARS GRIN-Global (`grin_df_undatus`, `grin_df_megalanthus`) & NParks (`nparks_df`):** Authoritative taxonomic treatment placing dragon fruit species under *Selenicereus* (*S. undatus* `#490920`, *S. megalanthus* `#410976`), documenting *Hylocereus undatus* synonymy and semi-epiphytic climbing cactus morphology.[^grin_df_undatus][^grin_df_megalanthus][^nparks_df]
2. **UH-CTAHR F&N-9 (`ctahr_fn9`) & F&N-28 (`ctahr_fn28`):** Core Hawaiian extension guides providing `6–8 in` cutting length with **5–7 day dry shade curing**, `6 x 6 in x 78 in` pillar umbrella supports, top tipping, `>100–102 °F` heat scorch warning, exact **6:40 PM–2:00 AM–dawn** nocturnal bloom dynamics, manual brush pollination, `~28–35 d` (`to 50 d`) harvest maturity, non-climacteric physiology, `10 °C` cold-chain target, and *S. megalanthus* peel-spine brushing.[^ctahr_fn9][^ctahr_fn28]
3. **Florida FSHS Trials (`fshs_114264`, `fshs_106060`, `fshs_86079`):** Empirical Florida research demonstrating **3/4-red harvest advantage** (`52.43` sugar:acid ratio, `9.36%` SSC, 10 d at 20 °C vs. 8 d full-red) on red-fleshed cv. `'Lisa'`, higher betalain ORAC (`7.6 vs. 3.0`), `7 °C` + carnauba coating (`2.94%` weight loss) vs. `<= 4–6 °C` chilling injury, and formal South Florida description of *Colletotrichum gloeosporioides* anthracnose symptoms.[^fshs_114264][^fshs_106060][^fshs_86079]
4. **Frontiers in Plant Science 2026 (`frontiers_df_2026`, `frontiers_med_2026`):** Recent controlled agronomic and Mediterranean review studies verifying `2.0 m` concrete posts (`0.5 m` burial, `2.5 x 3.0 m` spacing), `30 cm` cuttings, `25–35 day` long-day (`12–14 h`) bud development, self-fertile `'Vietnam White'` / *S. megalanthus* vs. self-incompatible red *S. costaricensis* lines, bee inefficiency at night, Negev shade-net benefit against solar bleaching, and Cactus Virus X screening.[^frontiers_df_2026][^frontiers_med_2026]

## Preserved Divergences & Knowledge Gaps

- <a id="df-src-nomenclature-merge"></a>**Taxonomic synonymy:** Botanies accept *Selenicereus*, while working pathologists and postharvest horticulturists frequently publish under *Hylocereus*; both names are linked so growers can read nursery tags and extension alerts accurately.[^grin_df_undatus][^fshs_106060]
- <a id="df-src-harvest-storage-nuance"></a>**Harvest stage & cold-chain variance:** Local dry-climate pickers wait until near-full red with yellowing bracts and store near `10 °C`, whereas humid Florida `'Lisa'` producers achieve superior shelf life (`10 d vs. 8 d`) by picking at **3/4-red** and holding at `7 °C` with carnauba coating—still remaining strictly above `<= 4–6 °C` chilling thresholds.[^ctahr_fn9][^ctahr_fn28][^fshs_114264][^fshs_106060]
- **Unresolved gaps:** Quantitative ballast/container minimum pot sizes (`gal` / counterweight specs) for top-heavy patio umbrellas in frost zones, and multi-day cryogenic pollen-storage germination curves across incompatible *S. costaricensis* clones remain missing from inspected open-access sources.

[^grin_df_undatus]: USDA-ARS GRIN-Global Taxonomy, *Selenicereus undatus* (Haw.) D. R. Hunt (`https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=490920`).
[^grin_df_megalanthus]: USDA-ARS GRIN-Global Taxonomy, *Selenicereus megalanthus* (K. Schum. ex Vaupel) Moran (`https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=410976`).
[^nparks_df]: NParks Flora & Fauna Web, *Selenicereus undatus* (Haw.) D.R.Hunt (`https://www.nparks.gov.sg/florafaunaweb/flora/1/4/1419`).
[^ctahr_fn9]: F. Zee, C.-R. Yen, and M. Nishina, *Pitaya (Dragon Fruit, Strawberry Pear)* (UH-CTAHR Fruits & Nuts F&N-9, 2004) (`https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-9.pdf`).
[^ctahr_fn28]: R. E. Paull, *Dragon Fruit: Postharvest Quality-Maintenance Guidelines* (UH-CTAHR Fruits & Nuts F&N-28, 2014) (`https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-28.pdf`).
[^fshs_114264]: M. Razali, S. A. Sargent, A. D. Berry, and J. K. Brecht, *Harvest Maturity Affects Fruit Quality and Postharvest Behavior of Red-fleshed Pitaya Fruit* (*Proc. Fla. State Hort. Soc.* 130:185-190, 2017) (`https://journals.flvc.org/fshs/en/article/download/114264/109577`).
[^fshs_106060]: M. Razali et al., *Postharvest Storage Temperature and Coating Effects on Fruit Quality of Red-fleshed Pitaya (Hylocereus costarricenses)* (*Proc. Fla. State Hort. Soc.* 129:190-194, 2016) (`https://journals.flvc.org/fshs/en/article/download/106060/101712`).
[^fshs_86079]: A. J. Palmateer and R. C. Ploetz, *Anthracnose of Pitahaya: A New Disease on a New Crop in South Florida* (*Proc. Fla. State Hort. Soc.* 119:50-51, 2006) (`https://journals.flvc.org/fshs/en/article/download/86079/82995`).
[^frontiers_df_2026]: Campos-Ruiz et al., *Frontiers in Plant Science* 17:1901632 (2026) (`https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1901632/full`).
[^frontiers_med_2026]: *Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps* (*Frontiers in Plant Science*, 2026) (`https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full`).
