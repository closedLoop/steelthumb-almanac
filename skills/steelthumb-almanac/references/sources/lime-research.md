---
type: Source
title: 'Lime Research Bibliography and Source Gaps'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: lime-research-coverage
      kind: descriptive
      statement: >-
        Verified primary coverage across Citrus × latifolia and Citrus × aurantiifolia spans
        USDA GRIN-Global taxonomy, Purdue Morton horticultural monographs, NParks tropical notes,
        Southern/Northern extension and RHS greenhouse guides, UC IPM pathology and CDFA/CCT
        quarantine directives, peer-reviewed fruit-fly/canker/phototoxicity studies, and USDA
        acidified canning rules.
      evidence:
        - source_id: grin_persian
          relation: supports
        - source_id: grin_key
          relation: supports
        - source_id: morton_tahiti
          relation: supports
        - source_id: morton_key
          relation: supports
        - source_id: pmc_tahiti_fly
          relation: supports
        - source_id: pmc_canker
          relation: supports
    - id: lime-research-gaps
      kind: descriptive
      statement: >-
        Primary open questions include modern HLB-tolerant rootstock yield performance under Tahiti
        and Key lime scions, side-by-side indoor winter survival benchmarks for spineless 'Yung'/'Palmetto'
        cultivars vs 'Bearss', and household relative-humidity storage trials near 9–10 °C.
      evidence:
        - source_id: morton_tahiti
          relation: qualifies
        - source_id: morton_key
          relation: qualifies
        - source_id: uga_b804
          relation: qualifies
sources:
  - id: grin_persian
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=314293
  - id: grin_key
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10683
  - id: morton_tahiti
    resource: https://hort.purdue.edu/newcrop/morton/tahiti_lime.html
  - id: morton_key
    resource: https://hort.purdue.edu/newcrop/morton/mexican_lime.html
  - id: nparks_key
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2810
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
  - id: uf_citrus
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
  - id: uf_hlb
    resource: https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
  - id: uc_phyt_root
    resource: https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
  - id: uc_phyt_gum
    resource: https://ipm.ucanr.edu/agriculture/citrus/phytophthora-gummosis/
  - id: cct_hlb
    resource: https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
  - id: cct_protect
    resource: https://californiacitrusthreat.org/protect-your-citrus/
  - id: cdfa_acp
    resource: https://www.cdfa.ca.gov/citrus/pests_diseases/acp/regulation.html
  - id: pmc_tahiti_fly
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11508662/
  - id: pmc_canker
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
  - id: pmc_scab
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8200574/
  - id: pmc_furo
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12503638/
  - id: nchfp_acid
    resource: https://nchfp.uga.edu/how/can/canning-tomatoes/tomato-acidification-directions/
  - id: umn_canning
    resource: https://extension.umn.edu/food/preparing/cooking-at-home/food-preservation/canning/tomatoes
---

# Lime Research Bibliography and Source Gaps

<a id="lime-research-coverage"></a>
Primary references verified for [Lime](../crops/lime.md) cover USDA GRIN nomenclature for both Persian (`Citrus × latifolia`)[^grin_persian] and Key (`Citrus × aurantiifolia`)[^grin_key] limes, Purdue NewCROP pomological and limestone/sand culture compendia[^morton_tahiti][^morton_key], Singapore NParks morphological limits[^nparks_key], marginal-zone outdoor and container cultivation guides[^uga_b804][^clemson_1364][^clemson_pests][^msstate_container][^umd_citrus][^umn_citrus][^rhs_citrus], Florida tree-storage and HLB diagnostics[^uf_citrus][^uf_hlb], California IPM/quarantine rules[^uc_phyt_root][^uc_phyt_gum][^cct_hlb][^cct_protect][^cdfa_acp], peer-reviewed Tahiti-lime postharvest/fruit-fly[^pmc_tahiti_fly], canker[^pmc_canker], scab[^pmc_scab], and phytophotodermatitis[^pmc_furo] studies, plus extension acidified-canning rules[^nchfp_acid][^umn_canning]. Note [dwarf lime](../crops/dwarf-lime.md) and [makrut lime leaves](../crops/makrut-lime-leaves.md) remain separate companion crop profiles in the Almanac.

## Remaining Gaps & Open Questions

