---
type: Procedure
title: 'Harvest, Ferment, and Extract Marula Fruit and Kernels'
description: 'Maturity grading after abscission, Ceratitis cosyra fruit-fly sanitation, steam-vs-cold juice extraction for Vitamin C retention, spontaneous fermentation parameters, and kernel oil recovery for marula (Sclerocarya birrea).'
status: draft
sources:
  - id: sanbi_marula
    title: 'SANBI PlantZAfrica: Sclerocarya birrea subsp. afra'
    resource: https://pza.sanbi.org/sclerocarya-birrea
  - id: pfaf_marula
    title: 'Plants For A Future: Sclerocarya birrea'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Sclerocarya+birrea
  - id: maturity_2026
    title: 'Maturity-driven shifts in physicochemical, phytochemical and mineral composition of marula fruit'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13642297/
  - id: juice_processing_2023
    title: 'Physicochemical properties and antioxidant activities of marula fruit steamed and boiled before juice extraction'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10420766/
  - id: ferment_yeast_2023
    title: 'Biodiversity of fermenting yeasts associated with marula fruits (Sclerocarya birrea)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10581541/
  - id: marula_fly_2023
    title: 'Larval and adult diet affect phenotypic plasticity in thermal tolerance of Ceratitis cosyra'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10926529/
  - id: provenance_2022
    title: 'Nutritional and phytochemical variation of Sclerocarya birrea among nine provenances in Malawi'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9578900/
  - id: kernel_oil_2024
    title: 'Chemical profile of Sclerocarya birrea subsp. caffra kernel oils: volatile compounds and fatty acids'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11487415/
  - id: food_safety_2025
    title: 'Marula [Sclerocarya birrea (A. Rich.) Hochst.] products as a food and medicine'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11876377/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/marula.md
  claims:
    - id: marula-proc-harvest-abscission
      kind: recommendation
      statement: 'Collect abscised green-mature fruit daily off swept ground or tarps and cure off-soil until skin yellows (fully ripe: 16.1 °Brix, pH 4.6, 0.78% sugar-to-acid ratio), rather than climbing trees or holding uncleaned fallen fruit over a week where spoilage losses approach 50%.'
      applicability:
        conditions: 'Harvest season (typically February–June in southern Africa)'
      quantity:
        property: titratable acidity (fully ripe pulp)
        unit: g/L
        value: 20.8
      evidence:
        - source_id: sanbi_marula
          relation: supports
          locator: 'Description (fruits green on tree, ripen yellow after falling Feb-June)'
        - source_id: maturity_2026
          relation: supports
          locator: 'Intro & Table 2 (Green 5.9 Brix / TA 35.8 g/L -> Ripe 16.1 Brix / TA 20.8 g/L / pH 4.6; ~50% spoilage)'
        - source_id: pfaf_marula
          relation: supports
          locator: 'Edible Uses (fruit bruises easily and cannot store >1 week fresh)'
    - id: marula-proc-fly-sanitation
      kind: recommendation
      statement: 'Inspect and cull bruised, weeping, or punctured fruit prior to pressing and promptly remove culled drops from beneath female trees to limit Ceratitis cosyra (marula fruit fly) breeding buildup.'
      applicability:
        conditions: 'Warm savanna harvest blocks prone to tephritid infestation'
      evidence:
        - source_id: marula_fly_2023
          relation: supports
          locator: 'Abstract & Intro (Ceratitis cosyra marula fruit fly thermal/larval ecology)'
    - id: marula-proc-steam-vs-raw-juice
      kind: recommendation
      statement: 'Choose raw cold pressing when targeting maximum Vitamin C concentration (95.11 mg/100 mL, pH 4.01) or steam fruit prior to extraction when targeting higher juice recovery (3.88% vs 1.86% raw) with better Vitamin C retention (75.67 mg/100 mL) than whole-fruit boiling (60.03 mg/100 mL).'
      applicability:
        conditions: 'Fresh juice, jelly, or pasteurized nectar runs'
      quantity:
        property: juice Vitamin C retention (steamed fruit extraction)
        unit: mg/100 mL
        value: 75.67
      evidence:
        - source_id: juice_processing_2023
          relation: supports
          locator: 'Table 1 (Raw A 95.11 mg/100 mL, Boiled B 60.03 mg/100 mL, Steamed C 75.67 mg/100 mL; Yield 1.86% -> 3.88%)'
    - id: marula-proc-ferment-or-cool
      kind: recommendation
      statement: 'Process fresh juice promptly under refrigeration or heat-treatment if avoiding alcohol, or allow native surface yeasts (Pichia kudriavzevii, Saccharomyces cerevisiae, and allied wild yeasts) to ferment strained pulp naturally into marula beer (0.9–5.5% v/v ethanol).'
      applicability:
        conditions: 'Non-alcoholic juice preservation versus traditional brewing'
      evidence:
        - source_id: ferment_yeast_2023
          relation: supports
          locator: 'Abstract & Table 1 (106 native ethanol-producing yeast isolates across 24 species on fruit surfaces)'
        - source_id: food_safety_2025
          relation: supports
          locator: 'Bioactive compounds (spontaneous marula beer 0.9–5.5% v/v without exogenous yeast/sugar; up to 15% wine)'
    - id: marula-proc-kernel-drying
      kind: recommendation
      statement: 'After stripping pulp, air-dry clean stones under shade (about 7 days) before manually cracking the hard endocarp to extract the 2–3 oil-rich edible kernels (51.6–57.7% lipid dry basis, ~73% oleic acid; ~4.1–4.2% kernel moisture).'
      applicability:
        conditions: 'Edible nut snack, porridge flour, and cold-pressed cosmetic/culinary oil recovery'
      quantity:
        property: shade-dried kernel moisture content
        unit: '%'
        min: 4.1
        max: 4.2
      evidence:
        - source_id: provenance_2022
          relation: supports
          locator: 'Section 2.4 & Results (7-day shade drying, kernel moisture 4.1–4.2%, kernel fat 51.6–57.7%)'
        - source_id: kernel_oil_2024
          relation: supports
          locator: 'Results & Discussion (~73% oleic acid in subsp. caffra kernel oil)'
        - source_id: pfaf_marula
          relation: supports
          locator: 'Edible Uses (2–3 kernels per nut, difficult extraction, 28% protein / high stability oil)'
