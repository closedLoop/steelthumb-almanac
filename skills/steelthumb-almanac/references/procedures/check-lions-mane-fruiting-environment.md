---
type: Procedure
title: Check lion’s mane fruiting temperature, humidity and airflow
description: Measure and investigate fruiting-space conditions without treating general extension ranges
  as a strain recipe.
status: draft
sources:
- id: ncat-mushrooms2026
  title: Gabriella Soto-Velez, NCAT ATTRA — Mushroom Cultivation, IP677, April 2026
  resource: https://www.ncat.org/wp-content/uploads/2026/05/mushroom-cultivation.pdf
- id: mycelia-m9514
  title: Mycelia — M9514 Hericium erinaceus, cultivation technical sheet; undated living page
  resource: https://mycelia.be/m9514-hericium-erinaceus/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: temperature
    kind: descriptive
    statement: NCAT lists 60–68°F for lion’s mane fruiting.
    applicability:
      conditions: Indoor fruiting-stage environmental check for identified Hericium erinaceus blocks.
        NCAT general extension guidance; confirm compatibility with the actual strain and supplier. Not
        incubation, substrate preparation or kit rehydration.
    evidence:
    - source_id: ncat-mushrooms2026
      relation: supports
      locator: Page 13, Table 2, Lion’s Mane row
    quantity:
      property: fruiting_air_temperature
      min: 60
      max: 68
      unit: degF
      basis: Extension planning range for lion’s mane; no named strain or controlled comparison specified.
  - id: humidity
    kind: descriptive
    statement: NCAT gives roughly 85–95% relative humidity as general mushroom-fruiting guidance.
    applicability:
      conditions: Indoor fruiting-stage environmental check for identified Hericium erinaceus blocks.
        NCAT general extension guidance; confirm compatibility with the actual strain and supplier. Not
        incubation, substrate preparation or kit rehydration.
    evidence:
    - source_id: ncat-mushrooms2026
      relation: supports
      locator: Page 12, Humidity
    quantity:
      property: fruiting_relative_humidity
      min: 85
      max: 95
      unit: '%'
      basis: General mushroom-fruiting guidance; not a measured optimum for a particular Hericium strain.
  - id: measure
    kind: recommendation
    statement: Use a thermometer and hygrometer to monitor fruiting-space conditions.
    applicability:
      conditions: Indoor fruiting-stage environmental check for identified Hericium erinaceus blocks.
        NCAT general extension guidance; confirm compatibility with the actual strain and supplier. Not
        incubation, substrate preparation or kit rehydration.
    evidence:
    - source_id: ncat-mushrooms2026
      relation: supports
      locator: Page 12, Temperature and Troubleshooting Humidity
  - id: air
    kind: recommendation
    statement: Use gentle air movement rather than a direct fan blast.
    applicability:
      conditions: Indoor fruiting-stage environmental check for identified Hericium erinaceus blocks.
        NCAT general extension guidance; confirm compatibility with the actual strain and supplier. Not
        incubation, substrate preparation or kit rehydration.
    evidence:
    - source_id: ncat-mushrooms2026
      relation: supports
      locator: Page 13, Fresh Air
  - id: wetness
    kind: descriptive
    statement: NCAT associates persistent condensation with excessive humidity or insufficient airflow.
    applicability:
      conditions: Indoor fruiting-stage environmental check for identified Hericium erinaceus blocks.
        NCAT general extension guidance; confirm compatibility with the actual strain and supplier. Not
        incubation, substrate preparation or kit rehydration.
    evidence:
    - source_id: ncat-mushrooms2026
      relation: supports
      locator: Page 12, Humidity and Troubleshooting Humidity
  - id: balance
    kind: recommendation
    statement: If fruiting bodies dry after ventilation increases, increase misting or humidification.
    applicability:
      conditions: Indoor fruiting-stage environmental check for identified Hericium erinaceus blocks.
        NCAT general extension guidance; confirm compatibility with the actual strain and supplier. Not
        incubation, substrate preparation or kit rehydration.
    evidence:
    - source_id: ncat-mushrooms2026
      relation: supports
      locator: Page 13, Fresh Air, final paragraph
  - id: m9514-identity
    kind: descriptive
    statement: Mycelia identifies M9514 as Hericium erinaceus.
    applicability:
      conditions: Mycelia M9514 supplier guidance compiled from experienced cultivators. Apply only to
        identified M9514 fruiting-stage material; not an independent environmental optimization trial
        or the unidentified kit strain.
    evidence:
    - source_id: mycelia-m9514
      relation: supports
      locator: Product title and Mushroom Production, Binomial name
  - id: m9514-temperature
    kind: descriptive
    statement: For M9514 fruiting, Mycelia lists room temperature of 16–21°C.
    applicability:
      conditions: Mycelia M9514 supplier guidance compiled from experienced cultivators. Apply only to
        identified M9514 fruiting-stage material; not an independent environmental optimization trial
        or the unidentified kit strain.
    evidence:
    - source_id: mycelia-m9514
      relation: supports
      locator: Mushroom Production, Fruiting conditions, room temperature
    quantity:
      property: fruiting_room_temperature
      min: 16
      max: 21
      unit: degC
      basis: M9514 supplier fruiting range; not substrate or incubation temperature.
  - id: m9514-rh
    kind: descriptive
    statement: For M9514 fruiting, Mycelia lists 85–95% relative humidity.
    applicability:
      conditions: Mycelia M9514 supplier guidance compiled from experienced cultivators. Apply only to
        identified M9514 fruiting-stage material; not an independent environmental optimization trial
        or the unidentified kit strain.
    evidence:
    - source_id: mycelia-m9514
      relation: supports
      locator: Mushroom Production, Fruiting conditions, relative humidity
    quantity:
      property: fruiting_relative_humidity
      min: 85
      max: 95
      unit: '%'
      basis: M9514 supplier fruiting range; separate from primordia induction.
  - id: m9514-co2
    kind: descriptive
    statement: For M9514 fruiting, Mycelia lists a CO₂ concentration of 500–1000 ppm.
    applicability:
      conditions: Mycelia M9514 supplier guidance compiled from experienced cultivators. Apply only to
        identified M9514 fruiting-stage material; not an independent environmental optimization trial
        or the unidentified kit strain.
    evidence:
    - source_id: mycelia-m9514
      relation: supports
      locator: Mushroom Production, Fruiting conditions, CO2-concentration
    quantity:
      property: fruiting_air_co2_concentration
      min: 500
      max: 1000
      unit: ppm
      basis: Supplier crop condition, not a human exposure limit or air-exchange rate.
  - id: m9514-light
    kind: descriptive
    statement: For M9514 fruiting, Mycelia specifies light below 500 lux.
    applicability:
      conditions: Mycelia M9514 supplier guidance compiled from experienced cultivators. Apply only to
        identified M9514 fruiting-stage material; not an independent environmental optimization trial
        or the unidentified kit strain.
    evidence:
    - source_id: mycelia-m9514
      relation: supports
      locator: Mushroom Production, Fruiting conditions, light
    quantity:
      property: fruiting_illuminance_upper_boundary
      value: 500
      unit: lux
      basis: Strictly below this value; no lamp duration or daily-light-integral supplied.
  relations:
  - predicate: applies_to
    target: /crops/lions-mane.md
