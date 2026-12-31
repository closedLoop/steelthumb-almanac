---
type: Source
title: 'Research Notes and Source Synthesis: Beet Microgreens'
description: Source synthesis, cross-source disagreements, and remaining evidence gaps for Beta vulgaris
  table beet microgreens.
status: draft
sources:
- id: grin_beta_vulgaris
  title: 'GRIN-Global Taxonomy: Beta vulgaris L. subsp. vulgaris'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7057
- id: murphy_2006_thesis
  title: 'Greenhouse Production of Microgreens: Growth Media, Fertilization and Seed Treatments (UDel
    MS Thesis)'
  resource: https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content
- id: umd_microgreens
  title: Growing Microgreens and Baby Greens Indoors — University of Maryland Extension
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: ufl_microgreens
  title: Microgreens — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
- id: johnny_production_pdf
  title: Microgreens Production Tech Sheet — Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
- id: johnny_yield_trial
  title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
- id: johnny_bulls_blood
  title: Beet, Bull's Blood — Microgreen Seed (2912M)
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/beet-bulls-blood-microgreen-seed-2912M.html
- id: johnny_red_beet
  title: Beet, Red Beet Organic Microgreen Seed (4544MG)
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/beet-red-beet-organic-microgreen-seed-4544MG.html
- id: psu_growing_microgreens
  title: Growing Microgreens — Penn State Extension
  resource: https://extension.psu.edu/growing-microgreens
- id: psu_food_safety
  title: Ensuring Food Safety in Microgreens Production — Penn State Extension
  resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
- id: udel_cercospora
  title: Cercospora Leaf Spot on Beet and Swiss Chard — UDel Weekly Crop Update
  resource: https://sites.udel.edu/weeklycropupdate/?p=14503
- id: usu_microgreens
  title: Grow Your Own Microgreens — Utah State University Extension
  resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
- id: purdue_foodlink
  title: Microgreens — FoodLink, Purdue Extension
  resource: https://extension.purdue.edu/foodlink/food.php?food=microgreens
- id: pmc9864543_review
  title: Microgreens—A Comprehensive Review of Bioactive Molecules and Health Benefits
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/
- id: pmc11842852_nutrition
  title: Balik et al. (2025), Nutritional quality profiles of six microgreens, Scientific Reports 15:6213
  resource: https://www.nature.com/articles/s41598-025-85860-z
- id: fabek_uher_2023
  title: Fabek Uher et al. (2023), Alfalfa, Cabbage, Beet and Fennel Microgreens in Floating Hydroponics—Perspective
    Nutritious Food?
  resource: https://doi.org/10.3390/plants12112098
- id: murphy_llort_pill_2010
  title: Murphy, Llort and Pill (2010), Factors Affecting the Growth of Microgreen Table Beet
  resource: https://doi.org/10.1080/19315261003648241
- id: mirabadi_2026_storage
  title: Torabi Mirabadi, Khalili and Ziya Motalebipour (2026), Effects of Preharvest Calcium Chloride
    and Postharvest UV-B Irradiation and Cyanocobalamin Treatments on Storage Quality and Bioactive Properties
    of Beet Microgreens
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13392627/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soak-versus-vermiculite-divergence
    kind: descriptive
    statement: UMD lists a 6–12-hour beet presoak and IFAS lists 24 hours; these recommendations are not
      a direct comparison with commercial pregermination.
    evidence:
    - source_id: umd_microgreens
      relation: supports
      locator: Seeds
    - source_id: ufl_microgreens
      relation: qualifies
      locator: 'Growing: beet presoak'
  - id: fertility-response-tradeoff
    kind: descriptive
    statement: The commercial beet trial compares combined seed and fertilizer treatments; its preplant
      and solution doses have different denominators, and toxicity is an interpretation.
    evidence:
    - source_id: murphy_2006_thesis
      relation: supports
      locator: Chapter 9, printed pp. 76–84; Tables 9.1 and 9.4
    applicability:
      conditions: Early Wonder Tall Top, January 2006 greenhouse trial; not a universal fertilizer recipe
        or toxicity ceiling.
  - id: red-beet-composition-study
    kind: descriptive
    statement: Balik et al. report red beet ascorbic acid of 32.72 mg/100 g fresh weight and nitrate of
      636.41 mg/kg fresh weight; these are study means, not universal crop values or a fertilizer-response
      result.
    evidence:
    - source_id: pmc11842852_nutrition
      relation: supports
      locator: 'Tables 1 and 5, Red beet rows; Materials and methods: plant materials, ascorbic acid,
        nitrate concentration'
    applicability:
      conditions: Peat-based growth-chamber crop; cultivar and beet-specific harvest day not identified
        in the inspected methods.
  - id: commercial-pregermination-scope
    kind: descriptive
    statement: Murphy’s commercial Early Wonder Tall Top experiment incubated seed in moist vermiculite
      before trough planting; days after planting exclude the 4.5-day incubation, and dimension/result
      inconsistencies prevent an exact reproduction claim.
    evidence:
    - source_id: murphy_2006_thesis
      relation: supports
      locator: Chapter 9, printed pp. 76–80 and Tables 9.4–9.5
  - id: yellow-lady-floating-study
    kind: descriptive
    statement: Fabek Uher et al. grew Yellow Lady beet microgreens in perlite trays moved to a floating
      nutrient basin after germination; the study describes cultivation, not a density or nutrient optimum.
    evidence:
    - source_id: fabek_uher_2023
      relation: supports
      locator: Sections 4.1–4.2 and 4.6; spring 2021 Zagreb experiment
    applicability:
      conditions: Yellow Lady yellow beet; heated greenhouse in Zagreb, Croatia; not a validated home,
        aquaponic or aeroponic route.
  - id: nft-comparison-scope
    kind: descriptive
    statement: Murphy, Llort and Pill compared fabric-supported NFT with fertilized peat-lite using different
      nutrient delivery regimes; the comparison does not isolate the effect of hydroponic flow alone.
    evidence:
    - source_id: murphy_llort_pill_2010
      relation: supports
      locator: Materials and Methods, Seed Ball Pregermination in Vermiculite or Gel and Growth in Peat-Lite
        or Hydroponics, pp. 258–259
  - id: four-day-storage-study-scope
    kind: descriptive
    statement: The 2026 beet storage experiment followed sealed polyethylene packs for four days and defined
      a sensory marketability score; that observation window is not a validated longer shelf life or a
      microbial safety limit.
    evidence:
    - source_id: mirabadi_2026_storage
      relation: supports
      locator: 'Sections 2.2–2.3: storage duration, packaging and sensory evaluation'
