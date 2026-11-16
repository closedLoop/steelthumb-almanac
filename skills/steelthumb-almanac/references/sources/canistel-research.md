---
type: Source
title: 'Canistel Research Bibliography and Source Gaps'
description: >-
  Verified botanical taxonomy, UF/IFAS extension production and invasive-risk clearance, Morton
  historical pomology, Singapore NParks and UH-CTAHR synonym disambiguation, and peer-reviewed
  Sapotaceae latex and carotenoid studies for Pouteria campechiana.
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: canistel-research-coverage
      kind: descriptive
      statement: >-
        Verified primary evidence for Pouteria campechiana (Sapotaceae) integrates USDA-ARS
        GRIN-Global taxonomy, UF/IFAS Extension HS1049 (Florida cultivar ratings, -1.6/-5 °C
        freeze tolerances, bloom-vs-fill irrigation contrast, Apr-Sept soil chelated iron, cone
        pruning, stem-end splitting, and 3-10 d at 24-28 °C ripening), UF/IFAS Invasive Plant
        Assessment (Not a problem; may be recommended), Morton (2-wk decorticated seed emergence,
        California failure, chicle adulterant latex, 58 mg vit C / 3.7 mg niacin), Singapore NParks,
        UH-CTAHR F_N-49, and PMC Sapotaceae latex and carotenoid analyses.
      evidence:
        - source_id: grin_canistel
          relation: supports
          locator: GRIN Taxon 102607
        - source_id: edis_canistel
          relation: supports
          locator: HS1049 p.1-6
        - source_id: ifas_assessment_canistel
          relation: supports
          locator: UF/IFAS Assessment Zone Conclusions
        - source_id: morton_canistel
          relation: supports
          locator: Purdue NewCROP chapter
        - source_id: nparks_canistel
          relation: supports
          locator: NParks Flora 3086
        - source_id: ctahr_fn49
          relation: supports
          locator: F_N-49 Table 1
        - source_id: pmc_sapotaceae_review
          relation: supports
          locator: PMC12609538
        - source_id: pmc_canistel_carotenoids
          relation: supports
          locator: PMC11464659
    - id: canistel-research-gaps
      kind: descriptive
      statement: >-
        Key unresolved gaps include empirical chilling-injury thresholds for unripe canistel,
        objective harvest maturity cutoffs for green-peeled 'Fitzpatrick', resolution of early
        Singapore establishment failure vs current NParks botanical listing, and UH-CTAHR F_N-49
        botanical misprinting of Pouteria lucuma under Eggfruit/Canistel.
      evidence:
        - source_id: edis_canistel
          relation: qualifies
          locator: 'HS1049 Table 1 & p.5 (Fitzpatrick greenish-yellow maturity without Brix/starch cutoff)'
        - source_id: morton_canistel
          relation: qualifies
          locator: 'Section Climate (Reports failure to persist in Singapore)'
        - source_id: nparks_canistel
          relation: qualifies
          locator: 'NParks Flora 3086 (Lists P. campechiana alongside syn. P. lucuma)'
        - source_id: ctahr_fn49
          relation: qualifies
          locator: 'F_N-49 Table 1 (Prints Pouteria lucuma beside Eggfruit/Canistel)'
sources:
  - id: grin_canistel
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=102607
  - id: edis_canistel
    resource: https://journals.flvc.org/edis/en/article/download/116113/114290
  - id: ifas_assessment_canistel
    resource: https://assessment.ifas.ufl.edu/assessments/pouteria-campechiana/
  - id: morton_canistel
    resource: https://hort.purdue.edu/newcrop/morton/canistel.html
  - id: nparks_canistel
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/0/3086
  - id: ctahr_fn49
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
  - id: pmc_sapotaceae_review
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12609538/
  - id: pmc_canistel_carotenoids
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11464659/
---

# Canistel Research Bibliography and Source Gaps

