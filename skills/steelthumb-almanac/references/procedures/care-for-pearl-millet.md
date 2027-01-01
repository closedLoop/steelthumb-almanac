---
type: Procedure
title: Care for pearl millet and investigate head abnormalities
description: Maintain the selected field route and keep suspect heads separate from food harvest.
status: draft
sources:
- id: icar-pearl
  title: ICAR-AICRP on Pearl Millet — Technologies
  resource: https://www.aicpmip.res.in/technologies.html
- id: icrisat-pearl
  title: Khairwal et al. 2007 — Pearl millet crop management and seed production manual
  resource: https://oar.icrisat.org/4060/1/158_07_Pearl_Millet_Manual.pdf
- id: dube-zimbabwe-2023
  title: Dube, Nyoni, Bhebhe, Sibanda, Maphosa and Bombom — Pearl millet production guide in Zimbabwe (2023)
  resource: https://www.researchgate.net/publication/370265041_PEARL_MILLET_PRODUCTION_GUIDE_IN_ZIMBABWE
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: nitrogen-timing
    kind: recommendation
    statement: ICAR splits nitrogen equally between basal application and 3–4 weeks after sowing, with
      adequate soil moisture.
    applicability:
      conditions: Indian field grain production; ICAR guidance, not a universal home-container or African
        recommendation.
    evidence:
    - source_id: icar-pearl
      relation: supports
      locator: Fertilization
    quantity:
      property: nitrogen_topdress_time
      unit: week
      min: 3
      max: 4
      basis: After sowing; half of applicable total nitrogen, not half of an unspecified fertilizer mass.
  - id: weed
    kind: recommendation
    statement: ICAR recommends hoeing/weeding at 15 and 30 days after sowing.
    applicability:
      conditions: Indian field grain production; ICAR guidance, not a universal home-container or African
        recommendation.
    evidence:
    - source_id: icar-pearl
      relation: supports
      locator: Weed control
    quantity:
      property: first_weeding_time
      unit: d
      value: 15
      basis: First operation after sowing; second operation at day 30 remains in statement.
  - id: water-stage
    kind: recommendation
    statement: During prolonged dry spells, ICAR prioritizes available irrigation at tillering, flowering
      and grain development.
    applicability:
      conditions: Indian field grain production; ICAR guidance, not a universal home-container or African
        recommendation.
    evidence:
    - source_id: icar-pearl
      relation: supports
      locator: Irrigation
  - id: ergot-cues
    kind: descriptive
    statement: ICRISAT describes sticky floral honeydew followed by dark, hard sclerotia as ergot signs.
    applicability:
      conditions: Pearl millet head inspection; not a definitive diagnosis from appearance alone.
    evidence:
    - source_id: icrisat-pearl
      relation: supports
      locator: Module 12, Symptoms of ergot, printed page 81 (PDF page 91)
  - id: zimbabwe-soil
    kind: recommendation
    statement: Base fertilizer application rates on soil analysis.
    applicability:
      conditions: Zimbabwe pearl millet soil-grown grain guidance; not a cultivar-specific trial or a diagnosis
        from symptoms alone.
    evidence:
    - source_id: dube-zimbabwe-2023
      relation: supports
      locator: Printed p. 7, section 5.1 Inorganic nutrient application
  - id: zimbabwe-water
    kind: descriptive
    statement: The Zimbabwe manual identifies flowering and grain formation as moisture-stress-sensitive
      stages.
    applicability:
      conditions: Zimbabwe pearl millet soil-grown grain guidance; not a cultivar-specific trial or a diagnosis
        from symptoms alone.
    evidence:
    - source_id: dube-zimbabwe-2023
      relation: supports
      locator: Printed pp. 9–10, section 7.0 Soil moisture and crop phenology
  - id: zimbabwe-weed
    kind: recommendation
    statement: The manual gives hand-weeding times of three and six weeks after sowing.
    applicability:
      conditions: Zimbabwe pearl millet soil-grown grain guidance; not a cultivar-specific trial or a diagnosis
        from symptoms alone.
    evidence:
    - source_id: dube-zimbabwe-2023
      relation: supports
      locator: Printed p. 11, section 7.2.2 Striga and general weed management
    quantity:
      property: first_manual_weeding_time
      unit: week
      value: 3
      basis: After sowing; second operation at six weeks. Separate from Indian timing.
  - id: zimbabwe-striga
    kind: descriptive
    statement: Striga-associated wilting, rolling or scorching can occur despite sufficient soil water.
    applicability:
      conditions: Zimbabwe pearl millet soil-grown grain guidance; not a cultivar-specific trial or a diagnosis
        from symptoms alone.
    evidence:
    - source_id: dube-zimbabwe-2023
      relation: supports
      locator: Printed p. 10, section 7.2.1 Striga
  relations:
  - predicate: applies_to
    target: /crops/pearl-millet.md
