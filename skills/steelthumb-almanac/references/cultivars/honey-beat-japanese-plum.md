---
type: Cultivar
title: Honey Beat Japanese plum
description: Japanese breeder guidance on pollen requirements and ripening damage.
status: draft
sources:
- id: naro-release
  title: NARO — Honey Beat research release, 25 January 2018
  resource: https://www.naro.go.jp/publicity_report/press/laboratory/nifts/079312.html
- id: naro-beat
  title: NARO — ハニービート cultivar account
  resource: https://www.naro.go.jp/collab/breed/0400/0409/077925.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: NARO bred Honey Beat (ハニービート) as a Japanese plum cultivar.
    applicability:
      conditions: Original Japanese breeder account, published 2018; no current stock availability inferred.
    evidence:
    - source_id: naro-release
      relation: supports
      locator: Points; cultivar development and characteristics
  - id: incompatibility
    kind: descriptive
    statement: Honey Beat is self-incompatible; NARO excludes Kiyo (貴陽) and Komatsu sumomo (小松すもも) from
      its suggested Japanese major-cultivar pollen donors.
    applicability:
      conditions: Breeder advisory; source category does not prove every unnamed or overseas cultivar
        compatible.
    evidence:
    - source_id: naro-beat
      relation: supports
      locator: Main characteristics — self-incompatibility bullet
  - id: cracking
    kind: descriptive
    statement: NARO warns that abundant rain during Honey Beat ripening may increase cracking, associated
      with concentric markings near the fruit stalk.
    applicability:
      conditions: Cultivar-specific possible susceptibility, not a diagnosis of every crack.
    evidence:
    - source_id: naro-release
      relation: supports
      locator: Cultivation cautions; glossary entries 7–8
  relations:
  - predicate: cultivar_of
    target: /crops/japanese-plum.md
---

# Honey Beat Japanese plum

<a id="identity"></a>
NARO bred Honey Beat (ハニービート) as a Japanese plum cultivar.[^naro-release]

<a id="incompatibility"></a>
Honey Beat is self-incompatible; NARO excludes Kiyo (貴陽) and Komatsu sumomo (小松すもも) from its suggested Japanese major-cultivar pollen donors.[^naro-beat]

<a id="cracking"></a>
NARO warns that abundant rain during Honey Beat ripening may increase cracking, associated with concentric markings near the fruit stalk.[^naro-release]

Use with the [Japanese plum hub](../crops/japanese-plum.md). Retain the Japanese label when buying nursery material; establish rootstock and local suitability. Obtain a named compatible donor and verify local flowering overlap before planting. The breeder's major-cultivar category is not an unrestricted compatibility list, and reciprocal donor ability is not inferred.

Editorial observation: distinguish flowers without set from fruit cracking near harvest. Record donor bloom, pollen access, rainfall and damage separately. Seek local diagnosis for lesions or decay; do not label all concentric marks an infection or infer a spray treatment. Recheck later fruit and compare rain exposure as observations only.

The [Japanese pollination guide](../guides/japanese-plum-pollination-japan.md) explains how to read a separate regional table; it does not add Honey Beat to that table. Full establishment, training, container, harvest-color and regional climate routes remain unresolved. [Source review](../sources/japanese-plum-japan-research.md).


[^naro-release]: [NARO — Honey Beat research release, 25 January 2018](https://www.naro.go.jp/publicity_report/press/laboratory/nifts/079312.html).
[^naro-beat]: [NARO — ハニービート cultivar account](https://www.naro.go.jp/collab/breed/0400/0409/077925.html).