---

# Check lion’s mane fruiting temperature, humidity and airflow

Use for identified Hericium erinaceus blocks already in the fruiting stage. Begin with the culture label, supplier instructions, a thermometer, a hygrometer and a record of the room or tent’s ventilation and humidification arrangement. Resolve an unidentified culture with its supplier first; the [crop hub](../crops/lions-mane.md) also covers another Hericium species, which this task does not automatically include.

This is a monitoring and adjustment task within the [indoor-block system](../systems/indoor-mushroom-fruiting-blocks.md), not a complete room design or substrate-production recipe. The [North Spore kit task](fruit-lions-mane-kit.md) owns that product’s opening and misting instructions. Do not add bag cuts, soak the block or replace its instructions solely because of this general environmental reference.

## Establish the comparison conditions

<a id="temperature"></a>NCAT lists 60–68°F for lion’s mane fruiting.[^ncat-mushrooms2026]

<a id="humidity"></a>NCAT gives roughly 85–95% relative humidity as general mushroom-fruiting guidance.[^ncat-mushrooms2026]

<a id="measure"></a>Use a thermometer and hygrometer to monitor fruiting-space conditions.[^ncat-mushrooms2026]

Confirm the actual strain’s fruiting settings with its supplier. Keep any difference from the NCAT ranges visible in the record; do not average incompatible settings. The temperature row is species-level guidance, while the humidity passage covers mushrooms generally. Neither identifies a tested setpoint for the kit in this bundle.

