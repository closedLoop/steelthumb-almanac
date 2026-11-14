---
type: Procedure
title: Plant a young fig in a container
description: Initial RHS container choice with a separately attributed nursery-depth instruction.
status: draft
sources:
- id: rhs-fig
  title: RHS Advice Team — How to grow figs
  resource: https://www.rhs.org.uk/fruit/figs/grow-your-own
- id: uc-slo-fig
  title: Linda Robertson, UC Master Gardeners of San Luis Obispo County — Fig Cultural Practices
  resource: https://ucanr.edu/site/uc-master-gardeners-san-luis-obispo-county/figs
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pot
    kind: recommendation
    statement: For a young fig, start with a pot about 30 cm wide and deep and peat-free, soil-based compost.
    applicability:
      conditions: RHS UK home-garden figs; young container-grown tree, with local cultivar and frost planning
        required.
    evidence:
    - source_id: rhs-fig
      relation: supports
      locator: Planting in a container
    quantity:
      property: initial_pot_width
      unit: cm
      value: 30
      basis: Approximate width and equal depth for young plant; not a mature-tree final volume.
  - id: site
    kind: recommendation
    statement: Place the pot in a warm, sunny, sheltered position.
    applicability:
      conditions: RHS UK home-garden figs; young container-grown tree, with local cultivar and frost planning
        required.
    evidence:
    - source_id: rhs-fig
      relation: supports
      locator: Planting; Planting in a container
  - id: depth
    kind: recommendation
    statement: UC San Luis Obispo recommends maintaining the nursery-container planting depth.
    applicability:
      conditions: California nursery-grown fig; used here as an explicit editorial transfer to UK container
        potting.
    evidence:
    - source_id: uc-slo-fig
      relation: supports
      locator: Culture — planting depth
  - id: water
    kind: recommendation
    statement: During hot, dry weather, check daily and water as needed for even moisture.
    applicability:
      conditions: RHS UK home-garden figs; young container-grown tree, with local cultivar and frost planning
        required.
    evidence:
    - source_id: rhs-fig
      relation: supports
      locator: Watering
    quantity:
      property: hot_dry_check_interval
      unit: day
      value: 1
      basis: Moisture inspection, not automatic daily irrigation.
  - id: drain
    kind: recommendation
    statement: Do not leave the container standing in a tray of water.
    applicability:
      conditions: RHS UK home-garden figs; young container-grown tree, with local cultivar and frost planning
        required.
    evidence:
    - source_id: rhs-fig
      relation: supports
      locator: Watering
  relations:
  - predicate: applies_to
    target: /crops/fig.md
---

# Plant a young fig in a container

Use an identified, locally suitable common-type [fig](../crops/fig.md), a draining container, the stated potting medium, water and a label. Editorial layout: one tree per pot. Inspect the actual rootball before selecting the initial pot; an already large or crowded nursery plant needs a size-specific decision, not forced placement in the example pot.

<a id="pot"></a>
For a young fig, start with a pot about 30 cm wide and deep and peat-free, soil-based compost.[^rhs-fig]

<a id="site"></a>
Place the pot in a warm, sunny, sheltered position.[^rhs-fig]

<a id="depth"></a>
UC San Luis Obispo recommends maintaining the nursery-container planting depth.[^uc-slo-fig]

<a id="water"></a>
During hot, dry weather, check daily and water as needed for even moisture.[^rhs-fig]

<a id="drain"></a>
Do not leave the container standing in a tray of water.[^rhs-fig]

Editorial potting sequence: check that drainage openings are clear, add enough medium to support the rootball at its existing surface level, remove the nursery container, place the plant, fill around it and water gently to settle the medium. Recheck settling and top up around the rootball as needed without covering its original surface. The RHS supplies container/medium and moisture guidance; the depth instruction comes from California and is a disclosed transfer, not one tested UK protocol.

Record stock, pot dimensions, medium and date. Observe moisture below the surface and drainage after watering, not just the appearance of the leaves. Continue with [feeding, protection and failure checks](../guides/fig-container-care.md). Fertilizer concentration requires the selected product label. Mature pot size, repotting/root-pruning technique and structural training require further guidance.

Do not import Georgia's deeper planting instruction for ground-grown bush training into this task. [Source boundary](../sources/fig-research.md).


[^rhs-fig]: [RHS Advice Team — How to grow figs](https://www.rhs.org.uk/fruit/figs/grow-your-own).
[^uc-slo-fig]: [Linda Robertson, UC Master Gardeners of San Luis Obispo County — Fig Cultural Practices](https://ucanr.edu/site/uc-master-gardeners-san-luis-obispo-county/figs).
