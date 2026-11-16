---
type: Crop
title: Salicornia food crop
description: Cultivated annual halophytic marsh samphires (Salicornia europaea agg. and Salicornia bigelovii) grown for crisp pre-woody green shoots in drained brackish or salt-amended beds.
status: draft
sources:
- id: pmc4268490
  title: 'Singh et al. (2014) — Salicornia as a crop plant in temperate regions: selection of genetically characterized ecotypes and optimization of their cultivation conditions'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC4268490/
- id: pmc9033102
  title: 'Cárdenas-Pérez et al. (2022) — Salicornia europaea L. Functional Traits Indicate Its Optimum Growth'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9033102/
- id: pmc9572425
  title: 'Lyra et al. (2022) — Evaluation of Salicornia bigelovii Germplasm for Food Use in Egypt and the United Arab Emirates'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9572425/
- id: pmc9655280
  title: 'Alfheeaid et al. (2022) — Salicornia bigelovii, S. brachiata and S. herbacea: Their Nutritional Characteristics and an Evaluation of Their Potential as Salt Substitutes'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9655280/
- id: rhs-salicornia
  title: RHS Plant Finder — Salicornia europaea agg. (marsh samphire)
  resource: https://www.rhs.org.uk/plants/160991/salicornia-europaea-agg/details
- id: rhs-crithmum
  title: RHS Plant Finder — Crithmum maritimum (rock samphire)
  resource: https://www.rhs.org.uk/plants/24479/crithmum-maritimum/details
- id: grin-salicornia-bigelovii
  title: USDA-ARS GRIN-Global — Salicornia bigelovii Torr.
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=412197
- id: icba-salicornia
  title: ICBA — Salicornia Biosaline Agriculture
  resource: https://www.biosaline.org/projects/salicornia-biosaline-agriculture
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity-and-taxonomy
    kind: descriptive
    statement: Culinary marsh samphire (sea beans, sea asparagus, hamcho) encompasses fast-growing leafless annual euhalophytes in the Amaranthaceae family, chiefly temperate diploid/tetraploid lineages in the Salicornia europaea aggregate (including S. ramosissima and S. dolichostachya, often historically labeled S. herbacea) and the warmer-season North American tetraploid Salicornia bigelovii, distinguished by acutely mucronate bracts.
    applicability:
      conditions: Cultivated annual Salicornia lineages for vegetable shoots and oilseed production.
    evidence:
    - source_id: pmc4268490
      relation: supports
      locator: Abstract / Discussion (Identification by ETS)
    - source_id: pmc9655280
      relation: supports
      locator: Sections 2, 3, and 5
    - source_id: rhs-salicornia
      relation: supports
      locator: Taxon entry Salicornia europaea agg.
    - source_id: grin-salicornia-bigelovii
      relation: supports
      locator: Taxon Salicornia bigelovii Torr.
  - id: lookalike-separation
    kind: recommendation
    statement: Do not confuse annual Salicornia crops with woody perennial Sarcocornia (such as Sarcocornia perennis, Genetically resolved as a distinct genus) or with aromatic cliff-dwelling rock samphire (Crithmum maritimum in the carrot family Apiaceae), which prefers dry rocky ledges rather than brackish mudflats.
    applicability:
      conditions: Seed sourcing, culinary labeling, and coastal identification where common name "samphire" overlaps.
    evidence:
    - source_id: pmc4268490
      relation: supports
      locator: Discussion (Identification of Salicornia spp.)
    - source_id: pmc9655280
      relation: supports
      locator: Conclusions (perennial Sarcocornia contrast)
    - source_id: rhs-crithmum
      relation: supports
      locator: Taxon entry Crithmum maritimum
  - id: salinity-window
    kind: descriptive
    statement: Although germination and early emergence succeed best in low salinity (0 to 100 mM NaCl), established Salicornia crops are euhalophytes whose vegetative shoot expansion and succulence peak in brackish-to-moderate salinity—roughly 100 to 257 mM NaCl for temperate S. dolichostachya and S. ramosissima or 200 to 400 mM NaCl for S. europaea—while freshwater (0 mM) and hypersaline conditions (513 to 1000 mM) depress growth.
    quantity:
      property: irrigation_salinity_optimum
      min: 100
      max: 400
      unit: mM NaCl
    applicability:
      conditions: Post-emergence vegetative growth across S. dolichostachya, S. ramosissima, and S. europaea trials; germination is separately salt-inhibited.
    evidence:
    - source_id: pmc4268490
      relation: supports
      locator: Results Table 8 & Table 9; Discussion
    - source_id: pmc9033102
      relation: supports
      locator: Abstract & Section 2.1–2.2
    - source_id: icba-salicornia
      relation: supports
      locator: Project overview (saline desert irrigation)
  - id: harvest-and-safety
    kind: recommendation
    statement: Clip crisp green terminal shoots (10 to 15 cm) before lower stems lignify or turn red in autumn, verify cultivation substrates are free of heavy-metal contamination because Salicornia hyperaccumulates salts alongside trace metals (nickel, arsenic, cadmium in polluted sites), and moderate dietary intake for sodium (over 1,500 to 3,400 mg per 100 g fresh weight depending on substrate salinity) and high iodine.
    applicability:
      conditions: Fresh gourmet market, home brackish-bed gardens, and wild-estuary avoidance.
    evidence:
    - source_id: pmc9572425
      relation: supports
      locator: Section 2.5 & Abstract
    - source_id: pmc9033102
      relation: supports
      locator: Introduction (senescence reddening)
    - source_id: pmc9655280
      relation: supports
      locator: Section 8 (sodium, iodine, and heavy-metal remediation)
