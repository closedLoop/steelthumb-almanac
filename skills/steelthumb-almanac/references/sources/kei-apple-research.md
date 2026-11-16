---
type: Source
title: 'Kei Apple Research Notes: Dioecy, Nomenclature, Cold Hardiness, and Knowledge Gaps'
description: 'Source ledger for Dovyalis caffra (accepted D. afra) synthesizing SANBI, USDA-ARS GRIN-Global, ICRAF Agroforestree, CAS 1947 Yearbook, Rare Fruit Club WA, NSW WeedWise, and peer-reviewed PMC food-science studies.'
status: draft
sources:
- id: sanbi_ka
  title: 'Dovyalis caffra (PlantZAfrica - SANBI)'
  resource: 'https://pza.sanbi.org/dovyalis-caffra'
- id: grin_ka
  title: 'Dovyalis caffra / Dovyalis afra - USDA-ARS GRIN-Global Taxonomy'
  resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=14616'
- id: icraf_ka
  title: 'Dovyalis caffra - World Agroforestry (ICRAF) Agroforestree Database 4.0'
  resource: 'https://apps.worldagroforestry.org/treedb/AFTPDFS/Dovyalis_caffra.PDF'
- id: cas1947_ka
  title: 'The Kei Apple - Dr. C. A. Schroeder (CAS Yearbook 1947)'
  resource: 'http://www.avocadosource.com/CAS_Yearbooks/CAS_32_1947/CAS_1947_PG_071-073.pdf'
- id: rfc_ka
  title: 'Dovyalis caffra (Kei Apple) - Rare Fruit Club of Western Australia'
  resource: 'https://rarefruitclub.au/wp/fruit-trees/dovyalis-caffra/'
- id: growables_ka
  title: 'Kei Apple Information Compendium (Growables / Morton)'
  resource: 'https://www.growables.org/information/TropicalFruit/KeiApple.htm'
- id: smgrowers_ka
  title: 'Dovyalis caffra Horticultural Profile - San Marcos Growers'
  resource: 'https://www.smgrowers.com/products/plants/plantdisplay.asp?plant_id=1695'
- id: nsw_ka
  title: 'Kei apple (Dovyalis afra) Biosecurity Profile - NSW WeedWise'
  resource: 'https://weeds.dpi.nsw.gov.au/Weed/KeiApple'
- id: pmc_ka_prox
  title: 'Proximate Analyses and Amino Acid Composition of Selected Wild Indigenous Fruits of Southern Africa (PMC8068051)'
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8068051/'
- id: pmc_ka_yogurt
  title: 'Effect of Different Formulations and Storage on Dovyalis caffra Fruit Yogurt (PMC11675328)'
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11675328/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ka-src-nomenclature-update
    kind: descriptive
    statement: 'Authoritative botanical databases (USDA-ARS GRIN-Global and SANBI PlantZAfrica) recognize Dovyalis afra (Hook. f. & Harv.) Warb. as the accepted current binomial and treat Dovyalis caffra as an orthographic variant/synonym, while horticultural literature and agroforestry databases still index the crop primarily under Dovyalis caffra.'
    applicability:
      conditions: 'Cross-referencing botanical, biosecurity, and horticultural records'
    evidence:
    - source_id: grin_ka
      relation: supports
      locator: 'Taxon #14616 synonymy under Dovyalis afra'
    - source_id: sanbi_ka
      relation: supports
      locator: 'Notes epithet origin and D. afra adoption'
    - source_id: nsw_ka
      relation: supports
      locator: 'Biosecurity listing under Kei apple (Dovyalis afra)'
    - source_id: icraf_ka
      relation: qualifies
      locator: 'Indexed under traditional binomial Dovyalis caffra'
  - id: ka-src-pollination-vector-and-parthenocarpy
    kind: descriptive
    statement: 'ICRAF and SANBI attribute Dovyalis caffra pollination primarily to insects (and birds on blossoms), whereas Rare Fruit Club WA notes potential wind pollination given petal-less flowers alongside rare inconsistent fruit set on isolated female shrubs.'
    applicability:
      conditions: 'Isolated home trees vs. windward-paired orchard plantings'
    evidence:
    - source_id: sanbi_ka
      relation: supports
      locator: 'Insect and bird pollination notes'
    - source_id: icraf_ka
      relation: supports
      locator: 'Insect pollination and 4-month fruit set'
    - source_id: rfc_ka
      relation: qualifies
      locator: 'Wind vector argument and isolated female fruiting note'
    - source_id: cas1947_ka
      relation: supports
      locator: 'Standard 1:20-30 male-to-female orchard ratio'
---
This source ledger compiles 10 verified HTTP 200 primary sources supporting [Kei apple](../crops/kei-apple.md) (*Dovyalis caffra* / *D. afra*) cultivation, spine/allelopathy safety, and culinary preservation.

## Inspected Primary Sources

