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
- id: martat-currants
  title: Martat — Herukoiden kasvatus
  resource: https://www.martat.fi/puutarha/hyotykasvit/puutarhamarjat/herukoiden-kasvatus/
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
  - id: finland-timing
    kind: recommendation
    statement: Martat recommends pruning established bushes before spring budbreak or immediately after
      autumn harvest.
    applicability:
      conditions: Finnish home-garden currant advice applied to ordinary established blackcurrant bushes;
        not standards, planting cuts or a cultivar trial.
    evidence:
    - source_id: martat-currants
      relation: supports
      locator: Hoito — pruning paragraphs 2–3
  - id: finland-renewal
    kind: recommendation
    statement: Remove dead, poor and ground-trailing branches; periodically thin oldest shoots at ground
      level, retaining about 20 shoots.
    applicability:
      conditions: Finnish home-garden currant advice applied to ordinary established blackcurrant bushes;
        not standards, planting cuts or a cultivar trial.
    evidence:
    - source_id: martat-currants
      relation: supports
      locator: Hoito — pruning paragraphs 2–3
    quantity:
      property: retained_shoots
      value: 20
      unit: shoot
      basis: Approximate mature-bush target in Finnish advisory guidance, not Ontario target or annual
        removal count.
  - id: finland-neglected
    kind: recommendation
    statement: For long-neglected bushes, spread shoot removal across several years.
    applicability:
      conditions: Finnish home-garden currant advice applied to ordinary established blackcurrant bushes;
        not standards, planting cuts or a cultivar trial.
    evidence:
    - source_id: martat-currants
      relation: supports
      locator: Hoito — pruning paragraphs 2–3
  - id: finland-initial
    kind: recommendation
    statement: At planting, Martat cuts shoots 15–20 cm above ground, just above a healthy bud.
    applicability:
      conditions: Finnish advisory establishment cut for ordinary nursery bushes; not mature renewal or
        standard-trained plants.
    evidence:
    - source_id: martat-currants
      relation: supports
      locator: Istutus
    quantity:
      property: initial_cut_height
      unit: cm
      min: 15
      max: 20
      basis: Height above finished soil; one establishment cut, not annual renewal height.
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

## Finnish establishment cut

<a id="finland-initial"></a>
At planting, Martat cuts shoots 15–20 cm above ground, just above a healthy bud.[^martat-currants]

This belongs to the [Finnish planting branch](plant-blackcurrant.md#finland-depth). Choose it instead of the UK bud-count method; neither initial cut is an annual mature-bush prescription.

## Finnish advisory branch

Use this branch only after checking local suitability and bush stage. It adds home-garden advice to the historical Finnish cultivar descriptions; it is not a Mikael or Marski performance trial.

<a id="finland-timing"></a>
Martat recommends pruning established bushes before spring budbreak or immediately after autumn harvest.[^martat-currants]

<a id="finland-renewal"></a>
Remove dead, poor and ground-trailing branches; periodically thin oldest shoots at ground level, retaining about 20 shoots.[^martat-currants]

<a id="finland-neglected"></a>
For long-neglected bushes, spread shoot removal across several years.[^martat-currants]

The Finnish retained count differs from Ontario's. Do not average the counts or apply both sequentially. Plant age, cultivar vigour and site are inputs to local selection; this source comparison does not establish which target performs better. When age or condition is unclear, obtain a local demonstration before substantial removal. Record the selected branch, stems retained and later growth/fruiting separately from the intended outcome.

[Inspection record](../sources/blackcurrant-finnish-home-pruning-research.md). Finnish planting now has a linked ground branch. Routine [care](care-for-blackcurrant.md#finland-water) and [harvest](harvest-blackcurrant.md#finland-pick) have scoped additions; quantified nutrition and container overwintering remain open.

Standards, severe renovation and summer mechanical pruning remain outside the documented task. The previously located Finnish research publication has no accessible full text in its repository record and supplies no adopted method; the advisory branch above uses a different, inspected source. [Crop](../crops/blackcurrant.md) · [Sources](../sources/blackcurrant-research.md).


[^rhs-black]: [RHS — How to grow blackcurrants](https://www.rhs.org.uk/fruit/blackcurrants/grow-your-own).
[^ontario-black]: [OMAFRA 22-033 — Growing Currants and Gooseberries for Home Gardens](https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf).

[^martat-currants]: [Martat — Herukoiden kasvatus](https://www.martat.fi/puutarha/hyotykasvit/puutarhamarjat/herukoiden-kasvatus/).
