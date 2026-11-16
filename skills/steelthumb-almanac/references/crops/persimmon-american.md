---
type: Crop
title: 'American Persimmon (Diospyros virginiana)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: pa-taxonomy-vs-kaki
      kind: descriptive
      statement: >-
        American persimmon (Diospyros virginiana L., Ebenaceae) is a cold-hardy North American
        deciduous tree (USDA Zones 4-9, dormant hardiness to roughly -29 to -32 C / -20 to -25 F)
        with blocky dark-gray bark and 2 to 5 cm fragrant berries, distinct from tender Oriental
        persimmon (Diospyros kaki, injured below ~-12 C / 10 F).
      quantity:
        property: cold_hardiness_minimum
        unit: degC
        min: -32
        max: -29
      evidence:
        - source_id: usda-grin-persimmon
          relation: supports
        - source_id: purdue-ho108
          relation: supports
        - source_id: usda-nrcs-pg
          relation: supports
    - id: pa-deep-taproot
      kind: recommendation
      statement: >-
        Plant 1- to 2-year-old young bare-root liners or tall tree-pot stock (or direct-seed
        stratified seed) into deep digging holes without bending or coiling the thick, fragile
        taproot; older wild-dug trees rarely survive transplanting.
      evidence:
        - source_id: psu-persimmon
          relation: supports
        - source_id: uky-ccd-cp1
          relation: supports
        - source_id: usda-nrcs-pg
          relation: supports
    - id: pa-ploidy-parthenocarpy
      kind: descriptive
      statement: >-
        Diospyros virginiana is predominantly dioecious and exists in two cytotype races:
        southern/Appalachian 60-chromosome tetraploids and midwestern/northern 90-chromosome
        hexaploids. Most named northern cultivars ('Prok', 'Meader', 'Yates', 'Early Golden',
        'John Rick', 'Morris Burton') are 90-chromosome types; cultivars such as 'Meader' set
        seedless fruit parthenocarpically without males, and pollination of 90-chromosome females
        by 60-chromosome males triggers seed abortion yielding mostly seedless fruit.
      evidence:
        - source_id: kysu-aps
          relation: supports
        - source_id: uky-ccd-cp1
          relation: supports
        - source_id: purdue-ho108
          relation: qualifies
          note: HO-108 advises male trees for reliable seeded crop set while recognizing propagated seedless selections such as 'Ennis'.
    - id: pa-astringency-jelly-soft
      kind: descriptive
      statement: >-
        Unripe and firm American persimmon flesh is fiercely puckering and inedible due to
        soluble tannins; true edibility develops only when fruit softens to a translucent
        jelly-soft consistency (by natural ripening on-tree before or after frost, or off-vine
        with ethylene/freezing/drying). Frost is NOT biologically required for sweetness.
      evidence:
        - source_id: purdue-ho108
          relation: supports
        - source_id: psu-persimmon
          relation: supports
        - source_id: kysu-aps
          relation: supports
    - id: pa-canning-unsafe-horse-hazard
      kind: descriptive
      statement: >-
        There are NO tested safe home-canning recipes for persimmon puree because fruit pH
        hovers near or above pH 4.6 and dense puree resists heat penetration (creating botulism
        risk even in pressure canners); freeze sieved pulp instead. Keep horses strictly fenced
        away from fruiting trees because ingested persimmon tannins polymerize in stomach acid
        into obstructive gastric phytobezoars causing fatal colic or stomach rupture.
      evidence:
        - source_id: aces-canning-safety
          relation: supports
        - source_id: nchfp-freezing
          relation: supports
        - source_id: extension-horses
          relation: supports
sources:
  - id: usda-grin-persimmon
    title: 'GRIN-Global Taxon Profile: Diospyros virginiana L.'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=14329'
  - id: usda-nrcs-pg
    title: 'USDA NRCS Plant Guide: Common Persimmon (Diospyros virginiana L.)'
    resource: 'https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_divi5.pdf'
  - id: purdue-ho108
    title: 'Purdue University Extension (HO-108): Persimmons'
    resource: 'https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-108-w.html'
  - id: kysu-aps
    title: 'Pomper et al. (KSU/ASHS): Pawpaw and the American Persimmon'
    resource: 'https://kysu.edu/wp-content/uploads/2017/07/PomperAPSfin2.pdf'
  - id: uky-ccd-cp1
    title: 'University of Kentucky Center for Crop Diversification (CCD-CP-1): American Persimmon'
    resource: 'https://ccd.uky.edu/sites/default/files/2024-11/ccd-cp-001_american-persimmon.pdf'
  - id: psu-persimmon
    title: 'Penn State Extension: Native Persimmon in the Garden and the Kitchen'
    resource: 'https://extension.psu.edu/native-persimmon-in-the-garden-and-the-kitchen'
  - id: nchfp-freezing
    title: 'National Center for Home Food Preservation (UGA): Freezing Persimmons'
    resource: 'https://nchfp.uga.edu/how/freeze/fruits/freezing-persimmons/'
  - id: aces-canning-safety
    title: 'Alabama Cooperative Extension System: The Truth About Canning Persimmons and What To Do Instead'
    resource: 'https://www.aces.edu/blog/topics/food-safety/the-truth-about-canning-persimmons-and-what-to-do-instead/'
  - id: extension-horses
    title: 'Extension Horses: Are persimmons potentially harmful to horses?'
    resource: 'https://horses.extension.org/are-persimmons-potentially-harmful-to-horses/'
