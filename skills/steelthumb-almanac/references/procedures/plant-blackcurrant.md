---
type: Procedure
title: Plant a blackcurrant bush
description: Establish an ordinary bush in ground or a large container.
status: draft
sources:
- id: rhs-black
  title: RHS — How to grow blackcurrants
  resource: https://www.rhs.org.uk/fruit/blackcurrants/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: depth
    kind: recommendation
    statement: Plant ordinary bushes 5 cm deeper than their previous soil level.
    applicability:
      conditions: RHS UK guidance for ordinary multi-stemmed blackcurrant bushes, not standard-trained
        plants.
    evidence:
    - source_id: rhs-black
      relation: supports
      locator: Planting in the ground
    quantity:
      property: additional_planting_depth
      unit: cm
      value: 5
      basis: Below previous nursery/rootball surface; not below root tips; standards excluded.
  - id: spacing
    kind: recommendation
    statement: Space UK bushes 1.5–1.8 m apart.
    applicability:
      conditions: RHS UK guidance for ordinary multi-stemmed blackcurrant bushes, not standard-trained
        plants.
    evidence:
    - source_id: rhs-black
      relation: supports
      locator: Planting in the ground
    quantity:
      property: bush_spacing
      unit: m
      min: 1.5
      max: 1.8
      basis: Use wider spacing for vigorous cultivars.
  - id: pot
    kind: recommendation
    statement: Use a pot at least 45 cm wide and deep, with soil-based peat-free compost.
    applicability:
      conditions: RHS UK guidance for ordinary multi-stemmed blackcurrant bushes, not standard-trained
        plants.
    evidence:
    - source_id: rhs-black
      relation: supports
      locator: Planting in a container
    quantity:
      property: minimum_container_dimension
      unit: cm
      value: 45
      basis: Both width and depth; not litres.
  relations:
  - predicate: applies_to
    target: /crops/blackcurrant.md
---

# Plant a blackcurrant bush

Choose a labeled bush such as [Ben Sarek](../cultivars/blackcurrant-ben-sarek.md), with local site and plant-health advice. The supported form is a multi-stemmed bush; standard-trained plants have different depth, staking and pruning decisions and are outside this procedure.

RHS favors sun and moisture-retentive, well-drained ground, avoiding late-frost sites. Plant while dormant when soil is workable, not frozen or very wet.[^rhs-black] Those are UK conditions, not an instruction to use UK calendar months worldwide.

<a id="depth"></a>
Plant ordinary bushes 5 cm deeper than their previous soil level.[^rhs-black]

<a id="spacing"></a>
Space UK bushes 1.5–1.8 m apart.[^rhs-black]

<a id="pot"></a>
Use a pot at least 45 cm wide and deep, with soil-based peat-free compost.[^rhs-black]

Work sequence: arrange the chosen bed or container, retain the previous soil-level mark, spread the roots in the planting hole, backfill, firm and water in.[^rhs-black] For the pot branch, use a draining container and retain watering access; applying the ordinary-bush depth to potting is an editorial interpretation of the general planting direction, not a separate pot-depth trial. One nursery bush per selected pot is the editorial layout used here.

Then follow [establishment pruning](prune-blackcurrant.md#initial) and [moisture checks](care-for-blackcurrant.md). Record cultivar, planting date, form, planting level and container dimensions. If water remains standing or the rootball dries while surrounding medium stays wet, inspect drainage and wetting before treating poor growth as a fertilizer deficiency.

RHS describes pots as a limited-duration option rather than permanent equivalent to the ground.[^rhs-black] Plan access to a bed or a locally supported replacement/repotting route. Exposed-pot frost protection for Ontario/Nordic conditions and fabric-bag transfer remain unfinished.


[^rhs-black]: [RHS — How to grow blackcurrants](https://www.rhs.org.uk/fruit/blackcurrants/grow-your-own).

[Blackcurrant crop](../crops/blackcurrant.md).
