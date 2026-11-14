---
type: Cultivar
title: Monmouth hazelnut
description: Rutgers nut-purpose selection with regional habit, bloom and tolerance evidence.
status: draft
sources:
- id: monmouth
  title: 'Rutgers Research — Hazelnuts: Monmouth'
  resource: https://research.rutgers.edu/agricultural-products/hazelnuts/monmouth
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: habit
    kind: descriptive
    statement: Rutgers describes Monmouth as moderately vigorous and somewhat spreading.
    applicability:
      conditions: Breeder description; no container-size inference.
    evidence:
    - source_id: monmouth
      relation: supports
      locator: Strengths & Qualities
  - id: bloom
    kind: descriptive
    statement: Monmouth has early-season bloom in the Rutgers New Jersey description.
    applicability:
      conditions: Relative regional bloom, not a global calendar.
    evidence:
    - source_id: monmouth
      relation: supports
      locator: Strengths & Qualities — pollination bullet
  - id: tolerance
    kind: descriptive
    statement: Rutgers describes Monmouth as having high quantitative tolerance to eastern filbert blight.
    applicability:
      conditions: Breeder regional description; not immunity or a guarantee against future strains.
    evidence:
    - source_id: monmouth
      relation: supports
      locator: Strengths & Qualities — EFB bullet
  relations:
  - predicate: cultivar_of
    target: /crops/european-hazelnut.md
---

# Monmouth hazelnut

<a id="habit"></a>
Rutgers describes Monmouth as moderately vigorous and somewhat spreading.[^monmouth]

<a id="bloom"></a>
Monmouth has early-season bloom in the Rutgers New Jersey description.[^monmouth]

<a id="tolerance"></a>
Rutgers describes Monmouth as having high quantitative tolerance to eastern filbert blight.[^monmouth]

## Choosing stock

This is a named European hazelnut selection for nut production. Obtain true-to-name nursery material and local disease/space advice; seed offspring do not establish the named clone. The [pairing guide](../guides/raritan-monmouth-pollination.md) records a supported New Jersey partner, with bloom overlap still needing local confirmation. Nursery availability, local yield and complete training/nutrition are unresolved.

Use the [European hazelnut hub](../crops/european-hazelnut.md) for regional establishment and handling references. Those routes are not a trial of this cultivar at the reader's site. Inspect suspected disease using the [EFB guide](../guides/hazelnut-eastern-filbert-blight-selection.md); investigate absent set separately from [empty shells](../guides/hazelnut-pollination-and-empty-nuts.md). Record later outcomes after any locally advised correction.

No cold-region limit, protected-system protocol or propagation authorization is supplied. [Source notes](../sources/rutgers-hazelnut-pair-research.md).


[^monmouth]: [Rutgers Research — Hazelnuts: Monmouth](https://research.rutgers.edu/agricultural-products/hazelnuts/monmouth).
