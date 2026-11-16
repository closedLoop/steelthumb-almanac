---
type: Source
title: 'Amla Research Notes and Source Registry'
status: draft
sources:
  - id: grin_emblica
    title: 'USDA ARS GRIN-Global Taxonomy: Phyllanthus emblica L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=28119
  - id: morton_1987_emblic
    title: 'Morton, J. 1987. Emblic (Fruits of Warm Climates, Purdue NewCROP)'
    resource: https://hort.purdue.edu/newcrop/morton/emblic.html
  - id: tnau_amla
    title: 'TNAU Agritech Portal: Horticulture - Fruits - Amla'
    resource: https://agritech.tnau.ac.in/horticulture/horti_fruits_amla.html
  - id: eagri_lec31
    title: 'eAgri HORT 282 Lecture 31: Aonla (Emblica officinalis)'
    resource: http://eagri.org/eagri50/HORT282/pdf/lec31.pdf
  - id: nparks_emblica
    title: 'NParks Singapore Flora & Fauna Web: Emblica officinalis'
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/6/3699
  - id: mahajan_2023_amla
    title: 'Mahajan et al. 2023. Genome of Phyllanthus emblica: the medicinal plant Amla with super antioxidant properties (Frontiers in Plant Science / PMC10505619)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10505619/
  - id: priyanka_2025_si
    title: 'Priyanka, Anjinayya & Anikethan. 2025. Self-Incompatibility in Fruit Crops (Agri Magazine 2(7):450-456, reviewing Singh et al. 2001 Aonla pollination)'
    resource: https://agrimagazine.in/wp-content/uploads/2025/07/E-AGM-02-07-126-450-456.pdf
  - id: purdue_famine_amla
    title: 'Purdue University HLA Famine Foods: Phyllanthus emblica'
    resource: https://www.purdue.edu/hla/sites/famine-foods/famine_food/phyllanthus-emblica/
  - id: icar_pollination_2013
    title: 'Singh, Srivastava & Dwivedi. Pollination and fruit set behaviour of aonla (Emblica officinalis), Indian J. Agric. Sci.'
    resource: https://epubs.icar.org.in/index.php/IJAgS/article/view/27469
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: amla-source-spacing-conflicts
      kind: descriptive
      statement: 'Published orchard spacings span 4.5 m (eAgri HORT282), 6.0 x 6.0 m (TNAU), and 9.0 to 12.0 m / 30 to 40 ft (Morton), reflecting intensive pruned clonal blocks versus large traditional trees rather than conflicting errors.'
      evidence:
        - source_id: eagri_lec31
          relation: supports
          locator: 'Planting'
        - source_id: tnau_amla
          relation: supports
          locator: 'Planting'
        - source_id: morton_1987_emblic
          relation: supports
          locator: 'Culture'
    - id: amla-source-biochem-pathways
      kind: descriptive
      statement: 'Chromosome counts in P. emblica span historical n/2n estimates (28 up to 104, recently resolved near 100) and the 519 Mbp genome assembly confirms three concurrent ascorbate biosynthesis pathways (L-galactose, galacturonate, and myo-inositol).'
      evidence:
        - source_id: mahajan_2023_amla
          relation: supports
          locator: 'Abstract and Introduction'
---

Research compilation supporting [Amla](../crops/amla.md), [Establish, Propagate, and Pollinate Amla](../procedures/establish-amla.md), [Train, Prune, Irrigate, and Diagnose Amla](../procedures/care-for-amla.md), and [Harvest, Store, and Process Amla](../procedures/harvest-amla.md). Compare [Gooseberry](../crops/gooseberry.md) (`Ribes uva-crispa` / `R. hirtellum`), which is completely unrelated botanically.

## Source Inventory and Coverage

