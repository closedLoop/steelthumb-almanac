---
type: Cultivar
title: Ohisamacot apricot
description: Japanese fresh-fruit selection with explicit identity and regional limits.
status: draft
sources:
- id: naro-apricot-2014
  title: Hideaki Yaegaki and colleagues — New Apricot Cultivars Ohisamacot and Nikonicot, Bulletin NARO
    Institute of Fruit Tree Science 18:1–12 (2014)
  resource: https://www.naro.go.jp/publicity_report/publication/archive/files/kakenhou18-1nikoniko.pdf
- id: naro-ohisamacot
  title: NARO — おひさまコット cultivar profile
  resource: https://www.naro.go.jp/collab/breed/0400/0401/001347.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Ohisamacot (おひさまコット) is a Prunus armeniaca cultivar; its former Japanese name Sunnycot
      refers to a different selection from American Sunny Cot.
    applicability:
      conditions: Japanese NARO breeding report; Prunus armeniaca, cultivar-specific evidence, not ume.
    evidence:
    - source_id: naro-apricot-2014
      relation: supports
      locator: Summary and p. 3, 育成経過
  - id: region
    kind: descriptive
    statement: NARO reports confirmed Ohisamacot suitability in Nagano, Fukui, Saitama and Ibaraki, with
      insufficient confirmation in other regions.
    applicability:
      conditions: NARO breeder profile; not a guarantee at every site within these prefectures.
    evidence:
    - source_id: naro-ohisamacot
      relation: supports
      locator: 栽培適地
  - id: set
    kind: recommendation
    statement: Ohisamacot is self-compatible and requires appropriate thinning because of good fruit set.
    applicability:
      conditions: Ohisamacot breeder guidance; does not guarantee fruit set despite frost or poor pollen
        transfer.
    evidence:
    - source_id: naro-ohisamacot
      relation: supports
      locator: 主要特性, fourth bullet
  relations:
  - predicate: cultivar_of
    target: /crops/apricot.md
---

# Ohisamacot apricot

<a id="identity"></a>
Ohisamacot (おひさまコット) is a Prunus armeniaca cultivar; its former Japanese name Sunnycot refers to a different selection from American Sunny Cot.[^naro-apricot-2014]

<a id="region"></a>
NARO reports confirmed Ohisamacot suitability in Nagano, Fukui, Saitama and Ibaraki, with insufficient confirmation in other regions.[^naro-ohisamacot]

<a id="set"></a>
Ohisamacot is self-compatible and requires appropriate thinning because of good fruit set.[^naro-ohisamacot]

An [apricot](../crops/apricot.md) selection. Retain the Japanese nursery name, scion and rootstock separately. Do not import a Sunny Cot compatibility record without resolving which selection was tested.

## Decisions before growing

Use the [Japanese material and crop-load guide](../guides/apricot-japan-material-and-crop-load.md) for harvest-purpose selection and trial context. The [pollination guide](../guides/apricot-pollination-compatibility.md) distinguishes compatibility from successful pollen transfer and observed set. Missing fruit alone does not prove incompatibility: record bloom, weather and subsequent losses using the [care guide](../guides/apricot-care-and-fruit-set.md).

Rootstock-specific planting, training, container size, local bloom calendar and quantitative harvest maturity remain unresolved. Obtain nursery and regional guidance before applying the existing California planting or UK pot branches. No dwarf habit, hydroponic route or current nursery availability is established. [Research scope](../sources/apricot-japan-research.md).


[^naro-apricot-2014]: [Hideaki Yaegaki and colleagues — New Apricot Cultivars Ohisamacot and Nikonicot, Bulletin NARO Institute of Fruit Tree Science 18:1–12 (2014)](https://www.naro.go.jp/publicity_report/publication/archive/files/kakenhou18-1nikoniko.pdf).
[^naro-ohisamacot]: [NARO — おひさまコット cultivar profile](https://www.naro.go.jp/collab/breed/0400/0401/001347.html).
