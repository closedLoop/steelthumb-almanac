---
type: Procedure
title: Establish and Train Bael
status: draft
sources:
  - id: morton_1987_bael
    title: 'Morton, J. 1987. Bael Fruit (Fruits of Warm Climates, Purdue NewCROP)'
    resource: https://hort.purdue.edu/newcrop/morton/bael_fruit.html
  - id: icraf_bael
    title: 'World Agroforestry (ICRAF). Agroforestree Database: Aegle marmelos'
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Aegle_marmelos.PDF
  - id: nparks_bael
    title: 'NParks Singapore Flora & Fauna Web: Aegle marmelos'
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3292
  - id: indhumathi_2023_bael
    title: 'Indhumathi, Prabhu & Arulmozhiyan. 2023. Production Technology and Medicinal Properties of Bael (AgroScience Today 4(6):606-610)'
    resource: https://www.magazines.cornous.com/downloadpdf/165
  - id: maurya_2025_bael
    title: 'Maurya et al. 2025. Standardization of propagation timing and methods in bael (Aegle marmelos) (ICAR IJAH PDF)'
    resource: https://epubs.icar.org.in/index.php/IJAH/article/download/174320/66783/535286
  - id: singh_2024_bael
    title: 'Singh et al. 2023/2024. Screening of bael varieties against Alternaria leaf spot (Alternaria alternata) and epidemiology (ICAR IJAH PDF)'
    resource: https://epubs.icar.org.in/index.php/IJAH/article/download/180444/66656/534347
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/bael.md
  claims:
    - id: bael-modern-spacing
      kind: recommendation
      statement: 'Plant commercial orchard bael cultivars at 6.0 x 6.0 m in 1.0 x 1.0 x 1.0 m pits amended with 25 kg farmyard manure when growing semi-dwarf or managed clonal selections.'
      quantity:
        property: tree_spacing
        value: 6.0
        unit: m
        basis: modern Indian orchard spacing recommendation
      evidence:
        - source_id: indhumathi_2023_bael
          relation: supports
          locator: 'Cultural Practices'
    - id: bael-wide-spacing-conflict
      kind: recommendation
      statement: 'Space large vigorous seedling or traditional orchard trees 7.6 to 9.1 m (25 to 30 ft) apart where canopy size is not restricted by compact cultivars or pruning.'
      quantity:
        property: tree_spacing
        min: 7.6
        max: 9.1
        unit: m
        basis: historical Morton wide-spacing guidance
      evidence:
        - source_id: morton_1987_bael
          relation: supports
          locator: 'Culture'
    - id: bael-softwood-graft-April
      kind: recommendation
      statement: 'When cloning bael in spring-monsoon subtropical regions, April softwood grafting achieved faster sprouting (15.71 days) and higher graft success (56.67%) than patch or chip budding.'
      quantity:
        property: graft_success_rate
        value: 56.67
        unit: percent
        basis: April 15 softwood grafting trial in Uttar Pradesh
      evidence:
        - source_id: maurya_2025_bael
          relation: supports
          locator: 'Abstract / Table 1-2'
    - id: bael-framework-scaffolds
      kind: recommendation
      statement: 'Stake young planted bael trees for upright growth and train 4 to 6 well-spaced primary scaffold branches while removing low secondary shoots near the trunk base.'
      quantity:
        property: primary_scaffold_branches
        min: 4
        max: 6
        unit: count
        basis: early canopy architecture guideline
      evidence:
        - source_id: indhumathi_2023_bael
          relation: supports
          locator: 'Cultural Practices'
    - id: bael-alternaria-humidity-window
      kind: descriptive
      statement: 'Alternaria alternata leaf spot progression on susceptible bael foliage peaks during warm humid monsoon periods at 27.6 to 35.8 C and 58 to 90% relative humidity.'
      quantity:
        property: disease_favorable_humidity
        min: 58
        max: 90
        unit: percent
        basis: field epidemiology observation
      evidence:
        - source_id: singh_2024_bael
          relation: supports
          locator: 'Epidemiology / Results'
---

Procedure for [Bael](../crops/bael.md) (`Aegle marmelos`): propagule choice, pit preparation, spacing, scaffold training, root-sucker control, and monsoon foliar monitoring.

## Propagation and Planting Stock Selection

