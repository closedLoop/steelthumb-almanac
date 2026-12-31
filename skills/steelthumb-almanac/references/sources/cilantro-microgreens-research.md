---
type: Source
title: 'Research Inventory: Cilantro Microgreens (Coriandrum sativum)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fraser-pretreatment-scope
    kind: descriptive
    statement: Fraser et al. prepared coriander using manual fruit splitting and a 48-hour water soak
      before germination and light experiments; this preparation is not a comparison of seed forms or
      soaking durations.
    evidence:
    - source_id: fraser_2017_original
      relation: supports
      locator: 'Materials and Methods: Plant material; Growth conditions; Results: UV-B inhibits shade
        avoidance responses in coriander'
  - id: psu-cilantro-yield-scope
    kind: descriptive
    statement: Penn State’s Estimated Yield table reports cilantro at 46.8 g/tray in its 2016–17 greenhouse
      series; cultivar and seed form are not specified.
    quantity:
      property: harvested_yield_per_tray
      value: 46.8
      unit: g/tray
      basis: Reported 2016–17 greenhouse series, no supplemental light; general trial seed rate 10–15
        g and two-week cycle; exact cilantro seed mass unspecified
    evidence:
    - source_id: psu_growing_microgreens
      relation: supports
      locator: Estimated Yield introduction and Cilantro row; Planting section
  - id: johnnys-cilantro-yield-scope
    kind: descriptive
    statement: Johnny’s 2017 Cilantro 919M row reports 6 oz/tray at 26 g seed/1020 tray and 20 days to
      first-true-leaf harvest; it is not identified as Monogerm 3446M.
    quantity:
      property: harvested_yield_per_tray
      value: 6
      unit: oz/tray
      basis: Cilantro 919M; 1020 tray; rounded repeated-sowing average with obvious outliers excluded
    evidence:
    - source_id: johnnys_yield_2017
      relation: supports
      locator: Page 1, 919M row and rounding note; page 2, About the Yield Trial and Stage of Maturity
        at Harvest
  - id: grower-seed-form-comparison
    kind: descriptive
    statement: Todd Marsh’s whole-versus-split cilantro comparison uses different seed lots, so it does
      not isolate seed form from lot differences.
    evidence:
    - source_id: marsh_split_comparison
      relation: supports
      locator: A Test Using Split Cilantro Seeds; The Pink Elephant in the Room
  - id: grower-soak-comparison
    kind: descriptive
    statement: Todd Marsh reports similar harvest masses from one dry-sown and one pre-soaked cilantro
      tray; this small comparison does not establish general equivalence.
    evidence:
    - source_id: marsh_soak_comparison
      relation: supports
      locator: 'Test: No Soaking versus Soaking Cilantro Seeds; Ultimate Decider — Total Harvest Mass;
        What Was the Result?'
  - id: storage-abstract-scope
    kind: descriptive
    statement: Misran and Md Ismail report a coriander microgreen PET packaging comparison, but the conference
      abstract does not supply the sensory acceptance criteria or microbiological endpoints needed for
      a storage recommendation.
    evidence:
    - source_id: misran_ismail_storage_abstract
      relation: supports
      locator: CP_P16, printed page 138 (PDF page 155)
  - id: cyprus-substrate-method-scope
    kind: descriptive
    statement: Kyriacou et al. compared Micro Splits coriander across five substrates in a Nicosia climate
      chamber; daily manual fertigation is reported, but per-tray irrigation volume is not specified.
    evidence:
    - source_id: kyriacou_2020_substrates
      relation: supports
      locator: Section 2.2, Plant Material and Climate Chamber Conditions; section 2.4, Harvesting Schedule
  - id: cyprus-coriander-yield-outcomes
    kind: descriptive
    statement: Kyriacou et al.’s coriander-by-substrate rows report the highest fresh yield on peat, 2.27
      ± 0.10 kg/m² (mean ± standard error, n=3), under that study’s chamber and harvest conditions.
    quantity:
      property: fresh_yield_per_area
      value: 2.27
      unit: kg/m2
      basis: Micro Splits coriander on peat; mean, SE 0.10, n=3; second-true-leaf harvest in Cyprus chamber
        study
    evidence:
    - source_id: kyriacou_2020_substrates
      relation: supports
      locator: Table 2, M × S coriander rows, Yield column and statistical notes; §2.4 harvest stage
  - id: cyprus-coriander-nitrate-basis
    kind: descriptive
    statement: Kyriacou et al. report nitrate as mg/kg fresh weight after sample-specific dry-matter conversion,
      while the other Table 3 minerals are g/kg dry weight; coriander substrate means must retain that
      distinction.
    evidence:
    - source_id: kyriacou_2020_substrates
      relation: supports
      locator: Section 2.5; Table 3 headings, coriander interaction rows and notes
  - id: portici-mat-method-scope
    kind: descriptive
    statement: Pannico et al. grew Micro Splits coriander on capillary mats in Portici, with daily beaker-applied
      nutrient solution; application volume and drainage management are not specified in the growing methods.
    evidence:
    - source_id: pannico_2020_mat
      relation: supports
      locator: Sections 2.1–2.2, printed page 3
