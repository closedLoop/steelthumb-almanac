---
type: Source
title: 'American Persimmon (Diospyros virginiana) Research Register'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: src-pa-ploidy-pollination-nuance
      kind: descriptive
      statement: >-
        Purdue Extension notes standard dioecious fruiting requiring male trees alongside
        seedless selections such as 'Ennis', whereas Kentucky State University and University
        of Kentucky specify cytotype biology: most named northern cultivars are 90-chromosome
        hexaploids ('Meader', 'Prok', 'Yates') capable of parthenocarpic seedless set alone or
        embryo-aborted seedless fruit when pollinated by southern 60-chromosome tetraploid males.
      evidence:
        - source_id: purdue-ho108
          relation: supports
        - source_id: kysu-aps
          relation: qualifies
        - source_id: uky-ccd-cp1
          relation: supports
    - id: src-pa-open-gaps
      kind: descriptive
      statement: >-
        Kentucky State University highlights active commercial gaps in replicated multi-state
        cultivar yield trials and evidence-based fertilization and canopy training schedules for
        Diospyros virginiana; extension cold-stratification temperatures also vary (50 F in
        HO-108 vs 33-40 F in silvics literature).
      evidence:
        - source_id: kysu-aps
          relation: supports
        - source_id: purdue-ho108
          relation: supports
        - source_id: usda-fs-silvics
          relation: qualifies
sources:
  - id: usda-grin-persimmon
    title: 'GRIN-Global Taxon Profile: Diospyros virginiana L.'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=14329'
  - id: usda-nrcs-pg
    title: 'USDA NRCS Plant Guide: Common Persimmon (Diospyros virginiana L.)'
    resource: 'https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_divi5.pdf'
  - id: usda-fs-silvics
    title: 'USDA Forest Service Silvics of North America: Diospyros virginiana L.'
    resource: 'https://research.fs.usda.gov/download/treesearch/9525.pdf'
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
  - id: ncsu-divi5
    title: 'NC State Extension Gardener Plant Toolbox: Diospyros virginiana'
    resource: 'https://plants.ces.ncsu.edu/plants/diospyros-virginiana/'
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

Source catalog backing [American persimmon](../crops/persimmon-american.md) (*Diospyros virginiana*), its [establishment and tree care](../procedures/establish-persimmon-american.md), and [harvest, de-astringency, and freezing](../procedures/harvest-persimmon-american.md) procedures.

## Inspected primary sources

- **USDA-ARS GRIN-Global**, **USDA NRCS Plant Guide (`pg_divi5.pdf`)**, **USDA Forest Service Silvics (`9525.pdf`)**, & **NC State Extension**: Define native Eastern/Midwestern North American range, blocky bark morphology, deep taproot erosion-control value vs. transplant sensitivity, and fatal southern *Cephalosporium diospyri* persimmon wilt + twig girdler (*Oncideres cingulata*) vector/wound entry requiring sanitation burning and pitch/wax wound sealing.[^usda-grin-persimmon][^usda-nrcs-pg][^usda-fs-silvics][^ncsu-divi5]
- **Kentucky State University (`PomperAPSfin2.pdf`)** & **University of Kentucky (`CCD-CP-1`)**: Document 60- vs. 90-chromosome ploidy geography, parthenocarpy vs. seed abortion (`'Meader'`, `'Prok'`, `'Yates'`), 20 × 27 ft spacing, 1:20–23 male ratios, 2–5 yr grafted fruiting vs. 4–9 yr seedlings, 35–75 lb/tree mature yield, black-fleck pulp variation (`'Meader'`/`'Killen'`/`'Morris Burton'`), and calyx-on picking.[^kysu-aps][^uky-ccd-cp1]
- **Purdue Extension HO-108** & **Penn State Extension**: Debunk the frost-for-ripeness myth, contrast hardy *D. virginiana* (-20 to -25 °F) against *D. kaki* (<10 °F injury), establish taproot-vertical young liner planting, June biennial fruit thinning, stainless/non-metallic pulp sieving, and ~3-day refrigerated ripe shelf life.[^purdue-ho108][^psu-persimmon]
- **NCHFP (UGA)**, **ACES Food Safety**, & **Extension Horses**: Establish 1/8 tsp (375 mg)/quart ascorbic acid freezing protocol, explicitly prohibit unsafe home canning of persimmon puree (~pH 4.6 + uneven heat transfer), and document fatal equine gastric phytobezoar impaction hazards.[^nchfp-freezing][^aces-canning-safety][^extension-horses]

## Evidence disagreements and open research gaps

- <a id="src-pa-ploidy-pollination-nuance"></a>**Dioecy vs. 90-chromosome parthenocarpy & stratification:** Older generalist bulletins treat *D. virginiana* strictly as dioecious needing male pollinators (`HO-108` lists 50 °F 60–90 d moist stratification), whereas ploidy/breeding syntheses (`kysu-aps`, `uky-ccd-cp1`, `usda-fs-silvics`) explain parthenocarpic seedless set in 90-chromosome selections and cite 33–40 °F cold stratification.[^purdue-ho108][^kysu-aps][^uky-ccd-cp1]
- <a id="src-pa-open-gaps"></a>**Remaining gaps:** KSU workshop authors explicitly report sparse replicated multi-year cultivar yield trials and thin empirical data on orchard fertilization, training systems, and black-fleck inheritance.[^kysu-aps][^usda-fs-silvics]

[^usda-grin-persimmon]: USDA-ARS GRIN-Global. Diospyros virginiana L. Taxon Profile. https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=14329
[^usda-nrcs-pg]: USDA NRCS. Common Persimmon Plant Guide (pg_divi5.pdf). https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_divi5.pdf
[^usda-fs-silvics]: USDA Forest Service Silvics of North America: Diospyros virginiana L. https://research.fs.usda.gov/download/treesearch/9525.pdf
[^purdue-ho108]: Hayden, R.A. (2001). HO-108: Persimmons. Purdue University Extension. https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-108-w.html
[^kysu-aps]: Pomper, K., Crabtree, S., Lowe, J., & Lehman, J. Pawpaw and the American Persimmon (KSU/ASHS Workshop). https://kysu.edu/wp-content/uploads/2017/07/PomperAPSfin2.pdf
[^uky-ccd-cp1]: University of Kentucky Center for Crop Diversification. American Persimmon Crop Profile (CCD-CP-001). https://ccd.uky.edu/sites/default/files/2024-11/ccd-cp-001_american-persimmon.pdf
[^psu-persimmon]: Penn State Extension. Native Persimmon in the Garden and the Kitchen. https://extension.psu.edu/native-persimmon-in-the-garden-and-the-kitchen
[^ncsu-divi5]: NC State Extension Gardener Plant Toolbox: Diospyros virginiana. https://plants.ces.ncsu.edu/plants/diospyros-virginiana/
[^nchfp-freezing]: National Center for Home Food Preservation (UGA). Freezing Persimmons. https://nchfp.uga.edu/how/freeze/fruits/freezing-persimmons/
[^aces-canning-safety]: Brannon, B. (2025). The Truth About Canning Persimmons and What To Do Instead. Alabama Cooperative Extension System. https://www.aces.edu/blog/topics/food-safety/the-truth-about-canning-persimmons-and-what-to-do-instead/
[^extension-horses]: Extension Horses (2019). Are persimmons potentially harmful to horses? https://horses.extension.org/are-persimmons-potentially-harmful-to-horses/
