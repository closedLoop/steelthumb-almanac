---
type: Procedure
title: Plant mauka caudices
description: Grower-scoped bed layout, bud placement and establishment follow-up for identified caudex
  material.
status: draft
sources:
- id: cultivariable-mauka
  title: Cultivariable — Mauka (Mirabilis expansa), growing instructions; undated living page
  resource: https://www.cultivariable.com/instructions/andean-roots-tubers/how-to-grow-mauka/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: bud
    kind: recommendation
    statement: Plant the caudex vertically with its bud at the soil surface.
    applicability:
      conditions: Cultivariable growing directions and grower experience, principally Pacific Northwest
        context; caudex stock, not botanical seed or an Andean field prescription.
    evidence:
    - source_id: cultivariable-mauka
      relation: supports
      locator: Starting from Caudices
  - id: spring
    kind: recommendation
    statement: Cultivariable prefers spring planting for caudices.
    applicability:
      conditions: Cultivariable growing directions and grower experience, principally Pacific Northwest
        context; caudex stock, not botanical seed or an Andean field prescription.
    evidence:
    - source_id: cultivariable-mauka
      relation: supports
      locator: Starting from Caudices
  - id: plants
    kind: descriptive
    statement: The grower uses 3 feet between plants within a row.
    applicability:
      conditions: Cultivariable growing directions and grower experience, principally Pacific Northwest
        context; caudex stock, not botanical seed or an Andean field prescription.
    evidence:
    - source_id: cultivariable-mauka
      relation: supports
      locator: Planting, spacing paragraph
    quantity:
      property: within_row_spacing
      value: 3
      unit: ft
      basis: Grower layout; not experimentally optimized.
  - id: rows
    kind: descriptive
    statement: The grower leaves 5 feet between rows.
    applicability:
      conditions: Cultivariable growing directions and grower experience, principally Pacific Northwest
        context; caudex stock, not botanical seed or an Andean field prescription.
    evidence:
    - source_id: cultivariable-mauka
      relation: supports
      locator: Planting, spacing paragraph
    quantity:
      property: between_row_spacing
      value: 5
      unit: ft
      basis: Grower layout; keep separate from within-row interval.
  - id: water
    kind: recommendation
    statement: Provide regular watering during caudex establishment.
    applicability:
      conditions: Cultivariable growing directions and grower experience, principally Pacific Northwest
        context; caudex stock, not botanical seed or an Andean field prescription.
    evidence:
    - source_id: cultivariable-mauka
      relation: supports
      locator: Starting from Caudices
  - id: sun
    kind: recommendation
    statement: Cultivariable calls for full sunlight for root production.
    applicability:
      conditions: Cultivariable growing directions and grower experience, principally Pacific Northwest
        context; caudex stock, not botanical seed or an Andean field prescription.
    evidence:
    - source_id: cultivariable-mauka
      relation: supports
      locator: Companion Planting
  relations:
  - predicate: applies_to
    target: /crops/mauka.md
---

# Plant mauka caudices

Use with the [mauka crop hub](../crops/mauka.md). Begin with correctly labeled caudex material with an identifiable bud. A caudex here is the thick basal stem used for propagation, not an arbitrary detached root or a packet of seed. Ask the producer to clarify material that cannot be oriented confidently.

## Choose the bed and season

<a id="spring"></a>Cultivariable prefers spring planting for caudices.[^cultivariable-mauka]

<a id="sun"></a>Cultivariable calls for full sunlight for root production.[^cultivariable-mauka]

<a id="plants"></a>The grower uses 3 feet between plants within a row.[^cultivariable-mauka]

<a id="rows"></a>The grower leaves 5 feet between rows.[^cultivariable-mauka]

Agree local soil preparation, nutrition, water supply and drainage before planting. Choose a window with a local frost plan; this task does not validate winter survival from a hardiness-zone label. Reserve room for the spreading plant and access for inspection. The two intervals describe one grower's bed arrangement, not comparative yield evidence.

## Place and follow the caudex

<a id="bud"></a>Plant the caudex vertically with its bud at the soil surface.[^cultivariable-mauka]

<a id="water"></a>Provide regular watering during caudex establishment.[^cultivariable-mauka]

Editorial hand-scale sequence: mark positions, make enough room for the actual propagule, orient it upright, and return soil around it while retaining the source's bud level. Label the plant and planting date. Check moisture and drainage at the planting position, then follow bud growth. The source supplies no fixed irrigation volume, root-zone moisture threshold or required fertilizer dose.

If the bud fails to grow, confirm orientation, planting material condition and the producer's expected timing before changing depth or adding water. Check for persistent saturation or visible decay and seek advice if the tissue deteriorates. Do not assume that no visible shoot establishes either death or drought. Record the agreed change and subsequent growth or failure.

Continue with [regional harvest and food decisions](../guides/mauka-regional-decisions.md). Local later care, winter handling, harvest-size targets and food processing still need evidence. The source also describes a deeper overwintering example but explicitly does not recommend it; that example is not this planting method. No supplied field outcome or complete perennial production route is asserted.

[^cultivariable-mauka]: [Cultivariable — Mauka (Mirabilis expansa), growing instructions; undated living page](https://www.cultivariable.com/instructions/andean-roots-tubers/how-to-grow-mauka/).
