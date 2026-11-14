---
type: Guide
title: 'Dry common beans: kidney-bean cooking boundary'
description: Distinguish raw dry seed from cooked food and retain FDA preparation requirements.
status: draft
sources:
- id: fda-toxins
  title: FDA — Natural Toxins in Food
  resource: https://www.fda.gov/food/chemical-contaminants-pesticides/natural-toxins-food
- id: fda-book
  title: FDA (2012) — Bad Bug Book, second edition, Phytohaemagglutinin chapter
  resource: https://www.fda.gov/files/food/published/Bad-Bug-Book-2nd-Edition-(PDF).pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: lectin
    kind: descriptive
    statement: Raw or undercooked beans can contain harmful phytohaemagglutinin; properly cooked kidney
      beans have low levels.
    applicability:
      conditions: FDA consumer guidance for raw dried kidney beans; not a complete recipe for every pulse
        or appliance.
    evidence:
    - source_id: fda-toxins
      relation: supports
      locator: Vegetables, Fruits, Plants and other Foods That Can Contain Toxins, Beans
  - id: soak
    kind: recommendation
    statement: For kidney beans, soak in water for at least five hours.
    applicability:
      conditions: FDA consumer guidance for raw dried kidney beans; not a complete recipe for every pulse
        or appliance.
    evidence:
    - source_id: fda-toxins
      relation: supports
      locator: Beans, soaking and boiling sentence
    quantity:
      property: minimum_soak_duration
      unit: h
      value: 5
      basis: Before cooking raw dried kidney beans; not seed germination.
  - id: boil
    kind: recommendation
    statement: Discard soaking water and boil the beans in fresh water for at least 30 minutes.
    applicability:
      conditions: FDA consumer guidance for raw dried kidney beans; not a complete recipe for every pulse
        or appliance.
    evidence:
    - source_id: fda-toxins
      relation: supports
      locator: Beans, soaking and boiling sentence
    quantity:
      property: minimum_boiling_duration
      unit: min
      value: 30
      basis: Boiling stage after soaking; not total time including heat-up.
  - id: slow-cooker
    kind: recommendation
    statement: Do not use a low-temperature slow cooker to cook raw kidney beans or dishes containing
      them.
    applicability:
      conditions: FDA consumer guidance for raw dried kidney beans; not a complete recipe for every pulse
        or appliance.
    evidence:
    - source_id: fda-book
      relation: supports
      locator: Phytohaemagglutinin, For Consumers snapshot and §4 Sources, PDF pp.250–251
---

# Dry common beans: kidney-bean cooking boundary

Dry seed harvest and cooking are separate tasks. This page records the inspected kidney-bean hazard-control sequence; it is not a universal pulse recipe, high-altitude process, pressure-cooker program or preservation method. Confirm bean identity and retain an applicable complete cooking recipe.

<a id="lectin"></a>
Raw or undercooked beans can contain harmful phytohaemagglutinin; properly cooked kidney beans have low levels.[^fda-toxins]

<a id="soak"></a>
For kidney beans, soak in water for at least five hours.[^fda-toxins]

<a id="boil"></a>
Discard soaking water and boil the beans in fresh water for at least 30 minutes.[^fda-toxins]

<a id="slow-cooker"></a>
Do not use a low-temperature slow cooker to cook raw kidney beans or dishes containing them.[^fda-book]

Editorial sequence: use a water-soaking vessel, fresh cooking water, a pot that can sustain boiling and a timer. Track the soaking and boiling stages separately; starting a timer while the pot is still heating does not follow the stated boiling duration. The FDA web summary does not specify a water-to-bean ratio, soak temperature, high-altitude adjustment or final tenderness time. Obtain those details from an applicable food-safety recipe before presenting this as a complete meal-preparation protocol.

Do not infer that tenderness, tasting or drying alone establishes the required treatment. If the process record is incomplete, seek applicable food-safety guidance before serving; no rescue rule for an interrupted or merely warmed batch is established here. Instructions for cooked-food cooling, storage, canning and other bean species need separate evidence. [Raw-seed harvest](../procedures/harvest-and-shell-dry-common-bean.md) · [Crop hub](../crops/dry-common-bean.md).


[^fda-toxins]: [FDA — Natural Toxins in Food](https://www.fda.gov/food/chemical-contaminants-pesticides/natural-toxins-food).
[^fda-book]: [FDA (2012) — Bad Bug Book, second edition, Phytohaemagglutinin chapter](https://www.fda.gov/files/food/published/Bad-Bug-Book-2nd-Edition-(PDF).pdf).
