---
type: Cultivar
title: Broadview walnut
description: English-walnut selection with qualified fertility and habit information.
status: draft
sources:
- id: rhs-walnut
  title: RHS Advice Team — Walnuts
  resource: https://www.rhs.org.uk/nuts/walnuts
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fertility
    kind: descriptive
    statement: Broadview is partially self-fertile, with improved cropping from cross-pollination in RHS
      guidance.
    applicability:
      conditions: UK guidance; confirm compatible local flowering overlap.
    evidence:
    - source_id: rhs-walnut
      relation: supports
      locator: 'Cultivar selection: Broadview'
  - id: habit
    kind: descriptive
    statement: RHS describes Broadview as relatively compact and slow growing.
    applicability:
      conditions: Relative habit, not dwarf dimensions or suitability for pots.
    evidence:
    - source_id: rhs-walnut
      relation: supports
      locator: 'Cultivar selection: Broadview'
  relations:
  - predicate: cultivar_of
    target: /crops/english-walnut.md
---

# Broadview walnut

<a id="fertility"></a>
Broadview is partially self-fertile, with improved cropping from cross-pollination in RHS guidance.[^rhs-walnut]

<a id="habit"></a>
RHS describes Broadview as relatively compact and slow growing.[^rhs-walnut]

Obtain a nursery label naming both cultivar and rootstock, local expected size, and pollen requirements. No disease-resistance spectrum, guaranteed yield or time to first crop is adopted. Follow the [English-walnut hub](../crops/english-walnut.md) for establishment and care, and investigate missing flowers separately from flowers without nuts. [Source limits](../sources/english-walnut-research.md).


[^rhs-walnut]: [RHS Advice Team — Walnuts](https://www.rhs.org.uk/nuts/walnuts).
