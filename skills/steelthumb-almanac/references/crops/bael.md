---
type: Crop
title: Bael
status: draft
scientific_name: Aegle marmelos
common_names:
  - Bael fruit
  - Bengal quince
  - Bel
  - Bilva
  - Golden apple
  - Stone apple
  - Wood apple (ambiguous common name)
aliases:
  - Aegle marmelos (L.) Correa
  - Bel
  - Bilva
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
  taxon: Aegle marmelos (Rutaceae)
  crops_group: fruit-and-nut
  claims:
    - id: bael-dry-season-fruiting
      kind: descriptive
      statement: 'Bael (Aegle marmelos) is a slow-growing spiny deciduous Rutaceae tree that requires a pronounced dry season to initiate flowering and ripen fruit, failing to set reliable crops in continuously wet equatorial climates.'
      evidence:
        - source_id: morton_1987_bael
          relation: supports
          locator: 'Climate'
        - source_id: nparks_bael
          relation: supports
          locator: 'Biogeography'
    - id: bael-temperature-tolerance
      kind: descriptive
      statement: 'Established bael trees tolerate extreme heat up to 48.9 C (120 F) in dry summers and light winter freezes down to -6.7 C (20 F) during dry deciduous dormancy in northern India.'
      quantity:
        property: ambient_air_temperature_tolerance
        min: -6.7
        max: 48.9
        unit: C
        basis: established dormant and dry-season tree tolerance
      evidence:
        - source_id: morton_1987_bael
          relation: supports
          locator: 'Climate'
    - id: bael-soil-ph-tolerance
      kind: descriptive
      statement: 'Bael adapts across soil pH 5.0 to 8.0 and tolerates rocky uplands, dry shallow limestone, alkaline high-pH soils, and periodic monsoon moisture once established.'
      quantity:
        property: soil_ph
        min: 5.0
        max: 8.0
        unit: pH
        basis: field soil tolerance range
      evidence:
        - source_id: morton_1987_bael
          relation: supports
          locator: 'Soil'
        - source_id: nparks_bael
          relation: supports
          locator: 'Plant Care and Propagation'
    - id: bael-fruit-development-window
      kind: descriptive
      statement: 'Fragrant flowers open in April to May immediately after the new spring leaf flush, and fruits require 10 to 11 months on the tree before reaching harvest maturity the following March through June.'
      quantity:
        property: bloom_to_harvest_duration
        min: 10
        max: 11
        unit: month
        basis: annual phenology from spring bloom to mature shell-yellowing
      evidence:
        - source_id: morton_1987_bael
          relation: supports
          locator: 'Season'
        - source_id: icraf_bael
          relation: supports
          locator: 'Biology'
    - id: bael-clonal-propagation-preference
      kind: recommendation
      statement: 'Propagate named thin-rind bael cultivars by softwood grafting, patch budding, or rooted suckers from own-rooted stock rather than seed, because seedling trees are thorny, genetically variable, and lose germination viability quickly.'
      evidence:
        - source_id: indhumathi_2023_bael
          relation: supports
          locator: 'Propagation'
        - source_id: maurya_2025_bael
          relation: supports
          locator: 'Results and Discussion'
        - source_id: icraf_bael
          relation: supports
          locator: 'Propagation'
    - id: bael-safety-furocoumarin-tannin
      kind: descriptive
      statement: 'Bael pulp, rind, roots, and leaves contain active furocoumarins (including marmelosin and psoralen), alkaloids, and high tannins (~9% in wild fruit pulp and ~20% in rind); leaf extracts show livestock abortifacient and antifertility toxicity warnings.'
      evidence:
        - source_id: icraf_bael
          relation: supports
          locator: 'Bioactive ingredients'
        - source_id: morton_1987_bael
          relation: supports
          locator: 'Toxicity'
        - source_id: indhumathi_2023_bael
          relation: supports
          locator: 'Table 1'
---

## Overview

Bael (*Aegle marmelos* (L.) Corr., family Rutaceae) is a slow-growing, deciduous, spiny fruit and medicinal tree native to the Indian subcontinent[^morton_1987_bael][^nparks_bael]. Do not confuse it with *Limonia acidissima* (syn. *Feronia limonia*), which also sometimes carries the English name "wood apple": bael bears trifoliate (occasionally 5-foliolate) aromatic citrus-family leaves, sharp straight spines (especially heavy on juvenile wood and root suckers), and globose to ovoid fruits 5–20 cm across with a hard woody shell around fragrant, seedy orange-yellow pulp[^morton_1987_bael][^nparks_bael][^icraf_bael].

