---
type: Procedure
title: Propagate globe artichoke from offsets
description: Detach rooted spring offsets and establish a perennial planting using the RHS UK branch.
status: draft
sources:
- id: rhs-globe-artichoke
  title: RHS — How to grow globe artichokes
  resource: https://www.rhs.org.uk/vegetables/globe-artichokes/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: clone
    kind: descriptive
    statement: Offsets produce clones of the parent and can preserve a named variety.
    applicability:
      conditions: RHS UK perennial globe-artichoke offset propagation; spring establishment, distinct
        from annual Imperial Star production.
    evidence:
    - source_id: rhs-globe-artichoke
      relation: supports
      locator: Propagating, final sentence
  - id: site
    kind: recommendation
    statement: Prepare a warm, sunny, sheltered site with fertile, free-draining soil; remove weeds before
      planting.
    applicability:
      conditions: RHS UK perennial globe-artichoke offset propagation; spring establishment, distinct
        from annual Imperial Star production.
    evidence:
    - source_id: rhs-globe-artichoke
      relation: supports
      locator: Preparing the ground
  - id: detach
    kind: recommendation
    statement: In spring, select vigorous outer rosettes 20–30 cm tall; slice vertically with a sharp
      knife to detach each with a section of root, then shorten leaves to 15 cm.
    applicability:
      conditions: RHS UK perennial globe-artichoke offset propagation; spring establishment, distinct
        from annual Imperial Star production.
    evidence:
    - source_id: rhs-globe-artichoke
      relation: supports
      locator: Propagating, offset paragraph
    quantity:
      property: offset_selection_height
      unit: cm
      min: 20
      max: 30
      basis: Before detachment; remaining leaf height after trimming 15 cm.
  - id: replant
    kind: recommendation
    statement: Plant offsets immediately at their previous growing depth, 75–90 cm apart; firm the soil
      and water well.
    applicability:
      conditions: RHS UK perennial globe-artichoke offset propagation; spring establishment, distinct
        from annual Imperial Star production.
    evidence:
    - source_id: rhs-globe-artichoke
      relation: supports
      locator: Propagating; Planting, final paragraph
    quantity:
      property: plant_spacing
      unit: cm
      min: 75
      max: 90
      basis: RHS perennial plant spacing; not the Imperial Star annual layout.
  - id: establish
    kind: recommendation
    statement: Water regularly during dry spells in the first summer.
    applicability:
      conditions: RHS UK perennial globe-artichoke offset propagation; spring establishment, distinct
        from annual Imperial Star production.
    evidence:
    - source_id: rhs-globe-artichoke
      relation: supports
      locator: Planting, final paragraph
  - id: winter
    kind: recommendation
    statement: For young plants, mulch the ground in autumn and add cloches or fleece during very cold,
      frosty weather.
    applicability:
      conditions: RHS UK perennial globe-artichoke offset propagation; spring establishment, distinct
        from annual Imperial Star production.
    evidence:
    - source_id: rhs-globe-artichoke
      relation: supports
      locator: Protecting over winter, first paragraph
  relations:
  - predicate: applies_to
    target: /crops/globe-artichoke.md
---

# Propagate globe artichoke from offsets

## Purpose and prerequisites

Make a new perennial planting of [globe artichoke](../crops/globe-artichoke.md) from a known parent clump. Keep the parent's cultivar label and propagation date. Select a parent whose identity and local suitability are known; this procedure does not establish freedom from pathogens.

Prepare the receiving site before detaching offsets. Have a sharp knife, trowel, ruler and watering equipment available. Plan local soil amendment and first-winter protection before starting. These spring instructions are scoped to the UK source, not a planting calendar for every Mediterranean or tropical location.

## Select, detach and plant

<a id="clone"></a>
Offsets produce clones of the parent and can preserve a named variety.[^rhs-globe-artichoke]

<a id="site"></a>
Prepare a warm, sunny, sheltered site with fertile, free-draining soil; remove weeds before planting.[^rhs-globe-artichoke]

<a id="detach"></a>
In spring, select vigorous outer rosettes 20–30 cm tall; slice vertically with a sharp knife to detach each with a section of root, then shorten leaves to 15 cm.[^rhs-globe-artichoke]

<a id="replant"></a>
Plant offsets immediately at their previous growing depth, 75–90 cm apart; firm the soil and water well.[^rhs-globe-artichoke]

<a id="establish"></a>
Water regularly during dry spells in the first summer.[^rhs-globe-artichoke]

<a id="winter"></a>
For young plants, mulch the ground in autumn and add cloches or fleece during very cold, frosty weather.[^rhs-globe-artichoke]

## First-season management and follow-up

Apply the [RHS first-year flower-removal gate](../sources/globe-artichoke-research.md#perennial-gate) to this establishment branch. That gate is maintained in the source catalog and is distinct from the first-year harvest aim of [Imperial Star](../cultivars/artichoke-imperial-star.md). Once the perennial harvest gate is met, use [closed-bud harvesting](harvest-globe-artichoke.md); the cutting procedure's Utah source remains explicit.

Editorial follow-up: record parent identity, detached root condition, planting depth, watering and emergence of new leaves. If an offset fails to establish, inspect moisture, drainage and root condition before assuming the cultivar is unsuitable. Compare affected and healthy offsets and seek local diagnosis for unexplained rot or repeated decline. This is an observation plan, not a disease treatment.

The protection step reduces exposure but does not guarantee winter survival. Specific cultivar cold limits, cover ventilation/removal, severe-winter strategies and complete container care still require local evidence. Whole-clump division and dormant planting pieces are different propagation tasks; do not substitute them for the rooted offsets described here. [Inspection notes](../sources/globe-artichoke-research.md#offsets).


[^rhs-globe-artichoke]: [RHS — How to grow globe artichokes](https://www.rhs.org.uk/vegetables/globe-artichokes/grow-your-own).