sources:
- id: ars_grin_coriandrum
  title: Coriandrum sativum L. - USDA ARS GRIN-Global Taxonomy
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=11523
- id: usu_microgreens
  title: Grow Your Own Microgreens - Utah State University Extension
  resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens
- id: psu_abcs
  title: The ABCs of Microgreens - Penn State Extension
  resource: https://extension.psu.edu/the-abcs-of-microgreens
- id: psu_growing_microgreens
  title: Growing Microgreens - Penn State Extension
  resource: https://extension.psu.edu/growing-microgreens
- id: psu_home_microgreens
  title: A Step-By-Step Guide for Growing Microgreens at Home - Penn State Extension
  resource: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
- id: purdue_home
  title: Grow Microgreens at Home - Purdue Extension
  resource: https://extension.purdue.edu/news/county/allen/2022/02/grow-microgreens-at-home.html
- id: purdue_foodlink
  title: Microgreens FoodLink Safety & Handling - Purdue Extension
  resource: https://extension.purdue.edu/foodlink/food.php?food=microgreens
- id: johnnys_8079
  title: Microgreens Production Tech Sheet (8079) - Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
- id: johnnys_chart
  title: Microgreens Comparison Chart - Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw82bb95b4/assets/information/microgreens-comparison-chart-pdf.pdf
- id: johnnys_3446m
  title: Cilantro, Monogerm Microgreen Seed (3446M) - Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/cilantro-monogerm-microgreen-seed-3446M.html
- id: johnnys_3446mg
  title: Cilantro, Monogerm Organic Microgreen Seed (3446MG) - Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/cilantro-monogerm-organic-microgreen-seed-3446MG.html
- id: mumms_coriander
  title: Coriander (Cilantro) Sprouting & Microgreen Guide - Mumm's Sprouting Seeds
  resource: https://sprouting.com/products/coriander-cilantro
- id: sproutpeople_cilantro
  title: Cilantro Micro-Greens Grow Guide - Sproutpeople
  resource: https://sproutpeople.org/products/cilantro-micro-greens
- id: pmc9864992_alkhayri
  title: 'Essential Oil from Coriandrum sativum: Phytochemistry and Biological Activity - Al-Khayri et
    al. (2023)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9864992/
- id: pmc5736551_fraser
  title: UV-B antagonises shade avoidance and increases quercetin in coriander - Fraser et al. (2017)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5736551/
- id: umd_microgreens
  title: Growing Microgreens and Baby Greens Indoors — UMD Extension
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: ifas_microgreens
  title: Microgreens — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
- id: sdsu_microgreens
  title: Growing Microgreens at Home — SDSU Extension
  resource: https://extension.sdstate.edu/growing-microgreens-home
- id: fraser_2017_original
  title: 'Fraser et al. (2017): UV-B antagonises shade avoidance and increases levels of the flavonoid
    quercetin in coriander'
  resource: https://doi.org/10.1038/s41598-017-18073-8
- id: johnnys_yield_2017
  title: 'Johnny’s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties (2017)'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
- id: marsh_split_comparison
  title: 'Todd Marsh: The 6 Benefits of Using Split Cilantro Seeds for Microgreens — Home Microgreens'
  resource: https://homemicrogreens.com/split-cilantro-seeds/
- id: marsh_soak_comparison
  title: 'Todd Marsh: Growing Cilantro From Seed — to Soak or Not to Soak the Seed — Home Microgreens'
  resource: https://homemicrogreens.com/growing-cilantro-from-seed/
- id: misran_ismail_storage_abstract
  title: 'Misran and Md Ismail: Effect of Storage Duration and Packaging on the Quality and Shelf Life
    of Microgreen Coriandrum sativum L., IAC 2024 abstract CP_P16'
  resource: https://iac-agri.org/wp-content/uploads/2026/02/IAC-Abstract-Book-2024-1.pdf
