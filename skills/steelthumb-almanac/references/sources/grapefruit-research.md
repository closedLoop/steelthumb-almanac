---
type: Source
title: Grapefruit Research Synthesis
description: 'Curated taxonomic, citrus breeding, desert-vs-humid heat-unit, rootstock clay/salinity, postharvest chilling-injury, and clinical furanocoumarin pharmacology references for grapefruit (Citrus x paradisi).'
status: draft
sources:
- id: grin-grapefruit
  title: 'USDA GRIN-Global — Citrus x paradisi Macfad. Taxon Detail'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10772
- id: luro-pmc12196667
  title: 'Luro et al. 2025 — Reproductive Biology and Polyembryony Evolution in Citrus (PMC12196667)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12196667/
- id: az-1925
  title: 'University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona'
  resource: https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf
- id: morton-grapefruit
  title: 'Purdue NewCROP / Morton (1987) — Grapefruit (Citrus paradisi)'
  resource: https://hort.purdue.edu/newcrop/morton/grapefruit.html
- id: tamu-citrus
  title: 'Texas A&M AgriLife Extension — Texas Citrus Home Fruit Production'
  resource: https://aggie-horticulture.tamu.edu/fruit-nut/fact-sheets/citrus/
- id: uf-hs1260
  title: 'UF/IFAS Extension (HS1260 / HS1261) — Rootstocks for Commercial Citrus Production in Florida'
  resource: https://ask.ifas.ufl.edu/publication/HS1260/pdf
- id: uf-hs132
  title: 'UF/IFAS Extension (HS132 / HS867) — Citrus Culture in the Home Landscape'
  resource: https://ask.ifas.ufl.edu/publication/HS132/pdf
- id: uf-hs261
  title: 'UF/IFAS Extension (HS261 / HS-1015) — Field Diagnosis and Management of Phytophthora Diseases'
  resource: https://ask.ifas.ufl.edu/publication/HS261/pdf
- id: uf-cg009
  title: 'UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot'
  resource: https://ask.ifas.ufl.edu/publication/CG009/pdf
- id: uga-b804
  title: 'UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia'
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: lsu-pub1234
  title: 'LSU AgCenter (Pub. 1234) — Citrus Production in Louisiana'
  resource: https://www.lsuagcenter.com/~/media/system/0/3/0/3/0303c226dfecea46ee66229eb7bf1d7f/pub1234citrus_adapdf.pdf
- id: lsu-cold
  title: 'LSU AgCenter — Protect Your Citrus Trees From the Cold'
  resource: https://apps.lsuagcenter.com/news_archive/2014/January/headline_news/Protect-your-citrus-trees-from-the-cold.htm
- id: uc-ipm-culture
  title: 'UC IPM — Cultural Tips for Growing Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/
- id: uc-ipm-hlb
  title: 'UC IPM — Huanglongbing (HLB) Pest Management Guidelines'
  resource: https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/
- id: uc-santa-clara
  title: 'UC Master Gardeners of Santa Clara County — Growing Great Citrus'
  resource: https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus
- id: ccpp-budwood
  title: 'UC Citrus Clonal Protection Program (CCPP) — Disease-Tested Budwood Supply'
  resource: https://www.ccnb.info/page.php?s=2&c=3
- id: cdfa-acp
  title: 'California Department of Food and Agriculture (CDFA) — Asian Citrus Psyllid & HLB Quarantine Advisory'
  resource: https://www.cdfa.ca.gov/plant/factsheets/ACP_FactSheet.pdf
- id: fda-grapefruit-drugs
  title: 'U.S. FDA Consumer Update — Grapefruit Juice and Medication Interactions'
  resource: https://www.fda.gov/consumers/consumer-updates/grapefruit-juice-and-some-drugs-dont-mix
- id: cmaj-pmc3589309
  title: 'Bailey et al. 2013 (CMAJ) — Grapefruit-Medication Interactions: Forbidden Fruit or Avoidable Consequences? (PMC3589309)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC3589309/
- id: uf-crec-914
  title: 'UF/IFAS News — Researchers Pinpoint Culprits in Grapefruit/Drug Interactions (UF 914 Hybrid)'
  resource: https://archive.news.ufl.edu/articles/2012/12/researchers-pinpoint-culprits-in-grapefruitdrug-interactions-ufifas-citrus-b.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: grapefruit-source-inventory
    kind: descriptive
    statement: 'Grapefruit cultivation and drug-safety documentation integrates GRIN taxonomy, Arizona desert extension AZ1925, Purdue Morton monograph, Texas/Florida/Louisiana/Georgia/California extension bulletins, HLB/CCPP quarantine policies, FDA consumer alerts, CMAJ clinical pharmacology reviews, and UF 914 low-furanocoumarin breeding updates.'
    evidence:
    - source_id: grin-grapefruit
      relation: supports
      locator: Taxon Detail
    - source_id: az-1925
      relation: supports
      locator: Cultivars, Rootstocks, and Fruit Quality
    - source_id: morton-grapefruit
      relation: supports
      locator: Heat Units and Chilling Storage
    - source_id: fda-grapefruit-drugs
      relation: supports
      locator: CYP3A4 and OATP Guidance
    - source_id: cmaj-pmc3589309
      relation: supports
      locator: Systematic Clinical Drug Interaction Review
---

# Grapefruit Research Synthesis

<a id="grapefruit-source-inventory"></a>
This bibliographic record collects verified taxonomic, extension horticultural, postharvest, quarantine, and clinical pharmacology references supporting [grapefruit](../crops/grapefruit.md) establishment, harvest, and safety advisories.[^grin-grapefruit][^az-1925][^morton-grapefruit][^fda-grapefruit-drugs][^cmaj-pmc3589309]

