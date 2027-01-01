---
type: Crop
title: Pearl millet
description: Food-grain crop with separately scoped Indian, Georgian and partial Zimbabwe establishment guidance.
status: draft
sources:
- id: kew-pearl
  title: Kew POWO — Pennisetum glaucum synonym record
  resource: https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:415048-1
- id: icar-pearl
  title: ICAR-AICRP on Pearl Millet — Technologies
  resource: https://www.aicpmip.res.in/technologies.html
- id: icrisat-pearl
  title: Khairwal et al. 2007 — Pearl millet crop management and seed production manual
  resource: https://oar.icrisat.org/4060/1/158_07_Pearl_Millet_Manual.pdf
- id: uga-pearl
  title: UGA Extension B1216 — Pearl Millet for Grain, reviewed April 9, 2024
  resource: https://fieldreport.caes.uga.edu/publications/B1216/pearl-millet-for-grain/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Kew treats Pennisetum glaucum as a synonym of Cenchrus americanus.
    applicability:
      conditions: Botanical name mapping.
    evidence:
    - source_id: kew-pearl
      relation: supports
      locator: Taxon heading and synonym statement
  - id: grain-material
    kind: recommendation
    statement: 'Choose a grain-producing cultivar: UGA warns that many forage hybrids do not produce grain.'
    applicability:
      conditions: Grain-purpose pearl millet; UGA southeastern US guidance.
    evidence:
    - source_id: uga-pearl
      relation: supports
      locator: Recommended Cultural Practices — Varieties
---

# Pearl millet

<a id="identity"></a>
Kew treats Pennisetum glaucum as a synonym of Cenchrus americanus.[^kew-pearl]

<a id="grain-material"></a>
Choose a grain-producing cultivar: UGA warns that many forage hybrids do not produce grain.[^uga-pearl]

The older production references use Pennisetum glaucum for pearl millet.[^icrisat-pearl] This hub covers mature grain, not fodder cutting, seed multiplication, microgreens or other millet species. Retain the labeled cultivar, seed lot, intended food use and local season. A generic bag marked “millet” does not resolve this profile's identity.

## Quick reference

| Decision | Supported owner / remaining input |
| --- | --- |
| Start and season | [Regional material and sowing decisions](../procedures/plant-pearl-millet.md); obtain local cultivar recommendation |
| Depth | [ICAR 2.5–3 cm](../procedures/plant-pearl-millet.md#depth); Georgia uses a different depth |
| Layout | [45 cm rows, 10–15 cm plants for ICAR zones A/B above 450 mm rainfall](../procedures/plant-pearl-millet.md#layout); not arid-zone geometry |
| Zimbabwe establishment | [Dube station method](../procedures/plant-pearl-millet.md#zimbabwe-layout) lacks covering depth; separate [LFSP conventional-row method](../procedures/plant-pearl-millet.md#lfsp-rows) includes [2–3 cm soil cover](../procedures/plant-pearl-millet.md#lfsp-cover). Keep layouts separate. |
| Nutrients | [Soil/product plan and ICAR nitrogen timing](../procedures/care-for-pearl-millet.md#nitrogen-timing) |
| Weeds / dry spells | [Indian care](../procedures/care-for-pearl-millet.md) or [Zimbabwe soil, moisture and weed checks](../procedures/care-for-pearl-millet.md#zimbabwe-soil). |
| Harvest | [Maturity and mechanical handling](../procedures/harvest-pearl-millet.md), or [Zimbabwe hand threshing and winnowing](../procedures/harvest-pearl-millet.md#zimbabwe-maturity). Threshing readiness does not verify storage moisture. |
| Storage | [PM-650 portion measurement](../procedures/measure-pearl-millet-pm650.md); [lot sampling, calibrated reference and storage gaps](../procedures/harvest-pearl-millet.md#storage-boundary) |
| Kitchen | [Rice-style boiling of dehulled food-grade grain](../procedures/cook-pearl-millet-grain.md); food-lot acceptance and dehulling remain separate gaps |
| Time / yield | No cultivar-specific global maturity interval or yield promise established here. |

## Named material

[PMV-3](../cultivars/pearl-millet-pmv3.md) is a documented Zimbabwe catalog option with differing maturity estimates; seed-lot suitability and availability require confirmation.

## Coverage

[Plant](../procedures/plant-pearl-millet.md) → [care and investigate](../procedures/care-for-pearl-millet.md) → [harvest](../procedures/harvest-pearl-millet.md). [Sources and regional limits](../sources/pearl-millet-research.md).

The field route combines identified Indian recommendations with an explicitly labeled small-plot setup adaptation. Full storage, kitchen processing, local performance of named African cultivars, short northern seasons, containers and controlled-water systems remain incomplete. In particular, no hydroponic, aquaponic or aeroponic grain-production recipe is implied by soil guidance.


[^kew-pearl]: [Kew POWO — Pennisetum glaucum synonym record](https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:415048-1).
[^icar-pearl]: [ICAR-AICRP on Pearl Millet — Technologies](https://www.aicpmip.res.in/technologies.html).
[^icrisat-pearl]: [Khairwal et al. 2007 — Pearl millet crop management and seed production manual](https://oar.icrisat.org/4060/1/158_07_Pearl_Millet_Manual.pdf).
[^uga-pearl]: [UGA Extension B1216 — Pearl Millet for Grain, reviewed April 9, 2024](https://fieldreport.caes.uga.edu/publications/B1216/pearl-millet-for-grain/).
