---
type: Source
title: 'Cape Gooseberry Research Notes and Source Registry'
status: draft
sources:
  - id: rhs_cape_gooseberry
    title: 'Royal Horticultural Society (RHS): Physalis peruviana'
    resource: https://www.rhs.org.uk/plants/87740/physalis-peruviana-f/details
  - id: rhs_ground_cherry
    title: 'Royal Horticultural Society (RHS): Physalis pubescens var. integrifolia (syn. P. pruinosa)'
    resource: https://www.rhs.org.uk/plants/243619/physalis-pubescens-var-integrifolia-f/details
  - id: nparks_cape_gooseberry
    title: 'NParks Singapore Flora & Fauna Web: Physalis peruviana L.'
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/6/7/6742
  - id: psu_ground_cherries
    title: 'Penn State Extension: Growing Ground Cherries'
    resource: https://extension.psu.edu/growing-ground-cherries
  - id: uaex_cape_gooseberry
    title: 'University of Arkansas Division of Agriculture: Physalis peruviana (Cape Gooseberry / Golden Berry)'
    resource: https://www.uaex.uada.edu/yard-garden/resource-library/plant-week/Physalis-peruviana-Cape-Gooseberry-Golden-Berry-Inca-Berry-01-12-2018.aspx
  - id: morton_1987_cape_gooseberry
    title: 'Morton, J. 1987. Cape Gooseberry (Fruits of Warm Climates, Purdue NewCROP)'
    resource: https://hort.purdue.edu/newcrop/morton/cape_gooseberry.html
  - id: ncsu_physalis_poison
    title: 'NC State Cooperative Extension Plant Toolbox: Physalis (Solanaceae Toxicity)'
    resource: https://plants.ces.ncsu.edu/plants/physalis/
  - id: kasali_2013_physalis
    title: 'Kasali et al. 2013. Toxicological evaluation of Physalis peruviana L. aqueous leaf extract (PMC3793154)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC3793154/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: cape-gooseberry-source-taxon-split
      kind: descriptive
      statement: 'Extension and botanical registries explicitly separate perennial 0.9 to 1.8 m Cape gooseberry (Physalis peruviana) from low annual ground cherry (P. pruinosa / P. grisea, RHS syn. P. pubescens var. integrifolia) and from Grossulariaceae Ribes gooseberries.'
      evidence:
        - source_id: psu_ground_cherries
          relation: supports
          locator: 'Species distinctions'
        - source_id: rhs_cape_gooseberry
          relation: supports
          locator: 'Profile (P. peruviana)'
        - source_id: rhs_ground_cherry
          relation: supports
          locator: 'Profile (P. pruinosa synonym)'
    - id: cape-gooseberry-source-toxicity-evidence
      kind: descriptive
      statement: 'High-severity solanine/solanidine poison warnings for unripe fruits and foliage in NC State Extension, Penn State Extension, and Morton (including cattle deaths) align with Kasali et al. (2013) aqueous leaf toxicity (guinea-pig LD50 ~ 1,280 mg/kg).'
      evidence:
        - source_id: ncsu_physalis_poison
          relation: supports
          locator: 'Poison summary'
        - source_id: morton_1987_cape_gooseberry
          relation: supports
          locator: 'Toxicity'
        - source_id: kasali_2013_physalis
          relation: supports
          locator: 'Abstract / Acute toxicity'
    - id: cape-gooseberry-source-spacing-frost-conflict
      kind: descriptive
      statement: 'Published row spacings diverge between India (0.45 x 0.9 m) and South Africa (0.6 to 0.9 x 1.2 to 2.4 m), while frost boundaries vary from USDA Zone 8+ perenniality / mild UK frost survival down to -0.75 C (30.5 F) plant kill in South Africa.'
      evidence:
        - source_id: morton_1987_cape_gooseberry
          relation: supports
          locator: 'Climate & Culture'
        - source_id: uaex_cape_gooseberry
          relation: supports
          locator: 'Hardiness zone'
---

Research compilation supporting [Cape Gooseberry](../crops/cape-gooseberry.md) (explicitly distinguished from [Ground cherry](../crops/ground-cherry.md) and [Gooseberry](../crops/gooseberry.md)), [Establish Cape Gooseberry in Lean Well-Drained Soil](../procedures/establish-cape-gooseberry.md), [Manage Fertility, Staking, Pests, and Rotation in Cape Gooseberry](../procedures/care-for-cape-gooseberry.md), and [Harvest, Dry-Husk Store, and Prepare Cape Gooseberry](../procedures/harvest-cape-gooseberry.md).

## Source Inventory and Coverage