---

<a id="pa-taxonomy-vs-kaki"></a>American persimmon (*Diospyros virginiana* L., Ebenaceae) is a slow-growing North American deciduous tree native from Connecticut and southern New York west to Kansas and south to Florida and Texas.[^usda-grin-persimmon][^usda-nrcs-pg] Hardy across USDA Zones 4–9 down to -29 to -32 °C (-20 to -25 °F), it develops characteristic thick dark-gray blocky bark and 2 to 5 cm fragrant orange-to-plum berries, distinguishing it cleanly from tender Oriental persimmon (*Diospyros kaki*), which suffers severe winter damage below about -12 °C (10 °F).[^purdue-ho108][^psu-persimmon]

<a id="pa-deep-taproot"></a>The tree drives a deep, coarse, sparsely branched taproot early in life, making established trees extremely difficult to move; plant vigorous 1- to 2-year-old bare-root liners, deep container stock, or direct-sown stratified seeds in deep holes without bending or pruning off the main taproot.[^psu-persimmon][^uky-ccd-cp1][^usda-nrcs-pg] <a id="pa-ploidy-parthenocarpy"></a>Wild trees are mostly dioecious (male and female flowers on separate trees), occurring across 60-chromosome southern/Appalachian and 90-chromosome midwestern/northern races: most named northern orchard selections (`'Prok'`, `'Meader'`, `'Yates'`, `'Early Golden'`, `'John Rick'`, `'Morris Burton'`) are 90-chromosome cultivars (`'Meader'` and `'Prok'` reliably set seedless fruit parthenocarpically without males, and pollen from 60-chromosome wild males causes embryo abortion leading to largely seedless fruit on 90-chromosome females).[^kysu-aps][^uky-ccd-cp1][^purdue-ho108]

<a id="pa-astringency-jelly-soft"></a>Green or merely firm-orange American persimmons contain intense soluble tannins that pucker the mouth aggressively; eat or puree fruit only once it reaches a wrinkled, translucent, **jelly-soft** consistency (frost is a common seasonal coincidence rather than a biological requirement, and early selections ripen cleanly before freeze).[^purdue-ho108][^psu-persimmon][^kysu-aps] <a id="pa-canning-unsafe-horse-hazard"></a>Because fruit acidity hovers near or above pH 4.6 and dense puree heats unevenly, there are NO safe home-canning recipes for persimmon puree (freeze sieved pulp instead), and horses must be fenced away from trees to prevent fatal gastric phytobezoars.[^aces-canning-safety][^nchfp-freezing][^extension-horses]

## Lifecycle procedures

- [Establish and maintain American persimmon](../procedures/establish-persimmon-american.md): deep taproot planting, dioecious vs. 90-chromosome cultivar pollination, orchard spacing, biennial thinning, and persimmon wilt (*Cephalosporium diospyri*) / twig girdler management.
- [Harvest, ripen, and process American persimmon](../procedures/harvest-persimmon-american.md): jelly-soft tannin loss vs. frost myth, calyx-on harvest, ethylene/cold ripening, black-fleck cultivar selection, stainless-steel pulp sieving, and safe NCHFP freezing + livestock warning.
- [American persimmon research synthesis](../sources/persimmon-american-research.md): USDA NRCS, Kentucky/Purdue/Penn State extension, food-safety, and equine veterinary primary sources.

## Quick reference