- id: kyriacou_2020_substrates
  title: 'Kyriacou et al. (2020): Phenolic Constitution, Phytochemical and Macronutrient Content in Three
    Species of Microgreens as Modulated by Natural Fiber and Synthetic Substrates'
  resource: https://doi.org/10.3390/antiox9030252
- id: pannico_2020_mat
  title: 'Pannico et al. (2020): Selenium Biofortification Impacts the Nutritive Value, Polyphenolic Content,
    and Bioactive Constitution of Variable Microgreens Genotypes'
  resource: https://doi.org/10.3390/antiox9040272
---

# Cilantro microgreen evidence scopes

This inventory supports [cilantro microgreens](../crops/cilantro-microgreens.md). Retained sources are not all reverified. Use the [home establishment task](../procedures/establish-cilantro-microgreens.md) for the maintained recommendation.

<a id="pretreatment-scope"></a>
## Pretreatment and covering alternatives

UMD names cilantro for a 6–12-hour soak, IFAS lists two hours, and USU Table 1 lists no presoak.[^umd_microgreens][^ifas_microgreens][^usu_microgreens] These are differently described methods, not evidence that whole fruits require soaking while split units should stay dry. The selected task uses UMD’s soak. A matched comparison retaining seed form, lot, medium and environment is needed before assigning causal advantages.

USU’s weighted-tray sequence changes from direct contact to an inverted cover partway through the dark period; it is not a prescription to leave weights on throughout emergence.[^usu_microgreens] Its general guidelines are separate from the selected IFAS emergence cue. Do not pool rates, cover depths or weights from unrelated methods into a new optimum.

## Unreviewed source inventory

The [supplier description](../crops/cilantro-microgreens.md#cilantro-mg-schizocarp-monogerm) and [original Fraser methods](#fraser-pretreatment-scope) now have scoped reviews. The [original yield observations](#psu-cilantro-yield-scope) are now scoped separately. Taxonomic authority and commercial storage still need claim-level audit. The prior inventory overextended source scope and is not evidence of their verification. Inspect original passages and tables before reinstating its interpretations. Resolve hull-retention treatment, seed-form comparisons and controlled-system operation with directly applicable evidence; no field outcomes have been supplied.

## Footnotes

[^ars_grin_coriandrum]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=11523
[^usu_microgreens]: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens
[^psu_abcs]: https://extension.psu.edu/the-abcs-of-microgreens
[^psu_growing_microgreens]: https://extension.psu.edu/growing-microgreens
[^psu_home_microgreens]: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
[^purdue_home]: https://extension.purdue.edu/news/county/allen/2022/02/grow-microgreens-at-home.html
[^purdue_foodlink]: https://extension.purdue.edu/foodlink/food.php?food=microgreens
[^johnnys_8079]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnnys_chart]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw82bb95b4/assets/information/microgreens-comparison-chart-pdf.pdf
[^johnnys_3446m]: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/cilantro-monogerm-microgreen-seed-3446M.html
[^johnnys_3446mg]: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/cilantro-monogerm-organic-microgreen-seed-3446MG.html
[^mumms_coriander]: https://sprouting.com/products/coriander-cilantro
[^sproutpeople_cilantro]: https://sproutpeople.org/products/cilantro-micro-greens
[^pmc9864992_alkhayri]: https://pmc.ncbi.nlm.nih.gov/articles/PMC9864992/
[^pmc5736551_fraser]: https://pmc.ncbi.nlm.nih.gov/articles/PMC5736551/