---

# Harvest, Ferment, and Extract Marula Fruit and Kernels

This procedure applies to [Marula (*Sclerocarya birrea*)](../crops/marula.md) when harvesting female fruiting trees for juice, beer/wine fermentation, jams, or high-oleic nut kernels.

## 1. Ground Collection and Maturity Sorting

1. <a id="marula-proc-harvest-abscission"></a>**Gather daily after natural drop**: Female trees drop fruits while skins are still pale green (typically February–June in southern Africa). Sweep beneath canopies or lay harvest cloths to catch fruit cleanly, then cure in shaded shallow crates until skins turn golden yellow. Green-abscised pulp measures roughly **5.9 °Brix / pH 3.1 / 35.8 g/L titratable acidity** (astringent, sour), shifting cleanly at yellow full ripeness to **16.1 °Brix / pH 4.6 / 20.8 g/L titratable acidity** (sugar-to-acid ratio 0.78%). Fresh fruit bruises easily and will not store longer than ~1 week; harvest bottlenecks frequently cause up to 50% postharvest spoilage.[^sanbi_marula][^maturity_2026][^pfaf_marula]
2. <a id="marula-proc-fly-sanitation"></a>**Cull infested drops promptly**: Discard cracked, softened, or maggot-punctured fruit away from the orchard floor so *Ceratitis cosyra* (marula fruit fly) larvae do not complete emergence cycles under productive female trees.[^marula_fly_2023]

## 2. Pulp Extraction: Cold Press vs Steam Blanching

