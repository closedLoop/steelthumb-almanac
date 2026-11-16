---
type: Crop
title: Amla
status: draft
scientific_name: Phyllanthus emblica
common_names:
  - Amla
  - Aonla
  - Emblic
  - Emblic myrobalan
  - Indian gooseberry (distinct from Ribes gooseberry)
aliases:
  - Emblica officinalis Gaertn.
  - Aonla
  - Nelhi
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
steelthumb:
  ontology_version: '0.2'
  license: MIT
  taxon: Phyllanthus emblica (Phyllanthaceae)
  crops_group: fruit-and-nut
  claims:
    - id: amla-distinct-from-ribes
      kind: descriptive
      statement: 'Amla (Phyllanthus emblica, syn. Emblica officinalis; Phyllanthaceae) is a tropical-to-subtropical deciduous tree bearing stone drupes with no botanical relationship to temperate Ribes gooseberries.'
      evidence:
        - source_id: grin_emblica
          relation: supports
          locator: 'Taxon details'
        - source_id: morton_1987_emblic
          relation: supports
          locator: 'Description'
        - source_id: mahajan_2023_amla
          relation: supports
          locator: 'Introduction'
    - id: amla-determinate-branchlet-shedding
      kind: descriptive
      statement: 'Amla is seasonally deciduous and drops entire slender floriferous determinate branchlets along with its miniature distichous leaves, rather than shedding individual leaflets cleanly like pinnate trees, often remaining partially foliated and looking misleadingly evergreen.'
      evidence:
        - source_id: morton_1987_emblic
          relation: supports
          locator: 'Description'
    - id: amla-cross-pollination-si
      kind: descriptive
      statement: 'Commercial amla cultivars such as NA-7 and Banarasi display sporophytic self-incompatibility: bagged selfed NA-7 set only 2.35% fruit versus 61.43% under open cross-pollination, and unpollinated trees can shed up to 70% of flowers within 3 weeks.'
      quantity:
        property: open_pollinated_fruit_set
        value: 61.43
        unit: percent
        basis: NA-7 open pollination comparison versus 2.35% selfed
      evidence:
        - source_id: priyanka_2025_si
          relation: supports
          locator: 'Sporophytic self-incompatibility - Aonla'
        - source_id: morton_1987_emblic
          relation: supports
          locator: 'Pollination'
    - id: amla-vitamin-c-range
      kind: descriptive
      statement: 'Fresh amla drupes contain unusually high and stable vitamin C concentrations (reported at 467 to 1,814 mg per 100 g fresh edible portion across Florida and Puerto Rico assays and up to 720 mg per 100 g in Indian reviews), stabilized by high hydrolysable tannins and three ascorbate biosynthesis pathways.'
      quantity:
        property: ascorbic_acid_fresh_pulp
        min: 467
        max: 1814
        unit: mg_per_100g
        basis: fresh edible fruit analyses across multiple sites
      evidence:
        - source_id: morton_1987_emblic
          relation: supports
          locator: 'Food Value Table'
        - source_id: mahajan_2023_amla
          relation: supports
          locator: 'Abstract and Introduction'
    - id: amla-climate-rainfall
      kind: descriptive
      statement: 'Mature amla trees flourish from sea level to 1,800 m in dry-to-subhumid subtropical regions with 630 to 800 mm ideal annual rainfall and tolerate summer heat up to 46 C (115 F) and light winter frosts, though young trees (<3 years) need shelter from frost and hot summer winds.'
      quantity:
        property: ideal_annual_rainfall
        min: 630
        max: 800
        unit: mm
        basis: subtropical orchard climate guideline
      evidence:
        - source_id: eagri_lec31
          relation: supports
          locator: 'Climate'
        - source_id: morton_1987_emblic
          relation: supports
          locator: 'Climate'
    - id: amla-boron-fruit-necrosis
      kind: recommendation
      statement: 'Distinguish physiological internal fruit necrosis (especially common in Francis / Hathijhool, starting as internal browning and corky gummy surface spots) from rust or storage rot; correct with bi-monthly borax sprays in September and October.'
      evidence:
        - source_id: morton_1987_emblic
          relation: supports
          locator: 'Pests and Diseases'
    - id: amla-tannin-chronic-caution
      kind: descriptive
      statement: 'Ripe amla fruits are intensely sour, astringent, and tannin-rich (13 tannins plus phenolic gallic/ellagic complexes); Morton cautions against habitual unmitigated heavy intake of crude tannic extracts and notes soaking in brine, alum blanching, or cooking/preserving reduces bitterness and astringency.'
      evidence:
        - source_id: morton_1987_emblic
          relation: supports
          locator: 'Food Uses and Medicinal Uses'
---

## Overview

