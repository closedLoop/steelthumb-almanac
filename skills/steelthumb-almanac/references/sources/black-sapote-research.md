---
type: Source
title: 'Black Sapote Research Bibliography and Source Gaps'
description: >-
  Verified taxonomy, Florida extension horticulture, ethnobotanical toxicity, Singapore NParks
  water-stress rating, and peer-reviewed agroforestry and postharvest studies for Diospyros
  nigra (black sapote).
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: black-sapote-research-coverage
      kind: descriptive
      statement: >-
        Verified primary evidence for Diospyros nigra (syn. D. digyna, Ebenaceae) synthesizes
        USDA-ARS GRIN-Global taxonomy, UF/IFAS Extension HS1055 (dioecious/polygamous floral
        sexing, '-1/-2 °C' freeze thresholds, '3-14 d' ambient ripening, Fe/Zn/Mn/B nutrition, and
        'Merida'/'Reineke' cultivar yield), Purdue Morton (caustic unripe fish-poison toxicity and
        Diospyros revoluta square-calyx lookalike disambiguation), Singapore NParks moisture
        sensitivity, and three peer-reviewed PMC articles covering Mexican agroforestry climate,
        leaf esculetin bioactivity, and Sicilian ambient ripening organic-acid chemistry.
      evidence:
        - source_id: grin_black_sapote
          relation: supports
          locator: GRIN Taxon 495707
        - source_id: edis_black_sapote
          relation: supports
          locator: HS1055 p.1-6
        - source_id: morton_black_sapote
          relation: supports
          locator: Purdue NewCROP chapter
        - source_id: nparks_black_sapote
          relation: supports
          locator: NParks Flora 7090
        - source_id: pmc_black_sapote_nsc
          relation: supports
          locator: PMC5658181
        - source_id: pmc_black_sapote_metabolites
          relation: supports
          locator: PMC6918230
        - source_id: pmc_black_sapote_regeneration
          relation: supports
          locator: PMC11545823
    - id: black-sapote-research-gaps
      kind: descriptive
      statement: >-
        Major evidence gaps remain around paired cultivar self-incompatibility vs parthenocarpy
        tables, reproducible Brix/starch/firmness curves for harvest timing across olive-green
        selections, and controlled postharvest ethylene or cold-chain temperatures distinguishing
        chilling injury from natural fast pudding senescence.
      evidence:
        - source_id: edis_black_sapote
          relation: qualifies
          locator: 'HS1055 p.1-6 (General 3-14 d ambient range; limited clone-level pollination matrix)'
        - source_id: morton_black_sapote
          relation: qualifies
          locator: 'Harvesting & Pollination (Self-incompatibility note without modern clone chart)'
sources:
  - id: grin_black_sapote
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=495707
  - id: edis_black_sapote
    resource: https://journals.flvc.org/edis/en/article/download/116176/114345
  - id: morton_black_sapote
    resource: https://hort.purdue.edu/newcrop/morton/black_sapote.html
  - id: nparks_black_sapote
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/7/0/7090
  - id: pmc_black_sapote_nsc
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5658181/
  - id: pmc_black_sapote_metabolites
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6918230/
  - id: pmc_black_sapote_regeneration
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11545823/
---

# Black Sapote Research Bibliography and Source Gaps

<a id="black-sapote-research-coverage"></a>
Primary literature assembled for [Black Sapote](../crops/black-sapote.md) (*Diospyros nigra*, Ebenaceae) spans USDA-ARS GRIN-Global nomenclature[^grin_black_sapote], UF/IFAS Extension `HS1055` home-orchard production (`floral sexing, cultivar metrics, fertilizer tables, 3–14 day ambient softening, and 191.7 mg/100 g vitamin C`)[^edis_black_sapote], Purdue Morton historical pomology (`2–6 day olive-green vs 10 day bright-green pick contrast, unripe caustic fish-poison toxicity, and square-calyxed Diospyros revoluta lookalike exclusion`)[^morton_black_sapote], Singapore NParks moisture sensitivity records[^nparks_black_sapote], and PubMed Central studies documenting Mexican highland agroforestry (`1,100 masl`, `22 °C`, `1,100 mm`)[^pmc_black_sapote_nsc], leaf esculetin antimicrobial screening[^pmc_black_sapote_metabolites], and Sicilian June harvest `3-day` ripening fractions[^pmc_black_sapote_regeneration].

## Remaining Gaps & Open Questions

<a id="black-sapote-research-gaps"></a>
- **Cultivar pollination and parthenocarpy matrix**: UF/IFAS and Morton confirm male-only `3–7`-flower trees bear no fruit and some female selections are self-incompatible[^edis_black_sapote][^morton_black_sapote], yet controlled paired-clone compatibility and seedless fruit-set data across `'Merida'`/`'Reineke'`, `'Bernicker'`, `'Mossman'`, and `'Ricks Late'` remain uncompiled in open extension sources.
- **Objective harvest index beyond visual calyx lift**: Ripening span differs (`2–6 days` olive-green vs `10 days` full-size bright-green in Morton; `3–14 days` in `HS1055`)[^edis_black_sapote][^morton_black_sapote]; objective non-destructive flesh/soluble-solids cutoffs separating rubbery immature picks from sweet chocolate-softening picks are absent.
- **Mounded-hole unit typo in extension text**: `HS1055` prints `3–4 ft` alongside metric `(0.6–0.9 m)` on one line (`whereas 0.6–0.9 m equals 2–3 ft`) and uses `'Seperb'` for `'Superb'`; follow metric `0.6–0.9 m` (`2–3 ft`) mound elevation pending UF/IFAS errata[^edis_black_sapote].
- **Controlled postharvest temperature thresholds**: Unlike `F_N-36` for sapodilla, open extension tables for black sapote lack verified optimal storage temperature/humidity curves and chilling-injury thresholds before softening.

[^grin_black_sapote]: USDA-ARS GRIN-Global Taxonomy, *Diospyros nigra* (Taxon 495707), https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=495707
[^edis_black_sapote]: UF/IFAS Extension HS1055, *Black Sapote Growing in the Florida Home Landscape*, https://journals.flvc.org/edis/en/article/download/116176/114345
[^morton_black_sapote]: Morton (1987), *Fruits of Warm Climates*: Black Sapote, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/black_sapote.html
[^nparks_black_sapote]: Singapore NParks Flora & Fauna Web, *Diospyros nigra* (7090), https://www.nparks.gov.sg/florafaunaweb/flora/7/0/7090
[^pmc_black_sapote_nsc]: PubMed Central PMC5658181, *Diospyros digyna* Michoacán agroforestry physiology, https://pmc.ncbi.nlm.nih.gov/articles/PMC5658181/
[^pmc_black_sapote_metabolites]: PubMed Central PMC6918230, Leaf metabolites of *Diospyros digyna*, https://pmc.ncbi.nlm.nih.gov/articles/PMC6918230/
[^pmc_black_sapote_regeneration]: PubMed Central PMC11545823, *Diospyros digyna* Sicilian harvest and ripening organic acids/proanthocyanidins, https://pmc.ncbi.nlm.nih.gov/articles/PMC11545823/
