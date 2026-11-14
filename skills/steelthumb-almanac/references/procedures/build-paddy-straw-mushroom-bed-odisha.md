---
type: Procedure
title: 'Build a paddy straw mushroom bed: Odisha branch'
description: A regional straw-bundle sequence with supplement and thermal-control prerequisites.
status: draft
sources:
- id: ouat-odisha2021
  title: N. Ranasingh and N. Chinera (OUAT) — Scientific Methods and importance of Producing Paddy Straw
    and Oyster Mushrooms in Odisha Condition, Odisha Review, November–December 2021, pp. 57–63
  resource: https://magazines.odisha.gov.in/orissareview/2021/Nov-Dec/engpdf/page57-63.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: inputs
    kind: recommendation
    statement: The Odisha bed example uses 7 kg straw, 200 g spawn and 200 g organic supplement for a
      nominal 1.5-foot cube.
    applicability:
      conditions: OUAT-authored Odisha straw-bundle bed guidance, 2021; cultivated paddy straw mushroom,
        not indoor compost shelves or oyster bags.
    evidence:
    - source_id: ouat-odisha2021
      relation: supports
      locator: Printed p. 60, Production inputs and Procedure
    quantity:
      property: straw_mass_per_bed
      unit: kg
      value: 7
      basis: Source input mass; moisture basis not explicit in input table, so no calculated spawn percentage
        adopted.
  - id: soak
    kind: recommendation
    statement: Soak 1.5-foot straw bundles in clean cold water for six hours, adjusting soaking time for
      straw stiffness.
    applicability:
      conditions: OUAT-authored Odisha straw-bundle bed guidance, 2021; cultivated paddy straw mushroom,
        not indoor compost shelves or oyster bags.
    evidence:
    - source_id: ouat-odisha2021
      relation: supports
      locator: Printed p. 60, Procedure opening
    quantity:
      property: nominal_soaking_duration
      unit: h
      value: 6
      basis: Conditional on stiffness; bundle length retained in statement.
  - id: heat
    kind: recommendation
    statement: The physical-treatment branch uses hot water or steam at 70–80 °C for one hour, followed
      by draining excess water.
    applicability:
      conditions: OUAT-authored Odisha straw-bundle bed guidance, 2021; cultivated paddy straw mushroom,
        not indoor compost shelves or oyster bags.
    evidence:
    - source_id: ouat-odisha2021
      relation: supports
      locator: Printed p. 60, Procedure opening
    quantity:
      property: physical_treatment_temperature
      unit: degC
      min: 70
      max: 80
      basis: Source one-hour physical treatment; sensor position and holding-time start unspecified.
  - id: layers
    kind: recommendation
    statement: 'Make three straw layers: allocate one-quarter of spawn and supplement to each of the first
      two, and the remaining half to the third.'
    applicability:
      conditions: OUAT-authored Odisha straw-bundle bed guidance, 2021; cultivated paddy straw mushroom,
        not indoor compost shelves or oyster bags.
    evidence:
    - source_id: ouat-odisha2021
      relation: supports
      locator: Printed pp. 60–61, bed-building prose
  - id: placement
    kind: recommendation
    statement: In the first layer, place spawn 3 inches in from the edge and 3 inches apart; distribute
      the third-layer allocation at edges and centre.
    applicability:
      conditions: OUAT-authored Odisha straw-bundle bed guidance, 2021; cultivated paddy straw mushroom,
        not indoor compost shelves or oyster bags.
    evidence:
    - source_id: ouat-odisha2021
      relation: supports
      locator: Printed pp. 60–61, bed-building prose
    quantity:
      property: spawn_edge_inset
      unit: in
      value: 3
      basis: First-layer edge inset; lateral interval has same value.
  - id: cover
    kind: recommendation
    statement: Add a 2–3-inch straw cover, then cover the bed with a 6 × 6-foot plastic sheet for the
      stated seven-day incubation.
    applicability:
      conditions: OUAT-authored Odisha straw-bundle bed guidance, 2021; cultivated paddy straw mushroom,
        not indoor compost shelves or oyster bags.
    evidence:
    - source_id: ouat-odisha2021
      relation: supports
      locator: Printed p. 61, opening paragraph
    quantity:
      property: straw_cover_depth
      unit: in
      min: 2
      max: 3
      basis: Unspawned cover layer in the described sequence; plastic dimensions and interval retained
        in statement.
  relations:
  - predicate: applies_to
    target: /crops/paddy-straw-mushroom.md