Amla (*Phyllanthus emblica* L., syn. *Emblica officinalis* Gaertn., family Phyllanthaceae; formerly Euphorbiaceae) is a subtropical and tropical deciduous tree prized across South and Southeast Asia for its hard, marble-like 6-furrowed green-yellow drupes[^grin_emblica][^morton_1987_emblic][^mahajan_2023_amla]. **Do not confuse amla ("Indian gooseberry") with the temperate European or American [Gooseberry](../crops/gooseberry.md) (*Ribes uva-crispa* / *Ribes hirtellum*):** true *Ribes* gooseberries are spiny temperate shrubs in Grossulariaceae, whereas *Phyllanthus emblica* is an `8–18 m` (up to `30 m` wild) frost-sensitive tree bearing hard lignified-stone drupes rich in tannins and vitamin C[^morton_1987_emblic][^eagri_lec31][^mahajan_2023_amla].

Three biological traits govern practical cultivation:
1. <a id="amla-determinate-branchlet-shedding"></a>**Seasonal shoot shedding:** Its tiny oblong leaves (`3 mm × 12–20 mm`) sit neatly along slender lateral determinate branchlets that look like compound pinnate leaves; during winter dormancy the tree sheds **entire determinate branchlets** along with their foliage, leaving permanent indeterminate limbs bare or only partly thinned[^morton_1987_emblic][^eagri_lec31]. Growers unfamiliar with this cycle often mistake normal branchlet drop for winter dieback or drought wilt.
2. <a id="amla-cross-pollination-si"></a>**Monoecious flowers + cross-pollination necessity:** Tiny greenish-yellow unisexual flowers cluster along lower axils of determinate branchlets (male flowers below, female distally), yet <a id="amla-distinct-from-ribes"></a>leading grafted cultivars (`'NA-7'`, `'Banarasi'`) show sporophytic self-incompatibility: bagged self-pollinated `'NA-7'` set just `2.35%` fruit compared with `61.43%` under open cross-pollination, and unpollinated blocks shed up to `70%` of flowers within `3 weeks`[^morton_1987_emblic][^priyanka_2025_si].
3. <a id="amla-vitamin-c-range"></a>**Super-stable vitamin C + tannin astringency:** Fresh drupes assay at `467–1,814 mg/100 g` ascorbic acid across Morton's Florida/Puerto Rico analyses (up to `720 mg/100 g` cited in Indian genomic work), protected from oxidation by high hydrolysable tannins and three ascorbate pathways (`L-galactose`, `galacturonate`, `myo-inositol`)—making cooked pickles, preserves (*murabba*), dehydrated slices, and brined fruit staples rather than sweet table eating[^morton_1987_emblic][^mahajan_2023_amla].

## Quick Reference

| Aspect | Summary | Notes |
| --- | --- | --- |
| Material | *Phyllanthus emblica* (Phyllanthaceae); budded/grafted clones: `'NA-7'`, `'NA-6'`, `'Krishna'` (`NA-4`), `'Kanchan'` (`NA-5`), `'Chakaiya'`, `'Banarasi'`, `'Francis'`, `'BSR-1'`[^tnau_amla][^eagri_lec31][^morton_1987_emblic] | Cross-pollinate; avoid solid single-clone blocks (`NA-7` needs `'NA-6'`, `'Krishna'`, or `'Chakaiya'`)[^priyanka_2025_si][^morton_1987_emblic] |
| Site, Soil & pH | Full sun; frost-light subtropical (`630–800 mm` ideal rain; mature trees tolerate up to `46 C`, light freezes; <3 yr saplings need wind/frost shelter)[^morton_1987_emblic][^eagri_lec31]; deep sandy loam to clay, tolerates moderate salinity/alkalinity (`pH` near `8.0` risks micronutrient chlorosis)[^morton_1987_emblic][^tnau_amla] | Pure coarse sand and poorly drained basins perform poorly[^eagri_lec31][^morton_1987_emblic] |
| Planting & Propagules | Shield/patch/Forkert budding onto `1`-yr sinker-tested seedling rootstocks (`85–100%` patch/Forkert take)[^morton_1987_emblic][^eagri_lec31]; spacing diverges by system: `4.5 m` (eAgri), `6.0 x 6.0 m` (TNAU), or `9–12 m` wide orchard (Morton)[^eagri_lec31][^tnau_amla][^morton_1987_emblic] | Top-work poor trees in dormant March (`1.2 m` trunk cut) and bud shoots Jun–Sep[^morton_1987_emblic] |
| Care, Training & Sanitation | Modified central leader (`0.75–1.0 m` clear trunk, `2–5` wide-angle scaffolds) to prevent brittle limb breakage[^tnau_amla][^eagri_lec31][^morton_1987_emblic]; remove rootstock suckers & crowded limbs (`Dec` eAgri / `Mar–Apr` TNAU); straw/polythene mulch[^tnau_amla][^eagri_lec31] | Drip irrigation saves `40–45%` water; supply `25–30 L/tree/day` `Oct–Dec` post-monsoon[^tnau_amla][^eagri_lec31] |
| Diagnostics / Investigate | Mass winter drop of slim whole leafy twigs = normal **determinate branchlet shedding**; `70%` early flower drop = self-incompatibility / missing pollinizer; internal brown/corky surface gummosis (`Francis`) = **boron fruit necrosis**; frass tunnels = *Indarbela* bark-eating caterpillar; circular reddish rust pustules = *Ravenelia emblicae*; shoot-tip galls = apical gall caterpillar[^morton_1987_emblic][^tnau_amla][^eagri_lec31] | Distinguish boron necrosis from *Ravenelia* rust and postharvest *Penicillium islandicum* blue mold[^morton_1987_emblic] |
| Harvest & Postharvest / Prep | Begins bearing yr `4–5`; winter harvest (`Feb` India) when crisp flesh stays hard/unyielding and skin shifts from bright light-green to **translucent whitish or dull greenish-yellow** (sometimes glossy when wiped)[^morton_1987_emblic][^eagri_lec31]; harvest by **vigorous shaking** or **hooked bamboo poles**[^eagri_lec31]; store cool (`2 C` preserves juice ascorbate) or preserve via brining, alum blanching, sugaring (*murabba*), pickles, chutneys[^morton_1987_emblic] | Sun-drying destroys `~65%` vitamin C vs vacuum-drying (`60–80 C`) retaining concentrated ascorbate[^morton_1987_emblic] |
| Safety / Toxins / Lookalikes | Not a *Ribes* [Gooseberry](../crops/gooseberry.md); intense hydrolysable tannins (`13` tannins) & astringency—avoid chronic heavy intake of crude unmitigated extracts (`morton_1987_emblic`)[^morton_1987_emblic]; brining/blanching/cooking improves palatability | Do not eat hard hexagonal stones; wash off storage mold (*Penicillium islandicum*)[^morton_1987_emblic] |
| Sources & Gaps | 7 verified HTTP-200 sources (USDA GRIN, Purdue Morton, TNAU, eAgri PDF, NParks, PMC10505619, Agri Magazine 2025) | Open gaps: quantitative chill-hour/photoperiod flower triggers outside India, California/Florida USDA Zone 9b survival by cultivar, soil boron cutoffs |