<a id="canistel-research-coverage"></a>
Primary literature assembled for [Canistel](../crops/canistel.md) (*Pouteria campechiana*, Sapotaceae) combines USDA-ARS GRIN-Global taxonomy[^grin_canistel], UF/IFAS Extension `HS1049` cultural tables (`recommended vs unrecommended cultivars, calcareous iron chlorosis drenches, pre-bloom dry vs bloom-fill irrigation, cone canopy architecture, stem-split risk, and 24–28 °C ripening`)[^edis_canistel], UF/IFAS Invasive Plant Assessment clearance (`not a problem species across Florida`)[^ifas_assessment_canistel], Morton pomology (`recalcitrant seed decortication to 2 wk, latex chicle history, vitamin/niacin composition`)[^morton_canistel], Singapore NParks[^nparks_canistel], UH-CTAHR `F_N-49` propagation ratings[^ctahr_fn49], Mesoamerican Sapotaceae latex synthesis[^pmc_sapotaceae_review], and carotenoid profiling (`1,004.35 ug/g` beta-carotene DW)[^pmc_canistel_carotenoids].

## Remaining Gaps & Open Questions

<a id="canistel-research-gaps"></a>
- **Green-peel cultivar (`'Fitzpatrick'`) objective harvest cues**: UF/IFAS notes `'Fitzpatrick'` remains greenish-yellow at harvest unlike yellow-orange `'Fairchild #1'`, `'Oro'`, and `'Trompo'`, yet publishes no soluble-solids (`°Brix`) or starch-loss harvest threshold to replace color break[^edis_canistel].
- **Andean lúcuma (*P. lucuma*) nomenclatural slippage**: UH-CTAHR `F_N-49` prints *Pouteria lucuma* beside "Eggfruit / Canistel" and `NParks 3086` carries legacy synonym cross-links, whereas GRIN (`Taxon 102607`) and UF/IFAS `HS1049` maintain warm-tropical *P. campechiana* separate from cool-Andean *P. lucuma*[^grin_canistel][^edis_canistel][^nparks_canistel][^ctahr_fn49].
- **Singapore climate persistence conflict**: Morton (1987) reported that canistel failed in early Singapore introductions, whereas NParks currently inventories *P. campechiana* in its flora database; quantitative humid-equatorial fruit-set yield trials are absent[^morton_canistel][^nparks_canistel].
- **Controlled pre-ripe chilling injury threshold**: Unlike UF/CTAHR `F_N-36` for sapodilla (`<15 °C` chilling injury of hard fruit), verified cold-storage temperature minimums for unripe firm canistel remain unpublished in open extension guides.

[^grin_canistel]: USDA-ARS GRIN-Global Taxonomy, *Pouteria campechiana* (Taxon 102607), https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=102607
[^edis_canistel]: UF/IFAS Extension HS1049, *Canistel Growing in the Florida Home Landscape*, https://journals.flvc.org/edis/en/article/download/116113/114290
[^ifas_assessment_canistel]: UF/IFAS Assessment of Non-native Plants, *Pouteria campechiana*, https://assessment.ifas.ufl.edu/assessments/pouteria-campechiana/
[^morton_canistel]: Morton (1987), *Fruits of Warm Climates*: Canistel, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/canistel.html
[^nparks_canistel]: Singapore NParks Flora & Fauna Web, *Pouteria campechiana* (3086), https://www.nparks.gov.sg/florafaunaweb/flora/3/0/3086
[^ctahr_fn49]: UH-CTAHR Extension Publication F_N-49, *Tropical Fruit & Nut Propagation*, https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
[^pmc_sapotaceae_review]: PubMed Central PMC12609538, Mesoamerican Sapotaceae comparative review, https://pmc.ncbi.nlm.nih.gov/articles/PMC12609538/
[^pmc_canistel_carotenoids]: PubMed Central PMC11464659, Carotenoid composition in *Pouteria campechiana*, https://pmc.ncbi.nlm.nih.gov/articles/PMC11464659/
