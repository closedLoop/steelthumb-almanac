---
type: Source
title: 'Soursop Research & Source Verification Ledger'
description: Verified HTTP 200 primary botanical, university extension, risk-assessment, and peer-reviewed clinical literature backing the Annona muricata OKF collection.
status: draft
sources:
  - id: grin-muricata
    title: 'GRIN-Global Taxonomy: Annona muricata L. (Taxon 3492)'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3492
  - id: ctahr-fn22
    title: 'UH-CTAHR Cooperative Extension: Soursop (F&N-22, June 2011)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-22.pdf
  - id: morton-soursop
    title: 'Purdue NewCROP: Soursop (Julia F. Morton, 1987)'
    resource: https://hort.purdue.edu/newcrop/morton/soursop.html
  - id: ifas-hs1499
    title: 'UF/IFAS Extension EDIS HS1499: Environmental Factors Impacting Subtropical and Tropical Fruit Crops (2026)'
    resource: https://journals.flvc.org/edis/en/article/download/139202/146093
  - id: ifas-eny834
    title: 'UF/IFAS Extension EDIS ENY-834: Insect/Mite Management in Annona spp.'
    resource: https://journals.flvc.org/edis/en/article/download/116101/114280/167090
  - id: ifas-hs1372
    title: 'UF/IFAS Extension EDIS HS1372: Hand Pruning and Training of Tropical and Subtropical Fruit Trees (2020)'
    resource: https://journals.flvc.org/edis/en/article/download/121890/124437
  - id: ifas-garden-annona
    title: 'UF/IFAS Gardening Solutions: Sweetsop, Soursop and Atemoya'
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/
  - id: nparks-muricata
    title: 'NParks Flora&FaunaWeb Singapore: Annona muricata L.'
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3258
  - id: pmc-mex-annona
    title: 'Current Situation and Perspectives of Fruit Annonaceae in Mexico (PMC8747276)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8747276/
  - id: pmc-cap-dose
    title: 'Annonaceae Consumption Worsens Disease Severity and Cognitive Deficits in Degenerative Parkinsonism (PMC10092620)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/
  - id: pmc-cap-coagg
    title: 'Protein Coaggregation in Caribbean Atypical Parkinsonism: The Contribution of Annonacin (PMC12287488)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12287488/
  - id: efsa-annona
    title: 'BfR / EFSA EU-FORA Series 3: Risk Assessment Regarding Annona muricata in Food Supplements (2020)'
    resource: https://www.efsa.europa.eu/sites/default/files/corporate_publications/files/200907-eu-fora-series-3.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: soursop-source-coverage
      kind: descriptive
      statement: Twelve directly inspected HTTP 200 sources anchor soursop taxonomy, humid-tropical cultivation, protogynous hand pollination, seed-borer and anthracnose triage, climacteric ripening, and annonacin neurotoxicity risk without relying on secondary gardening blogs.
      applicability:
        conditions: Complete reference corpus verified via direct HTTP fetch for Wave 3 Cluster w3-c6-annonaceae-custard-apples.
      evidence:
        - source_id: grin-muricata
          relation: supports
          locator: Taxonomic verification
        - source_id: ctahr-fn22
          relation: supports
          locator: Tropical agronomy, pH 5.0-6.5, pollination humidity, and postharvest baseline
        - source_id: morton-soursop
          relation: supports
          locator: Historical Pan-tropical cultivation and seed toxicity synthesis
        - source_id: ifas-hs1499
          relation: supports
          locator: 2026 abiotic thermal, wind, and flooding thresholds
        - source_id: ifas-eny834
          relation: supports
          locator: Dichogamy, beetle pollination, seed borer, hibiscus mealybug, and bronzing mite IPM
        - source_id: ifas-hs1372
          relation: supports
          locator: 8-12 ft pruning height and three-step collar-safe thinning protocol
        - source_id: ifas-garden-annona
          relation: supports
          locator: March pruning and cold sensitivity <50 °F
        - source_id: nparks-muricata
          relation: supports
          locator: Southeast Asian evergreen morphology, spine maturity cues, and anthracnose/Corticium sanitation
        - source_id: pmc-mex-annona
          relation: supports
          locator: Mexican cultivars, postharvest respiration/ethylene metrics, and acetogenin phytochemistry
        - source_id: pmc-cap-dose
          relation: supports
          locator: Clinical dose-response cohort data on Annonaceae fruit and herbal tea consumption
        - source_id: pmc-cap-coagg
          relation: supports
          locator: Mechanistic complex I and tau/alpha-synuclein aggregation evidence
        - source_id: efsa-annona
          relation: supports
          locator: European BfR/EFSA regulatory risk summary on food supplements
---

# Soursop Research & Source Verification Ledger

Return to [Soursop crop profile](../crops/soursop.md).

<a id="soursop-source-coverage"></a>
Every claim in the [Soursop](../crops/soursop.md) crop profile and its companion procedures ([Establish](../procedures/establish-soursop.md), [Pollinate & Diagnose](../procedures/pollinate-soursop.md), and [Harvest & Safety](../procedures/harvest-soursop.md)) traces to primary botanical, cooperative-extension, regulatory, or peer-reviewed clinical publications inspected directly over verified HTTP 200 endpoints:

