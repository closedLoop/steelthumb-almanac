---
type: Source
title: 'Lychee Research & Source Inspection Log'
status: draft
license: MIT
sources:
  - id: grin_litchi
    kind: dataset
    title: 'USDA ARS GRIN-Global Taxonomy: Litchi chinensis Sonn.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=22399
  - id: ctahr_lychee_fn2
    kind: extension-guide
    title: 'UH-CTAHR F&N-2: Growing Lychee in Hawaii (Zee, Yen, and Nishina 1999)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-2.pdf
  - id: uf_hs6_lychee
    kind: extension-guide
    title: 'UF/IFAS Extension HS6: Lychee Growing in the Florida Home Landscape (Crane, Balerdi, and Maguire 2005)'
    resource: https://journals.flvc.org/edis/en/article/download/116068/114251
  - id: fao_lychee_prop
    kind: reference
    title: 'FAO: The Lychee Crop in Asia and the Pacific — Chapter 5: Propagation and Establishment'
    resource: https://www.fao.org/4/ac681e/ac681e07.htm
  - id: fao_lychee_mgmt
    kind: reference
    title: 'FAO: The Lychee Crop in Asia and the Pacific — Chapter 6: Orchard Management and Plant Husbandry'
    resource: https://www.fao.org/4/ac681e/ac681e08.htm
  - id: morton_lychee
    kind: reference
    title: 'Morton (1987) Fruits of Warm Climates: Lychee (Litchi chinensis)'
    resource: https://www.hort.purdue.edu/newcrop/morton/lychee.html
  - id: ctahr_lychee_fn29
    kind: extension-guide
    title: 'UH-CTAHR F&N-29: Lychee Postharvest Quality-Maintenance Guidelines (Paull, Chen, and Ketsa 2014)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-29.pdf
  - id: ctahr_fn49
    kind: extension-guide
    title: 'UH-CTAHR F&N-49: Tropical Fruit Tree Propagation Guide (Love, Bowen, and Fleming 2017)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
  - id: fshs_wedge_graft
    kind: study
    title: 'Highly Successful Wedge Grafting for Rambutan, Lychee, Longan, Mangosteen and Other Fruit Trees (Tabora and Atienza 2006)'
    resource: https://journals.flvc.org/fshs/en/article/download/86066/82982/0
  - id: ctahr_pd86
    kind: extension-guide
    title: 'UH-CTAHR PD-86: Corky Bark Disease of Rambutan (Combs, Nickum, and Nelson 2012)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/pd-86.pdf
  - id: pmc_isenberg_2016
    kind: study
    title: 'Quantification of Toxins in Soapberry (Sapindaceae) Arils: Hypoglycin A and Methylenecyclopropylglycine (Isenberg et al. 2016)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5098216/
  - id: pmc_sinha_2020
    kind: study
    title: 'A recurring outbreak of litchi fruit consumption among children of Muzaffarpur, Bihar (Sinha et al. 2020)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7774918/
steelthumb:
  ontology_version: '0.2'
---
# Lychee Source Catalog and Reliability Notes

Every source below returned HTTP 200 and was directly read via full-document or targeted-section inspection. Preserved tensions (such as regional pH recommendations and slight frost-tolerance differences reported relative to longan) remain separated in [Lychee](../crops/lychee.md).

## Source Appraisal

