---
type: Source
title: 'Research Notes and Source Synthesis: Chard Microgreens'
description: Source inspection scopes and unresolved cultivar, production, composition and system evidence
  for chard microgreens.
status: draft
sources:
- id: grin_beta_vulgaris
  title: 'GRIN-Global Taxonomy: Beta vulgaris L. subsp. vulgaris'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7057
- id: johnny_bright_lights
  title: Bright Lights — Swiss Chard Seed (703D) | Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/vegetables/swiss-chard/bright-lights-swiss-chard-seed-703D.html
- id: johnny_rainbow_sprinkles
  title: Rainbow Sprinkles Mix — Organic Beet & Chard Microgreen Seeds (4106MG)
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-mixes/chard-and-beet-rainbow-sprinkles-mix-organic-microgreen-seed-4106MG.html
- id: johnny_yield_trial
  title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
- id: johnny_production_pdf
  title: Microgreens Production Tech Sheet — Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
- id: psu_growing_microgreens
  title: Growing Microgreens — Penn State Extension
  resource: https://extension.psu.edu/growing-microgreens
- id: psu_food_safety
  title: Ensuring Food Safety in Microgreens Production — Penn State Extension
  resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
- id: umd_microgreens
  title: Growing Microgreens and Baby Greens Indoors — University of Maryland Extension
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: ufl_microgreens
  title: Microgreens — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
- id: usu_microgreens
  title: Grow Your Own Microgreens — Utah State University Extension
  resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
- id: udel_cercospora
  title: Cercospora Leaf Spot on Beet and Swiss Chard — UDel Weekly Crop Update
  resource: https://sites.udel.edu/weeklycropupdate/?p=14503
- id: murphy_2006_thesis
  title: 'Greenhouse Production of Microgreens: Growth Media, Fertilization and Seed Treatments (UDel
    MS Thesis)'
  resource: https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content
- id: purdue_foodlink
  title: Microgreens — FoodLink, Purdue Extension
  resource: https://extension.purdue.edu/foodlink/food.php?food=microgreens
- id: pmc9864543_review
  title: Microgreens—A Comprehensive Review of Bioactive Molecules and Health Benefits
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/
- id: bulgari_2017_hydroponic
  title: 'Bulgari, Baldi, Ferrante and Lenzi (2017): Yield and quality of basil, Swiss chard, and rocket
    microgreens grown in a hydroponic system'
  resource: https://doi.org/10.1080/01140671.2016.1259642
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cover-burial-emphasis-on-chard
    kind: descriptive
    statement: IFAS lists Swiss chard among crops best covered with medium; that advice does not establish
      a chard-specific cover thickness or tray weight.
    evidence:
    - source_id: ufl_microgreens
      relation: supports
      locator: 'Growing: cover categories'
  - id: floating-study-scope
    kind: descriptive
    statement: Bulgari et al. studied Swiss chard in vermiculite cell trays on floating nutrient tanks,
      harvesting at first true leaf 17 days after sowing; the methods do not name a cultivar.
    evidence:
    - source_id: bulgari_2017_hydroponic
      relation: supports
      locator: 'Plant material and growing system; Harvesting and measurements; Results: Consumption of
        nutrient solution, yield, and growth parameters'
  - id: floating-study-nitrate
    kind: descriptive
    statement: The study reports Swiss chard shoot nitrate at 1061 mg/kg fresh weight; this is a trial
      observation, not a universal food-composition value.
    quantity:
      property: shoot_nitrate_concentration
      value: 1061
      unit: mg/kg
      basis: Fresh weight; study-specific Swiss chard microgreens; cultivar unspecified
    evidence:
    - source_id: bulgari_2017_hydroponic
      relation: supports
      locator: 'Results: Nitrates, chlorophylls, carotenoids, phenols, and anthocyanins content; Methods:
        Nitrogen and nitrates content'
  - id: composition-assay-basis
    kind: descriptive
    statement: Bulgari et al. measured total phenols using Folin–Ciocalteu, expressed as gallic-acid equivalents
      per fresh mass; their separate phenolic index is an absorbance measure, not the same quantity.
    evidence:
    - source_id: bulgari_2017_hydroponic
      relation: supports
      locator: 'Methods, printed page 121: Chlorophylls, carotenoids, phenols, and anthocyanins content'
---




This dossier includes reviewed passages and claims still requiring audit for [Chard Microgreens](../crops/chard-microgreens.md) (*Beta vulgaris* subsp. *vulgaris*, leaf-beet selections grown for shoots).

## Source Base Summary

