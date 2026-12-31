---
type: Crop
title: 'Mizuna microgreens: home trays and cultivar evidence'
status: draft
sources:
- id: grin-nipposinica
  title: 'USDA GRIN-Global Taxonomy: Brassica rapa L. subsp. nipposinica (L. H. Bailey) Hanelt (Mizuna
    Group)'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=319651
- id: johnny-mizuna-2883
  title: Mizuna Organic Microgreen Seed (Johnny's Selected Seeds 2883MG)
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-organic-microgreen-seed-2883MG.html
- id: johnny-mizuna-4546
  title: Mizuna Microgreen Seed (Johnny's Selected Seeds 4546M)
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-microgreen-seed-4546M.html
- id: johnny-mizuna-5343
  title: Mizuna, Red Microgreen Seed (Johnny's Selected Seeds 5343M)
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-red-microgreen-seed-5343M.html
- id: kyriacou-2021
  title: Ontogenetic Variation in the Mineral, Phytochemical and Yield Attributes of Brassicaceous Microgreens
    (Kyriacou et al., 2021)
  resource: https://www.mdpi.com/2304-8158/10/5/1032
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: mizuna-microgreens-taxonomy-stage
    kind: descriptive
    statement: GRIN lists Brassica rapa subsp. nipposinica with the alternative designation Brassica rapa
      Mizuna Group.
    applicability:
      conditions: GRIN taxon record 319651, inspected December 31, 2026; source-specific name treatment,
        not a claim of uniform cultivar traits.
    evidence:
    - source_id: grin-nipposinica
      relation: supports
      locator: 'Taxon heading and Comment: or Brassica rapa Mizuna Group'
  - id: mizuna-microgreens-fast-vs-true-leaf-harvest
    kind: descriptive
    statement: In the controlled-chamber study, mizuna 'Greens' reached the first true-leaf stage at 7
      days after sowing and the second at 12 days; fresh yields were 1.56 ± 0.08 and 2.81 ± 0.06 kg/m²,
      respectively (mean ± standard error, n = 3).
    applicability:
      conditions: Kyriacou et al. 2021, Condor Seed Production 'Greens', peat trays in Nicosia, Cyprus;
        stage-specific study results, not a home yield forecast or cotyledon comparison.
    evidence:
    - source_id: kyriacou-2021
      relation: supports
      locator: Sections 2.1–2.2 and Table 1, Mizuna × S1 and Mizuna × S2 rows; table caption defines uncertainty
  - id: supplier-seed-counts
    kind: descriptive
    statement: Johnny's lists average seed counts of 236,800/lb for product 2883MG, 271,200/lb for 4546M
      and 300,000/lb for red mizuna 5343M.
    applicability:
      conditions: Supplier product specifications inspected December 31, 2026; product identifiers are
        not cultivar names, and averages are not lot-specific guarantees.
    evidence:
    - source_id: johnny-mizuna-2883
      relation: supports
      locator: Product ID and Specs, average seeds/lb
    - source_id: johnny-mizuna-4546
      relation: supports
      locator: Product ID and Specs, average seeds/lb
    - source_id: johnny-mizuna-5343
      relation: supports
      locator: Product ID and Specs, average seeds/lb
---
<a id="mizuna-microgreens-taxonomy-stage"></a>GRIN lists *Brassica rapa* subsp. *nipposinica* with the alternative designation *Brassica rapa* Mizuna Group.[^grin-nipposinica] This profile covers mizuna grown for microgreens; use the separate [mizuna profile](mizuna.md) for the mature crop. Follow the linked home establishment and harvest tasks rather than a universal days-to-harvest schedule.

<a id="supplier-seed-counts"></a>Johnny's catalog averages are **236,800 seeds/lb** for organic product **2883MG**, **271,200 seeds/lb** for **4546M**, and **300,000 seeds/lb** for red mizuna **5343M**.[^johnny-mizuna-2883][^johnny-mizuna-4546][^johnny-mizuna-5343] These are product identifiers and dated supplier specifications, not cultivar names or seed-lot guarantees. Record the actual packet name and lot before comparing sowings. The supplier describes the green products as mild and the red product as very spicy; these descriptions do not establish how flavor changes with harvest age.

<a id="mizuna-microgreens-no-soak-germ"></a><a id="mizuna-microgreens-short-blackout-airflow"></a>For a home tray, follow the [sowing and early-care procedure](../procedures/establish-mizuna-microgreens.md). It specifies tray dimensions, a general sowing benchmark, emergence-based uncovering and a home light schedule. Dry sowing is a selected route, not a claim that soaking necessarily causes mucilaginous clumping. Chamber seed densities and continuous-light treatments are not substituted for this home guidance.

<a id="mizuna-microgreens-fast-vs-true-leaf-harvest"></a>Kyriacou et al. studied ‘Greens’ mizuna in peat trays in a Nicosia growth chamber. First true leaves appeared at 7 days after sowing (S1), and second true leaves at 12 days (S2). Fresh yield was **1.56 ± 0.08** and **2.81 ± 0.06 kg/m²**, respectively (mean ± standard error, n = 3).[^kyriacou-2021] This is a first-to-second-true-leaf comparison, not evidence for an early cotyledon optimum or a home yield guarantee. Use the [home harvest task](../procedures/harvest-mizuna-microgreens.md) for readiness and handling. Nutrient-method reproduction retains the [documented citation discrepancy](../sources/komatsuna-microgreens-research.md#nutrient-scope).

<a id="mizuna-microgreens-photoperiod-and-nitrate"></a>The [substrate task](../procedures/establish-mizuna-microgreens.md#establish-mizuna-substrate-nitrate-cap) gives home-tray guidance. The [nitrate evidence note](../sources/mizuna-microgreens-research.md#nitrate-scope) explains why a compost percentage is not a food-safety or legal-compliance guarantee. Continuous-light and composition comparisons require separate review before being used as growing targets.

## Quick Reference

| Field | Summary |
| :--- | :--- |
| **Material** | Untreated seed intended for microgreen use; [supplier product distinctions](#supplier-seed-counts) and [seed-hygiene guidance](../procedures/establish-mizuna-microgreens.md#seed-hygiene). Record cultivar or product and lot. |
| **Site/Soil/pH or Substrate** | Lightweight soilless mix; [home conditions and substrate guidance](../procedures/establish-mizuna-microgreens.md). Inert-system nutrition remains unresolved. |
| **Planting/Spacing/Propagules** | General home benchmark: 10–15 g per **10 × 20-inch** flat in 1–1½ inches of moist mix; [scope and sowing steps](../procedures/establish-mizuna-microgreens.md#establish-mizuna-dry-density). |
| **Care/Pruning/Training or Sanitation** | [Uncover after leaf emergence](../procedures/establish-mizuna-microgreens.md#establish-mizuna-short-blackout-airflow); [16-hour home light schedule](../procedures/establish-mizuna-microgreens.md#establish-mizuna-light-schedule), gentle airflow and moist, unsaturated mix. |
| **Diagnostics/Investigate** | Inspect stem and root condition, moisture and drainage using the [seedling-failure guide](../guides/microgreen-seedling-failure.md). A mist response or smell alone does not establish that a tray is safe to eat. |
| **Harvest & Postharvest/Preparation** | Use [leaf-stage readiness, clean cutting and home refrigeration](../procedures/harvest-mizuna-microgreens.md); study yields above are not tray forecasts. No mizuna-specific holding duration established here. |
| **Safety/Toxins/Lookalikes** | Raw ready-to-eat produce hygiene (sanitized blades/trays; distinct from mature [mizuna](../crops/mizuna.md)); no universal compost cap or mizuna nitrate pass/fail threshold is established by the [reviewed evidence](../sources/mizuna-microgreens-research.md#nitrate-scope). |
| **Sources/Gaps** | [Inspected sources and unresolved questions](../sources/mizuna-microgreens-research.md). Cultivar-specific storage, sensory response and complete controlled-system recipes remain open. |

[^grin-nipposinica]: USDA GRIN-Global Taxonomy, *Brassica rapa* L. subsp. *nipposinica* (L. H. Bailey) Hanelt: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=319651
[^johnny-mizuna-2883]: Johnny's Selected Seeds, *Mizuna Organic Microgreen Seed (2883MG)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-organic-microgreen-seed-2883MG.html
[^johnny-mizuna-4546]: Johnny's Selected Seeds, *Mizuna Microgreen Seed (4546M)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-microgreen-seed-4546M.html
[^johnny-mizuna-5343]: Johnny's Selected Seeds, *Mizuna, Red Microgreen Seed (5343M)*: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/mizuna-red-microgreen-seed-5343M.html
[^kyriacou-2021]: Kyriacou et al. (2021), *Foods* 10(5):1032 (PMC8151805): https://www.mdpi.com/2304-8158/10/5/1032
