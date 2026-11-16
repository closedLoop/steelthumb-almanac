---
type: Source
title: 'Lemon Research Bibliography and Source Gaps'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: lemon-research-coverage
      kind: descriptive
      statement: >-
        Primary coverage for Citrus × limon combines USDA GRIN taxonomy, Purdue Morton horticultural
        monographs, Southern/Northern US extension guides (UGA, Clemson, UF/IFAS, MSU, UMD, UMN),
        RHS greenhouse wintering standards, UC IPM pathology and quarantine protocols, and peer-reviewed
        scab, postharvest curing/fruit-fly, furocoumarin, and home-canning safety literature.
      evidence:
        - source_id: grin_lemon
          relation: supports
        - source_id: morton_lemon
          relation: supports
        - source_id: uga_b804
          relation: supports
        - source_id: rhs_citrus
          relation: supports
        - source_id: pmc_lemon_fly
          relation: supports
    - id: lemon-research-gaps
      kind: descriptive
      statement: >-
        Key remaining evidence gaps include side-by-side empirical yield trials of indoor-overwintered
        true lemons vs Meyer hybrids across low-light winter latitudes, standardized home-scale cellar
        curing humidity protocols, and quantitative mal secco vs scab resistance tables across modern
        seedless clones.
      evidence:
        - source_id: morton_lemon
          relation: qualifies
        - source_id: umd_citrus
          relation: qualifies
        - source_id: pmc_scab
          relation: qualifies
sources:
  - id: grin_lemon
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10732
  - id: morton_lemon
    resource: https://hort.purdue.edu/newcrop/morton/lemon.html
  - id: nparks_lemon
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/6/3671
  - id: uga_b804
    resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
  - id: clemson_1364
    resource: https://hgic.clemson.edu/factsheet/in-ground-citrus-production/
  - id: clemson_pests
    resource: https://hgic.clemson.edu/factsheet/citrus-insects-related-pests/
  - id: msstate_container
    resource: https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
  - id: umd_citrus
    resource: https://extension.umd.edu/resource/growing-dwarf-citrus
  - id: umn_citrus
    resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-citrus-indoors
  - id: rhs_citrus
    resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
  - id: uf_meyer
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/meyer-lemon/
  - id: uf_citrus
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
  - id: uf_hlb
    resource: https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
  - id: uc_phyt_root
    resource: https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
  - id: uc_phyt_gum
    resource: https://ipm.ucanr.edu/agriculture/citrus/phytophthora-gummosis/
  - id: uc_scales
    resource: https://ipm.ucanr.edu/home-and-landscape/scales/
  - id: uc_clm
    resource: https://ipm.ucanr.edu/home-and-landscape/citrus-leafminer/
  - id: cct_hlb
    resource: https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
  - id: cct_protect
    resource: https://californiacitrusthreat.org/protect-your-citrus/
  - id: cdfa_acp
    resource: https://www.cdfa.ca.gov/citrus/pests_diseases/acp/regulation.html
  - id: pmc_scab
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8200574/
  - id: pmc_lemon_fly
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12112354/
  - id: pmc_furo
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12503638/
  - id: pmc_lemon_eo
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/
  - id: nchfp_acid
    resource: https://nchfp.uga.edu/how/can/canning-tomatoes/tomato-acidification-directions/
  - id: umn_canning
    resource: https://extension.umn.edu/food/preparing/cooking-at-home/food-preservation/canning/tomatoes
  - id: psu_canning
    resource: https://extension.psu.edu/canning-and-freezing-questions-and-answers
---

# Lemon Research Bibliography and Source Gaps

<a id="lemon-research-coverage"></a>
Verified primary literature inspected for [Lemon](../crops/lemon.md) spans taxonomic authority[^grin_lemon], classic subtropical pomology and cultivar notes[^morton_lemon][^nparks_lemon], marginal-zone and indoor extension trials[^uga_b804][^clemson_1364][^clemson_pests][^msstate_container][^umd_citrus][^umn_citrus][^rhs_citrus], Florida cultivar and HLB diagnostic guides[^uf_meyer][^uf_citrus][^uf_hlb], California IPM and quarantine frameworks[^uc_phyt_root][^uc_phyt_gum][^uc_scales][^uc_clm][^cct_hlb][^cct_protect][^cdfa_acp], peer-reviewed pathology, postharvest fruit-fly, and furocoumarin studies[^pmc_scab][^pmc_lemon_fly][^pmc_furo][^pmc_lemon_eo], and home-canning food-safety advisories[^nchfp_acid][^umn_canning][^psu_canning].

## Remaining Gaps & Open Questions

