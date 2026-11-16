---
type: Source
title: 'Bael Research Notes and Source Registry'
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
  claims:
    - id: bael-source-cultivar-diversity
      kind: descriptive
      statement: 'Named Indian cultivars span dwarf compact semi-arid selections (Goma Yashi, NB-5, NB-16), heavy bearers (Thar Neelkanth ~75 kg/tree, NB-9 ~69 kg/tree, CISH B-1 ~67 kg/tree), early maturing selections (Thar Divya, CISH B-1), and low-seed thin-rind types (NB-5, NB-17).'
      evidence:
        - source_id: indhumathi_2023_bael
          relation: supports
          locator: 'Varieties Table (pp. 607-608)'
        - source_id: singh_2024_bael
          relation: supports
          locator: 'Varieties Evaluated'
    - id: bael-source-spacing-divergence
      kind: descriptive
      statement: 'Recommended bael orchard spacing diverges between older tropical wide-tree guidance (7.6 to 9.1 m / 25 to 30 ft) and modern managed Indian clonal cultivar guidance (6.0 x 6.0 m).'
      evidence:
        - source_id: morton_1987_bael
          relation: supports
          locator: 'Culture'
        - source_id: indhumathi_2023_bael
          relation: supports
          locator: 'Cultural Practices'
---

Research compilation supporting [Bael](../crops/bael.md), [Establish and Train Bael](../procedures/establish-bael.md), and [Harvest, Cure, Crack, and Process Bael](../procedures/harvest-bael.md).

## Source Inventory and Coverage

| Source ID | Type / Institution | Verified Contribution |
| --- | --- | --- |
| `morton_1987_bael` | Purdue NewCROP monograph (`Fruits of Warm Climates`) | Monsoon dry-season prerequisite, `-6.7` to `48.9 C` range, `pH 5–8`, `10–11` month fruiting cycle, `8`-day postharvest curing, strained pulp & *murabba* uses, high tannin & toxicity cautions[^morton_1987_bael] |
| `icraf_bael` | World Agroforestry (ICRAF) Agroforestree PDF | Deciduous Rutaceae morphology, ecological zones, recalcitrant/short-lived seed vs clonal propagation, bioactive furocoumarins (`marmelosin`, `psoralen`), livestock leaf-abortion warning[^icraf_bael] |
| `nparks_bael` | National Parks Board Singapore Flora & Fauna Web | Spiny young root suckers, alkaline/drought tolerance, *Papilio demoleus* and *P. polytes* butterfly hosts, sun-dried fruit slices & culinary notes[^nparks_bael] |
| `indhumathi_2023_bael` | TNAU Horticultural College authors (*AgroScience Today*, 2023) | Cultivar benchmarks (`NB-5`, `NB-9`, `Goma Yashi`, `CISH B-1/B-2`, `Thar Divya/Neelkanth`, `Pant` series), `6 x 6 m` spacing, `1 x 1 x 1 m` pits with `25 kg` FYM, `4–6` scaffold training, root suckers/patch budding/softwood grafting, phytoconstituent table[^indhumathi_2023_bael] |
| `maurya_2025_bael` | ICAR *Indian Journal of Agriculture & Horticulture* (2025) | Empirical comparison of propagation methods and dates: April 15 softwood grafting achieved fastest sprouting (`15.71 days`), `83.33%` sprout rate, and `56.67%` graft success[^maurya_2025_bael] |
| `singh_2024_bael` | ICAR *Indian Journal of Agricultural Horticulture* (2023/2024) | *Alternaria alternata* leaf spot epidemiology (`27.6–35.8 C`, `58–90%` RH) and varietal resistance ratings (`ND/AH-11`, `NB-4` resistant; `NB-5`, `NB-9`, `NB-16`, `NB-17` MR; `CISH B-2` MS), plus *murabba*/pulp nutrition[^singh_2024_bael] |

## Cultivars and Regional Divergence

- <a id="bael-source-cultivar-diversity"></a>Modern Indian semi-arid and subtropical breeding selections differ sharply from wild hard-shelled seedlings: `'Goma Yashi'` and `'NB-5'` have compact or semi-spreading habits (`~65 kg/plant` and `~54 kg/tree`), `'NB-9'` bears large elliptical processing fruits (`~69 kg/tree`), `'Thar Divya'` offers early February maturity for rainfed orchards, and `'Pant Sujata'` yields lightly seeded thin-rind fruits (`~65.6 kg/tree`) with noted fruit-splitting susceptibility[^indhumathi_2023_bael].
- <a id="bael-source-spacing-divergence"></a>Orchard spacing recommendations are kept distinct rather than averaged: historical general guidance specifies `7.6–9.1 m` (`25–30 ft`) for large mature trees[^morton_1987_bael], whereas contemporary Indian clonal plantings use `6.0 x 6.0 m` (`~277 trees/ha`)[^indhumathi_2023_bael].

## Known Evidence Gaps

- Cold-hardiness boundaries for specific grafted cultivars (`'Goma Yashi'`, `'NB-5'`, `'NB-9'`) grown in non-Indian Mediterranean or USDA Zone 9a/9b trials remain unverified; current `-6.7 C` dormancy tolerance derives from northern Indian observations of established trees.
- Quantitative drip-irrigation regimes to suppress monsoon/post-monsoon fruit splitting in thin-rind varieties such as `'Pant Sujata'` need controlled trial data.

[^morton_1987_bael]: https://hort.purdue.edu/newcrop/morton/bael_fruit.html
[^icraf_bael]: https://apps.worldagroforestry.org/treedb/AFTPDFS/Aegle_marmelos.PDF
[^nparks_bael]: https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3292
[^indhumathi_2023_bael]: https://www.magazines.cornous.com/downloadpdf/165
[^maurya_2025_bael]: https://epubs.icar.org.in/index.php/IJAH/article/download/174320/66783/535286
[^singh_2024_bael]: https://epubs.icar.org.in/index.php/IJAH/article/download/180444/66656/534347
