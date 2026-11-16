---
type: Source
title: 'Kumquat Research Bibliography and Source Gaps'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: kumquat-research-coverage
      kind: descriptive
      statement: >-
        Primary sources for Citrus japonica combine USDA GRIN nomenclature, Purdue Morton pomology,
        NParks Asian cultivar notes, UGA/Clemson/UF cold-hardiness trials, MSU/UMD/UMN/RHS container
        schedules, peer-reviewed citrus canker immunity and scab pathology articles, and California
        HLB quarantine frameworks.
      evidence:
        - source_id: grin_kumquat
          relation: supports
        - source_id: morton_kumquat
          relation: supports
        - source_id: clemson_1364
          relation: supports
        - source_id: uga_b804
          relation: supports
        - source_id: pmc_canker
          relation: supports
    - id: kumquat-research-gaps
      kind: descriptive
      statement: >-
        Documented gaps include peer-reviewed cultivar-specific postharvest cold-storage temperature
        and humidity curves for 'Meiwa' vs 'Nagami', controlled chilling-injury limits below 5 °C,
        and replicated modern HLB-tolerant rootstock trials for slow-growing kumquat scions.
      evidence:
        - source_id: morton_kumquat
          relation: qualifies
        - source_id: uf_citrus
          relation: qualifies
sources:
  - id: grin_kumquat
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10724
  - id: morton_kumquat
    resource: https://hort.purdue.edu/newcrop/morton/kumquat.html
  - id: nparks_kumquat
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/6/0/6087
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
  - id: uf_cold_citrus
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/cold-hardy-citrus/
  - id: uf_citrus
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
  - id: uf_hlb
    resource: https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
  - id: uc_phyt_root
    resource: https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
  - id: pmc_canker
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
  - id: pmc_scab
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8200574/
  - id: cct_hlb
    resource: https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
  - id: cct_protect
    resource: https://californiacitrusthreat.org/protect-your-citrus/
---

# Kumquat Research Bibliography and Source Gaps

<a id="kumquat-research-coverage"></a>
Verified primary literature for [Kumquat](../crops/kumquat.md) includes GRIN-Global synonymy (`Fortunella` -> *Citrus japonica*)[^grin_kumquat], Morton's species-by-species monograph and culinary preserve methods[^morton_kumquat], Singapore NParks notes on `'Fukushu'`[^nparks_kumquat], Southeast marginal-zone freeze ratings and `<=50%` N schedules[^uga_b804][^clemson_1364][^uf_cold_citrus], container wintering and mealybug/scale IPM[^msstate_container][^umd_citrus][^umn_citrus][^rhs_citrus][^clemson_pests][^uc_phyt_root], tree-storage and HLB diagnostics[^uf_citrus][^uf_hlb], bacterial canker resistance vs *Elsinoë fawcettii* scab kinetics[^pmc_canker][^pmc_scab], and quarantine protocols[^cct_hlb][^cct_protect].

## Remaining Gaps & Open Questions

<a id="kumquat-research-gaps"></a>
- **Cultivar-specific cold-storage curves**: Morton confirms thick-peeled kumquats store and ship well[^morton_kumquat] and UF advises leaving backyard citrus dry/unwashed until use[^uf_citrus], yet peer-reviewed commercial temperature/RH optimization and exact chilling-injury thresholds (`°C` and weeks) distinguishing `'Meiwa'` vs `'Nagami'` remain unverified from open primary sources here (`PMC` cold-storage specifics blocked or general-only).
- **HLB-tolerant trifoliate alternatives**: Replicated trials testing `'US-812'`/`'US-942'` scion-vigor balance compared with `'Flying Dragon'` and `'Rubidoux'` specifically for *C. japonica* are needed[^uga_b804].
- **Nutritive discrepancy note**: Historic composition tables in Morton report high dried-like caloric figures (`274 kcal / 100 g`) alongside `151 mg` ascorbic acid on raw-labeled kumquat; raw wet-weight composition should be checked against modern USDA FoodData Central analytical tables before publishing dietary macro claims[^morton_kumquat].

[^grin_kumquat]: USDA ARS GRIN-Global Taxonomy, *Citrus japonica*, https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10724
[^morton_kumquat]: Morton, J.F. (1987), *Kumquat*, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/kumquat.html
[^nparks_kumquat]: NParks Flora & Fauna Web, *Citrus japonica*, https://www.nparks.gov.sg/florafaunaweb/flora/6/0/6087
[^uga_b804]: UGA Extension Bulletin 804, *Citrus Fruit for Southern and Coastal Georgia*, https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
[^clemson_1364]: Clemson HGIC 1364, *In-Ground Citrus Production*, https://hgic.clemson.edu/factsheet/in-ground-citrus-production/
[^clemson_pests]: Clemson HGIC 2221, *Citrus Insects & Related Pests*, https://hgic.clemson.edu/factsheet/citrus-insects-related-pests/
[^msstate_container]: MSU Extension P2542, *Growing Citrus in Containers in Mississippi*, https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
[^umd_citrus]: UMD Extension, *Growing Dwarf Citrus*, https://extension.umd.edu/resource/growing-dwarf-citrus
[^umn_citrus]: UMN Extension, *Growing Citrus Indoors*, https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-citrus-indoors
[^rhs_citrus]: RHS, *Citrus: grow your own*, https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^uf_cold_citrus]: UF/IFAS, *Cold-Hardy Citrus*, https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/cold-hardy-citrus/
[^uf_citrus]: UF/IFAS, *Citrus*, https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
[^uf_hlb]: UF/IFAS, *Citrus Greening FAQs*, https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
[^uc_phyt_root]: UC IPM, *Phytophthora Root Rot*, https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
[^pmc_canker]: PMC11788333, *Xanthomonas citri* resistance in kumquats, https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
[^pmc_scab]: PMC8200574, *Elsinoë fawcettii* citrus scab lesion timing, https://pmc.ncbi.nlm.nih.gov/articles/PMC8200574/
[^cct_hlb]: California Citrus Threat, *Huanglongbing Quarantine*, https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
[^cct_protect]: California Citrus Threat, *Protect Your Citrus*, https://californiacitrusthreat.org/protect-your-citrus/