---

# Build a paddy straw mushroom bed: Odisha branch

Use labeled cultivated [paddy straw mushroom](../crops/paddy-straw-mushroom.md) spawn and the Odisha bundle-bed method. This is a different substrate arrangement from the [indoor compost treatment](treat-paddy-straw-mushroom-compost.md). Do not mix their thermal schedules, spawn calculations or watering instructions.

## Prepare the inputs and controls

<a id="inputs"></a>
The Odisha bed example uses 7 kg straw, 200 g spawn and 200 g organic supplement for a nominal 1.5-foot cube.[^ouat-odisha2021]

The article does not specify the supplement ingredient in this paddy-straw recipe. Obtain that formulation and the straw mass/moisture basis from the local method provider before assembling a batch. Its input table rounds spawn and supplement to “3%”; this page keeps the masses instead of making an exact percentage claim. Use a raised, supported platform and a sheltered growing location, with temperature/humidity monitoring and clean handling equipment; confirm loading and dimensions for the actual bed.

## Soak and physically treat

<a id="soak"></a>
Soak 1.5-foot straw bundles in clean cold water for six hours, adjusting soaking time for straw stiffness.[^ouat-odisha2021]

<a id="heat"></a>
The physical-treatment branch uses hot water or steam at 70–80 °C for one hour, followed by draining excess water.[^ouat-odisha2021]

Specify whether measurements represent treatment water, chamber air or substrate, where probes go, and when the hold begins before running equipment. These details and a verified safe-to-inoculate endpoint are not supplied by this passage. Do not add live spawn to a hot bed. The prepared-compost route's cooling value has not been validated for this bundle method. Chemical alternatives are outside this procedure.

## Assemble and incubate

<a id="layers"></a>
Make three straw layers: allocate one-quarter of spawn and supplement to each of the first two, and the remaining half to the third.[^ouat-odisha2021]

<a id="placement"></a>
In the first layer, place spawn 3 inches in from the edge and 3 inches apart; distribute the third-layer allocation at edges and centre.[^ouat-odisha2021]

<a id="cover"></a>
Add a 2–3-inch straw cover, then cover the bed with a 6 × 6-foot plastic sheet for the stated seven-day incubation.[^ouat-odisha2021]

The source describes the first two layers as five inches thick and the third as like the first; together with the cover, this is approximate geometry, not a precision-built cube. Its second layer reverses straw orientation. The timing is an example, not proof that colonization is complete on that day. Inspect and record actual mycelial development, bed temperature, moisture and competing growth. A complete cover-removal, aeration and watering schedule still needs local clarification; do not leave an overheating or abnormal bed unattended because a fixed interval was printed.

Later use the [stage-based harvest task](harvest-paddy-straw-mushroom.md), explicitly a cross-source continuation. Contamination response and food handling remain separate unresolved tasks. Keep observations, any deviations and harvest outcomes linked to the actual method used. [Source notes](../sources/paddy-straw-mushroom-research.md).


[^ouat-odisha2021]: [N. Ranasingh and N. Chinera (OUAT) — Scientific Methods and importance of Producing Paddy Straw and Oyster Mushrooms in Odisha Condition, Odisha Review, November–December 2021, pp. 57–63](https://magazines.odisha.gov.in/orissareview/2021/Nov-Dec/engpdf/page57-63.pdf).