1. **Botanical Taxonomy & Biosecurity (`grin_ka`, `sanbi_ka`, `nsw_ka`):** Establish current *Dovyalis afra* nomenclature alongside *D. caffra* synonymy, flower dimorphism (`5–10` male clusters vs. `1–3` stalked females), bird seed dispersal, and NSW Biosecurity Act eradication/prevention zones.[^grin_ka][^sanbi_ka][^nsw_ka]
2. **Cultivation, Frost & Pollination Ratios (`icraf_ka`, `cas1947_ka`, `smgrowers_ka`, `rfc_ka`, `growables_ka`):** Quantify `40–70 mm` spines, `3–5 ft` hedge vs. `12–15 ft` orchard spacing, **1 male per 20–30 females** windward ratio, `pH 5.5–8.5` adaptability, `18–20 °F` mature cold survival (`2 yr` young frost shield), `1 m` canopy skirting, root/fruit allelopathy, and `2-week` after-ripening from green-tinged yellow picks.[^icraf_ka][^cas1947_ka][^smgrowers_ka][^rfc_ka][^growables_ka]
3. **Nutrition & Pulp Processing (`pmc_ka_prox`, `pmc_ka_yogurt`):** Verify fruit proximate metrics (`0.003 g/100 g` low fat, `14.20 g/100 g` carbohydrates, `2.48 g/100 g` fiber in Nelspruit samples) and food-grade seed-free pulp finishing with `95 °C` (`15 min`) pasteurization for high-acid, pectin-rich food matrices.[^pmc_ka_prox][^pmc_ka_yogurt]

## Preserved Divergences & Knowledge Gaps

- <a id="ka-src-nomenclature-update"></a>**Nomenclature transition (*D. caffra* vs. *D. afra*):** Both names refer to the exact same crop; orchard nurseries and historical California/Florida monographs still use *D. caffra*, whereas GRIN, SANBI, and Australian biosecurity schedules now file under *D. afra*.[^grin_ka][^sanbi_ka][^nsw_ka][^icraf_ka]
- <a id="ka-src-pollination-vector-and-parthenocarpy"></a>**Wind vs. insect pollination & parthenocarpy:** Field sources disagree gently on whether insects/birds or wind drive primary pollen movement across the tiny petal-less blossoms, and isolated females occasionally fruit parthenocarpically; windward male pairing (`1:20–30`) or grafting a male branch covers both mechanisms reliably.[^sanbi_ka][^icraf_ka][^rfc_ka][^cas1947_ka]
- **Unresolved gaps:** Replicated cultivar trials reporting exact `°Brix` and titratable malic/citric acid curves across named low-acid fresh-eating selections (`'Arcadian zulufruit'` and Mediterranean/Negev selections) were not freely accessible in full-text open repositories during this pass.

[^sanbi_ka]: SANBI PlantZAfrica, *Dovyalis caffra* (`https://pza.sanbi.org/dovyalis-caffra`).
[^grin_ka]: USDA-ARS GRIN-Global Taxonomy, *Dovyalis afra* / *Dovyalis caffra* Taxon `#14616` (`https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=14616`).
[^icraf_ka]: World Agroforestry (ICRAF) Agroforestree Database 4.0, *Dovyalis caffra* (`https://apps.worldagroforestry.org/treedb/AFTPDFS/Dovyalis_caffra.PDF`).
[^cas1947_ka]: C. A. Schroeder, *The Kei Apple*, California Avocado Society 1947 Yearbook, pp. 71–73 (`http://www.avocadosource.com/CAS_Yearbooks/CAS_32_1947/CAS_1947_PG_071-073.pdf`).
[^rfc_ka]: Rare Fruit Club of Western Australia, *Dovyalis caffra* (`https://rarefruitclub.au/wp/fruit-trees/dovyalis-caffra/`).
[^growables_ka]: Growables (compiling Morton *Fruits of Warm Climates* and Fairchild sources), *Kei Apple* (`https://www.growables.org/information/TropicalFruit/KeiApple.htm`).
[^smgrowers_ka]: San Marcos Growers, *Dovyalis caffra* (`https://www.smgrowers.com/products/plants/plantdisplay.asp?plant_id=1695`).
[^nsw_ka]: NSW Department of Primary Industries WeedWise, *Kei apple (Dovyalis afra)* (`https://weeds.dpi.nsw.gov.au/Weed/KeiApple`).
[^pmc_ka_prox]: N. P. Sibiya, E. Kayitesi, and A. N. Moteetee, *Proximate Analyses and Amino Acid Composition of Selected Wild Indigenous Fruits of Southern Africa*, Foods 10(4) / `PMC8068051` (2021) (`https://pmc.ncbi.nlm.nih.gov/articles/PMC8068051/`).
[^pmc_ka_yogurt]: D. M. Waweru et al., *Effect of Different Formulations and Storage on the Physicochemical, Microbiological, and Organoleptic Characteristics of Dovyalis caffra Fruit Yogurt*, *Foods* / `PMC11675328` (2024) (`https://pmc.ncbi.nlm.nih.gov/articles/PMC11675328/`).
