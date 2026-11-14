---
type: Procedure
title: 'Plant cassava stakes: Nigerian field branch'
description: Preparation and horizontal establishment in draining loam, with source-age and production-purpose
  limits.
status: draft
sources:
- id: ics-cassava-nigeria
  title: ICS-Nigeria / IITA — Growing Cassava in Nigeria, commercial crop production guide; date not printed
    in inspected copy
  resource: https://biblio.iita.org/documents/U03ManIitaGrowingNothomNodev.pdf-8f9fd4aaa5294d9319f26833c5c0a2a4.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose deep, well-drained loamy soil; the Nigerian guide permits flat planting where drainage
      and soil depth are suitable.
    applicability:
      conditions: Older ICS-Nigeria field guide; horizontal stakes in deep, well-drained loamy soil, initially
        root-oriented. Not a leaf-production optimum or current pesticide recommendation.
    evidence:
    - source_id: ics-cassava-nigeria
      relation: supports
      locator: PDF page 2 — Choice of land; Land preparation
  - id: season
    kind: recommendation
    statement: Plant when local rains have become steady.
    applicability:
      conditions: Older ICS-Nigeria field guide; horizontal stakes in deep, well-drained loamy soil, initially
        root-oriented. Not a leaf-production optimum or current pesticide recommendation.
    evidence:
    - source_id: ics-cassava-nigeria
      relation: supports
      locator: PDF page 3 — Time of planting
  - id: prepare
    kind: recommendation
    statement: Cut unbruised stakes 20–25 cm long with at least five nodes from hard or semi-hardwood
      stems of plants 8–18 months old; plant promptly.
    applicability:
      conditions: Older ICS-Nigeria field guide; horizontal stakes in deep, well-drained loamy soil, initially
        root-oriented. Not a leaf-production optimum or current pesticide recommendation.
    evidence:
    - source_id: ics-cassava-nigeria
      relation: supports
      locator: PDF page 3 — Stem quality; Preparation; Handling
    quantity:
      property: stake_length
      unit: cm
      min: 20
      max: 25
      basis: Standard field stakes; node minimum and parent age retained in the statement.
  - id: plant
    kind: recommendation
    statement: For the horizontal branch, bury the whole stake 3–5 cm deep.
    applicability:
      conditions: Older ICS-Nigeria field guide; horizontal stakes in deep, well-drained loamy soil, initially
        root-oriented. Not a leaf-production optimum or current pesticide recommendation.
    evidence:
    - source_id: ics-cassava-nigeria
      relation: supports
      locator: PDF page 4 — Method of planting
    quantity:
      property: horizontal_stake_depth
      unit: cm
      min: 3
      max: 5
      basis: Depth of a wholly buried horizontal stake, not vertical insertion.
  - id: spacing
    kind: recommendation
    statement: The guide recommends an initial 0.9 m by 0.9 m spacing to allow for plant losses in root
      production.
    applicability:
      conditions: Older ICS-Nigeria field guide; horizontal stakes in deep, well-drained loamy soil, initially
        root-oriented. Not a leaf-production optimum or current pesticide recommendation.
    evidence:
    - source_id: ics-cassava-nigeria
      relation: supports
      locator: PDF page 4 — Plant population
    quantity:
      property: initial_plant_spacing
      unit: m
      value: 0.9
      basis: Both within and between rows for the guide’s root-oriented starting population; not a leaf-only
        optimum.
  - id: nutrition
    kind: recommendation
    statement: Base fertilizer recommendations on soil analysis.
    applicability:
      conditions: Older ICS-Nigeria field guide; horizontal stakes in deep, well-drained loamy soil, initially
        root-oriented. Not a leaf-production optimum or current pesticide recommendation.
    evidence:
    - source_id: ics-cassava-nigeria
      relation: supports
      locator: PDF page 6 — Fertilizer rate and time of application
  relations:
  - predicate: applies_to
    target: /crops/cassava.md
---

# Plant cassava stakes: Nigerian field branch

## Purpose and prerequisites

Establish identified [cassava](../crops/cassava.md) from mature stems. Select locally appropriate culinary stock through a nursery or extension source that can address planting-stock health. Have sharp cutting tools and a prepared, draining field. This branch preserves older Nigerian field instructions; it is not demonstrated as an optimal intensive leaf system.

## Prepare and plant

<a id="site"></a>
Choose deep, well-drained loamy soil; the Nigerian guide permits flat planting where drainage and soil depth are suitable.[^ics-cassava-nigeria]

<a id="season"></a>
Plant when local rains have become steady.[^ics-cassava-nigeria]

<a id="prepare"></a>
Cut unbruised stakes 20–25 cm long with at least five nodes from hard or semi-hardwood stems of plants 8–18 months old; plant promptly.[^ics-cassava-nigeria]

<a id="plant"></a>
For the horizontal branch, bury the whole stake 3–5 cm deep.[^ics-cassava-nigeria]

<a id="spacing"></a>
The guide recommends an initial 0.9 m by 0.9 m spacing to allow for plant losses in root production.[^ics-cassava-nigeria]

The source also gives upright and inclined methods for different soil contexts. Do not mix their insertion fractions with the horizontal depth here. Its root-production population discussion includes a different target surviving population; this task retains the initial layout rather than presenting the two spacings as interchangeable. Mixed cropping requires its own layout.

## Establishment follow-up

<a id="nutrition"></a>
Base fertilizer recommendations on soil analysis.[^ics-cassava-nigeria]

Record planting date, stock origin, soil condition, rainfall and observed emergence. Exact supplemental irrigation and replacement-stake timing are unresolved; obtain regional directions if rain becomes unreliable. Inspect failed positions for dry, deteriorated or damaged stakes rather than diagnosing from absent shoots alone. Seek local crop-health advice for unexplained losses, and observe replacement survival separately.

The inspected guide’s chemical control and fertilizer product quantities are not adopted. Resolve current weed control, nutrition and disease management for the site and intended edible product. This procedure completes the physical planting task; it does not complete the growing season. [Leaf use](../guides/cassava-leaf-use.md) and [source review](../sources/cassava-research.md) retain harvest and processing gaps.


[^ics-cassava-nigeria]: [ICS-Nigeria / IITA — Growing Cassava in Nigeria, commercial crop production guide; date not printed in inspected copy](https://biblio.iita.org/documents/U03ManIitaGrowingNothomNodev.pdf-8f9fd4aaa5294d9319f26833c5c0a2a4.pdf).
