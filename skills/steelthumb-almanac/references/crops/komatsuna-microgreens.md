---
type: Crop
title: 'Komatsuna microgreens: rapid-uniformity Japanese mustard-spinach shoots'
status: draft
sources:
- id: grin-perviridis
  title: 'USDA GRIN-Global Taxonomy: Brassica rapa L. subsp. nipposinica var. perviridis L. H. Bailey
    (komatsuna)'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=7687
- id: takii-komatsuna
  title: Komatsuna Cultivation Manual (Takii Seed)
  resource: https://www.takii.co.jp/tsk/manual/komatsuna.html
- id: ifas-gs-micro
  title: Microgreens (University of Florida IFAS Gardening Solutions)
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
  title: Kyriacou et al. (2021) — Ontogenetic Variation in the Mineral, Phytochemical and Yield Attributes
    of Brassicaceous Microgreens
  resource: https://www.mdpi.com/2304-8158/10/5/1032
- id: saito-goto-2023
  title: Saito and Goto (2023) — Evaluation of the enhancement of photosynthetic rate in a komatsuna (Brassica
    rapa L. var. perviridis) canopy with upward lighting using an optical simulation in a plant factory
    with artificial light
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1111338/full
- id: gupta-2023
  title: 'Brassicaceae microgreens: bioactive phytochemicals and cultivation review (Gupta et al., 2023)'
  resource: https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1053810/pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: komatsuna-microgreens-taxonomy-stage
    kind: descriptive
    statement: This profile concerns komatsuna grown for microgreen harvest rather than mature field greens.
    applicability:
      conditions: Protected tray or controlled-environment production using untreated seed for raw culinary
        consumption.
    evidence:
    - source_id: ifas-gs-micro
      relation: supports
      locator: Opening microgreen definition and Slow-Growing Microgreens list
  - id: komatsuna-microgreens-germ-speed-conflict
    kind: descriptive
    statement: Takii reports germination timing, while UF/IFAS lists komatsuna among slow-growing microgreens;
      these are different endpoints, not conflicting harvest measurements.
    applicability:
      conditions: Compare germination with microgreen classification; no common trial conditions or harvest-day
        range established.
    evidence:
    - source_id: takii-komatsuna
      relation: supports
      locator: 発芽と抽苔, 発芽適温
    - source_id: ifas-gs-micro
      relation: supports
      locator: Slow-Growing Microgreens
  - id: komatsuna-microgreens-unsoaked-uniform-canopy
    kind: recommendation
    statement: Broadcast dry komatsuna seed evenly without pre-soaking on pre-wetted sterile media at
      20 to 25 °C (68 to 77 °F), uncover promptly 1 to 2 days past emergence, switch to bottom watering,
      and hold airflow steady for a uniform crisp canopy without damping-off.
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
    statement: Kyriacou et al. defined S1 as first true leaf appearance and S2 as second true leaf appearance,
      reached at 7 and 12 days after sowing in their chamber experiment.
    applicability:
      conditions: Red-pigmented komatsuna from CN Seeds, peat trays in the Nicosia controlled growth chamber;
        not a universal home schedule.
    evidence:
    - source_id: kyriacou-2021
      relation: supports
      locator: §§2.1–2.2, growth conditions and phenological harvest stages
---
Komatsuna microgreens (*Brassica rapa* L. subsp. *nipposinica* var. *perviridis*, Japanese mustard spinach) deliver an even, upright stand of crisp succulent stems and sweet-mild mustard leaves prized raw in salads, sandwiches, and finishing garnishes.[^grin-perviridis][^kyriacou-2021] <a id="komatsuna-microgreens-taxonomy-stage"></a>This profile concerns komatsuna grown for microgreen harvest rather than mature [field greens](komatsuna.md).[^ifas-gs-micro] Use the [tray system](../systems/indoor-microgreen-trays.md) and [handling guidance](../guides/microgreen-water-and-handling.md).

