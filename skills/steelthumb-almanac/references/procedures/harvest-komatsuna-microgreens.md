---
type: Procedure
title: 'Harvest and handle komatsuna microgreens: crisp cotyledon cut and food-safety care'
status: draft
sources:
- id: ifas-gs-micro
  title: 'Microgreens (University of Florida IFAS Gardening Solutions)'
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
- id: ifas-edis-hs1164
  title: 'Microgreens: A New Specialty Crop (UF/IFAS Extension EDIS HS1164)'
  resource: https://journals.flvc.org/edis/en/article/download/123356/124773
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
- id: kyriacou-2021
  title: 'Developmental Stage and Genotype Shape Bioactive Phytochemicals in Microgreens (Kyriacou et al., 2021)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8151805
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/komatsuna-microgreens.md
  claims:
  - id: harvest-komatsuna-cotyledon-vs-first-leaf
    kind: recommendation
    statement: Shear komatsuna at full cotyledon expansion (around 7 to 10 DAS in dense warm chambers yielding ~2.34 kg/m2) for mild tender shoots, or at early first true leaf (around 9 to 14 days depending on ambient temperature and bench vigor) for ~26% higher fresh yield and nearly doubled purple-cultivar anthocyanins.
    applicability:
      conditions: Selecting harvest cutoff across fast chamber production versus cooler ambient extension schedules.
    quantity:
      property: harvest_days_range
      unit: d
      min: 7
      max: 14
    evidence:
    - source_id: kyriacou-2021
      relation: supports
      locator: S1 (7 DAS, 2.34 kg/m2) vs S2 (12 DAS, 2.95 kg/m2, anthocyanins 7.17->13.66 ug/g DW)
    - source_id: ifas-gs-micro
      relation: qualifies
      locator: Extension Slow-Growing class placing harvest at 9 to 14 days
    - source_id: ifas-edis-hs1164
      relation: supports
      locator: Standard harvest readiness at cotyledon expansion to first true leaf emergence
  - id: harvest-komatsuna-clean-dry-cut
    kind: recommendation
    statement: Allow surface condensation to clear ahead of harvest, grasp small tufts cleanly, shear just above the substrate collar using sanitized stainless blades leaving seed coats and roots untouched, and refrigerate promptly without rough bruising.
    applicability:
      conditions: Fresh ready-to-eat culinary cut and cold-chain packing.
    evidence:
    - source_id: psu-food-safety
      relation: supports
      locator: Sanitized blades, clean cut above root mat, and rapid cold storage
    - source_id: johnny-prod
      relation: supports
      locator: Dry-canopy cutting prior to pack-out and immediate refrigeration
  - id: harvest-komatsuna-fsma-classification
    kind: descriptive
    statement: Cutting komatsuna shoots above media places commercial sales under Produce Safety Rule raw-produce handling rather than whole-seed sprout rules, yet untreated seed hygiene and clean contact surfaces remain vital since greens are consumed raw.
    applicability:
      conditions: Food-safety scope separating above-media cut microgreens from germinated sprouts.
    evidence:
    - source_id: unh-fsma
      relation: supports
      locator: Substrate-cut microgreens separated from FSMA Subpart M sprouts
    - source_id: fda-produce-safety
      relation: supports
      locator: Covered raw agricultural commodity produce standards
---
Harvesting [komatsuna microgreens](../crops/komatsuna-microgreens.md) locks in crunchy, crisp petioles and bright purple-to-emerald cotyledons while keeping gritty substrate particles out of ready-to-eat packs per the [microgreen water and handling guide](../guides/microgreen-water-and-handling.md).[^ifas-edis-hs1164][^psu-food-safety]

<a id="harvest-komatsuna-cotyledon-vs-first-leaf"></a>
1. **Cut at cotyledon expansion or early first true leaf**: Under `70,000 seeds/m2` chamber lighting, full cotyledons cut cleanly at `7 DAS` (`~2.34 kg/m2`) for crisp mild spinach-mustard flavor; holding five additional days to `12 DAS` (first true leaf emergence) boosted purple komatsuna fresh mass 26% to `2.95 kg/m2` and nearly doubled anthocyanins while concentrating 3-butenyl and allyl isothiocyanates.[^kyriacou-2021] In cooler home rooms or lower seeding rates matching UF/IFAS extension trials, expect this harvest readiness to land around 9 to 14 days.[^ifas-gs-micro][^ifas-edis-hs1164]

<a id="harvest-komatsuna-clean-dry-cut"></a>
2. **Pre-dry canopy, shear high enough above medium, and chill promptly**: Hold back final bottom irrigation long enough that shoots stand crisp and dry-leaved at cutting.[^johnny-prod] Using sanitized food-grade scissors or a knife, take gentle handfuls and slice cleanly just above the root collar so peat crumbs, perlite, and dropped hulls remain in the tray.[^psu-food-safety] Pack dry-harvested komatsuna unwashed into clean vented clamshells where GAP clean-bench protocols allow (or spin gently only after potable cool-water rinse if required by buyer spec) and chill immediately.[^psu-food-safety][^johnny-prod]

<a id="harvest-komatsuna-fsma-classification"></a>
3. **Maintain raw-produce food safety boundaries**: Because shoots are grown anchored in trays and cut cleanly above the substrate rather than harvested whole with imbibed hulls and roots, commercial growers fall under FDA Produce Safety Rule raw-produce provisions rather than sprout rules—requiring strict sanitation on shears, harvest totes, potable water, and clean seed sourcing throughout.[^unh-fsma][^fda-produce-safety][^psu-food-safety]

[^ifas-gs-micro]: UF/IFAS Gardening Solutions, *Microgreens*: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
[^ifas-edis-hs1164]: UF/IFAS EDIS HS1164, *Microgreens: A New Specialty Crop*: https://journals.flvc.org/edis/en/article/download/123356/124773
[^psu-food-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^unh-fsma]: UNH Extension, *Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA?*: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
[^fda-produce-safety]: US FDA, *FSMA Final Rule on Produce Safety*: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production: Growing From Seed* (8079): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^kyriacou-2021]: Kyriacou et al. (2021), *Foods* 10(5):1032 (PMC8151805): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8151805