| Source ID | Type / Institution | Verified Contribution |
| --- | --- | --- |
| `grin_emblica` | USDA ARS GRIN-Global (`id=28119`) | Accepted nomenclature (*Phyllanthus emblica* L.), native subtropical Asian distribution, English/Hindi common names[^grin_emblica] |
| `morton_1987_emblic` | Purdue NewCROP monograph | Determinate branchlet shedding, monoecy/dioecy, `'Banarsi'`/`'Chakaiya'`/`'Francis'` traits, `70%` unpollinated drop, Forkert/patch (`85–100%`) vs chip (`60–80%`) vs inarch (`25–30%`), March `1.2 m` top-working, boron necrosis (`Francis`), *Penicillium islandicum*, vitamin C assays & drying loss (`65%` sun vs vacuum), tannin cautions[^morton_1987_emblic] |
| `tnau_amla` | Tamil Nadu Agricultural University Agritech Portal | `NA-7`/`BSR-1`/`Krishna`/`Kanchan` focus, `6 x 6 m` July–Aug planting, drip `40–45%` water savings, modified central leader `0.75–1 m`, `Mar–Apr` thinning + `FYM/NPK` dosage, shoot-gall caterpillar, *Indarbela*, *Ravenelia* rust (`0.2%` Mancozeb), `~100 kg/tree` yield[^tnau_amla] |
| `eagri_lec31` | eAgri HORT 282 PDF (`lec31.pdf`) | `630–800 mm` rainfall, `46 C` tolerance, `<3 yr` hot-wind/frost protection, `4.5 m` spacing, `25–30 L/tree/day` `Oct–Dec` drip, `Dec` pruning, `Feb` dull greenish-yellow harvest, shaking/hook poles, `50–70 kg` mature yield (`60–70 g`/fruit)[^eagri_lec31] |
| `nparks_emblica` | NParks Singapore Flora & Fauna Web | Wet-tropical native morphology, moth host records, ethnobotanical uses[^nparks_emblica] |
| `mahajan_2023_amla` | Frontiers in Plant Science / PMC10505619 (`2023`) | `519 Mbp` genome assembly, `L-galactose` + `galacturonate` + `myo-inositol` vitamin C biosynthesis, lignin/stone endocarp pathways, `<720 mg/100 g` vitamin C range[^mahajan_2023_amla] |
| `priyanka_2025_si` | *Agri Magazine* review (`2025`, citing Singh et al. 2001) | Sporophytic self-incompatibility in `NA-7` (`2.35%` selfed vs `61.43%` open), verified pollinizer pairings (`NA-6`, `Krishna`, `Chakaiya`)[^priyanka_2025_si] |
| `purdue_famine_amla` | Purdue HLA Famine Foods | Garhwal/Maharashtra pickling, raw use, sun-drying, historical family shift Euphorbiaceae -> Phyllanthaceae[^purdue_famine_amla] |
| `icar_pollination_2013` | ICAR *Indian J. Agric. Sci.* metadata record | Confirms Narendra Deva Univ. (`Kumarganj`) research group behind aonla pollination/fruit-set studies (full PDF behind journal login; quantitative data cited from open secondary synthesis `priyanka_2025_si`)[^icar_pollination_2013] |

## Divergence Log and Research Notes

- <a id="amla-source-spacing-conflicts"></a>**Spacing divergence:** `4.5 m` (`eAgri`), `6.0 × 6.0 m` (`TNAU`), and `9.0–12.0 m` (`Morton`) are retained as separate system claims depending on pruning regime and mature tree canopy height[^eagri_lec31][^tnau_amla][^morton_1987_emblic].
- <a id="amla-source-biochem-pathways"></a>**Family & chromosome reclassification:** Modern genomics places *P. emblica* in Phyllanthaceae (`519 Mbp`, high ploidy/chromosome count up to `100`) rather than Euphorbiaceae, explaining occasional legacy family labels across Indian university portals[^mahajan_2023_amla][^purdue_famine_amla][^eagri_lec31].

## Known Evidence Gaps

- Missing USDA Zone `9b/10a` freeze-survival thresholds for specific budded Indian clones (`'NA-7'`, `'Kanchan'`, `'Chakaiya'`) versus Florida seedling trees (`Laurel`/`Homestead` historical freezes).
- Quantitative soil-boron thresholds (`mg/kg`) predicting internal fruit necrosis before resorting to empirical September–October borax sprays.
- Direct open-access full text of `Singh et al. 2001` original data tables (verified here through `priyanka_2025_si` + `morton_1987_emblic` + `icar_pollination_2013` metadata).

[^grin_emblica]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=28119
[^morton_1987_emblic]: https://hort.purdue.edu/newcrop/morton/emblic.html
[^tnau_amla]: https://agritech.tnau.ac.in/horticulture/horti_fruits_amla.html
[^eagri_lec31]: http://eagri.org/eagri50/HORT282/pdf/lec31.pdf
[^nparks_emblica]: https://www.nparks.gov.sg/florafaunaweb/flora/3/6/3699
[^mahajan_2023_amla]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10505619/
[^priyanka_2025_si]: https://agrimagazine.in/wp-content/uploads/2025/07/E-AGM-02-07-126-450-456.pdf
[^purdue_famine_amla]: https://www.purdue.edu/hla/sites/famine-foods/famine_food/phyllanthus-emblica/
[^icar_pollination_2013]: https://epubs.icar.org.in/index.php/IJAgS/article/view/27469