| Source ID | Type / Institution | Verified Contribution |
| --- | --- | --- |
| `rhs_cape_gooseberry` | Royal Horticultural Society (UK) | `1–1.5 x 1–1.5 m` lax herbaceous perennial habit (*P. peruviana*, syn. *P. edulis*), chocolate-centered yellow flowers, orange berries[^rhs_cape_gooseberry] |
| `rhs_ground_cherry` | Royal Horticultural Society (UK) | Taxonomic separation of `P. pubescens` var. `integrifolia` (syn. *P. pruinosa*, "dwarf Cape gooseberry") as distinct smaller annual crop[^rhs_ground_cherry] |
| `nparks_cape_gooseberry` | NParks Singapore Flora & Fauna Web | `~1 m` shrub morphology, paired asymmetric velvety ovate-cordate leaves, `1.5–2.0 cm` glossy orange fruit inside light-brown balloon calyx, jam/fresh use, seed/cutting notes[^nparks_cape_gooseberry] |
| `psu_ground_cherries` | Penn State Extension | Practical field contrast: slower upright Zone `8+` perennial *P. peruviana* vs fast `10–11` week sprawling self-seeding annual `'Aunt Molly''s'` (*P. pruinosa*), non-*Ribes* separation, unripe/foliage toxin alert[^psu_ground_cherries] |
| `uaex_cape_gooseberry` | Univ. of Arkansas Extension (UADA) | `3–6 ft` perennial / `70–80 d` northern summer annual timing, Long Ashton `'Golden Berry'`, lean/medium-poor soil requirement vs rank excessive foliage, sticky berry **withanolide glycosides**, `150–300` seeds/berry, multi-month in-husk storage[^uaex_cape_gooseberry] |
| `morton_1987_cape_gooseberry` | Purdue NewCROP (`Fruits of Warm Climates`) | Sandy-gravelly soil advantage over fertile alluvium, `-0.75 C` (`30.5 F`) South Africa frost kill, `5,000–8,000` seeds/oz, `37.7%` hormone stem cutting rooting, India (`0.45 x 0.9 m`) vs South Africa (`0.6–0.9 x 1.2–2.4 m`) spacing, cutworms/mites/flea beetles/whiteflies/potato tuber moth/powdery mildew/viruses, never pick wet, unripe toxicity & Australian cattle deaths[^morton_1987_cape_gooseberry] |
| `ncsu_physalis_poison` | NC State Extension Plant Toolbox | High-severity poisoning rating for humans & horses due to **solanine** and **solanidine** alkaloids in all green/aerial tissues and unripe fruits, plus specialist *Colletes*/*Lasioglossum* bee pollination[^ncsu_physalis_poison] |
| `kasali_2013_physalis` | Experimental toxicology (`PMC3793154`) | Quantitative animal safety baseline noting *solanine* hazard and guinea-pig `LD50 ~ 1,280 mg/kg` (toxicity `>400 mg/kg`, mortality `>800 mg/kg`) for aqueous *P. peruviana* leaf extract[^kasali_2013_physalis] |

## Key Taxonomic, Regional & Safety Findings

- <a id="cape-gooseberry-source-taxon-split"></a>Commercial seed catalogs often blur `"ground cherry"`, `"Cape gooseberry"`, and `"goldenberry"`. Cross-linking Penn State Extension with RHS plant profiles anchors *Physalis peruviana* cleanly as the tall perennial bush distinct from low sprawling annual [Ground cherry](../crops/ground-cherry.md) (*P. pruinosa* / *P. grisea*)[^psu_ground_cherries][^rhs_cape_gooseberry][^rhs_ground_cherry].
- <a id="cape-gooseberry-source-toxicity-evidence"></a>All three garden extensions (`psu_ground_cherries`, `ncsu_physalis_poison`, `morton_1987_cape_gooseberry`) reinforce strict exclusion of unripe green berries and foliage due to **solanine/solanidine alkaloids**—validated further by Kasali et al. (`2013`) acute/subacute leaf toxicity thresholds[^ncsu_physalis_poison][^morton_1987_cape_gooseberry][^kasali_2013_physalis].
- <a id="cape-gooseberry-source-spacing-frost-conflict"></a>Both spacing (`0.45 x 0.9 m` India vs `0.6–0.9 x 1.2–2.4 m` South Africa) and frost boundaries (`-0.75 C` kill in South African irrigated/field conditions vs occasional light `~3 F` frost tolerance or Zone `8+` crown survival under UK/Arkansas mulch) are preserved as climate- and management-dependent observations rather than collapsed[^morton_1987_cape_gooseberry][^uaex_cape_gooseberry][^psu_ground_cherries].

## Known Evidence Gaps

- Controlled N-P-K critical thresholds quantifying where moderate fertility transitions into flowering-suppressing `"rank growth"` remain unverified across sandy vs silt-loam soils.
- Comparative commercial trials of Colombian `'Dorada'` / Kenyan / South African goldenberry selections (`'Golden Berry'` vs seed landraces) for mechanical dehusking durability and cracked-berry drop were not recovered in accessible open institutional literature.

[^rhs_cape_gooseberry]: https://www.rhs.org.uk/plants/87740/physalis-peruviana-f/details
[^rhs_ground_cherry]: https://www.rhs.org.uk/plants/243619/physalis-pubescens-var-integrifolia-f/details
[^nparks_cape_gooseberry]: https://www.nparks.gov.sg/florafaunaweb/flora/6/7/6742
[^psu_ground_cherries]: https://extension.psu.edu/growing-ground-cherries
[^uaex_cape_gooseberry]: https://www.uaex.uada.edu/yard-garden/resource-library/plant-week/Physalis-peruviana-Cape-Gooseberry-Golden-Berry-Inca-Berry-01-12-2018.aspx
[^morton_1987_cape_gooseberry]: https://hort.purdue.edu/newcrop/morton/cape_gooseberry.html
[^ncsu_physalis_poison]: https://plants.ces.ncsu.edu/plants/physalis/
[^kasali_2013_physalis]: https://pmc.ncbi.nlm.nih.gov/articles/PMC3793154/