| Dimension | Practical summary |
| --- | --- |
| Material & cultivars | Native *D. virginiana* (Zones 4–9; distinct from tender *D. kaki*). Grafted 90-chr cultivars bear in 2–5 yr (`'Prok'`, `'Meader'`, `'Yates'`, `'Early Golden'`, `'John Rick'`, `'Morris Burton'`, `'Killen'`, seedless `'Ennis'`); `'Meader'`, `'Killen'`, and `'Morris Burton'` have few/no dark pulp flecks.[^kysu-aps][^purdue-ho108][^uky-ccd-cp1] |
| Site, soil & pH | Full sun for heavy fruiting (persists in light understory); best on moist, well-drained heavy loams and river terraces, yet adapts to hot, dry, rocky, or seasonally wet soils. Suckers heavily from injured roots.[^usda-nrcs-pg][^psu-persimmon] |
| Planting & layout | Plant **1–2 yr young bare-root or tall pot stock** deep without bending the taproot; space **20 × 20 ft** (garden) to **20 × 27 ft** (orchard). For seeded fruit in dioecious blocks include 1 male per 20–23 females; `'Meader'`/`'Prok'` crop seedlessly alone.[^psu-persimmon][^purdue-ho108][^uky-ccd-cp1] |
| Training & care | Minimal pruning after initial modified-leader structure except dead/broken limbs or height containment; light fertility only (avoid excess lawn N); thin >half fruit within 1 mo after June bloom in heavy "on" years on young trees to soften biennial bearing.[^purdue-ho108] |
| Diagnostics & investigate | **Rapid crown wilt / death within 1–2 yr (South):** *Cephalosporium diospyri* persimmon wilt entering wounds/twig-girdler cuts—burn infected trees and seal healthy trunk bruises with pitch/wax.[^usda-nrcs-pg] **Cleanly ring-severed pencil twigs on ground:** twig girdler (*Oncideres cingulata*) beetle.[^usda-nrcs-pg] **Brown silk tents / large hornworms:** webworm & hickory horned devil.[^usda-nrcs-pg][^kysu-aps] **Green fruit never softening:** picked too immature or unpollinated drop; freeze/ethylene only works near maturity.[^psu-persimmon] |
| Harvest & storage | Mature grafted trees yield **35–75 lb/tree** in Sept–Nov. Wait for **jelly-soft** ripeness (or pick firm-colored with calyx cap on to soften off-tree away from bruising). Store peak-soft fruit <=3 d refrigerated, or near 0 °C 2–3 wk when picked firmer before pureeing.[^kysu-aps][^psu-persimmon][^uky-ccd-cp1] |
| Culinary & safety | Unripe flesh strongly astringent (tannins); crush through non-metallic/stainless sieve; add 1/8 tsp (375 mg) ascorbic acid/qt and **freeze** puree or whole fruit (NCHFP). **Do NOT home-can persimmon puree** (unsafe pH ~4.6 & uneven heat transfer). **Toxic/impaction hazard to horses:** keep horses off fallen fruit/pasture trees (gastric phytobezoars).[^nchfp-freezing][^aces-canning-safety][^purdue-ho108][^extension-horses] |
| Sources & gaps | Rich taxonomic, ploidy, taproot, wilt, and food-safety documentation (USDA NRCS, Purdue HO-108, KSU, UKY, PSU, ACES, NCHFP, Extension Horses). Open gaps noted by KSU: replicated multi-state cultivar yield trials and standardized orchard fertilization/training schedules.[^kysu-aps][^uky-ccd-cp1] |

[^usda-grin-persimmon]: USDA-ARS GRIN-Global. Diospyros virginiana L. Taxon Profile. https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=14329
[^usda-nrcs-pg]: USDA NRCS. Common Persimmon Plant Guide (pg_divi5.pdf). https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_divi5.pdf
[^purdue-ho108]: Hayden, R.A. (2001). HO-108: Persimmons. Purdue University Extension. https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-108-w.html
[^kysu-aps]: Pomper, K., Crabtree, S., Lowe, J., & Lehman, J. Pawpaw and the American Persimmon (KSU/ASHS Workshop). https://kysu.edu/wp-content/uploads/2017/07/PomperAPSfin2.pdf
[^uky-ccd-cp1]: University of Kentucky Center for Crop Diversification. American Persimmon Crop Profile (CCD-CP-001). https://ccd.uky.edu/sites/default/files/2024-11/ccd-cp-001_american-persimmon.pdf
[^psu-persimmon]: Penn State Extension. Native Persimmon in the Garden and the Kitchen. https://extension.psu.edu/native-persimmon-in-the-garden-and-the-kitchen
[^nchfp-freezing]: National Center for Home Food Preservation (UGA). Freezing Persimmons. https://nchfp.uga.edu/how/freeze/fruits/freezing-persimmons/
[^aces-canning-safety]: Brannon, B. (2025). The Truth About Canning Persimmons and What To Do Instead. Alabama Cooperative Extension System. https://www.aces.edu/blog/topics/food-safety/the-truth-about-canning-persimmons-and-what-to-do-instead/
[^extension-horses]: Extension Horses (2019). Are persimmons potentially harmful to horses? https://horses.extension.org/are-persimmons-potentially-harmful-to-horses/
