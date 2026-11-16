---
type: Source
title: Mandarin Research Synthesis
description: 'Curated taxonomic, horticultural extension, cold-hardiness, alternate-bearing thinning, and postharvest references for mandarin and satsuma cultivation (Citrus reticulata and hybrids).'
status: draft
sources:
- id: grin-mandarin
  title: 'USDA GRIN-Global — Citrus reticulata Blanco Taxon Detail'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10778
- id: luro-pmc12196667
  title: 'Luro et al. 2025 — Reproductive Biology and Polyembryony Evolution in Citrus (PMC12196667)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12196667/
- id: uf-ch116
  title: 'UF/IFAS Extension (CH116 / HS195) — The Satsuma Mandarin'
  resource: https://ask.ifas.ufl.edu/publication/CH116/pdf
- id: uf-hs1308
  title: 'UF/IFAS Extension (HS1308 / HS1334) — Backyard Citrus Rootstocks and Nursery Propagation'
  resource: https://ask.ifas.ufl.edu/publication/HS1308/pdf
- id: uf-hs1260
  title: 'UF/IFAS Extension (HS1260 / HS1261) — Rootstocks for Commercial Citrus Production in Florida'
  resource: https://ask.ifas.ufl.edu/publication/HS1260/pdf
- id: uf-ch082
  title: 'UF/IFAS Extension (CH082 / HS182) — Pollination of Citrus Hybrids'
  resource: https://ask.ifas.ufl.edu/publication/CH082/pdf
- id: uf-hs261
  title: 'UF/IFAS Extension (HS261 / HS-1015) — Field Diagnosis and Management of Phytophthora Diseases'
  resource: https://ask.ifas.ufl.edu/publication/HS261/pdf
- id: uf-cg009
  title: 'UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot'
  resource: https://ask.ifas.ufl.edu/publication/CG009/pdf
- id: uf-ss426
  title: 'UF/IFAS Extension (SS426 / SL 207) — Irrigation, Nutrition, and Citrus Fruit Quality'
  resource: https://ask.ifas.ufl.edu/publication/SS426/pdf
- id: uga-b804
  title: 'UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia'
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: tamu-citrus
  title: 'Texas A&M AgriLife Extension — Texas Citrus Home Fruit Production'
  resource: https://aggie-horticulture.tamu.edu/fruit-nut/fact-sheets/citrus/
- id: lsu-pub1234
  title: 'LSU AgCenter (Pub. 1234) — Citrus Production in Louisiana'
  resource: https://www.lsuagcenter.com/~/media/system/0/3/0/3/0303c226dfecea46ee66229eb7bf1d7f/pub1234citrus_adapdf.pdf
- id: lsu-satsuma-prune
  title: 'LSU AgCenter — Pruning a Satsuma Tree'
  resource: https://www.lsuagcenter.com/portals/blogs/southerngarden/pruning-satsuma-tree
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
- id: uc-placer-mandarin
  title: 'UC Cooperative Extension Placer-Nevada — Mandarin Fruit Quality and Rind Breakdown'
  resource: https://ucanr.edu/sites/default/files/2010-12/63818.pdf
- id: ccpp-budwood
  title: 'UC Citrus Clonal Protection Program (CCPP) — Disease-Tested Budwood Supply'
  resource: https://www.ccnb.info/page.php?s=2&c=3
- id: cdfa-acp
  title: 'California Department of Food and Agriculture (CDFA) — Asian Citrus Psyllid & HLB Quarantine Advisory'
  resource: https://www.cdfa.ca.gov/plant/factsheets/ACP_FactSheet.pdf
- id: nsw-thinning
  title: 'NSW DPI (Primefact 789) — Hand Thinning Citrus'
  resource: https://www.dpi.nsw.gov.au/__data/assets/pdf_file/0003/242814/Hand-thinning-citrus.pdf
- id: morton-mandarin
  title: 'Purdue NewCROP / Morton (1987) — Mandarin Orange (Citrus reticulata)'
  resource: https://hort.purdue.edu/newcrop/morton/mandarin_orange.html
- id: az-1925
  title: 'University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona'
  resource: https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: mandarin-source-inventory
    kind: descriptive
    statement: 'Mandarin and satsuma cultivation synthesis draws on GRIN taxonomy, peer-reviewed citrus reproductive genomics, UF/IFAS, UGA, TAMU, LSU, UC IPM/Placer, and NSW DPI extension handbooks, Purdue Morton monograph, and Arizona furanocoumarin safety summaries.'
    evidence:
    - source_id: grin-mandarin
      relation: supports
      locator: Taxon Detail
    - source_id: luro-pmc12196667
      relation: supports
      locator: Polyembryony Evolution in Citrus
    - source_id: uf-ch116
      relation: supports
      locator: Satsuma Cold Tolerance and Rootstock Trials
    - source_id: uf-hs1308
      relation: supports
      locator: Mandarin Hybrid Graft Incompatibility
    - source_id: nsw-thinning
      relation: supports
      locator: Hand Thinning Rates
    - source_id: uc-placer-mandarin
      relation: supports
      locator: Harvest Hygiene and Rind Breakdown
---

# Mandarin Research Synthesis

<a id="mandarin-source-inventory"></a>
This bibliographic record aggregates primary botanical, reproductive genomics, extension horticultural, postharvest, and quarantine references supporting the [mandarin](../crops/mandarin.md) profile and its cultivation procedures.[^grin-mandarin][^luro-pmc12196667][^uf-ch116][^uf-hs1308][^nsw-thinning][^uc-placer-mandarin]