Marula flesh clings tightly to the fibrous stone; processing choice governs juice volume versus Vitamin C preservation:

1. <a id="marula-proc-steam-vs-raw-juice"></a>**Match thermal pre-treatment to goal**:
   - **Cold raw pressing** yields the highest ascorbic acid (**95.11 ± 0.3 mg/100 mL**, pH 4.01) for fresh Vitamin C beverages, though pressed liquid yield per unit fruit weight is low (**1.86%**).
   - **Whole-fruit steaming prior to extraction** nearly doubles liquid yield (**3.88%**, pH 4.65) while retaining significantly more Vitamin C (**75.67 ± 0.2 mg/100 mL**) than boiling whole fruits before pressing (**60.03 ± 0.3 mg/100 mL** Vitamin C, 3.57% yield).[^juice_processing_2023]

## 3. Fermentation Management vs Stabilization

<a id="marula-proc-ferment-or-cool"></a>Wild yeasts carried on abscised fruit skins—predominantly *Pichia kudriavzevii*, *Pichia manshurica*, and *Saccharomyces cerevisiae*—immediately begin alcoholic fermentation once fruit warms or skins rupture.[^ferment_yeast_2023]

- **For non-alcoholic juice or jam**: Chill extracted pulp immediately, or heat-process into jam/pasteurized juice rather than leaving macerated pulp at ambient temperatures.
- **For traditional marula beer/wine**: Macerate peeled, pierced ripe fruits in clean water without commercial yeast or sugar additions; ambient fermentation naturally progresses from ~**0.9% v/v** initially to **5.5% v/v** in finished marula beer (higher sugar batches and longer ferments can reach up to 15% wine strength, or convert further into vinegar via acetic oxidation).[^food_safety_2025]

## 4. Stone Cleaning, Drying, and Kernel Cracking

1. <a id="marula-proc-kernel-drying"></a>**Do not discard spent stones**: Wash fiber from pressed stones and spread in a single layer under shade for roughly **7 days** until internal kernel moisture equilibrates near **4.1–4.2%** before cracking.[^provenance_2022]
2. **Crack for high-oleic oil kernels**: Each stone houses **2–3 small kernels** (`≤20 × 8 mm`) encased in exceptionally tough woody endocarp; careful manual cracking preserves unbroken kernels averaging **51.6–57.7% oil** (~**73% oleic acid** in *subsp. caffra* profiles), 28% protein, and strong oxidative stability for porridge enrichment, roasted nut butter, or cold-pressed culinary oil.[^pfaf_marula][^provenance_2022][^kernel_oil_2024]

[^sanbi_marula]: SANBI PlantZAfrica (*Sclerocarya birrea*): Feb–June abscission timing and ripening on ground.
[^pfaf_marula]: PFAF *Sclerocarya birrea*: <1-week fresh shelf life, 2–3 kernels/nut, high oil stability.
[^maturity_2026]: PMC13642297 (2026): green vs semi-ripe vs fully ripe °Brix, pH, titratable acidity, ~50% spoilage losses.
[^juice_processing_2023]: PMC10420766 (2023): raw vs boiled vs steamed marula juice yields and Vitamin C comparisons.
[^ferment_yeast_2023]: PMC10581541 (2023): 106 fermenting yeast strains (*Pichia*, *Saccharomyces*) isolated from Botswana marula.
[^marula_fly_2023]: PMC10926529 (2023): *Ceratitis cosyra* (marula fruit fly) host ecology and thermal tolerance.
[^provenance_2022]: PMC9578900 (2022): 7-day shade drying, 4.1–4.2% kernel moisture, 51.6–57.7% kernel fat across provenances.
[^kernel_oil_2024]: PMC11487415 (2024): ~73% oleic acid profile in *subsp. caffra* kernel oil.
[^food_safety_2025]: PMC11876377 (2025): spontaneous marula beer (0.9–5.5% v/v) and wine alcohol bounds.
