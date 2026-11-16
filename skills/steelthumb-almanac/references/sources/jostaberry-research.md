---
type: Source
title: 'Jostaberry Research Sources'
description: 'Verified HTTP 200 primary botanical, North American extension, WPBR statutory, and postharvest publications grounding Jostaberry.'
status: draft
sources:
- id: grin_nidigrolaria
  title: 'USDA ARS GRIN-Global — Ribes x nidigrolaria Rud. Bauer & A. Bauer (Jostaberry)'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=318352
- id: ui_bul855
  title: 'University of Idaho Extension (BUL 855) — Growing Currants, Gooseberries, and Jostaberries in the Inland Northwest and Intermountain West'
  resource: https://agresearch.montana.edu/warc/documents_ADA_accessible/cold_hardy_fruits/Uof%20Idaho-%20growing%20currants%20gooseberries%20jostaberries.pdf
- id: csu_7005
  title: 'Colorado State University Extension (Fact Sheet 7.005) — Currants, Gooseberries and Jostaberries'
  resource: https://extension.colostate.edu/resource/currants-gooseberries-and-jostaberries/
- id: osu_anr0162
  title: 'Ohio State University CFAES (ANR-0162) — Growing Currants, Gooseberries, and Jostaberries in Ohio'
  resource: https://cfaes.osu.edu/fact-sheet/growing-currants-gooseberries-and-jostaberries-ohio
- id: umn_ribes
  title: 'University of Minnesota Extension — Growing Currants and Gooseberries in the Home Garden'
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-currants-and-gooseberries-in-the-home-garden
- id: omafra_22_033
  title: 'OMAFRA (Publication 22-033) — Growing Currants and Gooseberries for Home Gardens'
  resource: https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf
- id: umass_guide
  title: 'UMass Extension New England Small Fruit Management Guide — Currants & Gooseberries'
  resource: https://www.umass.edu/agriculture-food-environment/fruit/ne-small-fruit-management-guide/currants-gooseberries
- id: umass_diseases
  title: 'UMass Extension New England Small Fruit Management Guide — Currants & Gooseberries: Diseases'
  resource: https://www.umass.edu/agriculture-food-environment/fruit/ne-small-fruit-management-guide/currants-gooseberries/pest-management/diseases
- id: cornell_wpbr
  title: 'Cornell Berries IPM — White Pine Blister Rust'
  resource: https://blogs.cornell.edu/berries/ipm/pest-alerts/white-pine-blister-rust/
- id: cornell_cox_2014
  title: 'Cornell Fruit Expo (Cox 2014) — White Pine Blister Rust and Ribes Management'
  resource: http://www.hort.cornell.edu/expo/proceedings/2014/Berries/Currant%20Production%20Cox.pdf
- id: nhbugs_wpbr
  title: 'NHBugs (UNH / NH Dept of Agriculture) — White Pine Blister Rust'
  resource: https://www.nhbugs.org/damaging-insects-diseases/white-pine-blister-rust
- id: maine_wpbr
  title: 'Maine DACF — White Pine Blister Rust Quarantine Rule (Chapter 1)'
  resource: https://www.maine.gov/dacf/mfs/forest_health/diseases/white_pine_blister_rust_rule.htm
- id: ri_wpbr
  title: 'Rhode Island DEM — White Pine Blister Rust Regulations (250-RICR-40-10-2)'
  resource: https://dem.ri.gov/sites/g/files/xkgbur861/files/pubs/regs/regs/agric/pinebls2.pdf
- id: umaine_4135
  title: 'University of Maine Extension (Bulletin #4135) — Storage Conditions: Fruits & Vegetables'
  resource: https://extension.umaine.edu/publications/wp-content/uploads/sites/52/2015/04/4135.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: source-jostaberry-corpus
    kind: descriptive
    statement: 'Fourteen verified HTTP 200 taxonomic, university extension, blister-rust pathology, state quarantine, and cold-storage publications ground the Jostaberry crop profile and companion procedures.'
    evidence:
    - source_id: grin_nidigrolaria
      relation: supports
      locator: 'Complex tri-species hybrid taxonomy (R. x nidigrolaria)'
    - source_id: ui_bul855
      relation: supports
      locator: 'Pollination set limits, no-cordon vigor, 9-12 cane 1/2/3-yr wood renewal, and mildew ranking'
    - source_id: cornell_cox_2014
      relation: supports
      locator: 'Virulent vCr blister rust detection on New Hampshire jostaberries'
---

# Jostaberry Research Sources

Inspected primary bibliography supporting the [Jostaberry crop profile](../crops/jostaberry.md), verified 2026-11-14 across fourteen HTTP 200 primary documents.

## Verified Primary Sources

