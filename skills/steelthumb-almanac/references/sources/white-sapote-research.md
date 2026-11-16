---
type: Source
title: 'White Sapote Research Bibliography and Source Gaps'
description: >-
  Verified botanical, extension, postharvest, phytosanitary, and toxicological bibliography and
  research gaps for Casimiroa edulis (white sapote, Rutaceae).
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: white-sapote-research-coverage
      kind: descriptive
      statement: >-
        Verified primary coverage for Casimiroa edulis brings together USDA-ARS GRIN-Global
        Rutaceae taxonomy, UF/IFAS Extension Home Landscape guide HS1054 (cultivars, cool/dry
        bloom dormancy, seed poisoning, scab, clipping, 26-28 °C ripening), Morton's comparative
        California/Florida/New Zealand pomology and raw-seed toxicology, UH-CTAHR F_N-36/F_N-49, and
        PMC papers on peel/seed bioactives, pulp chemistry/yoghurt pasteurization, and Rutaceae
        psyllid host ecology.
      evidence:
        - source_id: grin_white_sapote
          relation: supports
          locator: GRIN Taxon 9292
        - source_id: edis_white_sapote
          relation: supports
          locator: HS1054 p.1-6
        - source_id: morton_white_sapote
          relation: supports
          locator: Purdue NewCROP chapter
        - source_id: ctahr_fn36
          relation: supports
          locator: F_N-36 p.11-12 & Table 1
        - source_id: pmc_white_sapote_psyllid
          relation: supports
          locator: PMC8156214 Abstract & Results
    - id: white-sapote-research-gaps
      kind: descriptive
      statement: >-
        Major unresolved evidence gaps include standardized cross-pollination compatibility matrices
        across functionally female vs hermaphroditic clones, reconciling UH-CTAHR rapid field-chill
        advice vs Table 1 20 °C holding and UF/IFAS 26-28 °C ripening, and direct controlled-trial
        irrigation/salinity data across arid vs humid subtropical soils.
      evidence:
        - source_id: edis_white_sapote
          relation: qualifies
          locator: HS1054 p.1-2, p.5 (Functional femaleness, 26-28 °C ripen)
        - source_id: ctahr_fn36
          relation: qualifies
          locator: p.11 & Table 1 (Immediate field chill vs 68 °F / 20 °C Table 1)
        - source_id: morton_white_sapote
          relation: qualifies
          locator: Sections Pollination & Varieties (Aborted stigmas, C. tetrameria bitterness)
sources:
  - id: grin_white_sapote
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=9292
  - id: edis_white_sapote
    resource: https://journals.flvc.org/edis/en/article/download/116115/114292
  - id: morton_white_sapote
    resource: https://hort.purdue.edu/newcrop/morton/white_sapote.html
  - id: ctahr_fn36
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
  - id: ctahr_fn49
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
  - id: pmc_white_sapote_peel_seed
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5788222/
  - id: pmc_white_sapote_yoghurt
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9304470/
  - id: pmc_white_sapote_psyllid
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8156214/
---

# White Sapote Research Bibliography and Source Gaps

<a id="white-sapote-research-coverage"></a>
Primary references assembled for [White Sapote](../crops/white-sapote.md) (*Casimiroa edulis*, Rutaceae) encompass USDA-ARS GRIN-Global Rutaceae classification[^grin_white_sapote], Florida extension guidance covering cultivars, dormancy bloom cues, `3-week` seed viability, wide-root spacing, scab, stem clipping, and `26–28 °C` ripening[^edis_white_sapote], Morton's comparative California, Florida, and New Zealand records alongside aborted-stigma biology, wooly-leaved *C. tetrameria* bitterness, and raw seed alkaloid toxicology[^morton_white_sapote], UH-CTAHR propagation (`Grafting XX`) and foam-padded single-layer postharvest notes[^ctahr_fn36][^ctahr_fn49], peel/seed metabolite quantification[^pmc_white_sapote_peel_seed], fresh pulp physicochemical metrics (`15.6 °Brix`, `pH 5.80`)[^pmc_white_sapote_yoghurt], and Mexican citrus-zone psyllid (*Trioza erytreae*) host modeling[^pmc_white_sapote_psyllid].

## Remaining Gaps & Open Questions

<a id="white-sapote-research-gaps"></a>
- **Pollination compatibility charts**: Both Morton and UF/IFAS stress that some clones suffer pollen sterility or aborted stigmas (functionally female flowers) causing premature fruit drop[^edis_white_sapote][^morton_white_sapote], yet open extension sources lack a modern cultivar-by-cultivar pollinizer pairing matrix (`'Suebelle'`, `'Pike'`, `'Dade'`, `'Wilson'`, `'Reinekie'`, `'Golden'`).
- **Postharvest temperature contradiction**: UF/IFAS ripens firm-clipped white sapotes warm at `26–28 °C` (`79–82 °F`) before `7–10 d` refrigeration (`Morton`: `>=14 d` ripe fridge life), whereas UH-CTAHR `F_N-36` prose advises prompt field chilling at `3/4` ripeness while its Table 1 specifies `20 °C` (`68 °F`), `85–90%` RH for `14–21 d`[^edis_white_sapote][^ctahr_fn36][^morton_white_sapote]. Controlled chilling-injury thresholds vs ripeness stage remain unvalidated across modern varieties.
- **Cold hardiness & *C. tetrameria* status**: Reported mature survival ranges from `-3.3 °C` (`26 °F`) in humid Florida up to `-6.7 °C` (`20 °F`) in drier California wood, while the exact taxonomic/clonal boundary and rootstock influence of woolly-leaved *C. tetrameria* remain unsettled across public trials[^edis_white_sapote][^morton_white_sapote].

[^grin_white_sapote]: USDA-ARS GRIN-Global Taxonomy, *Casimiroa edulis* La Llave & Lex. (Taxon 9292), https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=9292
[^edis_white_sapote]: Crane, J.H. & Balerdi, C.F. (Nov 2005), *White Sapote Growing in the Home Landscape*, UF/IFAS Extension HS1054 (HS304), https://journals.flvc.org/edis/en/article/download/116115/114292
[^morton_white_sapote]: Morton, J.F. (1987), *White Sapote*, Fruits of Warm Climates, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/white_sapote.html
[^ctahr_fn36]: Love, K., Chen, N., & Paull, R.E. (July 2014), *Harvest and Postharvest Tips*, UH-CTAHR F_N-36, https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
[^ctahr_fn49]: Love, K. et al. (July 2017), *Tropical Fruit Tree Propagation Guide*, UH-CTAHR F_N-49, https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
[^pmc_white_sapote_peel_seed]: Elkady, W.M. et al. (2017), *Chemical Profile and Biological Activity of Casimiroa Edulis Non-Edible Fruit's Parts*, PMC5788222, https://pmc.ncbi.nlm.nih.gov/articles/PMC5788222/
[^pmc_white_sapote_yoghurt]: Shalaby, A.S. et al. (2022), *Probiotic yoghurt flavored with white sapote fruit*, PMC9304470, https://pmc.ncbi.nlm.nih.gov/articles/PMC9304470/
[^pmc_white_sapote_psyllid]: *African Citrus psyllid Trioza erytreae alternate host Casimiroa edulis*, PMC8156214, https://pmc.ncbi.nlm.nih.gov/articles/PMC8156214/
