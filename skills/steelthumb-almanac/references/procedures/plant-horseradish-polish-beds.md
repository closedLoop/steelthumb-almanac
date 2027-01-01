---
type: Procedure
title: Plant and tend horseradish in Polish beds
description: Scoped MODR stock and planting layout, early weed care and unresolved water/depth details.
status: draft
sources:
- id: modr-horseradish2020
  title: Emilia Sypnik, MODR Oddział Siedlce — Jak uprawiać chrzan?, Wieś Mazowiecka, March 2020,
    p. 31
  resource: https://www.modr.mazowsze.pl/images/wies-mazowiecka/dopobrania/Wies_Mazowiecka_03_2020.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soil-temperature
    kind: recommendation
    statement: Begin planting when soil temperature reaches at least 8°C.
    applicability:
      conditions: Polish ground-grown culinary horseradish, MODR March 2020 advice; selected flat-placement
        branch, not UK perennial containers or a controlled cultivar trial.
    evidence:
    - source_id: modr-horseradish2020
      relation: supports
      locator: Printed/PDF p. 31, Sadzenie i pielęgnacja uprawy, first paragraph
    quantity:
      property: minimum_planting_soil_temperature
      unit: °C
      value: 8
      basis: Soil, not air; source gives no sensor depth or averaging duration.
  - id: stock-length
    kind: recommendation
    statement: Use root cuttings 25–30 cm long.
    applicability:
      conditions: Polish ground-grown culinary horseradish, MODR March 2020 advice; selected flat-placement
        branch, not UK perennial containers or a controlled cultivar trial.
    evidence:
    - source_id: modr-horseradish2020
      relation: supports
      locator: Printed/PDF p. 31, Sadzenie i pielęgnacja uprawy, first paragraph
    quantity:
      property: root_cutting_length
      unit: cm
      min: 25
      max: 30
      basis: MODR stock dimensions; not a planting depth.
  - id: stock-diameter
    kind: recommendation
    statement: The specified root-cutting diameter is greater than 1 cm.
    applicability:
      conditions: Polish ground-grown culinary horseradish, MODR March 2020 advice; selected flat-placement
        branch, not UK perennial containers or a controlled cultivar trial.
    evidence:
    - source_id: modr-horseradish2020
      relation: supports
      locator: Printed/PDF p. 31, Sadzenie i pielęgnacja uprawy, first paragraph
    quantity:
      property: root_cutting_diameter_lower_boundary
      unit: cm
      value: 1
      basis: Strictly greater than this value, not inclusive.
  - id: planting-depth
    kind: recommendation
    statement: The selected flat-placement branch uses a planting depth of about 3–4 cm.
    applicability:
      conditions: Polish ground-grown culinary horseradish, MODR March 2020 advice; selected flat-placement
        branch, not UK perennial containers or a controlled cultivar trial.
    evidence:
    - source_id: modr-horseradish2020
      relation: supports
      locator: Printed/PDF p. 31, Sadzenie i pielęgnacja uprawy, first paragraph
    quantity:
      property: planting_depth
      unit: cm
      min: 3
      max: 4
      basis: Source depth wording; not a quantified top-cover thickness or a recommendation for vertical
        planting.
  - id: row-spacing
    kind: recommendation
    statement: Space rows 70–75 cm apart.
    applicability:
      conditions: Polish ground-grown culinary horseradish, MODR March 2020 advice; selected flat-placement
        branch, not UK perennial containers or a controlled cultivar trial.
    evidence:
    - source_id: modr-horseradish2020
      relation: supports
      locator: Printed/PDF p. 31, Sadzenie i pielęgnacja uprawy, first paragraph
    quantity:
      property: row_spacing
      unit: cm
      min: 70
      max: 75
      basis: Between rows of the selected field-bed layout.
  - id: cutting-spacing
    kind: recommendation
    statement: Space cuttings about 15 cm apart within rows.
    applicability:
      conditions: Polish ground-grown culinary horseradish, MODR March 2020 advice; selected flat-placement
        branch, not UK perennial containers or a controlled cultivar trial.
    evidence:
    - source_id: modr-horseradish2020
      relation: supports
      locator: Printed/PDF p. 31, Sadzenie i pielęgnacja uprawy, first paragraph
    quantity:
      property: within_row_cutting_spacing
      unit: cm
      value: 15
      basis: Planting positions, not a cutting length or density by mass.
  - id: early-weeds
    kind: recommendation
    statement: Remove weeds during early growth, when the crop is particularly sensitive to competition.
    applicability:
      conditions: Polish ground-grown culinary horseradish, MODR March 2020 advice; selected flat-placement
        branch, not UK perennial containers or a controlled cultivar trial.
    evidence:
    - source_id: modr-horseradish2020
      relation: supports
      locator: Printed/PDF p. 31, Sadzenie i pielęgnacja uprawy, second paragraph
  - id: water-quality
    kind: descriptive
    statement: The article associates water shortage with poorer marketable roots and excessive rain
      with root rotting.
    applicability:
      conditions: Polish ground-grown culinary horseradish, MODR March 2020 advice; selected flat-placement
        branch, not UK perennial containers or a controlled cultivar trial.
    evidence:
    - source_id: modr-horseradish2020
      relation: supports
      locator: Printed/PDF p. 31, final paragraph before Trzy terminy zbioru
  relations:
  - predicate: applies_to
    target: /crops/horseradish.md
