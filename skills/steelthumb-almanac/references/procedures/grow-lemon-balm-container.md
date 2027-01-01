---
type: Procedure
title: Grow lemon balm in a container
description: Establish a purchased plant, maintain moisture and manage seed spread.
status: draft
sources:
- id: rhs-lemon-balm
  title: RHS Advice Team — How to Grow Lemon Balm; date unspecified
  resource: https://www.rhs.org.uk/herbs/lemon-balm/grow-your-own
- id: illinois-lemon-balm
  title: Illinois Extension — Lemon Balm; date unspecified
  resource: https://extension.illinois.edu/herbs/lemon-balm
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Spring is an ideal UK planting time for purchased lemon balm; choose sun or partial shade
      and avoid waterlogged sites.
    applicability:
      conditions: RHS UK lemon-balm guidance, purchased outdoor-ready Melissa officinalis; container route.
    evidence:
    - source_id: rhs-lemon-balm
      relation: supports
      locator: Planting
  - id: pot
    kind: recommendation
    statement: Use a pot at least 25 cm wide and deep with peat-free soil-based compost.
    applicability:
      conditions: RHS UK lemon-balm guidance, purchased outdoor-ready Melissa officinalis; container route.
    evidence:
    - source_id: rhs-lemon-balm
      relation: supports
      locator: Planting, container sentence
    quantity:
      property: minimum_pot_width_and_depth
      unit: cm
      value: 25
      basis: Source minimum geometry; plant count not specified.
  - id: water
    kind: recommendation
    statement: Water container lemon balm to keep its compost evenly moist.
    applicability:
      conditions: RHS UK lemon-balm guidance, purchased outdoor-ready Melissa officinalis; container route.
    evidence:
    - source_id: rhs-lemon-balm
      relation: supports
      locator: Plant Care, opening paragraph
  - id: seed
    kind: recommendation
    statement: Remove lemon-balm flowering stalks before seed set to limit self-seeding.
    applicability:
      conditions: Illinois lemon-balm guidance; applies to seed-producing stock, not a claim about every
        cultivar.
    evidence:
    - source_id: illinois-lemon-balm
      relation: supports
      locator: 'Growing: Perennial'
  - id: winter
    kind: recommendation
    statement: Cold soggy winter conditions can rot lemon-balm roots; shelter pots from excessive rain.
    applicability:
      conditions: RHS UK lemon-balm guidance, purchased outdoor-ready Melissa officinalis; container route.
    evidence:
    - source_id: rhs-lemon-balm
      relation: supports
      locator: Problem Solving
  - id: seasonal
    kind: descriptive
    statement: Lemon balm naturally dies back in autumn as temperatures fall, with growth returning in
      spring.
    applicability:
      conditions: RHS UK seasonal pattern; not proof that an individual declining plant is healthy.
    evidence:
    - source_id: rhs-lemon-balm
      relation: supports
      locator: Harvesting, second paragraph
  relations:
  - predicate: applies_to
    target: /crops/lemon-balm.md
---

# Grow lemon balm in a container

Start with labeled [lemon balm](../crops/lemon-balm.md) already acclimated to outdoor conditions. Provide a pot with drainage holes, potting medium and room to inspect both the plant and nearby ground.

<a id="site"></a>
Spring is an ideal UK planting time for purchased lemon balm; choose sun or partial shade and avoid waterlogged sites.[^rhs-lemon-balm]

<a id="pot"></a>
Use a pot at least 25 cm wide and deep with peat-free soil-based compost.[^rhs-lemon-balm]

<a id="water"></a>
Water container lemon balm to keep its compost evenly moist.[^rhs-lemon-balm]

Editorial planting implementation: start with one plant per pot, remove its nursery container, position the root ball at its existing soil level and settle the medium around it. Plant count and planting depth are practical adaptations, not tested settings in these passages. Check actual medium before watering and allow excess water to drain. No fixed irrigation volume, fertilizer dose or permanent pot-size recommendation is supplied; use medium/product guidance and inspect developing root crowding.

## Manage spread and inspect change

<a id="seed"></a>
Remove lemon-balm flowering stalks before seed set to limit self-seeding.[^illinois-lemon-balm]

<a id="winter"></a>
Cold soggy winter conditions can rot lemon-balm roots; shelter pots from excessive rain.[^rhs-lemon-balm]

<a id="seasonal"></a>
Lemon balm naturally dies back in autumn as temperatures fall, with growth returning in spring.[^rhs-lemon-balm]

Editorial containment check: a container does not catch all shed seed. Inspect flower development and neighbouring ground, record any escaped seedlings and remove unwanted plants while identity is clear. Do not assume ordinary species seed will reproduce a named cultivar's claimed sterility.

Distinguish normal seasonal dieback from decline while the plant should be growing, especially where medium stays wet or leaves show lesions. Inspect drainage and recent care; obtain local diagnosis for unexplained losses rather than treating every yellow leaf as winter dormancy. Record any change and subsequent growth. Winter rain shelter alone does not establish frost protection in Ontario or Sweden.

Use [harvest guidance](harvest-lemon-balm.md) when leafy growth is present. Use the separate [division task](divide-lemon-balm.md) for clump multiplication. Renewal cutting and pest treatment still need separate complete procedures; no drastic cut is prescribed merely because the plant looks untidy. [Sources](../sources/lemon-balm-research.md).


[^rhs-lemon-balm]: [RHS Advice Team — How to Grow Lemon Balm; date unspecified](https://www.rhs.org.uk/herbs/lemon-balm/grow-your-own).
[^illinois-lemon-balm]: [Illinois Extension — Lemon Balm; date unspecified](https://extension.illinois.edu/herbs/lemon-balm).