---

# Care for pearl millet and investigate head abnormalities

Entry: an established stand with cultivar and sowing date recorded. Obtain a local soil-test-based nutrient recommendation and translate it through the actual fertilizer analysis and plot area before application. This page supplies timing, not a universal nutrient dose or replacement for the local plan. Missing dose/product information blocks fertilizer application, not observation of the crop.

<a id="nitrogen-timing"></a>
ICAR splits nitrogen equally between basal application and 3–4 weeks after sowing, with adequate soil moisture.[^icar-pearl]

<a id="weed"></a>
ICAR recommends hoeing/weeding at 15 and 30 days after sowing.[^icar-pearl]

<a id="water-stage"></a>
During prolonged dry spells, ICAR prioritizes available irrigation at tillering, flowering and grain development.[^icar-pearl]

<a id="ergot-cues"></a>
ICRISAT describes sticky floral honeydew followed by dark, hard sclerotia as ergot signs.[^icrisat-pearl]

Editorial care sequence: mark the planned weed checks, inspect growth stage and soil moisture, and record whether water is available during a dry spell. Exact irrigation depth and frequency require soil and local weather guidance; no daily watering schedule is inferred. Confirm moisture before the planned nitrogen topdressing rather than treating calendar age as sufficient.

## Zimbabwe care branch

Use this regional branch with a documented Zimbabwe establishment route. Obtain the actual cultivar, sowing date, local soil assessment and available water/input information. The Indian schedule above remains separately attributed.

<a id="zimbabwe-soil"></a>
Base fertilizer application rates on soil analysis.[^dube-zimbabwe-2023]

<a id="zimbabwe-water"></a>
The Zimbabwe manual identifies flowering and grain formation as moisture-stress-sensitive stages.[^dube-zimbabwe-2023]

<a id="zimbabwe-weed"></a>
The manual gives hand-weeding times of three and six weeks after sowing.[^dube-zimbabwe-2023]

<a id="zimbabwe-striga"></a>
Striga-associated wilting, rolling or scorching can occur despite sufficient soil water.[^dube-zimbabwe-2023]

Editorial implementation: plan weed checks from sowing, observe actual crop development and inspect moisture when approaching reproductive growth. Do not translate a stage-sensitive response into a fixed irrigation volume; request a local soil/weather-based delivery plan. The source's calendar association is not adopted as a universal flowering date. No fertilizer application is executable here without the soil-based product and dose plan.

For wilt or scorch, check soil moisture and the affected pattern before assuming drought or adding water. If symptoms persist in adequately moist soil, seek local root/weed and plant-health assessment; these symptoms do not by themselves identify Striga. Record whether an identified parasite is present, the assessed cause and subsequent growth. The weeding schedule is general crop care, not proof that removing visible shoots repairs established parasitic damage. Local management of a confirmed infestation remains unresolved.

## Distinguish a crop concern before changing care

Poor stand: return to the [establishment checks](plant-pearl-millet.md). Head abnormality: inspect florets and grain separately; record sticky material, dark structures, ordinary grain and recent weather rather than calling all discoloration drought. Photograph affected and unaffected heads for local plant-health assessment.

Editorial hold-and-refer boundary: keep suspect heads and their grain apart from the food lot pending assessment. No salt-flotation treatment, drying operation or visual sorting recipe here establishes that a suspect batch is suitable for food or feed. Do not use the seed-production treatment chapter as food-processing advice. Record the diagnosis and recommended disposition before deciding what to do with the lot; compare subsequent heads separately.

Disease identification and local treatment choices remain incomplete. No pesticide rates are adopted from historical manuals. [Harvest](harvest-pearl-millet.md) · [Crop](../crops/pearl-millet.md).


[^icar-pearl]: [ICAR-AICRP on Pearl Millet — Technologies](https://www.aicpmip.res.in/technologies.html).
[^icrisat-pearl]: [Khairwal et al. 2007 — Pearl millet crop management and seed production manual](https://oar.icrisat.org/4060/1/158_07_Pearl_Millet_Manual.pdf).

[^dube-zimbabwe-2023]: [Dube et al. (2023) — Pearl millet production guide in Zimbabwe](https://www.researchgate.net/publication/370265041_PEARL_MILLET_PRODUCTION_GUIDE_IN_ZIMBABWE), Lupane State University; printed pp. 7, 9–11.
