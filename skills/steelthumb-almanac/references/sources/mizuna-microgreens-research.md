---
type: Source
title: 'Mizuna microgreens research dossier: taxonomy, harvest timing, compost nitrates, and yield trials'
status: draft
sources:
- id: grin-nipposinica
  title: 'USDA GRIN-Global Taxonomy: Brassica rapa L. subsp. nipposinica (L. H. Bailey) Hanelt (Mizuna Group)'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=319651
- id: umd-microgreens
  title: Growing Microgreens and Baby Greens Indoors (University of Maryland Extension)
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: psu-microgreens
  title: Growing Microgreens (Penn State Extension)
  resource: https://extension.psu.edu/growing-microgreens
- id: psu-damping-off
  title: Damping-Off (Penn State Extension Plant Pathology)
  resource: https://extension.psu.edu/damping-off
- id: psu-food-safety
  title: Ensuring Food Safety in Microgreens Production (Penn State Extension)
  resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
- id: lsu-microgreens
  title: 'Microgreens: Small Plants, Big Flavors (LSU AgCenter)'
  resource: https://www.lsuagcenter.com/articles/page1625257098667
- id: sdsu-microgreens
  title: Growing Microgreens at Home (South Dakota State University Extension)
  resource: https://extension.sdstate.edu/growing-microgreens-home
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
- id: johnny-mizuna-4546
  title: 'Mizuna Microgreen Seed (Johnny''s Selected Seeds 4546M)'
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-microgreen-seed-4546M.html
- id: johnny-mizuna-5343
  title: 'Mizuna, Red Microgreen Seed (Johnny''s Selected Seeds 5343M)'
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-red-microgreen-seed-5343M.html
- id: digioia-2023
  title: 'Comparative morphometric, mineral, and nitrate evaluation of ten microgreen species (Di Gioia et al., 2023)'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/pdf
- id: kyriacou-2019
  title: 'Functional Quality in Novel Food Sources: Genotypic Variation in Microgreens (Kyriacou et al., 2019)'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01501/pdf
- id: kyriacou-2021
  title: 'Developmental Stage and Genotype Shape Bioactive Phytochemicals in Microgreens (Kyriacou et al., 2021)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8151805
- id: najera-2024
  title: 'Agro-industrial compost ratios modify yield and nitrate compliance in Mizuna Red Empire F1 microgreens (Najera et al., 2024)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10901005
- id: pmc-8781578
  title: 'Continuous 24 h LED illumination effects on mizuna microgreens (PMC8781578, 2022)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8781578
- id: gupta-2023
  title: 'Brassicaceae microgreens: bioactive phytochemicals and cultivation review (Gupta et al., 2023)'
  resource: https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1053810/pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: mizuna-microgreens-source-evidence-scope
    kind: descriptive
    statement: Verified evidence combines USDA GRIN taxonomy for Brassica rapa subsp. nipposinica, US extension microgreen and damping-off manuals, three Johnny's green and red mizuna cultivar sheets, and six peer-reviewed studies quantifying stage-by-stage biomass, phytochemicals, photoperiod response, and substrate-nitrate boundaries.
    applicability:
      conditions: Evidence synthesis supporting the mizuna-microgreens crop hub and procedures.
    evidence:
    - source_id: grin-nipposinica
      relation: supports
      locator: Brassica rapa subsp. nipposinica taxon record
    - source_id: psu-microgreens
      relation: supports
      locator: Penn State 12x20 tray yield and seeding benchmark
    - source_id: kyriacou-2021
      relation: supports
      locator: S1 (7 DAS) vs S2 (12 DAS) yield and bioactive comparison
    - source_id: digioia-2023
      relation: supports
      locator: cv. America seed weight, shoot mass, and high nitrate measurement
    - source_id: najera-2024
      relation: supports
      locator: Agro-compost ratio threshold (50:50 vs 75:25) against EU nitrate cap
  - id: mizuna-microgreens-source-gaps
    kind: descriptive
    statement: Cultivar-specific refrigerated postharvest decay and sensory curves comparing green vs. red mizuna past harvest day, as well as low-nitrogen rinse finish protocols for reducing 4,600 mg/kg nitrate loads, remain thin in published trials.
    applicability:
      conditions: Remaining gaps identified across current extension and journal datasets.
    evidence:
    - source_id: psu-food-safety
      relation: qualifies
      locator: General microgreen cold storage guidance without mizuna-specific day curves
    - source_id: digioia-2023
      relation: qualifies
      locator: Documents high nitrate at harvest without testing pre-harvest N-deprivation leaching
---
This source catalog aggregates all verified primary URLs examined for [mizuna microgreens](../crops/mizuna-microgreens.md).

<a id="mizuna-microgreens-source-evidence-scope"></a>
## Verified Source Synthesis

