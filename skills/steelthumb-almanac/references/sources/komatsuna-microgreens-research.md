---
type: Source
title: 'Komatsuna microgreens research dossier: taxonomy, growth-rate contrast, hydroponic feeds, and bioactives'
status: draft
sources:
- id: grin-perviridis
  title: 'USDA GRIN-Global Taxonomy: Brassica rapa L. subsp. nipposinica var. perviridis L. H. Bailey (komatsuna)'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7687
- id: takii-komatsuna
  title: Komatsuna Cultivation Manual (Takii Seed)
  resource: https://www.takii.co.jp/tsk/manual/komatsuna.html
- id: ifas-gs-micro
  title: 'Microgreens (University of Florida IFAS Gardening Solutions)'
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
- id: ifas-edis-hs1164
  title: 'Microgreens: A New Specialty Crop (UF/IFAS Extension EDIS HS1164)'
  resource: https://journals.flvc.org/edis/en/article/download/123356/124773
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
- id: kyriacou-2021
  title: 'Developmental Stage and Genotype Shape Bioactive Phytochemicals in Microgreens (Kyriacou et al., 2021)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8151805
- id: saito-goto-2023
  title: 'Komatsuna F1 Kuroba Pino Green nutrient transition timing (Saito & Goto, 2023)'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1111338/pdf
- id: gupta-2023
  title: 'Brassicaceae microgreens: bioactive phytochemicals and cultivation review (Gupta et al., 2023)'
  resource: https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1053810/pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: komatsuna-microgreens-source-evidence-scope
    kind: descriptive
    statement: Verified documentation merges USDA GRIN taxonomy, Takii seed-breeding thermal curves, UF/IFAS Gardening Solutions and EDIS HS1164 benchmarks, US extension tray sanitation manuals, Kyriacou et al.'s two-stage purple komatsuna phytochemical trial, and Chiba University's F1 Kuroba Pino Green nutrient timing study.
    applicability:
      conditions: Source corpus supporting the komatsuna-microgreens profile and procedures.
    evidence:
    - source_id: grin-perviridis
      relation: supports
      locator: Brassica rapa subsp. nipposinica var. perviridis taxon record
    - source_id: takii-komatsuna
      relation: supports
      locator: 20 to 25 °C optimum emergence vs field <=13 °C bolting threshold
    - source_id: ifas-gs-micro
      relation: qualifies
      locator: Slow-Growing 9 to 14 day extension classification
    - source_id: kyriacou-2021
      relation: supports
      locator: 7 DAS and 12 DAS purple komatsuna yields and bioactives
    - source_id: saito-goto-2023
      relation: supports
      locator: Day 7 EC 1.50 to 1.67 dS/m shift in F1 Kuroba Pino Green
  - id: komatsuna-microgreens-source-gaps
    kind: descriptive
    statement: Published multi-tray fresh-weight benchmarks in standard North American 1020 soil trays (ounces per tray across green vs. purple cultivars) and dedicated multi-day chilled clamshell shelf-life curves remain unquantified gaps.
    applicability:
      conditions: Gaps identified across reviewed horticultural literature.
    evidence:
    - source_id: johnny-prod
      relation: qualifies
      locator: Covers general microgreen 1020 methods without dedicated komatsuna yield trials
    - source_id: kyriacou-2021
      relation: qualifies
      locator: Reports peat/per-m2 chamber data without postharvest storage decay trials
---
This source catalog aggregates verified primary documents backing [komatsuna microgreens](../crops/komatsuna-microgreens.md).

<a id="komatsuna-microgreens-source-evidence-scope"></a>
## Verified Source Synthesis

