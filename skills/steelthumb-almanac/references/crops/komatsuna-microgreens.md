---
type: Crop
title: 'Komatsuna microgreens: home trays and research scope'
status: draft
sources:
- id: takii-komatsuna
  title: Komatsuna Cultivation Manual (Takii Seed)
  resource: https://www.takii.co.jp/tsk/manual/komatsuna.html
- id: ifas-gs-micro
  title: Microgreens (University of Florida IFAS Gardening Solutions)
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
- id: kyriacou-2021
  title: Kyriacou et al. (2021) — Ontogenetic Variation in the Mineral, Phytochemical and Yield Attributes
    of Brassicaceous Microgreens
  resource: https://www.mdpi.com/2304-8158/10/5/1032
- id: kew-perviridis
  title: Kew Plants of the World Online — Brassica rapa var. perviridis L.H.Bailey
  resource: https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:60452357-2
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
  - id: komatsuna-study-yield
    kind: descriptive
    statement: Study fresh yields were 2.34 ± 0.05 at S1 and 2.95 ± 0.09 kg FW/m² at S2 (mean ± SE, n
      = 3).
    applicability:
      conditions: Red-pigmented CN Seeds komatsuna, controlled peat-tray experiment in Nicosia; S1/S2
        as defined in the linked stage claim. Not home-tray predictions.
    evidence:
    - source_id: kyriacou-2021
      relation: supports
      locator: p. 6, Table 1, Komatsuna × S1/S2 rows; §§2.1–2.2 for conditions/stages
  - id: komatsuna-name-treatment
    kind: descriptive
    statement: Kew treats Brassica rapa var. perviridis L.H.Bailey as a synonym of Brassica rapa.
    applicability:
      conditions: POWO taxonomic treatment inspected December 31, 2026; does not identify a seed lot or
        make all Brassica rapa crop forms interchangeable.
    evidence:
    - source_id: kew-perviridis
      relation: supports
      locator: Taxon heading and synonym status
---
Komatsuna is treated here as a named leafy crop within *Brassica rapa*; the inspected microgreen experiment uses *B. rapa* var. *perviridis*.[^kyriacou-2021]

<a id="komatsuna-name-treatment"></a>Kew treats Brassica rapa var. perviridis L.H.Bailey as a synonym of Brassica rapa.[^kew-perviridis] Preserve the crop name and cultivar/seed-lot identity when applying guidance; species-level synonymy does not establish equivalent cultivation or food use across every crop form.

<a id="komatsuna-microgreens-taxonomy-stage"></a>This profile concerns komatsuna grown for microgreen harvest rather than mature [field greens](komatsuna.md).[^ifas-gs-micro] Use the [tray system](../systems/indoor-microgreen-trays.md) and [handling guidance](../guides/microgreen-water-and-handling.md).

<a id="komatsuna-microgreens-germ-speed-conflict"></a>Takii reports germination timing, while UF/IFAS lists komatsuna among slow-growing microgreens; these are different endpoints, not conflicting harvest measurements.[^takii-komatsuna][^ifas-gs-micro] Takii’s 2–3 days at 20–25 °C describes germination. The current UF/IFAS list supplies no numerical range for its slow-growing category. Neither establishes a matched cool-bench versus warm-chamber comparison. For planting see [establishment](../procedures/establish-komatsuna-microgreens.md).

<a id="komatsuna-microgreens-unsoaked-uniform-canopy"></a>Use the [home-tray establishment task](../procedures/establish-komatsuna-microgreens.md) for sowing, cover removal and early care. General extension guidance is separated there from research-chamber settings.