[^umd_microgreens]: [Growing Microgreens and Baby Greens Indoors — UMD Extension](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors).
[^ifas_microgreens]: [Microgreens — UF/IFAS Gardening Solutions](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/).
[^sdsu_microgreens]: [Growing Microgreens at Home — SDSU Extension](https://extension.sdstate.edu/growing-microgreens-home).


<a id="home-storage-scope"></a>
## Home storage scope

The [harvest task](../procedures/harvest-cilantro-microgreens.md) selects Purdue’s general unwashed refrigerator method.[^purdue_foodlink] UMD instead rinses and dries before immediate use or refrigeration.[^umd_microgreens] These instructions do not isolate a washing effect on cilantro shelf life. Obtain a cultivar- and package-specific study with explicit rejection endpoints before adopting a commercial holding period. An approved sanitizing/drying line is not established by these household sources.


<a id="fraser-pretreatment-scope"></a>
## Research pretreatment is not comparative evidence

Fraser et al. used Slow Bolt and Cruiser. They manually separated fruits into mericarps, soaked for 48 hours, germinated on damp tissue and selected germinated seeds after three days for potting. The treatment comparisons concerned light quality, including red:far-red and UV-B.[^fraser_2017_original]

No whole-versus-split or soak-duration comparison is reported in these methods/results. This does not validate a commercial monogerm advantage, a household soak recommendation, hull-detachment percentage or marketable tray yield. Selection after germination also prevents treating later plant measurements as an unbiased measure of seed-lot establishment. The study’s UV-B work needs a separate methods and applicability review before any growing recommendation.

[^fraser_2017_original]: [Fraser et al. (2017), original article](https://www.nature.com/articles/s41598-017-18073-8), Materials and Methods and Results; DOI 10.1038/s41598-017-18073-8.


<a id="psu-cilantro-yield-scope"></a>
## Separate yield observations

Penn State’s cilantro row gives 46.8 g/tray. Its series covered 14–28 crop cycles during 2016–17, without supplemental greenhouse lighting, using 10–15 g seed and a two-week production cycle. The planting section describes 12 × 20-inch ten-row trays, but the yield section does not restate tray dimensions or name cilantro’s cultivar/seed form.[^psu_growing_microgreens]

<a id="johnnys-cilantro-yield-scope"></a>
Johnny’s row 919M gives 26 g seed, 6 oz shoots and 20 days per 1020 tray. Each variety had at least three sowings during mid-August–late October 2017. Density was chosen by eye, seed weighed by packet difference, obvious outliers excluded and results rounded to half units. Harvest was at first true leaf.[^johnnys_yield_2017]

Neither comparison isolates seed-form, density or light effects. Keep the trial labels and units; do not pool them into a household forecast or identify 919M as the current Monogerm 3446M. Record actual tray area, seed form, lot, harvest stage and growing conditions for local comparison.

[^johnnys_yield_2017]: [Johnny’s 2017 original yield table and methods](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf), pages 1–2.


<a id="grower-seed-form-comparison"></a>
## Grower seed-form comparison

Todd Marsh’s two-tray comparison used equal seed masses but different lots from the same supplier. Both received soaking, peroxide treatment and pregermination; the author reports earlier development in the split-seed tray.[^marsh_split_comparison] Lot/genetic differences remain confounded with form. This is a published grower account, not replicated matched-lot evidence or validation of a sanitation treatment. No peroxide recipe is adopted here.

<a id="grower-soak-comparison"></a>
## Grower soaking comparison

A separate Marsh account compares 3.5 g dry seed per 38-in² tray, with one portion soaked about 24 hours and one dry-sown. It reports roughly 40 g harvested per tray after 17 days, differing by less than 1 g.[^marsh_soak_comparison] One tray per treatment supplies no estimate of between-tray variation. Early emergence and final yield are distinct outcomes; this does not prove soaking unnecessary for every lot or validate a general harvest calendar.

<a id="storage-abstract-scope"></a>
## Malaysian packaging abstract

Misran and Md Ismail’s CP_P16 abstract compares open and closed PET packaging at 10°C over 12 days, reporting sensory suitability up to eight days in closed packaging.[^misran_ismail_storage_abstract] It does not specify cultivar, package dimensions/fill, washing, replication, sensory panel/threshold or microbial testing. These missing methods prevent transfer to the home refrigerator procedure. Seek the full study or author clarification before an operational storage claim; its sensory conclusion is not a food-safety limit.

[^marsh_split_comparison]: [Todd Marsh: The 6 Benefits of Using Split Cilantro Seeds for Microgreens — Home Microgreens](https://homemicrogreens.com/split-cilantro-seeds/).
[^marsh_soak_comparison]: [Todd Marsh: Growing Cilantro From Seed — to Soak or Not to Soak the Seed — Home Microgreens](https://homemicrogreens.com/growing-cilantro-from-seed/).
[^misran_ismail_storage_abstract]: [Misran and Md Ismail: Effect of Storage Duration and Packaging on the Quality and Shelf Life of Microgreen Coriandrum sativum L., IAC 2024 abstract CP_P16](https://iac-agri.org/wp-content/uploads/2026/02/IAC-Abstract-Book-2024-1.pdf).


<a id="cyprus-substrate-method-scope"></a>
## Cyprus chamber substrate comparison

Kyriacou et al. used Micro Splits coriander at 46,000 seeds/m² in 14 × 19 × 6-cm trays, comparing agave fiber, capillary mat, cellulose sponge, coconut fiber and peat. Treatments had three replicates with randomized placement and daily tray rotation.[^kyriacou_2020_substrates]

Reported growth conditions were 300 ± 10 µmol/m²/s PPFD, a 12-hour photoperiod and 22/18 ± 1°C day/night. Daily manual fertigation used modified Hoagland solution at EC 0.4 ± 0.1 dS/m and pH 6 ± 0.2. Harvest followed second-true-leaf emergence.[^kyriacou_2020_substrates]

These are study settings, not optimized recommendations. Irrigation volume, drainage/recovery, substrate fill depth and an executable nutrient preparation need clarification before a complete growing task. The nutrient solution EC is distinct from substrate-extract EC. Chamber location does not demonstrate local outdoor performance; neither aquaponic nor aeroponic operation was tested. The [coriander yield rows](#cyprus-coriander-yield-outcomes) are inspected separately; the [nitrate basis and rows](#cyprus-coriander-nitrate-basis) are also inspected, while other composition outcomes remain under review.

[^kyriacou_2020_substrates]: [Kyriacou et al. (2020), original full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7139710/), §§2.2–2.4, DOI 10.3390/antiox9030252.


<a id="cyprus-coriander-yield-outcomes"></a>
## Coriander-specific substrate yields

Table 2 distinguishes species averages, substrate averages and their interaction. Use the coriander interaction rows, not the pooled substrate means, for this crop.[^kyriacou_2020_substrates]

| Substrate | Fresh yield, kg/m² (mean ± SE; n=3) | Reported grouping |
| --- | ---: | --- |
| Agave fiber | 1.28 ± 0.04 | ef |
| Capillary mat | 0.80 ± 0.08 | g |
| Cellulose sponge | 1.16 ± 0.12 | efg |
| Coconut fiber | 1.02 ± 0.02 | fg |
| Peat moss | 2.27 ± 0.10 | b |

The source uses Duncan’s comparison at p=0.05; shared letters do not establish a significant pairwise difference. Peat’s result is distinct from the other coriander treatments.[^kyriacou_2020_substrates] Preserve the [study conditions](#cyprus-substrate-method-scope): these are observations, not a household forecast or a universal substrate ranking. Substrates differed in several properties, so the comparison does not isolate salinity as the cause. Mat reuse, commercial throughput and microbial safety were not established by this yield table.


<a id="cyprus-coriander-nitrate-basis"></a>
## Coriander nitrate: retain the measurement basis

The study measured nitrate and minerals by ion chromatography. Nitrate was converted using each sample’s dry matter to mg/kg fresh weight; Table 3’s other minerals remain g/kg dry weight.[^kyriacou_2020_substrates]

| Coriander substrate | Nitrate, mg/kg fresh weight (mean ± SE; n=3) | Reported grouping |
| --- | ---: | --- |
| Agave fiber | 236.8 ± 25.2 | ef |
| Capillary mat | 186.5 ± 43.2 | f |
| Cellulose sponge | 255.4 ± 15.9 | ef |
| Coconut fiber | 333.1 ± 49.0 | def |
| Peat moss | 980.6 ± 37.2 | a |

These are the coriander interaction rows, not pooled means. The shared-letter comparison follows Table 3’s Duncan test at p=0.05.[^kyriacou_2020_substrates] Preserve the [chamber and harvest context](#cyprus-substrate-method-scope). Do not treat these as serving recommendations, a universal composition profile or a safety threshold. No fresh-serving mineral conversion or nutrient-withdrawal recipe is inferred from the table. An independently applicable growing or dietary claim needs separate evidence.


<a id="portici-mat-method-scope"></a>
## Portici capillary-mat study

Pannico et al. used Aquamat in 14 × 19 × 6-cm trays, sowing Micro Splits coriander at four seeds/cm². Conditions included 300 ± 10 µmol/m²/s PPFD, a 16/8-hour photoperiod and 24/18°C day/night temperatures. Coriander harvest was at second-true-leaf appearance, 19 days after sowing.[^pannico_2020_mat]

The nutrient formulation was supplied daily by beaker, with EC 0.35 dS/m and pH 6.0. The randomized three-replicate experiment included a control without added selenium alongside biofortification treatments.[^pannico_2020_mat] This is not a household enrichment recommendation.

Per-tray application volume, drainage/recovery, mat preparation and nutrient mixing remain unresolved for replication. Do not borrow those inputs from the [Cyprus substrate comparison](#cyprus-substrate-method-scope), which used different environmental settings. Neither study establishes a complete recirculating route. The reported day count is tied to this trial’s leaf-stage endpoint, not a universal maturity schedule.

[^pannico_2020_mat]: [Pannico et al. (2020), original publisher PDF](https://mdpi-res.com/d_attachment/antioxidants/antioxidants-09-00272/article_deploy/antioxidants-09-00272.pdf), §§2.1–2.2; DOI 10.3390/antiox9040272.