<a id="lime-research-gaps"></a>
- **HLB-tolerant modern rootstocks under acid limes**: Morton documents classic alemow (`Citrus macrophylla`), rough lemon, and sour orange performance for Tahiti and Key limes[^morton_tahiti][^morton_key], whereas recent Southern extension trials of `'US-812'`, `'US-942'`, and `'US-1516'` focus mainly on cold-hardy satsuma/mandarin scions rather than field lime trials[^uga_b804].
- **Indoor cultivar benchmarks**: Controlled winter fruiting and fruit-drop records comparing spineless `'Yung'`/`'Palmetto'` Key lime selections directly against `'Bearss'` Persian lime under residential window/LED light remain scarce[^morton_key][^umd_citrus].
- **Household storage precision**: Maintaining `9 °C` (`48.2 °F`) without dipping into Key lime's `7 °C` (`44.6 °F`) chilling-injury threshold inside standard domestic `3–4 °C` refrigerators is impractical without wine/cellar cooling; home kitchen holding tolerances at `4–5 °C` vs room counters deserve dedicated primary study[^morton_key].

[^grin_persian]: USDA ARS GRIN-Global Taxonomy, *Citrus × latifolia*, https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=314293
[^grin_key]: USDA ARS GRIN-Global Taxonomy, *Citrus × aurantiifolia*, https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10683
[^morton_tahiti]: Morton, J.F. (1987), *Tahiti Lime*, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/tahiti_lime.html
[^morton_key]: Morton, J.F. (1987), *Mexican Lime*, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/mexican_lime.html
[^nparks_key]: NParks Flora & Fauna Web, *Citrus × aurantiifolia*, https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2810
[^uga_b804]: UGA Extension Bulletin 804, *Citrus Fruit for Southern and Coastal Georgia*, https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
[^clemson_1364]: Clemson HGIC 1364, *In-Ground Citrus Production*, https://hgic.clemson.edu/factsheet/in-ground-citrus-production/
[^clemson_pests]: Clemson HGIC 2221, *Citrus Insects & Related Pests*, https://hgic.clemson.edu/factsheet/citrus-insects-related-pests/
[^msstate_container]: MSU Extension P2542, *Growing Citrus in Containers in Mississippi*, https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
[^umd_citrus]: UMD Extension, *Growing Dwarf Citrus*, https://extension.umd.edu/resource/growing-dwarf-citrus
[^umn_citrus]: UMN Extension, *Growing Citrus Indoors*, https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-citrus-indoors
[^rhs_citrus]: RHS, *Citrus: grow your own*, https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^uf_citrus]: UF/IFAS, *Citrus*, https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
[^uf_hlb]: UF/IFAS, *Citrus Greening FAQs*, https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
[^uc_phyt_root]: UC IPM, *Phytophthora Root Rot*, https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
[^uc_phyt_gum]: UC IPM, *Phytophthora Gummosis*, https://ipm.ucanr.edu/agriculture/citrus/phytophthora-gummosis/
[^cct_hlb]: California Citrus Threat, *Huanglongbing Quarantine*, https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
[^cct_protect]: California Citrus Threat, *Protect Your Citrus*, https://californiacitrusthreat.org/protect-your-citrus/
[^cdfa_acp]: CDFA, *ACP Regional Quarantine Zones*, https://www.cdfa.ca.gov/citrus/pests_diseases/acp/regulation.html
[^pmc_tahiti_fly]: PMC11508662, Green Persian lime storage and nonhost testing, https://pmc.ncbi.nlm.nih.gov/articles/PMC11508662/
[^pmc_canker]: PMC11788333, *Xanthomonas citri* canker susceptibility in Mexican lime, https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
[^pmc_scab]: PMC8200574, *Elsinoë fawcettii* citrus scab symptoms, https://pmc.ncbi.nlm.nih.gov/articles/PMC8200574/
[^pmc_furo]: PMC12503638, Citrus furocoumarin phytophotodermatitis, https://pmc.ncbi.nlm.nih.gov/articles/PMC12503638/
[^nchfp_acid]: NCHFP, *Tomato Acidification Directions*, https://nchfp.uga.edu/how/can/canning-tomatoes/tomato-acidification-directions/
[^umn_canning]: UMN Extension, *Canning Tomatoes*, https://extension.umn.edu/food/preparing/cooking-at-home/food-preservation/canning/tomatoes