<a id="komatsuna-microgreens-stage-pigment-flavor"></a>Kyriacou et al. defined S1 as first true leaf appearance and S2 as second true leaf appearance, reached at 7 and 12 days after sowing in their chamber experiment.[^kyriacou-2021] These observations apply to red-pigmented material in controlled peat-tray culture. Use the [harvest task](../procedures/harvest-komatsuna-microgreens.md) for the general readiness cue; this study does not establish a universal harvest date or sensory benefit. <a id="komatsuna-microgreens-hydroponic-feed-shift"></a>The former day-seven feeding prescription is withdrawn. Use the [home-tray nutrient guidance](../procedures/establish-komatsuna-microgreens.md#establish-komatsuna-day7-nutrient-shift); [source notes](../sources/komatsuna-microgreens-research.md#nutrient-scope) distinguish research methods from tested nutrient recommendations.

## Research yield, not a production guarantee

<a id="komatsuna-study-yield"></a>
Study fresh yields were 2.34 ± 0.05 at S1 and 2.95 ± 0.09 kg FW/m² at S2 (mean ± SE, n = 3).[^kyriacou-2021] See the [study stage definition](#komatsuna-microgreens-stage-pigment-flavor) before using these values. The difference is about 26.1% of the earlier mean (editorial arithmetic), not a prediction for another cultivar, tray or nutrient plan. Standard errors describe these reported means; they are not a likely yield range for home growers. No area-to-tray forecast or preferred harvest date is inferred.

## Quick Reference

| Field | Summary |
| :--- | :--- |
| **Material** | Komatsuna seed identified for microgreen use; follow the [untreated-seed check](../procedures/establish-komatsuna-microgreens.md#seed-hygiene). Keep seed-lot and cultivar records; the research genotype is not a recommendation for every seed product. |
| **Site/Soil/pH or Substrate** | Home trays with lightweight soilless mix; nutrient and hydroponic limits are explained in the [establishment task](../procedures/establish-komatsuna-microgreens.md). |
| **Planting/Spacing/Propagules** | See the [tray-specific sowing benchmark](../procedures/establish-komatsuna-microgreens.md#establish-komatsuna-unsoaked-broadcast); research density is not a home-tray prescription. |
| **Care/Pruning/Training or Sanitation** | Follow [home-tray care](../procedures/establish-komatsuna-microgreens.md#establish-komatsuna-day7-nutrient-shift). No automatic day-seven fertilizer change; a complete komatsuna hydroponic nutrient route remains unresolved. |
| **Diagnostics/Investigate** | Record sowing date, germination, and true-leaf appearance separately. A slow-growing classification is not a diagnosis of failed germination; use the [seedling-failure checks](../guides/microgreen-seedling-failure.md) alongside the [establishment task](../procedures/establish-komatsuna-microgreens.md). |
| **Harvest & Postharvest/Preparation** | Use [cotyledon-to-first-leaf readiness](../procedures/harvest-komatsuna-microgreens.md#harvest-komatsuna-cotyledon-vs-first-leaf). The [research stage comparison](#komatsuna-microgreens-stage-pigment-flavor) used different endpoints; its dates are study observations. |
| **Safety/Toxins/Lookalikes** | Use the [harvest and handling task](../procedures/harvest-komatsuna-microgreens.md). A crop name or clean appearance does not verify a particular tray’s condition. |
| **Sources/Gaps** | [Inspected sources and limits](../sources/komatsuna-microgreens-research.md). Home procedures combine general extension guidance; cultivar optimization, disease diagnosis, storage duration and complete hydroponic routes remain unresolved. |

[^takii-komatsuna]: Takii Seed, *Komatsuna Cultivation Manual*: https://www.takii.co.jp/tsk/manual/komatsuna.html
[^ifas-gs-micro]: UF/IFAS Gardening Solutions, *Microgreens*: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
[^kyriacou-2021]: [Kyriacou et al. (2021) — Ontogenetic Variation in the Mineral, Phytochemical and Yield Attributes of Brassicaceous Microgreens](https://www.mdpi.com/2304-8158/10/5/1032).

[^kew-perviridis]: [Kew Plants of the World Online — Brassica rapa var. perviridis](https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:60452357-2), inspected December 31, 2026.
