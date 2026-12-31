---
type: Procedure
title: 'Harvest and handle komatsuna microgreens: crisp cotyledon cut and food-safety care'
status: draft
sources:
- id: ifas-gs-micro
  title: Microgreens (University of Florida IFAS Gardening Solutions)
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
- id: sdsu-microgreens
  title: SDSU — Growing Microgreens at Home (updated October 17, 2022)
  resource: https://extension.sdstate.edu/growing-microgreens-home
- id: purdue-foodlink
  title: Purdue FoodLink — Microgreens
  resource: https://extension.purdue.edu/foodlink/food.php?food=microgreens
- id: fda-produce-safety
  title: FSMA Final Rule on Produce Safety (US FDA)
  resource: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/komatsuna-microgreens.md
  claims:
  - id: harvest-komatsuna-cotyledon-vs-first-leaf
    kind: recommendation
    statement: Harvest at the cotyledon stage or as the first true leaves emerge, cutting above the growing
      medium.
    applicability:
      conditions: General UF/IFAS microgreen guidance applied to komatsuna; inspect stage rather than
        assuming a fixed harvest day.
    evidence:
    - source_id: ifas-gs-micro
      relation: supports
      locator: Opening definition and Growing, harvest paragraph
  - id: harvest-komatsuna-clean-dry-cut
    kind: recommendation
    statement: Wash hands before harvesting and use clean scissors or a knife to cut above the growing
      medium.
    applicability:
      conditions: General SDSU home-microgreen guidance applied to komatsuna; not a commercial sanitation
        plan.
    evidence:
    - source_id: sdsu-microgreens
      relation: supports
      locator: Keeping it Safe; Harvest and Storage
  - id: harvest-komatsuna-fsma-classification
    kind: descriptive
    statement: The US Produce Safety Rule has exclusions and qualified exemptions; crop cutting height
      alone does not establish farm coverage.
    applicability:
      conditions: US federal coverage orientation, inspected December 31, 2026; no determination for an
        individual farm or other jurisdiction.
    evidence:
    - source_id: fda-produce-safety
      relation: supports
      locator: Exemptions; personal/on-farm consumption and qualified exemptions
  - id: home-refrigeration
    kind: recommendation
    statement: For home storage, lightly wrap unwashed microgreens in a damp paper towel and refrigerate
      in a plastic bag.
    applicability:
      conditions: Purdue general home-microgreen storage guidance applied to komatsuna; no crop-specific
        holding-duration guarantee.
    evidence:
    - source_id: purdue-foodlink
      relation: supports
      locator: Storage, Short-Term Storage
---

# Harvest and handle komatsuna microgreens

Use this task after [home-tray establishment](establish-komatsuna-microgreens.md) for [komatsuna microgreens](../crops/komatsuna-microgreens.md). Have clean cutting tools and a suitable food container ready. Check the [water and handling guide](../guides/microgreen-water-and-handling.md), including its suspect-crop response, before harvesting.

<a id="harvest-komatsuna-cotyledon-vs-first-leaf"></a>
1. **Check readiness**: Harvest at the cotyledon stage or as the first true leaves emerge, cutting above the growing medium.[^ifas-gs-micro] The [research stage comparison](../crops/komatsuna-microgreens.md#komatsuna-microgreens-stage-pigment-flavor) uses different endpoints; do not treat study dates as a fixed home schedule.

<a id="harvest-komatsuna-clean-dry-cut"></a>
2. **Make a clean cut**: Wash hands before harvesting and use clean scissors or a knife to cut above the growing medium.[^sdsu-microgreens] The earlier instruction to withhold final irrigation is not established by the inspected guidance and is not part of this route.

<a id="home-refrigeration"></a>
3. **Choose immediate use or home storage**: For storage, Purdue advises lightly wrapping unwashed microgreens in a damp paper towel and refrigerating in a plastic bag.[^purdue-foodlink] For eating, follow the maintained [consumer-rinsing instruction](../guides/microgreen-water-and-handling.md#consumer-washing) and [raw-meat separation](../guides/microgreen-water-and-handling.md#raw-meat-separation). This is home handling, not a commercial wash-line or pack-out design.

## Follow-up and limits

Editorial record: note harvest date, leaf stage, packaging and refrigeration history. Do not treat appearance or a consumer rinse as proof that suspect material is safe. Use the [suspect-crop response](../guides/microgreen-water-and-handling.md#mold-disposition) when appropriate. A komatsuna-specific holding duration, sanitizer regimen and commercial cold-chain specification remain unresolved. Seek applicable storage evidence and product-label instructions rather than extending general advice into a guarantee.

<a id="harvest-komatsuna-fsma-classification"></a>
## Commercial coverage is a separate decision

The US Produce Safety Rule has exclusions and qualified exemptions; cutting height alone does not establish farm coverage. FDA lists personal/on-farm consumption among exclusions and describes farm-dependent conditions.[^fda-produce-safety] Consult its current coverage resources for the operation before assigning obligations. This page does not determine Subpart M status, commercial compliance, or requirements outside the United States.

[Source review and remaining gaps](../sources/komatsuna-microgreens-research.md#harvest-review).

[^ifas-gs-micro]: [UF/IFAS — Microgreens, opening definition and Growing](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/).
[^sdsu-microgreens]: [SDSU — Growing Microgreens at Home, Keeping it Safe and Harvest and Storage](https://extension.sdstate.edu/growing-microgreens-home).
[^purdue-foodlink]: [Purdue FoodLink — Microgreens, Short-Term Storage](https://extension.purdue.edu/foodlink/food.php?food=microgreens).
[^fda-produce-safety]: [FDA — Produce Safety Rule, Exemptions and coverage resources](https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety).