- <a id="source-jostaberry-corpus"></a>**Taxonomic Identity:** USDA-ARS GRIN-Global (`#318352`)[^grin_nidigrolaria] authenticates *Ribes × nidigrolaria* Rud. Bauer & A. Bauer from *R. nigrum × R. divaricatum × R. uva-crispa*.
- **University Extension Agronomy, Pollination & Pruning:** University of Idaho BUL 855[^ui_bul855] provides detailed jostaberry coverage (`'Josta'` solitary fruit-set problem, `'Jostine'`/`'Jogranda'` partial self-sterility, `5 × 10–12 ft` spacing, incompatibility with rigid cordons, `9–12` cane renewal across `1/2/3-yr` spurs distinct from blackcurrant, `2–4 wk` on-bush holding, stem removal against boiled grassy taste, and lowest powdery mildew susceptibility ranking across *Ribes*). Colorado State `7.005`[^csu_7005] specifies `3.5–4.5 × 6–8 ft` home spacing, `pH 6–7`, afternoon shade in dry sunny sites, pairing red + black forms, `4–8 qt/bush` yields, March pruning, and purple-black softness. Ohio State `ANR-0162`[^osu_anr0162], UMN[^umn_ribes], OMAFRA `22-033`[^omafra_22_033], and UMass[^umass_guide][^umass_diseases] confirm bumblebee/hoverfly pollination, October 2021 Ohio regulatory repeal, chloride-free K nutrition, and broad leaf-spot/mildew tolerance.
- **White Pine Blister Rust & Flavor Trade-offs:** Cox (2014)[^cornell_cox_2014] and Cornell WPBR[^cornell_wpbr] qualify `'Josta'` field-resistance claims by documenting *vCr* blister-rust infections in 2013 NH plantings; Maine Ch. 1[^maine_wpbr] and Rhode Island `250-RICR-40-10-2`[^ri_wpbr] confirm blanket *Ribes* quarantine/permit rules, while NHBugs[^nhbugs_wpbr] lists jostaberry as permit-approved (`noting "bland flavor"` alongside `OSU`/`UMN`'s sweeter-than-gooseberry rating).
- **Postharvest Cold Proxy:** UMaine Bulletin `#4135`[^umaine_4135] provides `31–32 °F, 90–95% RH` cold storage (`1–4 wk` currants / `3–4 wk` gooseberries) as closest proxy alongside CSU shelf-life guidance.

## Uncovered Gaps

Controlled postharvest cold-storage life trials specific to *Ribes × nidigrolaria*, controlled pollination-pair yield studies across `'Josta'`/`'Jostine'`/`'Jogranda'`, and dedicated USDA nutritional composition datasets for jostaberry remain open for research.

[^grin_nidigrolaria]: [USDA ARS GRIN-Global — Ribes x nidigrolaria Rud. Bauer & A. Bauer (Jostaberry)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=318352).
[^ui_bul855]: [University of Idaho Extension (BUL 855) — Growing Currants, Gooseberries, and Jostaberries in the Inland Northwest and Intermountain West](https://agresearch.montana.edu/warc/documents_ADA_accessible/cold_hardy_fruits/Uof%20Idaho-%20growing%20currants%20gooseberries%20jostaberries.pdf).
[^csu_7005]: [Colorado State University Extension (Fact Sheet 7.005) — Currants, Gooseberries and Jostaberries](https://extension.colostate.edu/resource/currants-gooseberries-and-jostaberries/).
[^osu_anr0162]: [Ohio State University CFAES (ANR-0162) — Growing Currants, Gooseberries, and Jostaberries in Ohio](https://cfaes.osu.edu/fact-sheet/growing-currants-gooseberries-and-jostaberries-ohio).
[^umn_ribes]: [University of Minnesota Extension — Growing Currants and Gooseberries in the Home Garden](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-currants-and-gooseberries-in-the-home-garden).
[^omafra_22_033]: [OMAFRA (Publication 22-033) — Growing Currants and Gooseberries for Home Gardens](https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf).
[^umass_guide]: [UMass Extension New England Small Fruit Management Guide — Currants & Gooseberries](https://www.umass.edu/agriculture-food-environment/fruit/ne-small-fruit-management-guide/currants-gooseberries).
[^umass_diseases]: [UMass Extension New England Small Fruit Management Guide — Currants & Gooseberries: Diseases](https://www.umass.edu/agriculture-food-environment/fruit/ne-small-fruit-management-guide/currants-gooseberries/pest-management/diseases).
[^cornell_wpbr]: [Cornell Berries IPM — White Pine Blister Rust](https://blogs.cornell.edu/berries/ipm/pest-alerts/white-pine-blister-rust/).
[^cornell_cox_2014]: [Cornell Fruit Expo (Cox 2014) — White Pine Blister Rust and Ribes Management](http://www.hort.cornell.edu/expo/proceedings/2014/Berries/Currant%20Production%20Cox.pdf).
[^nhbugs_wpbr]: [NHBugs (UNH / NH Dept of Agriculture) — White Pine Blister Rust](https://www.nhbugs.org/damaging-insects-diseases/white-pine-blister-rust).
[^maine_wpbr]: [Maine DACF — White Pine Blister Rust Quarantine Rule (Chapter 1)](https://www.maine.gov/dacf/mfs/forest_health/diseases/white_pine_blister_rust_rule.htm).
[^ri_wpbr]: [Rhode Island DEM — White Pine Blister Rust Regulations (250-RICR-40-10-2)](https://dem.ri.gov/sites/g/files/xkgbur861/files/pubs/regs/regs/agric/pinebls2.pdf).
[^umaine_4135]: [University of Maine Extension (Bulletin #4135) — Storage Conditions: Fruits & Vegetables](https://extension.umaine.edu/publications/wp-content/uploads/sites/52/2015/04/4135.pdf).