- **`grin_litchi`** (`USDA ARS GRIN-Global`)[^grin_litchi] — Authoritative nomenclatural anchor for *Litchi chinensis* Sonn. (Sapindaceae).
- **`ctahr_lychee_fn2`** (`UH-CTAHR F&N-2`, 1999)[^ctahr_lychee_fn2] — Primary Pacific island extension manual giving quantitative air-layering ring dimensions (`2.5–3.75 cm`), post-removal shade (`50–70%`) and rootball soaking (`10–15 min`), cool-dry floral threshold (`<15 °C`), leaf N window (`1.75–1.85%`), flush pinching, and dragon-head harvest pruning (`15–30 cm`). Older publication date (1999) means registered pesticide lists were excluded.
- **`uf_hs6_lychee`** (`UF/IFAS HS6`, 2005)[^uf_hs6_lychee] — Subtropical Florida extension benchmark (archived OJS download replacing redirected Ask IFAS link) detailing exact cold damage thresholds (`-2 to 0 °C` young; `-3 to -4 °C` mature), August nitrogen cutoff, calcareous Fe-EDDHA chelate drenches, mounded establishment (`0.6–0.9 m`), cultivar traits, and USDA nutritional reference values.
- **`fao_lychee_prop` & `fao_lychee_mgmt`** (`FAO Regional Monograph`)[^fao_lychee_prop][^fao_lychee_mgmt] — Asian and Australian multi-country synthesis covering recalcitrant seed longevity (`<=4 days` dry), graft compatibility (`'Wai Chee'` vs `'Tai So'`), leaf standards (`1.5–1.8% N`), and traditional (`100–200 trees/ha`) vs. pruned high-density (`300–1,500 trees/ha`) spacing.
- **`morton_lychee`** (`Purdue NewCrop / Morton 1987`)[^morton_lychee] — Classic comparative historical reference preserving Chinese `pH 6.0–7.0` guidance, ditch-bed drainage, Mauritius warmer-winter fruiting anomaly, and fruit-cracking physiology.
- **`ctahr_lychee_fn29`** (`UH-CTAHR F&N-29`, 2014)[^ctahr_lychee_fn29] — Postharvest physiological reference documenting non-climacteric respiration (`<1 nL/kg/h` ethylene), `2–5 °C` / `90–95% RH` polyethylene bag storage (`3–5 weeks`), and U.S. prohibition on $SO_2$ for fresh lychee.
- **`ctahr_fn49` & `fshs_wedge_graft`** (`UH-CTAHR 2017`, `FSHS 2006`)[^ctahr_fn49][^fshs_wedge_graft] — Clonal propagation confirmations covering clean cambium scraping (`2.5–3.0 cm`) and `95%` wedge-grafting success on third-flush seedling rootstocks.
- **`ctahr_pd86`** (`UH-CTAHR PD-86`, 2012)[^ctahr_pd86] — Plant pathology source confirming *Dolabra nepheliae* cross-infection on lychee, `10%` bleach tool disinfestation, and warning against rambutan intercropping.
- **`pmc_isenberg_2016` & `pmc_sinha_2020`** (`J. Agric. Food Chem. 2016` / `PLOS ONE 2020`)[^pmc_isenberg_2016][^pmc_sinha_2020] — Peer-reviewed toxicological and epidemiological evidence quantifying HGA (`12.4–152 ug/g` dried outbreak aril) and MCPG (`44.9–220 ug/g` dried outbreak aril), fasting/malnutrition mechanism, seed hazard, and OP co-exposure context.

[^grin_litchi]: USDA ARS GRIN-Global Taxonomy — https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=22399
[^ctahr_lychee_fn2]: UH-CTAHR F&N-2 *Growing Lychee in Hawaii* — https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-2.pdf
[^uf_hs6_lychee]: UF/IFAS HS6 *Lychee Growing in the Florida Home Landscape* — https://journals.flvc.org/edis/en/article/download/116068/114251
[^fao_lychee_prop]: FAO Ch. 5 Propagation and Establishment — https://www.fao.org/4/ac681e/ac681e07.htm
[^fao_lychee_mgmt]: FAO Ch. 6 Orchard Management — https://www.fao.org/4/ac681e/ac681e08.htm
[^morton_lychee]: Morton (1987) *Fruits of Warm Climates*: Lychee — https://www.hort.purdue.edu/newcrop/morton/lychee.html
[^ctahr_lychee_fn29]: UH-CTAHR F&N-29 *Lychee Postharvest Quality-Maintenance Guidelines* — https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-29.pdf
[^ctahr_fn49]: UH-CTAHR F&N-49 *Tropical Fruit Tree Propagation Guide* — https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
[^fshs_wedge_graft]: Tabora & Atienza (2006) Wedge Grafting — https://journals.flvc.org/fshs/en/article/download/86066/82982/0
[^ctahr_pd86]: UH-CTAHR PD-86 *Corky Bark Disease of Rambutan* — https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/pd-86.pdf
[^pmc_isenberg_2016]: Isenberg et al. (2016) PMC5098216 — https://pmc.ncbi.nlm.nih.gov/articles/PMC5098216/
[^pmc_sinha_2020]: Sinha et al. (2020) PMC7774918 — https://pmc.ncbi.nlm.nih.gov/articles/PMC7774918/
