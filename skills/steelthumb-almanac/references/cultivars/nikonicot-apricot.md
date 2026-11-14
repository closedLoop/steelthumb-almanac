---
type: Cultivar
title: Nikonicot apricot
description: Japanese apricot selection with a cultivar-specific crop-load caution.
status: draft
sources:
- id: naro-apricot-2014
  title: Hideaki Yaegaki and colleagues — New Apricot Cultivars Ohisamacot and Nikonicot, Bulletin NARO
    Institute of Fruit Tree Science 18:1–12 (2014)
  resource: https://www.naro.go.jp/publicity_report/publication/archive/files/kakenhou18-1nikoniko.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Nikonicot (ニコニコット) is a self-compatible Prunus armeniaca selection from Rival × Anzu Tsukuba
      5.
    applicability:
      conditions: Japanese NARO breeding report; Prunus armeniaca, cultivar-specific evidence, not ume.
    evidence:
    - source_id: naro-apricot-2014
      relation: supports
      locator: Summary; p. 3, 育成経過
  - id: load
    kind: recommendation
    statement: The breeders emphasize thinning Nikonicot because heavy cropping can leave its fruit small.
    applicability:
      conditions: Japanese NARO breeding report; Prunus armeniaca, cultivar-specific evidence, not ume.
    evidence:
    - source_id: naro-apricot-2014
      relation: supports
      locator: p. 9, 栽培上の留意点
  relations:
  - predicate: cultivar_of
    target: /crops/apricot.md
---

# Nikonicot apricot

<a id="identity"></a>
Nikonicot (ニコニコット) is a self-compatible Prunus armeniaca selection from Rival × Anzu Tsukuba 5.[^naro-apricot-2014]

<a id="load"></a>
The breeders emphasize thinning Nikonicot because heavy cropping can leave its fruit small.[^naro-apricot-2014]

Use the [apricot hub](../crops/apricot.md) and [Japanese material and crop-load guide](../guides/apricot-japan-material-and-crop-load.md). This is a separate cultivar from [Ohisamacot](ohisamacot-apricot.md); do not transfer the latter's nursery identity or regional suitability statement.

For small fruit, record retained crop load alongside moisture, tree condition and actual cultivar identity before choosing an intervention. The load caution is a candidate explanation, not a diagnosis of every small fruit. Compare subsequent size and losses after a locally supported adjustment; do not treat comparison with another tree as a controlled trial.

Planting, rootstock, training, container geometry and local harvest maturity need additional evidence. The crop-level [harvest task](../procedures/harvest-apricots.md) is an explicitly external advisory route, not a Nikonicot experiment. [Source notes](../sources/apricot-japan-research.md).


[^naro-apricot-2014]: [Hideaki Yaegaki and colleagues — New Apricot Cultivars Ohisamacot and Nikonicot, Bulletin NARO Institute of Fruit Tree Science 18:1–12 (2014)](https://www.naro.go.jp/publicity_report/publication/archive/files/kakenhou18-1nikoniko.pdf).
