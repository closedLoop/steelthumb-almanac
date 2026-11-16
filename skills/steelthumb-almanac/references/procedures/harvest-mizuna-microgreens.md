---
type: Procedure
title: 'Harvest and handle mizuna microgreens: 7-to-10-day cotyledons versus true-leaf yield'
status: draft
sources:
- id: psu-microgreens
  title: Growing Microgreens (Penn State Extension)
  resource: https://extension.psu.edu/growing-microgreens
- id: psu-food-safety
  title: Ensuring Food Safety in Microgreens Production (Penn State Extension)
  resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
- id: unh-fsma
  title: 'Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA? (UNH Extension)'
  resource: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
- id: fda-produce-safety
  title: FSMA Final Rule on Produce Safety (US FDA)
  resource: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
- id: johnny-prod
  title: 'Micro Greens Production: Growing From Seed (Johnny''s Selected Seeds)'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
- id: johnny-mizuna-2883
  title: 'Mizuna Organic Microgreen Seed (Johnny''s Selected Seeds 2883MG)'
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-organic-microgreen-seed-2883MG.html
- id: johnny-mizuna-5343
  title: 'Mizuna, Red Microgreen Seed (Johnny''s Selected Seeds 5343M)'
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-red-microgreen-seed-5343M.html
- id: kyriacou-2021
  title: 'Developmental Stage and Genotype Shape Bioactive Phytochemicals in Microgreens (Kyriacou et al., 2021)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8151805
- id: kyriacou-2019
  title: 'Functional Quality in Novel Food Sources: Genotypic Variation in Microgreens (Kyriacou et al., 2019)'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01501/pdf
- id: digioia-2023
  title: 'Comparative morphometric, mineral, and nitrate evaluation of ten microgreen species (Di Gioia et al., 2023)'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/mizuna-microgreens.md
  claims:
  - id: harvest-mizuna-fast-vs-true-leaf
    kind: recommendation
    statement: Cut mizuna at 7 to 10 days after sowing for mild tender cotyledons (peak phenolic and ascorbate density), or wait until 10 to 16 days at the first-to-second true leaf to capture roughly 80% higher fresh biomass and classic mustard-peppery bite.
    applicability:
      conditions: Selecting harvest maturity between delicate salad-garnish cotyledons and serrated true-leaf yield.
    quantity:
      property: first_true_leaf_harvest
      unit: d
      min: 10
      max: 16
    evidence:
    - source_id: kyriacou-2021
      relation: supports
      locator: S1 (7 DAS, 1.56 kg/m2, higher phenolics/ascorbate) vs S2 (12 DAS, 2.81 kg/m2)
    - source_id: johnny-mizuna-2883
      relation: supports
      locator: 7 to 12 d mild cotyledon or 10 to 15 d standard harvest; 12 d first true leaf 10 oz/tray
    - source_id: johnny-mizuna-5343
      relation: qualifies
      locator: Red mizuna cut at 10 to 15 d delivers spicier peppery punch
    - source_id: psu-microgreens
      relation: supports
      locator: 2 week harvest averaging 176.5 g per 12x20 tray
    - source_id: kyriacou-2019
      relation: qualifies
      locator: 16 DAS yields up to 2.63 to 3.52 kg/m2
  - id: harvest-mizuna-dry-shear-hygiene
    kind: recommendation
    statement: Stop bottom watering long enough before cutting that stems stand crisp and surface-dry, shear just above the root collar with sanitized blades leaving peat and seed coats behind, and refrigerate promptly without rough wet bruising.
    applicability:
      conditions: Fresh raw-produce cutting and cold storage in vented food-grade containers.
    evidence:
    - source_id: johnny-prod
      relation: supports
      locator: Dry-canopy harvest, clean blade cut, and immediate chilling guidance
    - source_id: psu-food-safety
      relation: supports
      locator: Knife sanitization, clean cut above medium, and cold-chain handling
    - source_id: digioia-2023
      relation: qualifies
      locator: Shoots cut cleanly above substrate line at 14 DAS averaging 47.59 mg FW per shoot
  - id: harvest-mizuna-fsma-distinction
    kind: descriptive
    statement: Because mizuna shoots are grown anchored in trays and cut cleanly above the substrate rather than consumed whole with imbibed roots and hulls, commercial production falls under Produce Safety Rule raw-produce hygiene rather than sprout Subpart M rules.
    applicability:
      conditions: Regulatory and food-safety boundary for harvested tray microgreens eaten uncooked.
    evidence:
    - source_id: unh-fsma
      relation: supports
      locator: Substrate-cut microgreens excluded from sprout definition under FSMA
    - source_id: fda-produce-safety
      relation: supports
      locator: FDA Produce Safety Rule compliance for raw covered greens
