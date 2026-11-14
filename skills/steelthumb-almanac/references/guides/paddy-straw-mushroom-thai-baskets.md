---
type: Guide
title: 'Thai straw-mushroom baskets: incubation and ventilation'
description: Distinct Pathum Thani and Rayong basket guidance with transition and recipe gaps retained.
status: draft
sources:
- id: pathum-basket2025
  title: Pathum Thani Provincial Agricultural Office — การเพาะเห็ดฟางในตะกร้า, DOAE, April 2025
  resource: https://esc.doae.go.th/การเพาะเห็ดฟางในตะกร้า-3/
- id: rayong-baskets
  title: Rayong Agricultural Occupation Promotion and Development Center — เทคนิคการเพาะเห็ดฟางในตะกร้า;
    date unspecified, hosted March 2024
  resource: https://esc.doae.go.th/wp-content/uploads/2024/03/เทคนิคการเพาะเห็ดฟางในตะกร้า.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: basket
    kind: recommendation
    statement: The Pathum Thani method uses a plastic basket with 1-inch mesh openings, rice straw, straw-mushroom
      spawn, glutinous rice flour and a supplemental feed.
    applicability:
      conditions: Thai extension straw-mushroom basket method; source common name เห็ดฟาง, labeled cultivated
        spawn, not wild identification.
    evidence:
    - source_id: pathum-basket2025
      relation: supports
      locator: วัสดุอุปกรณ์
    quantity:
      property: basket_mesh_opening
      unit: in
      value: 1
      basis: Basket opening, not spawn spacing or basket diameter.
  - id: incubate
    kind: recommendation
    statement: 'Pathum Thani gives 37–40 °C for the initial basket incubation: days 1–4 in summer or rainy
      season, and days 1–7 in winter.'
    applicability:
      conditions: Thai extension straw-mushroom basket method; source common name เห็ดฟาง, labeled cultivated
        spawn, not wild identification.
    evidence:
    - source_id: pathum-basket2025
      relation: supports
      locator: การดูแลรักษา
    quantity:
      property: basket_incubation_temperature
      unit: degC
      min: 37
      max: 40
      basis: Source temperature range; measurement position not specified.
  - id: fruit
    kind: recommendation
    statement: Its fruiting-induction instructions give 28–32 °C on days 5–8 after establishment.
    applicability:
      conditions: Thai extension straw-mushroom basket method; source common name เห็ดฟาง, labeled cultivated
        spawn, not wild identification.
    evidence:
    - source_id: pathum-basket2025
      relation: supports
      locator: การบังคับเส้นใย
    quantity:
      property: basket_fruiting_induction_temperature
      unit: degC
      min: 28
      max: 32
      basis: Source calendar overlaps its winter incubation branch; unresolved, not universal transition
        timing.
  - id: vent
    kind: recommendation
    statement: During induction, open the plastic cover morning and evening for 15 minutes each time.
    applicability:
      conditions: Thai extension straw-mushroom basket method; source common name เห็ดฟาง, labeled cultivated
        spawn, not wild identification.
    evidence:
    - source_id: pathum-basket2025
      relation: supports
      locator: การบังคับเส้นใย
    quantity:
      property: ventilation_opening_duration
      unit: min
      value: 15
      basis: Each opening in this basket-cover method, not a measured air-change rate.
  - id: rayong-inspect
    kind: recommendation
    statement: Rayong instructs growers to incubate shaded, closed bags, then open them to inspect for
      fluffy white mycelium where spawn was placed.
    applicability:
      conditions: Rayong Thai straw-mushroom basket method; transition from colonization to fruiting,
        not treatment for an arbitrary stalled or contaminated crop.
    evidence:
    - source_id: rayong-baskets
      relation: supports
      locator: PDF p. 4, การบ่มเส้นใย paragraph
  - id: rayong-transition
    kind: recommendation
    statement: Its transition step sprays clean water onto the mycelium to break it apart, then loosens
      the black bag mouth for airflow and lower surrounding temperature and humidity.
    applicability:
      conditions: Rayong Thai straw-mushroom basket method; transition from colonization to fruiting,
        not treatment for an arbitrary stalled or contaminated crop.
    evidence:
    - source_id: rayong-baskets
      relation: supports
      locator: PDF p. 4, การตัดเส้นใย paragraph
  - id: rayong-vent
    kind: recommendation
    statement: After that transition, Rayong allows opening the bag for five minutes once or twice daily,
      with watering to increase moisture.
    applicability:
      conditions: Rayong Thai straw-mushroom basket method; transition from colonization to fruiting,
        not treatment for an arbitrary stalled or contaminated crop.
    evidence:
    - source_id: rayong-baskets
      relation: supports
      locator: PDF p. 4, paragraph beginning หลังตัดเส้นใย
    quantity:
      property: bag_opening_duration
      unit: min
      value: 5
      basis: Rayong post-transition basket method; frequency retained in statement, not air changes per
        hour.