---








This dossier contains reviewed passages and claims still requiring audit for [Beet Microgreens](../crops/beet-microgreens.md) (table/garden beet cultivars grown for young shoots).

## Primary Source Inventory

1. **Botanical scope:** GRIN includes several cultivated groups within *Beta vulgaris* subsp. *vulgaris*, including Garden Beet and Leaf Beet. Its displayed family is Chenopodiaceae; it does not support attributing an Amaranthaceae placement to that page. The crop hub uses the explicit cultivated-group scope.[^grin_beta_vulgaris]
2. **Experimental growing evidence:** Murphy (2006) covers seed, medium and fertilizer experiments. The [commercial-trial limits](#fertility-response-tradeoff) below have been inspected; other chapter-specific claims remain outside this pass.
3. **Home establishment and supplier trial:** UMD and IFAS support the scoped [home procedure](../procedures/establish-beet-microgreens.md). Johnny’s 2017 original chart and methods support the [Bull’s Blood observation and its limits](../crops/beet-microgreens.md#bulls-blood-yield-benchmark). Product and other commercial production claims need separate inspection.
4. **Composition:** The [red-beet study observation](#red-beet-composition-study) is scoped below. Other composition and pathology claims still require original-method review.

<a id="soak-versus-vermiculite-divergence"></a>

## Explicit Disagreements & Gaps

- **Presoak:** The [home task](../procedures/establish-beet-microgreens.md#presoak-and-pregermination-options) selects UMD’s 6–12-hour option; IFAS gives 24 hours.[^umd_microgreens][^ufl_microgreens] Commercial pregermination requires its own method audit; these sources do not prove one optimum.
- **Fertility:** Use the scoped [home care task](../procedures/establish-beet-microgreens.md#emergence-temperature-lighting-and-fertigation). The commercial comparison below is not a substitute nutrient recipe.
- **Remaining Gaps:** Replicated soluble **oxalate** (`mg/100 g FW`) and tissue **nitrate** benchmarks specifically for red/bull's-blood beet microgreens across zero- vs high-nitrate fertilization regimes, plus direct seed-lot testing thresholds for *Cercospora beticola* transmission in 14–21 day indoor microgreen trays.

[^grin_beta_vulgaris]: [GRIN-Global: Beta vulgaris L. subsp. vulgaris](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7057)
[^murphy_2006_thesis]: [Murphy (2006): Greenhouse Production of Microgreens (UDel MS Thesis)](https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content)
[^umd_microgreens]: [UMD Extension: Growing Microgreens and Baby Greens Indoors](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors)
[^ufl_microgreens]: [UF/IFAS Gardening Solutions: Microgreens](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/)
[^johnny_production_pdf]: [Johnny's Selected Seeds: Microgreens Production Tech Sheet](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf)
[^johnny_yield_trial]: [Johnny's Selected Seeds: Micro Greens Yield Trial Comparison Chart](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf)
[^johnny_bulls_blood]: [Johnny's Selected Seeds: Beet, Bull's Blood Microgreen Seed (2912M)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/beet-bulls-blood-microgreen-seed-2912M.html)
[^johnny_red_beet]: [Johnny's Selected Seeds: Red Beet Organic Microgreen Seed (4544MG)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/beet-red-beet-organic-microgreen-seed-4544MG.html)
[^psu_growing_microgreens]: [Penn State Extension: Growing Microgreens](https://extension.psu.edu/growing-microgreens)
[^psu_food_safety]: [Penn State Extension: Ensuring Food Safety in Microgreens Production](https://extension.psu.edu/ensuring-food-safety-in-microgreens-production)
[^udel_cercospora]: [UDel/Rutgers Weekly Crop Update: Cercospora Leaf Spot on Beet and Swiss Chard](https://sites.udel.edu/weeklycropupdate/?p=14503)
[^usu_microgreens]: [USU Extension: Grow Your Own Microgreens](https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf)
[^purdue_foodlink]: [Purdue Extension FoodLink: Microgreens](https://extension.purdue.edu/foodlink/food.php?food=microgreens)
[^pmc9864543_review]: [Bhaswant et al. (2023): Microgreens Bioactive Molecules Review (PMC9864543)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/)
[^pmc11842852_nutrition]: [Balik et al. (2025): Nutritional quality profiles of six microgreens](https://www.nature.com/articles/s41598-025-85860-z)

<a id="fertility-response-tradeoff"></a>
## Commercial fertilizer trial: scope and unresolved dose

Murphy's Table 9.4 distinguishes preplant mg N/L of growth medium from daily mg N/L of solution. The cited yield comparison changes both pregermination and fertilization, so it does not isolate a fertilizer-only gain. The discussion proposes salt toxicity and describes moisture/light confounding.[^murphy_2006_thesis]

A reproduction gap remains: printed p. 77 reports incorporating 40 g calcium nitrate into 38 L medium, while the treatment table labels 1000 mg N/L medium. Reconcile the material amount and nutrient basis before deriving a dose; no corrected value is inferred here. A treatment label is not a mixing recipe.[^murphy_2006_thesis]

<a id="storage-scope"></a>
## Home storage scope

The [harvest task](../procedures/harvest-beet-microgreens.md#chill-tolerant-cold-storage) selects Purdue’s general home refrigerator method.[^purdue_foodlink] UMD instead describes rinsing and drying before immediate use or refrigeration.[^umd_microgreens] These are differently described handling routes, not a controlled comparison proving washing improves or reduces beet shelf life. Neither establishes a beet-specific commercial holding guarantee. Resolve cultivar, harvest stage, package, temperature and quality-rejection endpoints in an original beet storage trial before adding one.

<a id="red-beet-composition-study"></a>
## Red-beet composition: one growth-chamber study

Balik et al. (2025) report the following red-beet means on a fresh-weight basis.[^pmc11842852_nutrition]

| Analyte | Reported result | Location |
| --- | --- | --- |
| Ascorbic acid | 32.72 ± 0.08 mg/100 g FW | Table 1 |
| Nitrate | 636.41 ± 52.78 mg/kg FW | Table 5 |

The inspected methods and table footnotes do not identify the ± statistic or replication count; it is not labeled SD or SE here. Ascorbic acid was measured by HPLC and nitrate colorimetrically. These are measurements of composition, not dietary outcomes.[^pmc11842852_nutrition]

The crop grew in peat-based medium in a growth chamber. Methods give a general first-true-leaf harvest window of 7–21 days after germination, without a beet-specific day or named cultivar. Nutrient reporting combines “¼ strength” with listed concentrations; the dilution basis needs clarification before interpreting this as an applied dose. The study does not compare fertilizer rates or establish an optimum.[^pmc11842852_nutrition]

Do not transfer these means to all cultivars or the home tray route. Obtain cultivar, replication, exact harvest stage/date and nutrient dilution details before designing a matched comparison. Soluble/total oxalate, betalain quantities and dietary interpretation remain separate unresolved questions.

<a id="commercial-pregermination-scope"></a>
## Commercial pregermination: timing and reproduction limits

Murphy’s January 2006 commercial experiment used ‘Early Wonder Tall Top’ seed incubated in fine vermiculite for 4.5 days at 20 °C before trough planting. Water was specified relative to dry vermiculite mass. The harvest clock starts at trough planting; this is not a comparison at equal time since first hydration.[^murphy_2006_thesis]

Printed dimensions conflict: the trough width is both 254 cm and 10 inches; the incubation container width is both 143 cm and 7.5 inches. Resolve these before scaling area, density or container geometry. The reported 18% final yield gain also does not reconcile with the displayed treatment means; Tables 9.4 and 9.5 disagree slightly on the control mean.[^murphy_2006_thesis]

This study is evidence about a commercial treatment, not an executable home recipe. Resolve dimensions, outcome arithmetic, [fertilizer reporting](#fertility-response-tradeoff), and hygiene requirements before replication. Use the separate [home presoak route](../procedures/establish-beet-microgreens.md#presoak-and-pregermination-options) for home guidance.

<a id="yellow-lady-floating-study"></a>
## Yellow Lady in floating hydroponics

Fabek Uher et al. grew ‘Yellow Lady’ beet microgreens in a heated Zagreb greenhouse in spring 2021. Perlite-filled trays received 357 g seed/m², then entered a floating nutrient basin after germination. The methods report harvest at 25 days after sowing. These are study settings, not tested optima.[^fabek_uher_2023]

Prepared solution pH was 5.5–5.8; measured pH averaged 6.43 (range 6.05–6.97). Prepared EC was 2.3 mS/cm; observed EC averaged 2.38 mS/cm. Initial settings and observed values must not be merged into a maintained control target.[^fabek_uher_2023]

Before reproducing this arrangement, obtain tray contact/drainage, basin working depth, aeration, replenishment and hygiene details. The inspected methods do not resolve all those operating decisions. The germination wording (“5 days later”) also needs clarification before assigning a transfer day. Do not substitute this study’s density for the [home sowing route](../procedures/establish-beet-microgreens.md#seeding-rate-density).

No yield advantage over another system, red-beet equivalence, aquaponic suitability or aeroponic protocol is established here. The [fennel evidence guide](../guides/fennel-microgreens-floating-evidence.md) discusses the same experiment for a different crop; it is not independent replication.

[^fabek_uher_2023]: [Fabek Uher et al. (2023), Plants 12, 2098](https://doi.org/10.3390/plants12112098), sections 4.1–4.2 and 4.6. Original summary; no figures or tables reproduced.

<a id="nft-comparison-scope"></a>
## NFT comparison: whole arrangements, not flow alone

Murphy, Llort and Pill (2010) compared absorbent-fabric NFT troughs with fertilized peat-lite trays. NFT solution circulated continuously and was replaced every five days. Reported solution EC was 2 dS/m and pH 5.9. These settings describe the experiment, not an optimum.[^murphy_llort_pill_2010]

The systems received different nutrient regimes. Two troughs sharing a tank formed one NFT replication; the split-plot design had four replications. Seed treatments included untreated material and pregermination. Thus, any system contrast concerns the complete arrangements, not flow alone. Pretreatment time also precedes the days-after-planting harvest clock.[^murphy_llort_pill_2010]

A practical NFT route still needs flow rate, reservoir working volume, monitoring/adjustment records, present-day material specifications and hygiene controls. Do not convert a reported EC into a nutrient formula or assume an older commercial formulation is unchanged. Nor does this experiment resolve the separate [2006 commercial-trial reporting gaps](#commercial-pregermination-scope). Obtain those operating details before a reproducible procedure; the [home tray route](../procedures/establish-beet-microgreens.md) remains separate.

[^murphy_llort_pill_2010]: [Murphy, Llort and Pill (2010), International Journal of Vegetable Science 16:253–266](https://doi.org/10.1080/19315261003648241). Inspected the [author-posted full text](https://www.researchgate.net/publication/271926540_Factors_Affecting_the_Growth_of_Microgreen_Table_Beet), methods pp. 258–259. Original summary; no tables reproduced.

<a id="four-day-storage-study-scope"></a>
## Four-day storage experiment: endpoint and limits

Torabi Mirabadi et al. (2026) followed treated beet microgreens in sealed polyethylene packs at 4 ± 1 °C for four days. Section 2.3 describes a trained panel using a five-point appearance/off-odor scale, with 3 as the marketability limit.[^mirabadi_2026_storage] This distinguishes a defined sensory criterion from storage duration alone; it does not establish a microbial safety endpoint or longer holding period.

Treatment reproduction remains unresolved. The abstract and methods give different dimensions for UV dose, and the dark-germination, light-treatment and harvest timelines need reconciliation. The inspected plant-material section does not name a cultivar. No UV, vitamin or calcium-treatment recipe is adopted. Obtain corrected methods, cultivar identity and treatment-by-day rejection results before extending the [home storage guidance](../procedures/harvest-beet-microgreens.md#chill-tolerant-cold-storage).

[^mirabadi_2026_storage]: [Torabi Mirabadi, Khalili and Ziya Motalebipour (2026), Food Science & Nutrition 14:e72137](https://pmc.ncbi.nlm.nih.gov/articles/PMC13392627/), DOI 10.1002/fsn3.72137; abstract and §§2.1–2.3. Original summary, no figures reproduced.