---
Harvesting [mizuna microgreens](../crops/mizuna-microgreens.md) balances turnaround speed and flavor heat, while clean above-media cutting preserves crisp white-to-crimson stems and prevents grit contamination per the [microgreen water and handling guide](../guides/microgreen-water-and-handling.md).[^johnny-prod][^psu-food-safety]

<a id="harvest-mizuna-fast-vs-true-leaf"></a>
1. **Time harvest for mild cotyledons or serrated first-leaf yield**: Cut at 7 to 10 days after sowing when expanded heart-shaped cotyledons are mild, sweet-herbaceous, and rich in phenolic and ascorbate density (`~1.56 kg/m2` at `7 DAS` in chamber trials).[^kyriacou-2021][^johnny-mizuna-2883] Delaying harvest to 10 to 16 days as the first notched or serrated true leaf opens captures roughly +80.1% additional fresh weight (`2.81 kg/m2` at `12 DAS`, ~`10 oz/1020` in Johnny's trials, ~`176.5 g` per `12x20"` tray in Penn State trials, and up to `3.52 kg/m2` at `16 DAS`) along with deeper red coloration in red cultivars and sharper allyl/3-butenyl isothiocyanate pepperiness.[^kyriacou-2021][^johnny-mizuna-2883][^johnny-mizuna-5343][^psu-microgreens][^kyriacou-2019]

<a id="harvest-mizuna-dry-shear-hygiene"></a>
2. **Pre-dry the canopy, shear cleanly above the collar, and chill**: Skip final irrigation just ahead of harvest so shoots stand turgid yet surface-dry; hold upright small bundles gently and shear just above the substrate surface with sanitized stainless scissors or a harvest knife so peat crumbs and unsprouted hulls drop clear.[^johnny-prod][^psu-food-safety][^digioia-2023] Pack loosely without crushing petioles into vented food-grade containers and refrigerate promptly; unwashed crisp dry-harvested brassicas store cleaner than rough-washed shoots unless buyer rules mandate sanitized potable rinsing followed by gentle spin drying.[^psu-food-safety][^johnny-prod]

<a id="harvest-mizuna-fsma-distinction"></a>
3. **Separate cut microgreen hygiene from whole sprouts**: Cutting shoots cleanly above the root mat separates raw mizuna microgreens from whole germinated sprouts under US FDA Produce Safety Rule classifications, though clean seed sourcing, potable water, sanitized trays, and cold-chain temperature discipline remain mandatory for uncooked greens.[^unh-fsma][^fda-produce-safety][^psu-food-safety]

[^psu-microgreens]: Penn State Extension, *Growing Microgreens*: https://extension.psu.edu/growing-microgreens
[^psu-food-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^unh-fsma]: UNH Extension, *Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA?*: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
[^fda-produce-safety]: US FDA, *FSMA Final Rule on Produce Safety*: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production: Growing From Seed* (8079): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-mizuna-2883]: Johnny's Selected Seeds, *Mizuna Organic Microgreen Seed (2883MG)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-organic-microgreen-seed-2883MG.html
[^johnny-mizuna-5343]: Johnny's Selected Seeds, *Mizuna, Red Microgreen Seed (5343M)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-red-microgreen-seed-5343M.html
[^kyriacou-2021]: Kyriacou et al. (2021), *Foods* 10(5):1032 (PMC8151805): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8151805
[^kyriacou-2019]: Kyriacou et al. (2019), *Frontiers in Plant Science* 10:1501: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01501/pdf
[^digioia-2023]: Di Gioia et al. (2023), *Frontiers in Plant Science* 14:1220691: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/pdf