---

# Salicornia food crop

<a id="identity-and-taxonomy"></a>
Culinary marsh samphire (sea beans, sea asparagus, *hamcho*) encompasses fast-growing leafless annual euhalophytes in the Amaranthaceae family, chiefly temperate diploid/tetraploid lineages in the *Salicornia europaea* aggregate (including *S. ramosissima* and *S. dolichostachya*, often historically labeled *S. herbacea*)[^pmc4268490][^rhs-salicornia] and the warmer-season North American tetraploid *Salicornia bigelovii*, distinguished by acutely mucronate bracts.[^pmc9655280][^grin-salicornia-bigelovii]

<a id="lookalike-separation"></a>
Do not confuse annual *Salicornia* crops with woody perennial *Sarcocornia* (such as *Sarcocornia perennis*, genetically resolved as a distinct genus)[^pmc4268490][^pmc9655280] or with aromatic cliff-dwelling rock samphire (*Crithmum maritimum* in the carrot family Apiaceae), which prefers dry rocky ledges rather than brackish mudflats.[^rhs-crithmum]

<a id="salinity-window"></a>
Although germination and early emergence succeed best in low salinity (0 to 100 mM NaCl), established *Salicornia* crops are euhalophytes whose vegetative shoot expansion and succulence peak in brackish-to-moderate salinity—roughly 100 to 257 mM NaCl for temperate *S. dolichostachya* and *S. ramosissima*[^pmc4268490] or 200 to 400 mM NaCl for *S. europaea*—while freshwater (0 mM) and hypersaline conditions (513 to 1000 mM) depress growth.[^pmc9033102][^icba-salicornia]

