---
type: Crop
title: 'Komatsuna microgreens: rapid-uniformity Japanese mustard-spinach shoots'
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
- id: lsu-microgreens
  title: 'Microgreens: Small Plants, Big Flavors (LSU AgCenter)'
  resource: https://www.lsuagcenter.com/articles/page1625257098667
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
  - id: komatsuna-microgreens-taxonomy-stage
    kind: descriptive
    statement: Komatsuna microgreens are crisp, tender mustard-spinach shoots of Brassica rapa L. subsp. nipposinica var. perviridis L. H. Bailey (purple and green types) harvested indoors at cotyledon to first-leaf expansion within 7 to 14 days, separate from field-grown bolting-sensitive greens.
    applicability:
      conditions: Protected tray or controlled-environment production using untreated seed for raw culinary consumption.
    evidence:
    - source_id: grin-perviridis
      relation: supports
      locator: Taxon record 7687 for Brassica rapa subsp. nipposinica var. perviridis
    - source_id: gupta-2023
      relation: supports
      locator: Brassicaceae microgreens taxonomic grouping
    - source_id: takii-komatsuna
      relation: qualifies
      locator: Contrasts mature-crop <=13 °C vernalization bolting and 26-30 °C wilt limits
  - id: komatsuna-microgreens-germ-speed-conflict
    kind: descriptive
    statement: Sources diverge on harvest pace because UF/IFAS classifies komatsuna as Slow-Growing (9 to 14 days), whereas Takii documents 2 to 3 day emergence at 20 to 25 °C (Chiba trials transplant at 1 DAS) and Kyriacou et al. achieved rapid dense yields by 7 DAS (2.34 kg/m2) and 12 DAS (2.95 kg/m2).
    applicability:
      conditions: Ambient extension bench culture (9-14 d) vs dense 70,000 seeds/m2 climate-controlled chambers (7-12 d).
    quantity:
      property: days_to_harvest
      unit: d
      min: 7
      max: 14
    evidence:
    - source_id: ifas-gs-micro
      relation: supports
      locator: Listed under Slow-Growing microgreens requiring 9 to 14 days
    - source_id: takii-komatsuna
      relation: qualifies
      locator: Optimal germination 20 to 25 °C with 2 to 3 day emergence
    - source_id: saito-goto-2023
      relation: qualifies
      locator: F1 Kuroba Pino Green seedlings moved onto polyurethane mats at 1 DAS
    - source_id: kyriacou-2021
      relation: qualifies
      locator: Purple komatsuna 2.34 kg/m2 at S1 (7 DAS) and 2.95 kg/m2 at S2 (12 DAS)
    - source_id: umd-microgreens
      relation: supports
      locator: General Brassica germination ~36 h at 72 °F
  - id: komatsuna-microgreens-unsoaked-uniform-canopy
    kind: recommendation
    statement: Broadcast dry komatsuna seed evenly without pre-soaking on pre-wetted sterile media at 20 to 25 °C (70 to 75 °F), uncover promptly 1 to 2 days past emergence, switch to bottom watering, and hold airflow steady for a uniform crisp canopy without damping-off.
    applicability:
      conditions: Dense indoor trays or hydroponic capillary mats prior to canopy closure.
    quantity:
      property: germination_temp_c
      unit: °C
      min: 20
      max: 25
    evidence:
    - source_id: takii-komatsuna
      relation: supports
      locator: Germination optimum 20 to 25 °C (absolute range 5 to 35 °C)
    - source_id: umd-microgreens
      relation: supports
      locator: Direct unsoaked Brassica sowing onto damp substrate
    - source_id: lsu-microgreens
      relation: supports
      locator: Prompt dome lift 1 to 2 days after germination and bottom watering
    - source_id: psu-damping-off
      relation: supports
      locator: Airflow and dry-collar irrigation to halt damping-off pathogens
  - id: komatsuna-microgreens-stage-pigment-flavor
    kind: descriptive
    statement: Advancing harvest of purple komatsuna microgreens from 7 DAS (S1) to 12 DAS (S2) increased fresh biomass 26% (2.34 to 2.95 kg/m2) and nearly doubled anthocyanins (7.17 to 13.66 ug/g DW), while maintaining highest total chlorophyll (953 ug/kg FW) alongside 3-butenyl and allyl isothiocyanate notes.
    applicability:
      conditions: Growth-chamber purple komatsuna grown at 70,000 seeds/m2, 300 PPFD, and EC 0.4 dS/m quarter-strength nutrient solution.
    quantity:
      property: stage_biomass_yield
      unit: kg/m2
      min: 2.34
      max: 2.95
    evidence:
    - source_id: kyriacou-2021
      relation: supports
      locator: Results tables comparing S1 (7 DAS) and S2 (12 DAS) yield, chlorophyll, HAC, anthocyanins, and VOCs
  - id: komatsuna-microgreens-hydroponic-feed-shift
    kind: recommendation
    statement: On inert polyurethane or foam mats, hydrate germinating komatsuna ('F1 Kuroba Pino Green') with plain water for days 1 to 6 after sowing and initiate complete nutrient solution (EC 1.50 to 1.67 dS/m, pH 5.5 to 6.5) starting at 7 DAS when cotyledons expand beyond endosperm reserves.
    applicability:
      conditions: Inert soilless hydroponic mats grown past cotyledon emergence toward first true leaf.
    quantity:
      property: nutrient_ec_from_day7
      unit: dS/m
      min: 1.5
      max: 1.67
    evidence:
    - source_id: saito-goto-2023
      relation: supports
      locator: Chiba hydroponic protocol switching from tap water (1-6 DAS) to EC 1.50-1.67 dS/m at 7 DAS
    - source_id: johnny-prod
      relation: qualifies
      locator: Organically amended peat/coir tray mixes often suffice with clean potable water through 7 to 12 days