1. **Botanical identity & nomenclature:** USDA-ARS GRIN-Global (*Taxon 3492*)[^grin-muricata].
2. **Lowland tropical agronomy & pollination:** UH–CTAHR *F&N-22*[^ctahr-fn22], Purdue NewCROP *Soursop*[^morton-soursop], NParks Singapore Flora&FaunaWeb[^nparks-muricata], UF/IFAS EDIS *HS1499* (2026)[^ifas-hs1499], and UF/IFAS Gardening Solutions[^ifas-garden-annona].
3. **Canopy training & IPM diagnostics:** UF/IFAS EDIS *HS1372*[^ifas-hs1372] and *ENY-834*[^ifas-eny834].
4. **Postharvest physiology & Mexican cultivar selection:** INIFAP/MDPI review (*PMC8747276*)[^pmc-mex-annona].
5. **Annonacin neurotoxicity & culinary food safety:** Movement Disorders Guadeloupe/Martinique cohort (*PMC10092620*)[^pmc-cap-dose], neuropathological/biophysical coaggregation study (*PMC12287488*)[^pmc-cap-coagg], and BfR/EFSA EU-FORA technical risk evaluation (*e181112*)[^efsa-annona].

## Recorded Source Nuances & Knowledge Gaps

- **Flood tolerance nuance:** UF/IFAS *HS1499* rates *Annona muricata* moderately flood-tolerant compared with flood-sensitive sugar apple[^ifas-hs1499], whereas UH–CTAHR[^ctahr-fn22] and NParks Singapore[^nparks-muricata] emphasize intolerance of waterlogged ground; practical establishment retains raised-bed aeration on shallow water-table soils.
- **Regional spacing range:** Small backyard dwarf-topped orchards in Puerto Rico plant at 2.4 × 2.4 m while fertile uncrowded orchards plant up to 6.0 × 7.5 m[^ctahr-fn22].
- **Remaining gap:** Quantitative cultivar comparisons on fruit-to-pulp recovery and cold-tolerance limits across rootstock combinations (such as *Annona glabra* pond apple vs. seedling *A. muricata*) remain thin in accessible public English extension sheets.

## Footnotes

[^grin-muricata]: USDA-ARS GRIN-Global Taxonomy, *Annona muricata* L. (Taxon 3492), [GRIN](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3492).
[^ctahr-fn22]: Love, K., & Paull, R. E. (2011), *Soursop (F&N-22)*, UH–CTAHR Cooperative Extension, [CTAHR PDF](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-22.pdf).
[^morton-soursop]: Morton, J. F. (1987), *Soursop — Fruits of Warm Climates*, Purdue NewCROP, [Purdue NewCROP](https://hort.purdue.edu/newcrop/morton/soursop.html).
[^ifas-hs1499]: Crane, J. H., et al. (2026), *Quick Guide to Environmental Factors Impacting Subtropical and Tropical Fruit Crops in Florida (HS1499)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/139202/146093).
[^ifas-eny834]: Peña, J. E., & Crane, J. H. (2006), *Insect/Mite Management in Annona spp. (ENY-834)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/116101/114280/167090).
[^ifas-hs1372]: Wasielewski, J., Crane, J. H., & Balerdi, C. (2020), *Hand Pruning and Training of Tropical and Subtropical Fruit Trees (HS1372)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/121890/124437).
[^ifas-garden-annona]: UF/IFAS Gardening Solutions, *Sweetsop, Soursop and Atemoya*, [UF/IFAS](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/).
[^nparks-muricata]: NParks Flora&FaunaWeb Singapore, *Annona muricata* L., [NParks](https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3258).
[^pmc-mex-annona]: Hernández Fuentes, L. M., et al. (2022), *Current Situation and Perspectives of Fruit Annonaceae in Mexico*, Plants via PMC, [PMC8747276](https://pmc.ncbi.nlm.nih.gov/articles/PMC8747276/).
[^pmc-cap-dose]: Cleret de Langavant, L., et al. (2022), *Annonaceae Consumption Worsens Disease Severity and Cognitive Deficits in Degenerative Parkinsonism*, Movement Disorders, [PMC10092620](https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/).
[^pmc-cap-coagg]: González-Lizárraga, F., et al. (2025), *Protein Coaggregation in Caribbean Atypical Parkinsonism: The Contribution of Annonacin*, [PMC12287488](https://pmc.ncbi.nlm.nih.gov/articles/PMC12287488/).
[^efsa-annona]: Raclariu-Manolica, A. C., Bakhiya, N., & Hirsch-Ernst, K. I. (2020), *Risk assessment regarding the use of Annona muricata in food supplements*, BfR / EFSA EU-FORA Series 3, [EFSA PDF](https://www.efsa.europa.eu/sites/default/files/corporate_publications/files/200907-eu-fora-series-3.pdf).