- **Botany & hybrid genetics:** *Citrus × paradisi* taxonomy[^grin-grapefruit], pomelo × sweet orange parentage and inherited `CitRWP` nucellar polyembryony[^luro-pmc12196667], and historical Caribbean/Florida cultivar monographs.[^morton-grapefruit]
- **Heat-unit climate, rootstocks & spacing:** Arizona desert vs coastal heat-unit contrasts and Swingle/*Star Ruby* clay/*Phytophthora* vulnerabilities[^az-1925], Santa Clara cool-coastal hybrid alternatives (`'Oroblanco'`, `'Melogold'`)[^uc-santa-clara], Texas `24–36 hr` posthole drainage and salinity vs `sour orange`[^tamu-citrus], Florida rootstocks and *Phytophthora* thresholds[^uf-hs1260][^uf-hs132][^uf-hs261][^uf-cg009], Louisiana `20–40 ft` spacing and `< 26 °F` fruit threshold[^lsu-pub1234][^lsu-cold], and Georgia cold-hardiness limits.[^uga-b804]
- **HLB quarantine, harvest & chilling injury:** CCPP budwood testing[^ccpp-budwood], CDFA ACP quarantine rules[^cdfa-acp], UC IPM HLB/cultural management[^uc-ipm-hlb][^uc-ipm-culture], and `< 50 °F` (`10 °C`) chilling-injury pitting vs `60.8 °F` 7-day preconditioning.[^morton-grapefruit]
- **Furanocoumarin medication safety:** FDA consumer warnings on CYP3A4 and OATP drug-transporter interactions[^fda-grapefruit-drugs], Bailey et al. 2013 CMAJ pharmacokinetics (`200–250 mL` dose and `25%` 24-hour persistence across `>85` listed compounds)[^cmaj-pmc3589309], and UF/IFAS Lake Alfred low-furanocoumarin breeding (`UF 914`).[^uf-crec-914]

[^grin-grapefruit]: [USDA GRIN-Global — Citrus x paradisi Macfad. Taxon Detail](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10772).
[^luro-pmc12196667]: [Luro et al. 2025 — Reproductive Biology and Polyembryony Evolution in Citrus (PMC12196667)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12196667/).
[^az-1925]: [University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona](https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf).
[^morton-grapefruit]: [Purdue NewCROP / Morton (1987) — Grapefruit (Citrus paradisi)](https://hort.purdue.edu/newcrop/morton/grapefruit.html).
[^tamu-citrus]: [Texas A&M AgriLife Extension — Texas Citrus Home Fruit Production](https://aggie-horticulture.tamu.edu/fruit-nut/fact-sheets/citrus/).
[^uf-hs1260]: [UF/IFAS Extension (HS1260 / HS1261) — Rootstocks for Commercial Citrus Production in Florida](https://ask.ifas.ufl.edu/publication/HS1260/pdf).
[^uf-hs132]: [UF/IFAS Extension (HS132 / HS867) — Citrus Culture in the Home Landscape](https://ask.ifas.ufl.edu/publication/HS132/pdf).
[^uf-hs261]: [UF/IFAS Extension (HS261 / HS-1015) — Field Diagnosis and Management of Phytophthora Diseases](https://ask.ifas.ufl.edu/publication/HS261/pdf).
[^uf-cg009]: [UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot](https://ask.ifas.ufl.edu/publication/CG009/pdf).
[^uga-b804]: [UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/).
[^lsu-pub1234]: [LSU AgCenter (Pub. 1234) — Citrus Production in Louisiana](https://www.lsuagcenter.com/~/media/system/0/3/0/3/0303c226dfecea46ee66229eb7bf1d7f/pub1234citrus_adapdf.pdf).
[^lsu-cold]: [LSU AgCenter — Protect Your Citrus Trees From the Cold](https://apps.lsuagcenter.com/news_archive/2014/January/headline_news/Protect-your-citrus-trees-from-the-cold.htm).
[^uc-ipm-culture]: [UC IPM — Cultural Tips for Growing Citrus](https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/).
[^uc-ipm-hlb]: [UC IPM — Huanglongbing (HLB) Pest Management Guidelines](https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/).
[^uc-santa-clara]: [UC Master Gardeners of Santa Clara County — Growing Great Citrus](https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus).
[^ccpp-budwood]: [UC Citrus Clonal Protection Program (CCPP) — Disease-Tested Budwood Supply](https://www.ccnb.info/page.php?s=2&c=3).
[^cdfa-acp]: [California Department of Food and Agriculture (CDFA) — Asian Citrus Psyllid & HLB Quarantine Advisory](https://www.cdfa.ca.gov/plant/factsheets/ACP_FactSheet.pdf).
[^fda-grapefruit-drugs]: [U.S. FDA Consumer Update — Grapefruit Juice and Medication Interactions](https://www.fda.gov/consumers/consumer-updates/grapefruit-juice-and-some-drugs-dont-mix).
[^cmaj-pmc3589309]: [Bailey et al. 2013 (CMAJ) — Grapefruit-Medication Interactions: Forbidden Fruit or Avoidable Consequences? (PMC3589309)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3589309/).
[^uf-crec-914]: [UF/IFAS News — Researchers Pinpoint Culprits in Grapefruit/Drug Interactions (UF 914 Hybrid)](https://archive.news.ufl.edu/articles/2012/12/researchers-pinpoint-culprits-in-grapefruitdrug-interactions-ufifas-citrus-b.html).