- **Taxonomy & Extension Foundation**: USDA GRIN-Global anchors *Brassica rapa* L. subsp. *nipposinica* (Mizuna Group)[^grin-nipposinica]. UMD, Penn State, LSU, and SDSU define unsoaked *Brassica* tray seeding (`~36 h` germination at `72 °F`), `176.5 g` (`0.39 lb`) yield per `12x20"` tray from `10 to 15 g` seed, damp-off humidity/airflow controls, untreated seed hygiene, and Produce Safety Rule separation from sprouts[^umd-microgreens][^psu-microgreens][^psu-damping-off][^lsu-microgreens][^sdsu-microgreens][^psu-food-safety][^unh-fsma][^fda-produce-safety].
- **Seed-House Metrics**: Johnny's production guide and three mizuna cultivars (`2883MG` organic green, `4546M` standard green, `5343M` spicy red) cover `236,800` to `300,000` seeds/lb, `9.5 g/1020` trial seeding, `3 d` emergence, and `10 oz/tray` yield at `12 d` first true leaf (`7–15 d` range)[^johnny-prod][^johnny-mizuna-2883][^johnny-mizuna-4546][^johnny-mizuna-5343].
- **Peer-Reviewed Quantitative Trials**: Kyriacou et al. (2019, 2021) quantify `1.72 g/1,000` seed weight, `+80.1%` FW expansion from `7 DAS` (`1.56 kg/m2`) to `12 DAS` (`2.81 kg/m2`) and up to `3.52 kg/m2` at `16 DAS`, peak phenolics (`1,933 ug/g DW`), ascorbate (`119.3 mg/kg FW`), and allyl/3-butenyl ITC VOCs[^kyriacou-2019][^kyriacou-2021]. Di Gioia et al. (2023) record `2.025 g/1,000` seed mass (`95%` germ), `1,211.7 g/m2`, and species-high `4,602 mg/kg FW` nitrate[^digioia-2023]. Najera et al. (2024) test compost blends (`50:50` safe vs. `75:25` over EU nitrate cap), continuous `24 h` LED tolerance is verified in PMC8781578, and Gupta et al. (2023) reviews *Brassicaceae* phytonutrient dynamics[^najera-2024][^pmc-8781578][^gupta-2023].

<a id="mizuna-microgreens-source-gaps"></a>
## Open Research Gaps

- **Pre-harvest nitrate leaching / finish water**: While Di Gioia et al. flags `>4,600 mg/kg FW` nitrate and Najera et al. sets compost bounds, direct trials testing a 2-to-3-day plain-water flush before harvest in mizuna remain absent.[^digioia-2023]
- **Cultivar cold-storage shelf life**: Comparative clamshell decay, yellowing, and ITC aroma retention over 7 to 14 days at `4–5 °C` comparing green vs. red mizuna require dedicated postharvest studies.[^psu-food-safety]

[^grin-nipposinica]: USDA GRIN-Global Taxonomy, *Brassica rapa* L. subsp. *nipposinica*: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=319651
[^umd-microgreens]: University of Maryland Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^psu-microgreens]: Penn State Extension, *Growing Microgreens*: https://extension.psu.edu/growing-microgreens
[^psu-damping-off]: Penn State Extension Plant Pathology, *Damping-Off*: https://extension.psu.edu/damping-off
[^psu-food-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^lsu-microgreens]: LSU AgCenter, *Microgreens: Small Plants, Big Flavors*: https://www.lsuagcenter.com/articles/page1625257098667
[^sdsu-microgreens]: South Dakota State University Extension, *Growing Microgreens at Home*: https://extension.sdstate.edu/growing-microgreens-home
[^unh-fsma]: UNH Extension, *Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA?*: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
[^fda-produce-safety]: US FDA, *FSMA Final Rule on Produce Safety*: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production: Growing From Seed* (8079): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnny-mizuna-2883]: Johnny's Selected Seeds, *Mizuna Organic Microgreen Seed (2883MG)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-organic-microgreen-seed-2883MG.html
[^johnny-mizuna-4546]: Johnny's Selected Seeds, *Mizuna Microgreen Seed (4546M)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-microgreen-seed-4546M.html
[^johnny-mizuna-5343]: Johnny's Selected Seeds, *Mizuna, Red Microgreen Seed (5343M)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-red-microgreen-seed-5343M.html
[^digioia-2023]: Di Gioia et al. (2023), *Frontiers in Plant Science* 14:1220691: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1220691/pdf
[^kyriacou-2019]: Kyriacou et al. (2019), *Frontiers in Plant Science* 10:1501: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01501/pdf
[^kyriacou-2021]: Kyriacou et al. (2021), *Foods* 10(5):1032 (PMC8151805): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8151805
[^najera-2024]: Najera et al. (2024), *Red Empire F1 compost-peat study* (PMC10901005): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10901005
[^pmc-8781578]: Continuous 24 h LED illumination on *Brassica rapa* var. *nipposinica* microgreens (2022, PMC8781578): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8781578
[^gupta-2023]: Gupta et al. (2023), *Frontiers in Genetics* 14:1053810: https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1053810/pdf