---

# Plant and tend horseradish in Polish beds

This is MODR’s Polish ground-bed branch for labeled culinary [horseradish](../crops/horseradish.md). Plan access for eventual lifting and removal of roots; the crop hub’s persistence warning applies. The [UK container route](grow-horseradish-containers-uk.md) has different placement, care and harvest decisions.

## Prepare the bed and planting material

Have identified planting roots, a length measure, soil thermometer, prepared bed, hand tools, labels and irrigation access. The article calls for nutrient-rich, humus-containing ground and mineral fertilization based on soil analysis.[^modr-horseradish2020] Resolve a local nutrient plan before planting: its printed fertilizer quantities have ambiguous units/bases and are not reproduced as a home dose. Stock health and the actual cultivar must be confirmed with the supplier; dimensions alone do not establish disease freedom.

<a id="soil-temperature"></a>
Begin planting when soil temperature reaches at least 8°C.[^modr-horseradish2020]

<a id="stock-length"></a>
Use root cuttings 25–30 cm long.[^modr-horseradish2020]

<a id="stock-diameter"></a>
The specified root-cutting diameter is greater than 1 cm.[^modr-horseradish2020]

Record soil-temperature measurement location and time. The source does not prescribe sensor depth or duration, so obtain locally appropriate monitoring instructions rather than treating a brief surface reading as a validated trigger.

## Lay out and plant

<a id="planting-depth"></a>
The selected flat-placement branch uses a planting depth of about 3–4 cm.[^modr-horseradish2020]

<a id="row-spacing"></a>
Space rows 70–75 cm apart.[^modr-horseradish2020]

<a id="cutting-spacing"></a>
Space cuttings about 15 cm apart within rows.[^modr-horseradish2020]

Keep this layout together. The source also mentions angled and vertical alternatives but does not define their complete geometry. Its depth wording does not identify a top-versus-center measurement reference. Confirm that detail and the root’s direction within the row with the local adviser before setting out the bed; do not silently turn the quoted depth into a new soil-cover rule. WODR’s separate angled/top-cover instruction is compared in the [source notes](../sources/polish-horseradish-research.md).

Mark planting positions and actual dimensions, close the planting space with the prepared soil and check that the stock has not shifted. These are editorial implementation steps, not a measured emergence guarantee. No emergence-day count is available.

## Tend and investigate

<a id="early-weeds"></a>
Remove weeds during early growth, when the crop is particularly sensitive to competition.[^modr-horseradish2020]

<a id="water-quality"></a>
The article associates water shortage with poorer marketable roots and excessive rain with root rotting.[^modr-horseradish2020]

Editorial monitoring: check soil moisture and drainage along with leaf growth, rather than automatically adding water to every declining plant. Compare affected and unaffected positions and record recent rainfall/irrigation. Persistent wilting, damaged roots or unexplained decline needs local diagnosis; the source’s water association is not proof of the cause. Resolve any drainage or irrigation problem before repeating the same treatment, then inspect subsequent growth.

Water amount, irrigation trigger and complete disease diagnosis remain unresolved. The article’s root-stripping operation lacks a clear stage/frequency for this home adaptation, so no stripping schedule is added. Historical chemical treatments are not supplied.

## Plan the harvest purpose

The [Polish production and use guide](../guides/polish-horseradish-purposes.md) separates food-processing roots from later propagation stock. The reported calendars are not universal maturity cues or three harvests from one plant. This task ends with planted stock and early care; [Minnesota hand lifting and intact-root storage](lift-horseradish-roots.md) now supply a separate regional branch; local transfer, root-size readiness, storage duration and a complete seasonal nutrient/water plan still need evidence. Do not use the UK container’s root-retention fraction as a field-harvest rule.


[^modr-horseradish2020]: [Emilia Sypnik, MODR Oddział Siedlce — Jak uprawiać chrzan?, Wieś Mazowiecka, March 2020, p. 31](https://www.modr.mazowsze.pl/images/wies-mazowiecka/dopobrania/Wies_Mazowiecka_03_2020.pdf).