---
Komatsuna microgreens (*Brassica rapa* L. subsp. *nipposinica* var. *perviridis*, Japanese mustard spinach) deliver an even, upright stand of crisp succulent stems and sweet-mild mustard leaves prized raw in salads, sandwiches, and finishing garnishes.[^grin-perviridis][^kyriacou-2021] <a id="komatsuna-microgreens-taxonomy-stage"></a>Unlike mature outdoor [komatsuna](../crops/komatsuna.md), where exposure below 13 °C triggers vernalization bolting and heat from 26 to 30 °C causes afternoon wilting, culinary microgreens remain a strictly short-cycle indoor crop harvested in [indoor microgreen trays](../systems/indoor-microgreen-trays.md) under hygienic raw-produce rules in the [microgreen water and handling guide](../guides/microgreen-water-and-handling.md) well before chilling sensitivity or fibrous petioles emerge.[^takii-komatsuna][^ifas-edis-hs1164][^gupta-2023]

<a id="komatsuna-microgreens-germ-speed-conflict"></a>Extension and research sources report a notable pace discrepancy: UF/IFAS Gardening Solutions groups komatsuna among "Slow-Growing" microgreens (9 to 14 days), whereas Takii's breeding manual records rapid 2 to 3 day emergence at 20 to 25 °C (and UMD cites ~36 h *Brassica* sprouting at 72 °F), Chiba University trials transfer germinated `'F1 Kuroba Pino Green'` seedlings onto hydroponic mats already at 1 DAS, and Kyriacou et al. (2021) measured top-tier biomass in purple komatsuna by 7 DAS (`2.34 kg/m2`) and 12 DAS (`2.95 kg/m2`).[^ifas-gs-micro][^takii-komatsuna][^umd-microgreens][^saito-goto-2023][^kyriacou-2021] Warm 20 to 25 °C media, dense uniform scatter, and uninterrupted post-emergence light close most of that gap when producing crisp trays in [establishing komatsuna microgreens](../procedures/establish-komatsuna-microgreens.md).

<a id="komatsuna-microgreens-unsoaked-uniform-canopy"></a>Like other brassicas, round komatsuna seeds sow dry without any pre-soaking, anchor quickly under brief cover, and require prompt dome removal 1 to 2 days post-emergence plus immediate transition to bottom watering and airflow to avoid collar damping-off in dense stands.[^umd-microgreens][^lsu-microgreens][^psu-damping-off][^psu-microgreens]

<a id="komatsuna-microgreens-stage-pigment-flavor"></a>In Kyriacou et al.'s two-stage comparison of purple komatsuna microgreens grown at `70,000 seeds/m2`, extending harvest from `7 DAS` (cotyledon expansion) to `12 DAS` (first true leaf emergence) boosted fresh yield 26% (`2.34 -> 2.95 kg/m2`) and nearly doubled anthocyanin concentration (`7.17 -> 13.66 ug/g DW`), delivering peak total chlorophyll (`953 ug/kg FW`) and strong hydrophilic antioxidant activity (`HAC 26.07`) alongside characteristic 3-butenyl and allyl isothiocyanate pungency detailed in [harvesting komatsuna microgreens](../procedures/harvest-komatsuna-microgreens.md).[^kyriacou-2021] <a id="komatsuna-microgreens-hydroponic-feed-shift"></a>Where production shifts onto inert polyurethane or foam mats beyond day 7, Saito & Goto (2023) demonstrate holding seedlings on plain water for days 1 to 6 and introducing balanced EC `1.50 to 1.67 dS/m` (`pH 5.5–6.5`) starting at `7 DAS` once cotyledon reserves deplete, whereas compost- or peat-based home trays generally finish cleanly on plain potable water.[^saito-goto-2023][^johnny-prod]