<a id="komatsuna-microgreens-germ-speed-conflict"></a>Takii reports germination timing, while UF/IFAS lists komatsuna among slow-growing microgreens; these are different endpoints, not conflicting harvest measurements.[^takii-komatsuna][^ifas-gs-micro] Takii’s 2–3 days at 20–25 °C describes germination. The current UF/IFAS list supplies no numerical range for its slow-growing category. Neither establishes a matched cool-bench versus warm-chamber comparison. For planting see [establishment](../procedures/establish-komatsuna-microgreens.md).

<a id="komatsuna-microgreens-unsoaked-uniform-canopy"></a>Like other brassicas, round komatsuna seeds sow dry without any pre-soaking, anchor quickly under brief cover, and require prompt dome removal 1 to 2 days post-emergence plus immediate transition to bottom watering and airflow to avoid collar damping-off in dense stands.[^umd-microgreens][^lsu-microgreens][^psu-damping-off][^psu-microgreens]

<a id="komatsuna-microgreens-stage-pigment-flavor"></a>Kyriacou et al. defined S1 as first true leaf appearance and S2 as second true leaf appearance, reached at 7 and 12 days after sowing in their chamber experiment.[^kyriacou-2021] These observations apply to red-pigmented material in controlled peat-tray culture. Use the [harvest task](../procedures/harvest-komatsuna-microgreens.md) for the general readiness cue; this study does not establish a universal harvest date or sensory benefit. <a id="komatsuna-microgreens-hydroponic-feed-shift"></a>The former day-seven feeding prescription is withdrawn. Use the [home-tray nutrient guidance](../procedures/establish-komatsuna-microgreens.md#establish-komatsuna-day7-nutrient-shift); [source notes](../sources/komatsuna-microgreens-research.md#nutrient-scope) distinguish research methods from tested nutrient recommendations.

## Quick Reference

| Field | Summary |
| :--- | :--- |
| **Material** | Untreated culinary *Brassica rapa* subsp. *nipposinica* var. *perviridis* seed (green types e.g. 'F1 Kuroba Pino Green' and high-anthocyanin purple komatsuna cultivars); dry-sown only. |
| **Site/Soil/pH or Substrate** | Home trays with lightweight soilless mix; nutrient and hydroponic limits are explained in the [establishment task](../procedures/establish-komatsuna-microgreens.md). |
| **Planting/Spacing/Propagules** | Zero pre-soak; even dry broadcast (`~10–15 g` per 12x20 tray, or up to `70,000 seeds/m2` in high-airflow VF chambers); shallow surface scatter on pre-moistened medium; brief 2 d dark cover. |
| **Care/Pruning/Training or Sanitation** | Follow [home-tray care](../procedures/establish-komatsuna-microgreens.md#establish-komatsuna-day7-nutrient-shift). No automatic day-seven fertilizer change; a complete komatsuna hydroponic nutrient route remains unresolved. |
| **Diagnostics/Investigate** | Record sowing date, germination, and true-leaf appearance separately. A slow-growing classification is not a diagnosis of failed germination; investigate failed emergence through the [establishment task](../procedures/establish-komatsuna-microgreens.md). |
| **Harvest & Postharvest/Preparation** | Use [cotyledon-to-first-leaf readiness](../procedures/harvest-komatsuna-microgreens.md#harvest-komatsuna-cotyledon-vs-first-leaf). The [research stage comparison](#komatsuna-microgreens-stage-pigment-flavor) used different endpoints; its dates are study observations. |
| **Safety/Toxins/Lookalikes** | Raw ready-to-eat green using untreated seed and sanitized tools; exclude substrate grit and unsprouted coats below cut height. |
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
[^kyriacou-2021]: [Kyriacou et al. (2021) — Ontogenetic Variation in the Mineral, Phytochemical and Yield Attributes of Brassicaceous Microgreens](https://www.mdpi.com/2304-8158/10/5/1032).
[^saito-goto-2023]: [Saito and Goto (2023) — Evaluation of the enhancement of photosynthetic rate in a komatsuna (Brassica rapa L. var. perviridis) canopy with upward lighting using an optical simulation in a plant factory with artificial light](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2023.1111338/full).
[^gupta-2023]: Gupta et al. (2023), *Frontiers in Genetics* 14:1053810: https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1053810/pdf