In cultivation, its defining signature is monsoon-subtropical stress tolerance combined with patience: <a id="bael-dry-season-fruiting"></a>established trees need a distinct dry season to flower and set fruit well—failing to crop reliably in perennially humid equatorial lowlands[^morton_1987_bael]—yet <a id="bael-temperature-tolerance"></a>tolerate winter chills down to `-6.7 C` (`20 F`) when leafless and dry summer heat up to `48.9 C` (`120 F`)[^morton_1987_bael]. Even more strikingly, <a id="bael-fruit-development-window"></a>fruit requires `10 to 11 months` on the tree from April–May flowering until the next March–June dry season, when the woody shell yellows and cracks open for strained sherbet drinks or cured *murabba* preserves[^morton_1987_bael][^icraf_bael][^singh_2024_bael].

## Quick Reference

| Aspect | Summary | Notes |
| --- | --- | --- |
| Material | *Aegle marmelos* (Rutaceae); named thin-rind selections such as `'NB-5'`, `'NB-9'`, `'Goma Yashi'`, `'Kaghzi'`, `'Thar Divya'`[^morton_1987_bael][^indhumathi_2023_bael] | Seedlings are variable and thorny; keep cultivar/rootstock origin separate[^indhumathi_2023_bael][^morton_1987_bael] |
| Site, Soil & pH | Full sun; dry-season monsoon/subtropical heat (`-6.7` to `48.9 C` mature range); `pH 5.0–8.0`; rocky, alkaline, limestone, or seasonally moist soils[^morton_1987_bael][^nparks_bael] | Fails to fruit without a distinct dry season[^morton_1987_bael] |
| Planting & Propagules | `6.0 x 6.0 m` modern orchard spacing (`7.6–9.1 m` historic wide spacing); `1 x 1 x 1 m` pit; softwood grafts, patch buds, or true-to-type rooted suckers[^morton_1987_bael][^indhumathi_2023_bael][^maurya_2025_bael] | Remove root suckers arising below a graft/bud union[^indhumathi_2023_bael] |
| Care, Training & Sanitation | Train `4–6` well-spaced scaffold limbs and clear low suckers; prune/monitor monsoon foliage for *Alternaria alternata* leaf spot (`27.6–35.8 C`, `58–90%` RH)[^indhumathi_2023_bael][^singh_2024_bael] | Handle heavy spiny prunings with thick leather gloves[^morton_1987_bael][^nparks_bael] |
| Diagnostics / Investigate | Defoliation/black leaf spots in monsoon warmth (`27.6–35.8 C`) points to *Alternaria alternata* leaf spot (`'CISH B-2'` MS vs `'NB-4'`, `'ND/AH-11'` resistant); split hulls suggest moisture fluctuations; thorny shoots below graft union indicate rootstock suckering[^singh_2024_bael][^indhumathi_2023_bael] | Chewed young leaflets often host swallowtail caterpillars (*Papilio demoleus*, *P. polytes*)[^nparks_bael] |
| Harvest & Postharvest / Prep | `10–11 months` post-bloom (`Mar–Jun`): woody shell turns yellowish-green; cure ~`8 days` post-pick until green fades and stem loosens[^morton_1987_bael]; never drop fruit (cracks spoil pulp); saw/crack shell for strained pulp sherbet, jam, or sliced dried/syrup *murabba*[^morton_1987_bael][^singh_2024_bael] | Unripe/semi-ripe slices are boiled in sugar syrup for *murabba*; fully ripe pulp is strained for cool drinks[^morton_1987_bael][^singh_2024_bael] |
| Safety / Toxins / Lookalikes | Rigid axillary spines on branches/suckers[^nparks_bael]; furocoumarins (`marmelosin`, `psoralen`) and high tannins (~`9%` wild pulp, ~`20%` rind)[^morton_1987_bael][^icraf_bael]; leaves show livestock abortifacient and antifertility warnings[^icraf_bael][^morton_1987_bael] | Do not confuse with *Limonia acidissima* ("wood apple") or consume raw unstrained wild rind/leaf extracts[^morton_1987_bael][^icraf_bael] |
| Sources & Gaps | 6 verified sources (Purdue Morton, ICRAF, NParks, TNAU/AgroScience Today, 2 ICAR IJAH papers) | Open gaps: cold-hardiness limits for young grafted cultivars outside India, quantitative irrigation thresholds against fruit cracking, chill/heat-unit models |