## Quick Reference

| Field | Summary |
| :--- | :--- |
| **Material** | Untreated culinary *Brassica rapa* subsp. *nipposinica* var. *perviridis* seed (green types e.g. 'F1 Kuroba Pino Green' and high-anthocyanin purple komatsuna cultivars); dry-sown only. |
| **Site/Soil/pH or Substrate** | Sterile fine peat/coir tray mix or clean polyurethane/hydroponic mats (`pH 5.5–6.5` in solution); `20–25 °C` (`~70–75 °F`) germination bed, brisk horizontal fan airflow post-blackout. |
| **Planting/Spacing/Propagules** | Zero pre-soak; even dry broadcast (`~10–15 g` per 12x20 tray, or up to `70,000 seeds/m2` in high-airflow VF chambers); shallow surface scatter on pre-moistened medium; brief 2 d dark cover. |
| **Care/Pruning/Training or Sanitation** | Remove domes 1–2 d after emergence; switch to bottom-watering; inert mats use tap water days 1–6 then EC `1.50–1.67 dS/m` (`7 DAS` onward) or `EC 0.4 dS/m` 1/4 Hoagland; rich organic trays use clean water alone. |
| **Diagnostics/Investigate** | Separate bright white **root hairs** on newly sprouted radicles (vanish with gentle mist) from spreading fungal mycelium/pinched collars under stagnant wet domes; differentiate normal `9–14 d` cool-bench pace (UF/IFAS) from seed-rot stalling (`<5 °C` or saturated mud). |
| **Harvest & Postharvest/Preparation** | Cut cleanly above collar at `7–10 d` (tender mild cotyledons, `~2.34 kg/m2` dense VF) or `10–14 d` (first true leaf, `+26%` FW `~2.95 kg/m2` and doubled anthocyanins in purple cultivars); handle gently and chill fast. |
| **Safety/Toxins/Lookalikes** | Raw ready-to-eat green using untreated seed and sanitized tools (separate from overwintered field [komatsuna](../crops/komatsuna.md) where `<=13 °C` chilling causes bolting); exclude substrate grit and unsprouted coats below cut height. |
| **Sources/Gaps** | Grounded in USDA GRIN, Takii, UF/IFAS (`Gardening Solutions` & `HS1164`), UMD, Penn State, LSU, Kyriacou 2021, Saito & Goto 2023; direct 1020 soil-tray ounce benchmarks (`oz/tray`) and komatsuna-specific 10-day cold shelf-life curves remain sparse. |

[^grin-perviridis]: USDA GRIN-Global Taxonomy, *Brassica rapa* L. subsp. *nipposinica* var. *perviridis* L. H. Bailey: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7687
[^takii-komatsuna]: Takii Seed, *Komatsuna Cultivation Manual*: https://www.takii.co.jp/tsk/manual/komatsuna.html
[^ifas-gs-micro]: UF/IFAS Gardening Solutions, *Microgreens*: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
[^ifas-edis-hs1164]: UF/IFAS EDIS HS1164, *Microgreens: A New Specialty Crop*: https://journals.flvc.org/edis/en/article/download/123356/124773
[^umd-microgreens]: University of Maryland Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^psu-microgreens]: Penn State Extension, *Growing Microgreens*: https://extension.psu.edu/growing-microgreens
[^psu-damping-off]: Penn State Extension Plant Pathology, *Damping-Off*: https://extension.psu.edu/damping-off
[^lsu-microgreens]: LSU AgCenter, *Microgreens: Small Plants, Big Flavors*: https://www.lsuagcenter.com/articles/page1625257098667
[^johnny-prod]: Johnny's Selected Seeds, *Micro Greens Production: Growing From Seed* (8079): https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^kyriacou-2021]: Kyriacou et al. (2021), *Foods* 10(5):1032 (PMC8151805): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8151805
[^saito-goto-2023]: Saito & Goto (2023), *Frontiers in Plant Science* 14:1111338: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1111338/pdf
[^gupta-2023]: Gupta et al. (2023), *Frontiers in Genetics* 14:1053810: https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1053810/pdf
