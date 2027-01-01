---
type: Cultivar
title: Chorus cabbage (コーラス)
description: Named Japanese cabbage material with source-specific maturity and applicability limits.
status: draft
sources:
- id: takii-chorus-release
  title: Takii Seed — Chorus release, 18 June 2008
  resource: https://www.takii.co.jp/info/news_080618.html
- id: takii-chorus-2008
  title: Katsuhisa Ookita, Takii Ibaraki Research Farm — Chorus, Takii Saizensen summer 2008, pp. 9–10
  resource: https://www.takii.co.jp/tsk/bn/pdf/20080609.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: descriptive
    statement: Takii’s 2008 release describes Chorus as an F1 between quality-type and Green Ball-type
      cabbage material.
    applicability:
      conditions: Historical Japanese supplier guidance, summer/June 2008; regional categories are source-defined,
        not global climate equivalents.
    evidence:
    - source_id: takii-chorus-release
      relation: supports
      locator: Opening cultivar-parentage paragraph
  - id: maturity
    kind: descriptive
    statement: The release gives Chorus harvest at 60–65 days after transplanting, with heads around 1.0–1.3
      kg.
    applicability:
      conditions: Historical Japanese supplier guidance, summer/June 2008; regional categories are source-defined,
        not global climate equivalents.
    evidence:
    - source_id: takii-chorus-release
      relation: supports
      locator: 主な特長, third bullet
  - id: spacing
    kind: descriptive
    statement: Ookita’s 2008 field guidance gives Chorus a within-row plant spacing of 27–35 cm.
    applicability:
      conditions: Historical Japanese supplier guidance, summer/June 2008; regional categories are source-defined,
        not global climate equivalents.
    evidence:
    - source_id: takii-chorus-2008
      relation: supports
      locator: Printed p. 10, 栽植密度
  - id: cool-season
    kind: descriptive
    statement: For Japan’s cool-region category, the 2008 Chorus schedule gives sowing from mid-March
      to early July and harvest from early July through October.
    applicability:
      conditions: Historical Japanese supplier guidance, summer/June 2008; regional categories are source-defined,
        not global climate equivalents.
    evidence:
    - source_id: takii-chorus-2008
      relation: supports
      locator: Printed p. 10, 適作型, row 1
  - id: intermediate-season
    kind: descriptive
    statement: For Japan’s intermediate-region category, the 2008 Chorus schedule gives sowing from mid-July
      to early August and harvest from late October through November.
    applicability:
      conditions: Historical Japanese supplier guidance, summer/June 2008; regional categories are source-defined,
        not global climate equivalents.
    evidence:
    - source_id: takii-chorus-2008
      relation: supports
      locator: Printed p. 10, 適作型, row 2
  - id: warm-season
    kind: descriptive
    statement: For Japan’s warm-region category, the 2008 Chorus schedule gives sowing from late July
      to mid-August and harvest from late October to early December.
    applicability:
      conditions: Historical Japanese supplier guidance, summer/June 2008; regional categories are source-defined,
        not global climate equivalents.
    evidence:
    - source_id: takii-chorus-2008
      relation: supports
      locator: Printed p. 10, 適作型, row 3
  relations:
  - predicate: cultivar_of
    target: /crops/cabbage.md
---

# Chorus cabbage (コーラス)

Named material within [heading cabbage](../crops/cabbage.md). Supplier descriptions are not independent field validation.

<a id="material"></a>
Takii’s 2008 release describes Chorus as an F1 between quality-type and Green Ball-type cabbage material.[^takii-chorus-release]

<a id="maturity"></a>
The release gives Chorus harvest at 60–65 days after transplanting, with heads around 1.0–1.3 kg.[^takii-chorus-release]

<a id="spacing"></a>
Ookita’s 2008 field guidance gives Chorus a within-row plant spacing of 27–35 cm.[^takii-chorus-2008]

<a id="cool-season"></a>
For Japan’s cool-region category, the 2008 Chorus schedule gives sowing from mid-March to early July and harvest from early July through October.[^takii-chorus-2008]

<a id="intermediate-season"></a>
For Japan’s intermediate-region category, the 2008 Chorus schedule gives sowing from mid-July to early August and harvest from late October through November.[^takii-chorus-2008]

<a id="warm-season"></a>
For Japan’s warm-region category, the 2008 Chorus schedule gives sowing from late July to mid-August and harvest from late October to early December.[^takii-chorus-2008]

## Using this information

These historical ranges describe a seasonal envelope, not every sowing date paired with every harvest date. Confirm current packet and local timing; do not assign a distant city to a Japanese region solely from its temperature label. Days begin at transplanting. Head mass is a supplier estimate, not household yield or bag performance. Row spacing, exact transplant stage, complete nutrition and container dimensions remain unresolved; do not combine the plant interval with another source’s row width as though tested together.

The [bag comparison](../guides/cabbage-takii-bags.md) records why a cultivar name alone does not settle container volume, medium or nutrition. See the [source review](../sources/cabbage-japanese-cultivars-research.md) for inspected material and remaining decisions.

[^takii-chorus-release]: [Takii Seed — Chorus release, 18 June 2008](https://www.takii.co.jp/info/news_080618.html).

[^takii-chorus-2008]: [Katsuhisa Ookita, Takii Ibaraki Research Farm — Chorus, Takii Saizensen summer 2008, pp. 9–10](https://www.takii.co.jp/tsk/bn/pdf/20080609.pdf).