- **Taxonomy & Japanese Breeding Physiology**: USDA GRIN-Global establishes *Brassica rapa* L. subsp. *nipposinica* var. *perviridis* L. H. Bailey as the botanical home for komatsuna (`spinach mustard`)[^grin-perviridis]. Takii's cultivation manual establishes seed germination kinetics (`20–25 °C` optimal `2–3 d` emergence within a `5–35 °C` bracket) alongside the mature-crop `<=13 °C` bolting vernalization and `26–30 °C` wilt boundaries that microgreen stages completely bypass[^takii-komatsuna].
- **Extension Pace Conflict & Indoor Food Safety**: UF/IFAS Gardening Solutions (`Slow-Growing, 9–14 days`) and EDIS `HS1164` represent subtropical bench schedules[^ifas-gs-micro][^ifas-edis-hs1164], while UMD, Penn State, LSU, SDSU, Johnny's Production Guide, UNH, and US FDA define general unsoaked *Brassica* bench management (`~36 h` at `72 °F`, `10–15 g` per 12x20 tray), `1–2 d` post-emergence dome removal, root-hair diagnostics, *Pythium* damping-off control, and Produce Safety Rule separation from sprouts[^umd-microgreens][^psu-microgreens][^psu-damping-off][^psu-food-safety][^lsu-microgreens][^sdsu-microgreens][^johnny-prod][^unh-fsma][^fda-produce-safety].
- **Peer-Reviewed Trials**: Kyriacou et al. (2021) demonstrates high chamber speed and phytochemical quality in purple komatsuna (`2.34 kg/m2` at `7 DAS` vs `2.95 kg/m2` at `12 DAS`, `953 ug/kg FW` chlorophyll, `HAC 26.07`, anthocyanins doubling `7.17 -> 13.66 ug/g DW`, 3-butenyl and allyl ITCs)[^kyriacou-2021]. Saito & Goto (2023) at Chiba University establish hydroponic `'F1 Kuroba Pino Green'` transplanting at `1 DAS` on tap water (`1–6 DAS`) followed by `EC 1.50–1.67 dS/m`, `pH 5.5–6.5` from `7 DAS` onward, while Gupta et al. (2023) situates komatsuna inside *Brassicaceae* functional microgreen reviews[^saito-goto-2023][^gupta-2023].

<a id="komatsuna-microgreens-source-gaps"></a>
## Open Research Gaps

- **Commercial 1020 soil-tray ounce benchmarks**: Unlike mizuna or red amaranth, Johnny's Selected Seeds does not publish an individual `1020`-tray yield trial card (`oz/tray`) specifically comparing green vs. purple komatsuna seed lots under organic peat.[^johnny-prod]
- **Postharvest chilled clamshell shelf life**: Direct multi-day `4–5 °C` yellowing, wilt, and glucosinolate retention comparisons between green and purple komatsuna microgreens remain unpublished.[^kyriacou-2021][^psu-food-safety]

[^grin-perviridis]: USDA GRIN-Global Taxonomy, *Brassica rapa* L. subsp. *nipposinica* var. *perviridis*: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7687
[^takii-komatsuna]: Takii Seed, *Komatsuna Cultivation Manual*: https://www.takii.co.jp/tsk/manual/komatsuna.html
[^ifas-gs-micro]: UF/IFAS Gardening Solutions, *Microgreens*: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
[^ifas-edis-hs1164]: UF/IFAS EDIS HS1164, *Microgreens: A New Specialty Crop*: https://journals.flvc.org/edis/en/article/download/123356/124773
[^umd-microgreens]: University of Maryland Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^psu-microgreens]: Penn State Extension, *Growing Microgreens*: https://extension.psu.edu/growing-microgreens
[^psu-damping-off]: Penn State Extension Plant Pathology, *Damping-Off*: https://extension.psu.edu/damping-off
[^psu-food-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^lsu-microgreens]: LSU AgCenter, *Microgreens: Small Plants, Big Flavors*: https://www.lsuagcenter.com/articles/page1625257098667
[^sdsu-microgreens]: South Dakota State University Extension, *Growing Microgreens at Home*: https://extension.sdstate.edu/growing-microgreens-home
[^unh-fsma]: UNH Extension, *Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA?*: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
[^fda-produce-safety]: US FDA, *FSMA Final Rule on Produce Safety*: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production: Growing From Seed* (8079): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^kyriacou-2021]: Kyriacou et al. (2021), *Foods* 10(5):1032 (PMC8151805): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8151805
[^saito-goto-2023]: Saito & Goto (2023), *Frontiers in Plant Science* 14:1111338: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1111338/pdf
[^gupta-2023]: Gupta et al. (2023), *Frontiers in Genetics* 14:1053810: https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1053810/pdf