1. **Choose clonal cultivars over random seedlings:** Bael seed loses viability rapidly in dry storage and seedling progenies segregate heavily for large thorny habits, small hard shells, and late bearing[^icraf_bael][^morton_1987_bael][^maurya_2025_bael]. Select thin-rind or productive releases such as `'NB-5'`, `'NB-9'`, `'Goma Yashi'`, `'CISH B-1'`, `'Thar Divya'`, or `'Thar Neelkanth'`[^indhumathi_2023_bael][^morton_1987_bael].
2. **Clonal propagation options:** <a id="bael-softwood-graft-April"></a>Commercial nurseries clone bael via patch budding or softwood grafting onto 1-year seedling rootstocks; in ICAR field trials in Uttar Pradesh, softwood grafting performed around April 15 gave the earliest sprouting (`15.71 days`), highest sprouting (`83.33%`), and highest graft success (`56.67%`) compared with patch or chip budding across other months[^maurya_2025_bael][^indhumathi_2023_bael].
3. **Separate root suckers from grafted tops:** Root suckers sprout vigorously along lateral roots and carry stiff, straight spines[^nparks_bael][^morton_1987_bael]. Only use detached rooted suckers as planting stock when the parent tree itself is an own-rooted superior tree; if your tree is budded or grafted, prune away any suckers emerging below the union so wild thorny rootstock does not overtake the cultivar[^indhumathi_2023_bael].

## Site Preparation, Pit Digging, and Spacing

- **Climate & Drainage Check:** Site in full sun in frost-light subtropical or monsoon zones with a pronounced dry season for flower induction and fruit sweetening[^morton_1987_bael][^nparks_bael]. Bael tolerates rocky, limestone, alkaline, or pH `5.0–8.0` dryland soils and intermittent wet spells, but does not crop in continuously humid equatorial climates[^morton_1987_bael].
- **Pit Preparation:** Excavate `1.0 x 1.0 x 1.0 m` planting pits before rainy-season establishment and refill with topsoil blended with `25 kg` well-rotted farmyard manure per pit[^indhumathi_2023_bael].
- **Spacing (regional choice):**
  - <a id="bael-modern-spacing"></a>**Compact & managed Indian orchard systems:** Space grafted cultivars such as `'NB-5'`, `'NB-9'`, or `'Goma Yashi'` at `6.0 x 6.0 m`[^indhumathi_2023_bael].
  - <a id="bael-wide-spacing-conflict"></a>**Traditional / vigorous wide spacing:** Where planting vigorous seedlings or unpruned full-size trees on fertile sites, retain historical spacing of `7.6 to 9.1 m` (`25 to 30 ft`)[^morton_1987_bael]. (Do not average these; choose based on cultivar vigor and canopy management.)

## Early Training, Care, and Sanitation

1. **Staking and Scaffold Framework:** <a id="bael-framework-scaffolds"></a>Stake newly planted saplings for vertical trunk support, suppress low secondary shoots near the base, and select `4 to 6` well-spaced primary scaffold branches to form a balanced crown above thorny basal sprouts[^indhumathi_2023_bael].
2. **Establishment Watering & Minimal Fertility:** Irrigate regularly during the first 1–2 dry seasons until deep drought-tolerant taproots anchor; young trees benefit from `25 kg` farmyard manure per tree and modest NP feeding (`50:25:50 g` NP in young-tree Indian trials) once monsoon rains recede, though mature trees require minimal inputs and over-lush wet soil slows fruiting[^indhumathi_2023_bael][^morton_1987_bael].
3. **Monsoon Disease and Pest Triage:**
   - <a id="bael-alternaria-humidity-window"></a>Inspect foliage during monsoon heat (`27.6 to 35.8 C`, `58 to 90%` RH) for circular-to-irregular brown necrotic spots caused by *Alternaria alternata*; prioritize resistant cultivars (`'NB-4'`, `'ND/AH-11'`, `'ND/AH-8'`) over susceptible selections (`'CISH B-2'`) in humid corridors[^singh_2024_bael].
   - Check defoliated flush tips for green-brown caterpillars of lime butterfly (*Papilio demoleus*) and common mormon (*Papilio polytes*), removing larvae by hand when young trees are heavily grazed[^nparks_bael].
   - Avoid sharp dry-to-flooded soil moisture swings during fruit expansion to reduce fruit splitting in crack-prone selections such as `'Pant Sujata'`[^indhumathi_2023_bael].

[^morton_1987_bael]: https://hort.purdue.edu/newcrop/morton/bael_fruit.html
[^icraf_bael]: https://apps.worldagroforestry.org/treedb/AFTPDFS/Aegle_marmelos.PDF
[^nparks_bael]: https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3292
[^indhumathi_2023_bael]: https://www.magazines.cornous.com/downloadpdf/165
[^maurya_2025_bael]: https://epubs.icar.org.in/index.php/IJAH/article/download/174320/66783/535286
[^singh_2024_bael]: https://epubs.icar.org.in/index.php/IJAH/article/download/180444/66656/534347
