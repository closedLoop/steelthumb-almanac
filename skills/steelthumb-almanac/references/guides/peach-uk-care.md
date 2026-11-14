---
type: Guide
title: Peach care decisions in the UK
description: Compact-tree container care, flowering support and a scoped failed-set investigation.
status: draft
sources:
- id: rhs-peach
  title: RHS Advice Team — How to grow peaches
  resource: https://www.rhs.org.uk/fruit/peaches/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pot
    kind: recommendation
    statement: For compact peaches, use a container at least 45 cm wide and deep with loam-based potting
      compost.
    applicability:
      conditions: RHS UK peach guidance; system and stage specified in statement.
    evidence:
    - source_id: rhs-peach
      relation: supports
      locator: Planting in containers
    quantity:
      property: minimum_container_width_and_depth
      unit: cm
      value: 45
      basis: Both width and depth; not pot volume or rootball clearance.
  - id: water
    kind: recommendation
    statement: Keep potted trees evenly moist during growth and maintain free drainage, especially in
      winter.
    applicability:
      conditions: RHS UK peach guidance; system and stage specified in statement.
    evidence:
    - source_id: rhs-peach
      relation: supports
      locator: Watering
  - id: feed
    kind: recommendation
    statement: One container-feeding option is organic high-potassium liquid feed every fortnight during
      growth.
    applicability:
      conditions: RHS UK peach guidance; system and stage specified in statement.
    evidence:
    - source_id: rhs-peach
      relation: supports
      locator: Feeding
    quantity:
      property: feeding_interval
      unit: day
      value: 14
      basis: Application interval only; concentration must follow product directions.
  - id: pollinate
    kind: recommendation
    statement: In UK greenhouse peaches, dab each flower centre with a small brush over several dry, sunny
      days.
    applicability:
      conditions: RHS UK peach guidance; system and stage specified in statement.
    evidence:
    - source_id: rhs-peach
      relation: supports
      locator: Improving the crop
  - id: set
    kind: recommendation
    statement: Poor fruit set can follow blossom frost or poor pollination.
    applicability:
      conditions: RHS UK peach guidance; system and stage specified in statement.
    evidence:
    - source_id: rhs-peach
      relation: supports
      locator: Problem Solving
  - id: frost
    kind: recommendation
    statement: For forecast blossom frost, support an overnight cover clear of flowers and remove it by
      day.
    applicability:
      conditions: RHS UK peach guidance; system and stage specified in statement.
    evidence:
    - source_id: rhs-peach
      relation: supports
      locator: Protecting from frost
  - id: prune
    kind: recommendation
    statement: RHS restricts peach pruning to spring or summer to reduce disease risk.
    applicability:
      conditions: RHS UK peach guidance; system and stage specified in statement.
    evidence:
    - source_id: rhs-peach
      relation: supports
      locator: Pruning And Training
---

# Peach care decisions in the UK

This decision guide supports [peach](../crops/peach.md) planning in the UK. It is not a complete potting or greenhouse-control procedure. Resolve exact stock, potting depth, drainage construction, support and local winter protection with the nursery before planting.

<a id="pot"></a>
For compact peaches, use a container at least 45 cm wide and deep with loam-based potting compost.[^rhs-peach]

<a id="water"></a>
Keep potted trees evenly moist during growth and maintain free drainage, especially in winter.[^rhs-peach]

<a id="feed"></a>
One container-feeding option is organic high-potassium liquid feed every fortnight during growth.[^rhs-peach]

Select the fertilizer product and use its concentration instructions; the interval is not a dose. Record medium and product, rather than copying a ground fertilizer rate into a container.

## Flowering and investigation

<a id="pollinate"></a>
In UK greenhouse peaches, dab each flower centre with a small brush over several dry, sunny days.[^rhs-peach]

<a id="set"></a>
Poor fruit set can follow blossom frost or poor pollination.[^rhs-peach]

<a id="frost"></a>
For forecast blossom frost, support an overnight cover clear of flowers and remove it by day.[^rhs-peach]

Editorial task walk: distinguish no flowers, flowers without subsequent fruit, and fruit formed then lost. For the middle case, record flowering dates, observed frost, cover use and access by pollinators. Those observations support choosing protection or hand-pollination at the next suitable flowering opportunity; they do not prove one cause. Record later set separately and seek diagnosis if it remains unexplained. Do not expect frost-killed flowers to recover through pollination.

## Training boundary

<a id="prune"></a>
RHS restricts peach pruning to spring or summer to reduce disease risk.[^rhs-peach]

UGA's winter-pruning advice differs; [source notes](../sources/peach-research.md) retain that disagreement. This guide provides no cutting sequence. Obtain instructions for the actual fan, bush or compact form before pruning. Fruit thinning, leaf-curl prevention, repotting, greenhouse temperature/ventilation and a full disease differential remain priority research tasks. The supported [harvest action](../procedures/harvest-peaches.md) can be followed once fruit reaches the described stage.


[^rhs-peach]: [RHS Advice Team — How to grow peaches](https://www.rhs.org.uk/fruit/peaches/grow-your-own).

For cultivar selection beyond this UK scope, consult the [Kawanakajima Hakuto pollen requirement](../cultivars/kawanakajima-hakuto-peach.md#pollen); hand pollination still requires an appropriate pollen source.