## Key Management Decisions

- **Site selection before planting:** Prioritize full sun and a climate with a reliable dry season for floral induction; avoid continuously saturated lowland clay and constantly humid equatorial sites where vegetative growth continues at the expense of fruit[^morton_1987_bael]. <a id="bael-soil-ph-tolerance"></a>Bael tolerates poor, rocky, calcareous, and alkaline high-pH soils (`pH 5.0–8.0`) better than most citrus-family trees once established[^morton_1987_bael][^nparks_bael].
- **Propagation vs. root suckers:** <a id="bael-clonal-propagation-preference"></a>Use named clonally propagated nursery stock (`'NB-5'`, `'NB-9'`, `'Goma Yashi'`, `'Thar Divya'`, `'Thar Neelkanth'`, `'Kaghzi'`) rather than open-pollinated seedlings[^indhumathi_2023_bael][^maurya_2025_bael][^morton_1987_bael]. In ICAR field evaluation, April 15 softwood grafting produced the fastest bud-break (`15.7 days`) and highest graft success (`56.67%`) compared with patch or chip budding[^maurya_2025_bael]. Where trees are own-rooted, detached **root suckers** clone the mother genotype, whereas root suckers emerging from beneath a budded or grafted cultivar belong to the thorny seedling rootstock and must be pruned cleanly at origin[^indhumathi_2023_bael][^nparks_bael].
- **Cultivar notes and disease resistance:** ICAR screening against *Alternaria alternata* leaf spot found `'ND/AH-11'`, `'NB-4'`, and `'ND/AH-8'` resistant and `'NB-5'`, `'NB-9'`, `'NB-16'`, `'NB-17'`, `'Pant Aparna'`, and `'Pant Sujata'` moderately resistant, while `'CISH B-2'` showed moderate susceptibility[^singh_2024_bael]. Note also `'Goma Yashi'` and `'NB-5'` offer compact canopies suited to `6 × 6 m` orchards, whereas `'Pant Sujata'` is prone to fruit splitting under uneven moisture[^indhumathi_2023_bael].
- **Handling, toxicity, and kitchen preparation:** <a id="bael-safety-furocoumarin-tannin"></a>Active furocoumarins (`psoralen`, `marmelosin`), skimmianine/fagarine alkaloids, and concentrated tannins (`~9%` in wild pulp, `~20%` in rind) mandate culinary rather than unsupervised crude-extract use[^morton_1987_bael][^icraf_bael][^indhumathi_2023_bael]. ICRAF warns that bael leaves can cause abortion in livestock and both Morton and ICRAF note antifertility effects in concentrated preparations[^icraf_bael][^morton_1987_bael]; handle thorny prunings carefully and clean sap off sun-exposed skin because Rutaceae furocoumarins can sensitize skin.

## Procedures in This Collection

1. [Establish and Train Bael](../procedures/establish-bael.md) — Site selection, pit preparation, clonal grafting/budding/root-sucker distinctions, `6 x 6 m` vs `7.6–9.1 m` spacing, scaffold training, and monsoon disease watch.
2. [Harvest, Cure, Crack, and Process Bael](../procedures/harvest-bael.md) — Reading the `10–11` month shell color shift, `8`-day postharvest curing, impact-free picking, cracking woody shells, strained pulp drinks/sherbet, and green-stage *murabba*.

See [Bael Research Notes](../sources/bael-research.md) for source evaluations, regional cultivar yield/weight records, and evidence gaps.

[^morton_1987_bael]: https://hort.purdue.edu/newcrop/morton/bael_fruit.html
[^icraf_bael]: https://apps.worldagroforestry.org/treedb/AFTPDFS/Aegle_marmelos.PDF
[^nparks_bael]: https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3292
[^indhumathi_2023_bael]: https://www.magazines.cornous.com/downloadpdf/165
[^maurya_2025_bael]: https://epubs.icar.org.in/index.php/IJAH/article/download/174320/66783/535286
[^singh_2024_bael]: https://epubs.icar.org.in/index.php/IJAH/article/download/180444/66656/534347