- **Botany, polyembryony evolution & hybrid pollination:** *Citrus reticulata* taxonomy[^grin-mandarin], monoembryonic-to-polyembryonic evolutionary transition via `CitRWP`[^luro-pmc12196667], self-incompatible hybrid pollenizer spacing[^uf-ch082], and Purdue cultivar/storage history.[^morton-mandarin]
- **Cold hardiness & Gulf/Pacific establishment:** Quincy, Florida satsuma cold survival (`14–15 °F` acclimated vs `22 °F` unacclimated) and `'Flying Dragon'` vs `'Rubidoux'` yield trials[^uf-ch116], Georgia indoor nursery/soil-bank guidelines[^uga-b804], Louisiana spacing, droop propping, and June 1 freeze pruning[^lsu-pub1234][^lsu-satsuma-prune][^lsu-cold], and Texas `24–36 hr` posthole drainage/salinity guidance.[^tamu-citrus]
- **Rootstock compatibility, quarantine, & *Phytophthora*:** UF/IFAS mandarin hybrid incompatibility advisories[^uf-hs1308], Florida rootstock salinity/*Phytophthora* traits[^uf-hs1260][^uf-hs261][^uf-cg009], CCPP pathogen-free budwood[^ccpp-budwood], ACP quarantine law[^cdfa-acp], UC IPM HLB & cultural sheets[^uc-ipm-hlb][^uc-ipm-culture][^uc-santa-clara], and nutrition/puffing interactions.[^uf-ss426]
- **Alternate-bearing thinning, harvest clipping, rind breakdown, & drug safety:** NSW DPI `20–30%` fruitlet hand-thinning targets[^nsw-thinning], Placer County `8:1` vs taste sampling, dry flush clipping, and `>90%` rain-cold rind-breakdown suppression[^uc-placer-mandarin], and low mandarin furanocoumarin status vs grapefruit and pomelo.[^az-1925]

[^grin-mandarin]: [USDA GRIN-Global — Citrus reticulata Blanco Taxon Detail](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10778).
[^luro-pmc12196667]: [Luro et al. 2025 — Reproductive Biology and Polyembryony Evolution in Citrus (PMC12196667)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12196667/).
[^uf-ch116]: [UF/IFAS Extension (CH116 / HS195) — The Satsuma Mandarin](https://ask.ifas.ufl.edu/publication/CH116/pdf).
[^uf-hs1308]: [UF/IFAS Extension (HS1308 / HS1334) — Backyard Citrus Rootstocks and Nursery Propagation](https://ask.ifas.ufl.edu/publication/HS1308/pdf).
[^uf-hs1260]: [UF/IFAS Extension (HS1260 / HS1261) — Rootstocks for Commercial Citrus Production in Florida](https://ask.ifas.ufl.edu/publication/HS1260/pdf).
[^uf-ch082]: [UF/IFAS Extension (CH082 / HS182) — Pollination of Citrus Hybrids](https://ask.ifas.ufl.edu/publication/CH082/pdf).
[^uf-hs261]: [UF/IFAS Extension (HS261 / HS-1015) — Field Diagnosis and Management of Phytophthora Diseases](https://ask.ifas.ufl.edu/publication/HS261/pdf).
[^uf-cg009]: [UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot](https://ask.ifas.ufl.edu/publication/CG009/pdf).
[^uf-ss426]: [UF/IFAS Extension (SS426 / SL 207) — Irrigation, Nutrition, and Citrus Fruit Quality](https://ask.ifas.ufl.edu/publication/SS426/pdf).
[^uga-b804]: [UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/).
[^tamu-citrus]: [Texas A&M AgriLife Extension — Texas Citrus Home Fruit Production](https://aggie-horticulture.tamu.edu/fruit-nut/fact-sheets/citrus/).
[^lsu-pub1234]: [LSU AgCenter (Pub. 1234) — Citrus Production in Louisiana](https://www.lsuagcenter.com/~/media/system/0/3/0/3/0303c226dfecea46ee66229eb7bf1d7f/pub1234citrus_adapdf.pdf).
[^lsu-satsuma-prune]: [LSU AgCenter — Pruning a Satsuma Tree](https://www.lsuagcenter.com/portals/blogs/southerngarden/pruning-satsuma-tree).
[^lsu-cold]: [LSU AgCenter — Protect Your Citrus Trees From the Cold](https://apps.lsuagcenter.com/news_archive/2014/January/headline_news/Protect-your-citrus-trees-from-the-cold.htm).
[^uc-ipm-culture]: [UC IPM — Cultural Tips for Growing Citrus](https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/).
[^uc-ipm-hlb]: [UC IPM — Huanglongbing (HLB) Pest Management Guidelines](https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/).
[^uc-santa-clara]: [UC Master Gardeners of Santa Clara County — Growing Great Citrus](https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus).
[^uc-placer-mandarin]: [UC Cooperative Extension Placer-Nevada — Mandarin Fruit Quality and Rind Breakdown](https://ucanr.edu/sites/default/files/2010-12/63818.pdf).
[^ccpp-budwood]: [UC Citrus Clonal Protection Program (CCPP) — Disease-Tested Budwood Supply](https://www.ccnb.info/page.php?s=2&c=3).
[^cdfa-acp]: [California Department of Food and Agriculture (CDFA) — Asian Citrus Psyllid & HLB Quarantine Advisory](https://www.cdfa.ca.gov/plant/factsheets/ACP_FactSheet.pdf).
[^nsw-thinning]: [NSW DPI (Primefact 789) — Hand Thinning Citrus](https://www.dpi.nsw.gov.au/__data/assets/pdf_file/0003/242814/Hand-thinning-citrus.pdf).
[^morton-mandarin]: [Purdue NewCROP / Morton (1987) — Mandarin Orange (Citrus reticulata)](https://hort.purdue.edu/newcrop/morton/mandarin_orange.html).
[^az-1925]: [University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona](https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf).