1. **Identity and material:** Use the [crop identity and supplier distinctions](../crops/chard-microgreens.md#multigerm-seed-and-color-stagger). Product counts do not isolate a processing effect; a changing beet-and-chard blend is not a pure-chard comparison.
2. **Supplier trial:** The original Johnny’s table and methods support the scoped [Bright Lights observation](../crops/chard-microgreens.md#cultivar-trial-yield-contrast). Comparison with other trials requires matched cultivar, area, harvest stage and growing conditions.
3. **Home establishment:** The [revised task](../procedures/establish-chard-microgreens.md) selects UMD’s chard soak and general indoor care, with IFAS covered sowing and emergence cues. Mechanistic seed-treatment claims and weighted-tray schedules remain unresolved.[^umd_microgreens][^ufl_microgreens]
4. **Harvest and composition:** The [home harvest task](../procedures/harvest-chard-microgreens.md) uses general extension guidance. Chard-specific pathology and commercial storage remain unresolved. The [floating study](#floating-study-scope) provides scoped production and nitrate evidence; other composition claims remain under review.

<a id="chard-yield-gap-psu-vs-johnnys"></a>
<a id="cover-burial-emphasis-on-chard"></a>
## Explicit Disagreements & Remaining Evidence Gaps

- **Yield comparison:** The prior cross-trial attribution to light and density is not established. Inspect the original Penn State table and trial methods before adopting its quantities; a side-by-side comparison would be needed to isolate causes.
- **Remaining Gaps:** Cultivar-level germination stagger distributions across individual `'Bright Lights'` color segregates (yellow/gold vs crimson vs white), replicated soluble-oxalate (`mg/100 g FW`) measurements specifically on chard microgreens, and crop-specific disease evidence for indoor trays.

[^grin_beta_vulgaris]: [GRIN-Global: Beta vulgaris L. subsp. vulgaris](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7057)
[^johnny_bright_lights]: [Johnny's Selected Seeds: Bright Lights Swiss Chard Seed (703D)](https://www.johnnyseeds.com/vegetables/swiss-chard/bright-lights-swiss-chard-seed-703D.html)
[^johnny_rainbow_sprinkles]: [Johnny's Selected Seeds: Rainbow Sprinkles Mix Organic Beet & Chard Microgreen Seeds (4106MG)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-mixes/chard-and-beet-rainbow-sprinkles-mix-organic-microgreen-seed-4106MG.html)
[^johnny_yield_trial]: [Johnny's Selected Seeds: Micro Greens Yield Trial Comparison Chart](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf)
[^johnny_production_pdf]: [Johnny's Selected Seeds: Microgreens Production Tech Sheet](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf)
[^psu_growing_microgreens]: [Penn State Extension: Growing Microgreens](https://extension.psu.edu/growing-microgreens)
[^psu_food_safety]: [Penn State Extension: Ensuring Food Safety in Microgreens Production](https://extension.psu.edu/ensuring-food-safety-in-microgreens-production)
[^umd_microgreens]: [UMD Extension: Growing Microgreens and Baby Greens Indoors](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors)
[^ufl_microgreens]: [UF/IFAS Gardening Solutions: Microgreens](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/)
[^usu_microgreens]: [USU Extension: Grow Your Own Microgreens](https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf)
[^udel_cercospora]: [UDel/Rutgers Weekly Crop Update: Cercospora Leaf Spot on Beet and Swiss Chard](https://sites.udel.edu/weeklycropupdate/?p=14503)
[^murphy_2006_thesis]: [Murphy (2006): Greenhouse Production of Microgreens (UDel MS Thesis)](https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content)
[^purdue_foodlink]: [Purdue Extension FoodLink: Microgreens](https://extension.purdue.edu/foodlink/food.php?food=microgreens)
[^pmc9864543_review]: [Bhaswant et al. (2023): Microgreens Bioactive Molecules Review (PMC9864543)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/)

<a id="home-storage-scope"></a>
## Home storage scope

The [harvest procedure](../procedures/harvest-chard-microgreens.md#postharvest-chill-storage) selects Purdue’s general unwashed refrigerator route.[^purdue_foodlink] UMD instead describes rinsing and drying before immediate use or refrigeration.[^umd_microgreens] These differently described routes do not prove a washing effect on chard shelf life. Obtain a cultivar- and package-specific study with explicit rejection criteria before a commercial holding recommendation.


<a id="floating-study-scope"></a>
## Floating-system study scope

The 2014 trial used three tanks per species: vermiculite cells, 242 g/m² Swiss chard seed, dark germination at 24°C, then roofed outdoor 5-L half-strength Hoagland tanks (initial pH 5.56; EC 1.12 mS/cm). Nutrient solution restored volume below 4-cm depth; first-true-leaf harvest occurred at 17 days.[^bulgari_2017_hydroponic]

These describe a trial, not optimized settings. Cultivar identity, aeration and operating hygiene need further evidence before a complete home procedure. No aquaponic or aeroponic adaptation is established.

<a id="floating-study-nitrate"></a>
## Composition applicability

Shoot nitrate was 1061 mg/kg fresh weight, measured colorimetrically.[^bulgari_2017_hydroponic] It does not establish oxalate content or a dietary recommendation. See the [assay basis and pending table checks](#composition-assay-basis) before using other composition numbers.

[^bulgari_2017_hydroponic]: [Bulgari et al. (2017), DOI](https://doi.org/10.1080/01140671.2016.1259642). Original methods and results inspected in the [author-posted full text](https://www.researchgate.net/publication/310800278_Yield_and_quality_of_basil_Swiss_chard_and_rocket_microgreens_grown_in_a_hydroponic_system).


<a id="composition-assay-basis"></a>
## Composition assay basis and unresolved table values

The original methods distinguish Folin–Ciocalteu total phenols (µg gallic-acid equivalents/g fresh weight) from a separate absorbance-based phenolic index. They also report an anthocyanin assay as cyanidin-3-glucoside equivalents; this measurement description does not establish individual pigment identities.[^bulgari_2017_hydroponic]

The secondary review omits these assay-equivalent qualifications from its chard row.[^pmc9864543_review] Use the original assay basis when comparing studies. Pigment and phenol values remain withheld pending inspection of the rendered primary table, including its unit headings and an apparent total/component inconsistency in extracted text. Do not silently repair a published number or transfer a secondary unit into a food profile.