<a id="lemon-research-gaps"></a>
- **Indoor yield benchmarks by light flux**: Extension guides give broad photoperiod targets (`6–12 h`), yet controlled fruit-yield data comparing true `'Eureka'`/`'Lisbon'` trees against [dwarf Meyer lemon](../crops/dwarf-meyer-lemon.md) indoors under winter LEDs remain sparse[^umd_citrus].
- **Home-scale green-lemon curing**: Commercial curing parameters (`13–14.5 °C`, `85–90% RH`) are well documented[^morton_lemon], but accessible home cellar humidity/ventilation trials separating decay loss from rind shriveling need primary horticultural verification.
- **Rootstock & scab updates**: Historic citrange incompatibility on `'Eureka'`[^morton_lemon] and *Elsinoë fawcettii* infection kinetics[^pmc_scab] are well supported, while current HLB-tolerant U.S./Mediterranean rootstock trials (e.g., `US-812`, `US-942`) with true lemon scions were summarized mainly for cold-hardy sweet citrus rather than multi-site true lemon orchards[^clemson_1364][^uga_b804].

[^grin_lemon]: USDA ARS GRIN-Global Taxonomy, *Citrus × limon*, https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10732
[^morton_lemon]: Morton, J.F. (1987), *Lemon*, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/lemon.html
[^nparks_lemon]: NParks Flora & Fauna Web, *Citrus × limon*, https://www.nparks.gov.sg/florafaunaweb/flora/3/6/3671
[^uga_b804]: UGA Extension Bulletin 804, *Citrus Fruit for Southern and Coastal Georgia*, https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
[^clemson_1364]: Clemson HGIC 1364, *In-Ground Citrus Production*, https://hgic.clemson.edu/factsheet/in-ground-citrus-production/
[^clemson_pests]: Clemson HGIC 2221, *Citrus Insects & Related Pests*, https://hgic.clemson.edu/factsheet/citrus-insects-related-pests/
[^msstate_container]: MSU Extension P2542, *Growing Citrus in Containers in Mississippi*, https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
[^umd_citrus]: UMD Extension, *Growing Dwarf Citrus*, https://extension.umd.edu/resource/growing-dwarf-citrus
[^umn_citrus]: UMN Extension, *Growing Citrus Indoors*, https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-citrus-indoors
[^rhs_citrus]: RHS, *Citrus: grow your own*, https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^uf_meyer]: UF/IFAS, *Meyer Lemon*, https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/meyer-lemon/
[^uf_citrus]: UF/IFAS, *Citrus*, https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
[^uf_hlb]: UF/IFAS, *Citrus Greening FAQs*, https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
[^uc_phyt_root]: UC IPM, *Phytophthora Root Rot*, https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
[^uc_phyt_gum]: UC IPM, *Phytophthora Gummosis*, https://ipm.ucanr.edu/agriculture/citrus/phytophthora-gummosis/
[^uc_scales]: UC IPM, *Scales*, https://ipm.ucanr.edu/home-and-landscape/scales/
[^uc_clm]: UC IPM, *Citrus Leafminer*, https://ipm.ucanr.edu/home-and-landscape/citrus-leafminer/
[^cct_hlb]: California Citrus Threat, *Huanglongbing Quarantine*, https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
[^cct_protect]: California Citrus Threat, *Protect Your Citrus*, https://californiacitrusthreat.org/protect-your-citrus/
[^cdfa_acp]: CDFA, *ACP Regional Quarantine Zones*, https://www.cdfa.ca.gov/citrus/pests_diseases/acp/regulation.html
[^pmc_scab]: PMC8200574, *Elsinoë fawcettii* citrus scab progression, https://pmc.ncbi.nlm.nih.gov/articles/PMC8200574/
[^pmc_lemon_fly]: PMC12112354, Green 'Lisbon' lemon degreening and storage, https://pmc.ncbi.nlm.nih.gov/articles/PMC12112354/
[^pmc_furo]: PMC12503638, Citrus furocoumarin phytophotodermatitis, https://pmc.ncbi.nlm.nih.gov/articles/PMC12503638/
[^pmc_lemon_eo]: PMC13376701, Cold-pressed *C. limon* furocoumarins and volatiles, https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/
[^nchfp_acid]: NCHFP, *Tomato Acidification Directions*, https://nchfp.uga.edu/how/can/canning-tomatoes/tomato-acidification-directions/
[^umn_canning]: UMN Extension, *Canning Tomatoes*, https://extension.umn.edu/food/preparing/cooking-at-home/food-preservation/canning/tomatoes
[^psu_canning]: PSU Extension, *Canning and Freezing Q&A*, https://extension.psu.edu/canning-and-freezing-questions-and-answers
