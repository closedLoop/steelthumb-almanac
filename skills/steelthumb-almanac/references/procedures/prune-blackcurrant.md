---
type: Procedure
title: Prune blackcurrants by age and regional method
description: Separate initial cutting from annual renewal of mature bushes.
status: draft
sources:
- id: rhs-black
  title: RHS — How to grow blackcurrants
  resource: https://www.rhs.org.uk/fruit/blackcurrants/grow-your-own
- id: ontario-black
  title: OMAFRA 22-033 — Growing Currants and Gooseberries for Home Gardens
  resource: https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: initial
    kind: recommendation
    statement: For newly planted dormant UK bushes, cut stems to one or two buds above ground.
    applicability:
      conditions: RHS UK guidance for ordinary multi-stemmed blackcurrant bushes, not standard-trained
        plants.
    evidence:
    - source_id: rhs-black
      relation: supports
      locator: Pruning and Training — Newly bought blackcurrants
    quantity:
      property: retained_buds_after_planting
      unit: bud
      min: 1
      max: 2
      basis: Dormant ordinary bushes only, not standards or an annual mature-bush cut.
  - id: ontario-renewal
    kind: recommendation
    statement: In late winter or early spring, Ontario retains 10–12 shoots, about half one-year-old,
      removing shoots older than three years near ground level.
    applicability:
      conditions: Mature blackcurrant bushes in Ontario; not redcurrant spur pruning.
    evidence:
    - source_id: ontario-black
      relation: supports
      locator: Pruning, PDF page 3
    quantity:
      property: retained_mature_shoots
      unit: shoot
      min: 10
      max: 12
      basis: Typical mature bush; source allows more with very good vigour.
  - id: uk-renewal
    kind: recommendation
    statement: For bushes aged four years or more, RHS removes up to one-third of the oldest stems each
      winter.
    applicability:
      conditions: RHS UK guidance for ordinary multi-stemmed blackcurrant bushes, not standard-trained
        plants.
    evidence:
    - source_id: rhs-black
      relation: supports
      locator: Pruning and Training — Established bushes
    quantity:
      property: maximum_old_stem_fraction_removed
      unit: fraction
      value: 0.3333333333333333
      basis: Established age four or older; not a requirement to cut exactly one-third.
  - id: young
    kind: recommendation
    statement: During the first three years, lightly remove weak or low shoots if growth is strong; if
      weak, cut at least half the shoots to the base.
    applicability:
      conditions: RHS ordinary young blackcurrant bushes, autumn or winter; standards excluded.
    quantity:
      property: weak_bush_minimum_shoot_fraction_cut
      unit: fraction
      value: 0.5
      basis: At least half, only weak-growth branch in first three years; not routine removal from vigorous
        bushes.
    evidence:
    - source_id: rhs-black
      relation: supports
      locator: Pruning and Training — In the first three years after planting
  relations:
  - predicate: applies_to
    target: /crops/blackcurrant.md
---

# Prune blackcurrants by age and regional method

Identify the plant as an ordinary blackcurrant bush and record planting year. Have sharp secateurs and tools suited to thicker stems. The establishment cut is not an annual recipe for mature fruiting bushes.

<a id="initial"></a>
For newly planted dormant UK bushes, cut stems to one or two buds above ground.[^rhs-black]

<a id="ontario-renewal"></a>
In late winter or early spring, Ontario retains 10–12 shoots, about half one-year-old, removing shoots older than three years near ground level.[^ontario-black]

<a id="uk-renewal"></a>
For bushes aged four years or more, RHS removes up to one-third of the oldest stems each winter.[^rhs-black]

Choose the appropriate age and regional branch. These are different renewal instructions, not cumulative operations: do not first remove the UK fraction and then cut further merely to reach the Ontario count. For a young bush use the stage-specific branch below.

<a id="young"></a>
During the first three years, lightly remove weak or low shoots if growth is strong; if weak, cut at least half the shoots to the base.[^rhs-black]

Editorial work sequence: inspect the bush before cutting, mark old versus recent shoots, choose the regional method and remove only the selected stems. If shoot ages cannot be distinguished, seek a nursery demonstration rather than guessing a whole-bush cut. Record retained shoots and subsequent new growth and flowering. Refer swollen buds to the [care procedure](care-for-blackcurrant.md#buds) instead of assuming every poorly cropping stem is simply old.

Standards, severe renovation and summer mechanical pruning remain outside the documented task. The Finnish pruning publication located during research has no accessible full text in its repository record and supplies no adopted method. [Crop](../crops/blackcurrant.md) · [Sources](../sources/blackcurrant-research.md).


[^rhs-black]: [RHS — How to grow blackcurrants](https://www.rhs.org.uk/fruit/blackcurrants/grow-your-own).
[^ontario-black]: [OMAFRA 22-033 — Growing Currants and Gooseberries for Home Gardens](https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf).