<a id="harvest-and-safety"></a>
Clip crisp green terminal shoots (10 to 15 cm) before lower stems lignify or turn red in autumn,[^pmc9572425][^pmc9033102] verify cultivation substrates are free of heavy-metal contamination because *Salicornia* hyperaccumulates salts alongside trace metals (nickel, arsenic, cadmium in polluted sites), and moderate dietary intake for sodium (over 1,500 to 3,400 mg per 100 g fresh weight depending on substrate salinity) and high iodine.[^pmc9572425][^pmc9655280]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Select defined annual seed lots matched to climate: temperate *S. europaea* / *S. dolichostachya* / *S. ramosissima* for cool northern summers or *S. bigelovii* (`ICBA-10`) for hot arid/coastal systems; avoid mixing perennial *Sarcocornia*[^pmc4268490][^pmc9572425] |
| Site / Soil / pH | Full sun, porous sandy or peat-perlite bed with positive drainage and leaching fraction so salt does not crust the root zone; watch alkaline seawater pH (> 8.0) locking out iron in hydroponics in [Establish Salicornia](../procedures/establish-salicornia-food-crop.md) |
| Planting / Spacing / Propagules | Sow ungraded dimorphic seed shallowly under low salinity (0–100 mM NaCl) at ~15 to 20/10 °C; space 20 cm in-row or direct-seed continuous rows at 0.5 g/m² in 50–100 cm rows in [Establish Salicornia](../procedures/establish-salicornia-food-crop.md) |
| Care / Salinity / Light | Ramp irrigation salinity to 100–257 mM NaCl (or ~200–400 mM for *S. europaea*) only after establishment; maintain long photoperiods (>= 14–18 h northern genotypes, >= 13.5 h southern) to delay flowering in [Establish Salicornia](../procedures/establish-salicornia-food-crop.md) |
| Diagnostics / Investigate | Distinguish iron chlorosis in high-pH hydroponics (fixable with Fe-EDDHA) from silt-loam drip salt buildup (`ECe` climbing to ~28 dS/m without leaching) and late-season red senescence in [Harvest Salicornia](../procedures/harvest-salicornia-food-crop.md) |
| Harvest & Postharvest | Snip tender crisp green 10–15 cm upper shoots before flowering/lignification; expect slow multi-week regrowth if cutting at 10 cm stubble; blanch or brine-rinse excess surface salt in [Harvest Salicornia](../procedures/harvest-salicornia-food-crop.md) |
| Safety / Lookalikes | Do not forage polluted coastal marshes (accumulates Ni, As, Cd); separate annual *Salicornia* from woody *Sarcocornia* and rock samphire (*Crithmum maritimum*); limit high-Na shoots in hypertension or iodine-sensitive diets[^pmc9655280] |
| Sources / Gaps | [Source inspection](../sources/salicornia-food-crop-research.md) summarizes temperate UK/German trials, UAE/Egypt *S. bigelovii* trials, and unresolved fertilizer-EC curves for container home growers |

Commercial oilseed extraction (seeds yield ~20–30% edible linoleic-rich oil) and livestock fodder integration sit outside this fresh-vegetable profile.[^pmc9572425][^pmc9655280] No supplied field report is attached.

[^pmc4268490]: [Singh et al. (2014) — Salicornia as a crop plant in temperate regions: selection of genetically characterized ecotypes and optimization of their cultivation conditions](https://pmc.ncbi.nlm.nih.gov/articles/PMC4268490/).
[^pmc9033102]: [Cárdenas-Pérez et al. (2022) — Salicornia europaea L. Functional Traits Indicate Its Optimum Growth](https://pmc.ncbi.nlm.nih.gov/articles/PMC9033102/).
[^pmc9572425]: [Lyra et al. (2022) — Evaluation of Salicornia bigelovii Germplasm for Food Use in Egypt and the United Arab Emirates](https://pmc.ncbi.nlm.nih.gov/articles/PMC9572425/).
[^pmc9655280]: [Alfheeaid et al. (2022) — Salicornia bigelovii, S. brachiata and S. herbacea: Their Nutritional Characteristics and an Evaluation of Their Potential as Salt Substitutes](https://pmc.ncbi.nlm.nih.gov/articles/PMC9655280/).
[^rhs-salicornia]: [RHS Plant Finder — Salicornia europaea agg. (marsh samphire)](https://www.rhs.org.uk/plants/160991/salicornia-europaea-agg/details).
[^rhs-crithmum]: [RHS Plant Finder — Crithmum maritimum (rock samphire)](https://www.rhs.org.uk/plants/24479/crithmum-maritimum/details).
[^grin-salicornia-bigelovii]: [USDA-ARS GRIN-Global — Salicornia bigelovii Torr.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=412197).
[^icba-salicornia]: [ICBA — Salicornia Biosaline Agriculture](https://www.biosaline.org/projects/salicornia-biosaline-agriculture).