## Key Management Decisions

- **Never plant a solid single-cultivar block:** <a id="amla-cross-pollination-si-note"></a>Plan alternating rows or mixed blocks of mutually compatible budded cultivars such as `'NA-7' + 'NA-6'` or `'NA-7' + 'Krishna' ('NA-4')` or `'Banarasi' + 'Chakaiya'`, and preserve honeybee foraging during spring bloom (`Mar–May` in North India; summer in Florida)[^priyanka_2025_si][^morton_1987_emblic].
- **Climate & juvenile protection:** <a id="amla-climate-rainfall"></a>Young trees under `3 years` old need windbreak/hot-wind shading during `May–June` heat and frost wrapping in winter, even though mature trees withstand up to `46 C` (`115 F`) dry heat and recover vigorously from periodic freeze damage[^eagri_lec31][^morton_1987_emblic].
- **Check cultivar-specific boron necrosis risk:** <a id="amla-boron-fruit-necrosis"></a>If planting or troubleshooting `'Francis'` (`'Hathijhool'`), watch for internal browning turning into surface corky/gummy spots—a non-pathogenic boron disorder rather than fungal rot—and schedule September–October bi-monthly borax sprays[^morton_1987_emblic].
- **Tannin and preparation caution:** <a id="amla-tannin-chronic-caution"></a>Fresh raw amla followed by plain water gives a famous sweet aftertaste, yet unprocessed flesh is harshly sour and tannic; Morton warns against habitual chronic consumption of concentrated crude tannin preparations (`13` identified tannins plus ellagic/gallic phenolics) and documents salt-brining, pricking, alum blanching, and syrup boiling before canning or candying[^morton_1987_emblic].

## Procedures in This Collection

1. [Establish, Propagate, and Pollinate Amla](../procedures/establish-amla.md) — Sinker-seed rootstock raising, Forkert/patch/shield budding, March top-working, pollinizer pairings, and choosing `4.5 m`, `6.0 m`, or `9–12 m` spacing.
2. [Train, Prune, Irrigate, and Diagnose Amla](../procedures/care-for-amla.md) — Modified central leader framing against brittle limb snap, winter determinate-shoot-shedding vs. pest diagnosis, boron fruit necrosis, and *Indarbela*/*Ravenelia* controls.
3. [Harvest, Store, and Process Amla](../procedures/harvest-amla.md) — Reading the dull/translucent greenish-yellow hard-flesh pick window, vigorous shaking and hook-pole harvest, *Penicillium islandicum* rot suppression, vitamin C retention during drying, and traditional brining/preserving.

See [Amla Research Notes](../sources/amla-research.md) for source coverage, regional spacing/pruning divergences, and research gaps.

[^grin_emblica]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=28119
[^morton_1987_emblic]: https://hort.purdue.edu/newcrop/morton/emblic.html
[^tnau_amla]: https://agritech.tnau.ac.in/horticulture/horti_fruits_amla.html
[^eagri_lec31]: http://eagri.org/eagri50/HORT282/pdf/lec31.pdf
[^nparks_emblica]: https://www.nparks.gov.sg/florafaunaweb/flora/3/6/3699
[^mahajan_2023_amla]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10505619/
[^priyanka_2025_si]: https://agrimagazine.in/wp-content/uploads/2025/07/E-AGM-02-07-126-450-456.pdf