Editorial measurement sequence: follow each instrument’s placement and reading instructions, check conditions near the fruiting blocks, and record temperature, RH, instrument position, misting and ventilation state. Repeat at different points in the operating cycle rather than relying on one convenient reading. NCAT supplies no sensor accuracy, logging interval, controller hysteresis or room-capacity calculation. Resolve those with instrument/equipment instructions before automated scaling.


## Named-strain branch: Mycelia M9514

<a id="m9514-identity"></a>Mycelia identifies M9514 as Hericium erinaceus.[^mycelia-m9514]

<a id="m9514-temperature"></a>For M9514 fruiting, Mycelia lists room temperature of 16–21°C.[^mycelia-m9514]

<a id="m9514-rh"></a>For M9514 fruiting, Mycelia lists 85–95% relative humidity.[^mycelia-m9514]

<a id="m9514-co2"></a>For M9514 fruiting, Mycelia lists a CO₂ concentration of 500–1000 ppm.[^mycelia-m9514]

<a id="m9514-light"></a>For M9514 fruiting, Mycelia specifies light below 500 lux.[^mycelia-m9514]

Use this branch only after confirming M9514 on the culture or block record and confirming fruiting-stage readiness. Mycelia states that its technical sheets compile experienced cultivators’ data and that differences in cultivation conditions can substantially affect results.[^mycelia-m9514] These values are not a validated replacement for another supplier’s kit instructions.

Add a suitable CO₂ meter and lux meter to the temperature/RH instruments. Follow their calibration, placement and reading instructions, recording readings near the crop during the operating cycle. A concentration range does not determine fan size or switching frequency: block load, enclosure and incoming air still require a separate design. If readings remain outside the agreed range, investigate equipment operation with the supplier before altering bag openings or substrate moisture. Recheck conditions and development after each recorded adjustment. The light limit supplies neither a lamp schedule nor a lower bound.

Mycelia’s induction and incubation rows describe other stages and are not adopted here. Its substrate percentages omit enough preparation detail that this task does not become a block-making recipe. No production duration, flush count or yield is promised.

## Inspect moisture and air together

<a id="air"></a>Use gentle air movement rather than a direct fan blast.[^ncat-mushrooms2026]

<a id="wetness"></a>NCAT associates persistent condensation with excessive humidity or insufficient airflow.[^ncat-mushrooms2026]

Compare persistent wet surfaces with the recorded RH and ventilation state. Condensation is a reason to investigate both variables, not proof of a particular contamination organism or a universal diagnosis. Follow supplier guidance for suspect or deteriorating blocks; this task supplies no chemical rescue or permission to eat questionable mushrooms.

<a id="balance"></a>If fruiting bodies dry after ventilation increases, increase misting or humidification.[^ncat-mushrooms2026]

Adjust the existing setup within its operating instructions, record what changed, and recheck air readings, surface wetness and subsequent fruit development. Increased air movement may alter both temperature and moisture; a fan timer alone does not establish effective fresh-air exchange. If wetness or drying persists despite the apparent readings, check instrument placement and consult the supplier before escalating the change.

NCAT gives no lion’s-mane CO₂ limit; the M9514 branch supplies a supplier-specific concentration range only. Airflow rate, fan duty cycle and quantified water dose remain unresolved design inputs for a controlled room; do not borrow them from plant hydroponics or a different fungus. Use the [kit’s development-based harvest instructions](fruit-lions-mane-kit.md#harvest) only for that product, then its [fresh handling task](store-lions-mane.md). No outcome or yield is asserted by reaching a numerical range.

[Source inspection](../sources/lions-mane-environment-research.md).

[^ncat-mushrooms2026]: [Gabriella Soto-Velez, NCAT ATTRA — Mushroom Cultivation, IP677, April 2026](https://www.ncat.org/wp-content/uploads/2026/05/mushroom-cultivation.pdf).

[^mycelia-m9514]: [Mycelia — M9514 Hericium erinaceus, cultivation technical sheet; undated living page](https://mycelia.be/m9514-hericium-erinaceus/).