---

# Thai straw-mushroom baskets: incubation and ventilation

This guide adds Thai-language extension context to [paddy straw mushroom](../crops/paddy-straw-mushroom.md). It applies to the named basket arrangement; it does not repair missing controls in an Indian bed by substitution.

<a id="basket"></a>
The Pathum Thani method uses a plastic basket with 1-inch mesh openings, rice straw, straw-mushroom spawn, glutinous rice flour and a supplemental feed.[^pathum-basket2025]

The article does not quantify the flour or supplemental feed or identify the feed formulation. Basket outer dimensions and total substrate/spawn loading remain inputs. Use a complete matching local recipe before filling a basket. Perform the [spawn-quality checks](../procedures/inspect-paddy-straw-mushroom-spawn.md) and retain species/strain and batch labels.

## Stage-specific cover management

<a id="incubate"></a>
Pathum Thani gives 37–40 °C for the initial basket incubation: days 1–4 in summer or rainy season, and days 1–7 in winter.[^pathum-basket2025]

<a id="fruit"></a>
Its fruiting-induction instructions give 28–32 °C on days 5–8 after establishment.[^pathum-basket2025]

<a id="vent"></a>
During induction, open the plastic cover morning and evening for 15 minutes each time.[^pathum-basket2025]

The winter incubation interval overlaps the stated induction calendar. The page does not explain that transition; confirm the intended winter schedule with the method provider and record actual colonization before relying on calendar days. The temperature measurement position is also unspecified. These are reference values, not a complete automated controller specification.

The earlier DOAE-hosted leaflet describes a different initial opening event followed by repeated ventilation. That is not silently merged into the Pathum Thani schedule. Indian [indoor compost](paddy-straw-mushroom-indoor-planning.md) and [Odisha bed](../procedures/build-paddy-straw-mushroom-bed-odisha.md) conditions remain separate. Opening for a timed interval does not establish a portable CO₂ concentration or air-exchange rate across differently sized enclosures.

## Rayong transition branch

The Rayong Agricultural Occupation Promotion and Development Center describes a separate black-bag basket method. Do not insert the following into Pathum Thani's schedule as though the two documents report one trial.

<a id="rayong-inspect"></a>
Rayong instructs growers to incubate shaded, closed bags, then open them to inspect for fluffy white mycelium where spawn was placed.[^rayong-baskets]

<a id="rayong-transition"></a>
Its transition step sprays clean water onto the mycelium to break it apart, then loosens the black bag mouth for airflow and lower surrounding temperature and humidity.[^rayong-baskets]

<a id="rayong-vent"></a>
After that transition, Rayong allows opening the bag for five minutes once or twice daily, with watering to increase moisture.[^rayong-baskets]

The Thai term for the transition is “ตัดเส้นใย”: the described action uses a water spray, not a blade. This action occurs at the colonized-mycelium stage; it is not a recommendation to spray developing pinheads, and it does not refute the Indian indoor method's warning about wetting primordia. Exact spray pressure, volume and an operational completion criterion remain unspecified.

Rayong's prose says incubate for four to seven days, while the transition heading labels days four to five. Retain that internal timing ambiguity and inspect development; do not claim a reconciled winter calendar. Its five-minute opening differs from Pathum Thani's fifteen-minute interval, and neither establishes enclosure air-exchange performance. Basket loading, bag geometry and local conditions must remain attached to the method.

The leaflet also uses a molasses soak and manure supplementation in its preparation branch. That preparation has not been adopted here: material provenance, ingredient amounts per defined spawn/bed mass and sanitation controls still need review. A fruiting-transition description alone does not supply a complete basket recipe.

## Observe and continue

Editorial record: basket geometry, substrate and spawn, starting date, season, temperature measurement point, colonization, cover-opening times, moisture condition and pin development. For stalled pins, review these records before increasing watering or temperature. This guide does not diagnose contamination or prescribe a chemical rescue.

Use the existing [harvest task](../procedures/harvest-paddy-straw-mushroom.md) as an explicitly cross-source picking continuation. Complete basket loading, water control, regional strain suitability, contamination management and food handling remain open. No guaranteed yield or harvest date is adopted. [Source notes](../sources/paddy-straw-mushroom-research.md).


[^pathum-basket2025]: [Pathum Thani Provincial Agricultural Office — การเพาะเห็ดฟางในตะกร้า, DOAE, April 2025](https://esc.doae.go.th/การเพาะเห็ดฟางในตะกร้า-3/).

[^rayong-baskets]: [Rayong Agricultural Occupation Promotion and Development Center — เทคนิคการเพาะเห็ดฟางในตะกร้า; date unspecified, hosted March 2024](https://esc.doae.go.th/wp-content/uploads/2024/03/เทคนิคการเพาะเห็ดฟางในตะกร้า.pdf).
