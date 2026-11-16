---
type: Source
title: 'Calamansi Research Bibliography and Source Gaps'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: calamansi-research-coverage
      kind: descriptive
      statement: >-
        Verified primary coverage for Citrus × microcarpa bridges Philippine DA-ATI tropical
        orchard and processing extension bulletins, USDA GRIN taxonomy, Singapore NParks and
        Purdue Morton monographs, peer-reviewed fruit-phenology and canker-resistance articles,
        and US/UK marginal-zone and indoor houseplant guides.
      evidence:
        - source_id: grin_calamansi
          relation: supports
        - source_id: da_ati_calamansi
          relation: supports
        - source_id: morton_calamondin
          relation: supports
        - source_id: pmc_calamansi
          relation: supports
        - source_id: rhs_citrus
          relation: supports
    - id: calamansi-research-gaps
      kind: descriptive
      statement: >-
        Open research gaps include reconciling US/lab canker immunity reports with wet-tropic
        Philippine orchard field guidance, controlled rootstock-by-density comparisons under
        modern HLB management, and formal home water-bath pH validation for bottled calamansi
        preserves and nip.
      evidence:
        - source_id: morton_calamondin
          relation: qualifies
        - source_id: da_ati_calamansi
          relation: qualifies
        - source_id: pmc_canker
          relation: qualifies
sources:
  - id: grin_calamansi
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=313480
  - id: morton_calamondin
    resource: https://hort.purdue.edu/newcrop/morton/calamondin.html
  - id: nparks_calamansi
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/3/3351
  - id: da_ati_calamansi
    resource: https://ati2.da.gov.ph/ati-4b/content/sites/default/files/2022-12/calamansi_final.pdf
  - id: pmc_calamansi
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10146261/
  - id: pmc_canker
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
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
  - id: uf_hlb
    resource: https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
  - id: uc_phyt_root
    resource: https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
  - id: cct_hlb
    resource: https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
  - id: cct_protect
    resource: https://californiacitrusthreat.org/protect-your-citrus/
  - id: cdfa_acp
    resource: https://www.cdfa.ca.gov/citrus/pests_diseases/acp/regulation.html
---

# Calamansi Research Bibliography and Source Gaps

<a id="calamansi-research-coverage"></a>
Verified primary literature inspected for [Calamansi](../crops/calamansi.md) brings together USDA GRIN nomenclature[^grin_calamansi], Southeast Asian orchard spacing, rainy-season nutrition, bark-borer management, and beverage/preserve recipes from the Philippine DA-ATI extension manual[^da_ati_calamansi], Singapore NParks morphological limits[^nparks_calamansi], Morton's classic pomological and cutting/storage compendium[^morton_calamondin], peer-reviewed anthesis-to-pick phenology (`78–84 d`) and stem-clip trials[^pmc_calamansi], *Xanthomonas citri* canker assays[^pmc_canker], U.S. Gulf Coast and UK greenhouse wintering references[^uga_b804][^clemson_1364][^clemson_pests][^msstate_container][^umd_citrus][^umn_citrus][^rhs_citrus][^uf_cold_citrus], and IPM/HLB quarantine frameworks[^uf_hlb][^uc_phyt_root][^cct_hlb][^cct_protect][^cdfa_acp].

## Remaining Gaps & Open Questions

<a id="calamansi-research-gaps"></a>
- **Tropical vs temperate canker/scab discrepancy**: Controlled assays and Florida summaries describe calamondin as immune or strongly resistant to canker and scab[^morton_calamondin][^pmc_canker], whereas Philippine commercial advisories list citrus scab and bacterial canker among field diseases needing copper/fungicide schedules[^da_ati_calamansi]. Cultivar clone differences, wet monsoon inoculum loads, and co-infecting lesions warrant local comparative field verification.
- **High-density vs traditional Philippine spacing**: Traditional DA-ATI spacing (`5 m`)[^da_ati_calamansi] contrasts with modern intensified citrus pruning systems; peer-reviewed multi-year pruning and HLB-tolerant rootstock comparisons specifically on *C. × microcarpa* remain scarce.
- **Acidified processing & copper-free preserve validation**: Historic DA-ATI recipes note refrigerating `<=10 °C` calamansi nip and boiling green skins in a copper vat[^da_ati_calamansi]; tested modern stainless-steel water-bath pH protocols equivalent to NCHFP lemon/lime rules are unverified for calamansi preserves.

[^grin_calamansi]: USDA ARS GRIN-Global Taxonomy, *Citrus × microcarpa*, https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=313480
[^morton_calamondin]: Morton, J.F. (1987), *Calamondin*, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/calamondin.html
[^nparks_calamansi]: NParks Flora & Fauna Web, *Citrus × microcarpa*, https://www.nparks.gov.sg/florafaunaweb/flora/3/3/3351
[^da_ati_calamansi]: Philippine DA-ATI Region 4B, *Calamansi* Guide, https://ati2.da.gov.ph/ati-4b/content/sites/default/files/2022-12/calamansi_final.pdf
[^pmc_calamansi]: PMC10146261, Calamondin phenology, maturity timing, and stem clipping, https://pmc.ncbi.nlm.nih.gov/articles/PMC10146261/
[^pmc_canker]: PMC11788333, *Xanthomonas citri* canker resistance across calamondin and kumquats, https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
[^uga_b804]: UGA Extension Bulletin 804, *Citrus Fruit for Southern and Coastal Georgia*, https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
[^clemson_1364]: Clemson HGIC 1364, *In-Ground Citrus Production*, https://hgic.clemson.edu/factsheet/in-ground-citrus-production/
[^clemson_pests]: Clemson HGIC 2221, *Citrus Insects & Related Pests*, https://hgic.clemson.edu/factsheet/citrus-insects-related-pests/
[^msstate_container]: MSU Extension P2542, *Growing Citrus in Containers in Mississippi*, https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
[^umd_citrus]: UMD Extension, *Growing Dwarf Citrus*, https://extension.umd.edu/resource/growing-dwarf-citrus
[^umn_citrus]: UMN Extension, *Growing Citrus Indoors*, https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-citrus-indoors
[^rhs_citrus]: RHS, *Citrus: grow your own*, https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^uf_cold_citrus]: UF/IFAS, *Cold-Hardy Citrus*, https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/cold-hardy-citrus/
[^uf_hlb]: UF/IFAS, *Citrus Greening FAQs*, https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
[^uc_phyt_root]: UC IPM, *Phytophthora Root Rot*, https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
[^cct_hlb]: California Citrus Threat, *Huanglongbing Quarantine*, https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
[^cct_protect]: California Citrus Threat, *Protect Your Citrus*, https://californiacitrusthreat.org/protect-your-citrus/
[^cdfa_acp]: CDFA, *ACP Regional Quarantine Zones*, https://www.cdfa.ca.gov/citrus/pests_diseases/acp/regulation.html
