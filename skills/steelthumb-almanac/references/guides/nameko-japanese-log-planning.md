---
type: Guide
title: Plan Japanese nameko logs and plug inoculation
description: Wood, seasonal planning and matched tool distinctions with missing depth
  and strain-range conflict retained.
status: draft
sources:
- id: kinokkusu-nameko
  title: Kinokkusu — なめこの自然栽培・原木栽培法(長木); revision unspecified
  resource: https://www.kinokkusu.co.jp/saibai/sa-g-name.html
- id: kinokkusu-nameko-products
  title: Kinokkusu — なめこの品種; revision unspecified
  resource: https://www.kinokkusu.co.jp/shouhin/s-k-name.html
- id: kinokkusu-log-tools
  title: Kinokkusu — 原木栽培用接種器具; revision unspecified
  resource: https://www.kinokkusu.co.jp/shouhin/s-g-kigu.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: wood-size
    kind: descriptive
    statement: Kinokkusu describes logs about 1–2 m long and 10–25 cm thick as manageable,
      without requiring a fixed length.
    applicability:
      conditions: Kinokkusu Japanese outdoor nameko log planning; exact delivered
        strain, wood and local seasons require confirmation. Not the Field & Forest
        protocol.
    evidence:
    - source_id: kinokkusu-nameko
      relation: supports
      locator: Section 2
  - id: cut-season
    kind: descriptive
    statement: The supplier cuts wood between autumn leaf coloration and spring bud
      emergence.
    applicability:
      conditions: Kinokkusu Japanese outdoor nameko log planning; exact delivered
        strain, wood and local seasons require confirmation. Not the Field & Forest
        protocol.
    evidence:
    - source_id: kinokkusu-nameko
      relation: supports
      locator: Section 2
  - id: inoculation-season
    kind: descriptive
    statement: Autumn-cut logs are inoculated before snowfall; winter-to-early-spring
      logs by about May.
    applicability:
      conditions: Kinokkusu Japanese outdoor nameko log planning; exact delivered
        strain, wood and local seasons require confirmation. Not the Field & Forest
        protocol.
    evidence:
    - source_id: kinokkusu-nameko
      relation: supports
      locator: Section 3
  - id: one-metre-count
    kind: descriptive
    statement: For the illustrated 1 m log, the approximate inoculation count is log
      thickness in centimetres multiplied by four.
    applicability:
      conditions: Kinokkusu Japanese outdoor nameko log planning; exact delivered
        strain, wood and local seasons require confirmation. Not the Field & Forest
        protocol.
    evidence:
    - source_id: kinokkusu-nameko
      relation: supports
      locator: Section 3, inoculation diagram caption and count formula
  - id: plug-size
    kind: descriptive
    statement: The nameko product page specifies plugs 8.5 mm thick and 18 mm long.
    applicability:
      conditions: Kinokkusu Japanese outdoor nameko log planning; exact delivered
        strain, wood and local seasons require confirmation. Not the Field & Forest
        protocol.
    evidence:
    - source_id: kinokkusu-nameko-products
      relation: supports
      locator: 販売品目, 種駒サイズ
  - id: plug-bit
    kind: descriptive
    statement: The tool catalogue lists 8.5 mm drill bits for plugs and 12 mm bits
      for loose spawn.
    applicability:
      conditions: Kinokkusu Japanese outdoor nameko log planning; exact delivered
        strain, wood and local seasons require confirmation. Not the Field & Forest
        protocol.
    evidence:
    - source_id: kinokkusu-log-tools
      relation: supports
      locator: キリ
  - id: n108
    kind: descriptive
    statement: N108 is listed for natural log cultivation with a 6–10°C fruiting range.
    applicability:
      conditions: Kinokkusu Japanese outdoor nameko log planning; exact delivered
        strain, wood and local seasons require confirmation. Not the Field & Forest
        protocol.
    evidence:
    - source_id: kinokkusu-nameko-products
      relation: supports
      locator: 自然栽培用, N108
  - id: n109-conflict
    kind: descriptive
    statement: N109 has an 8–13°C fruiting range on the cultivation page and 8–12°C
      on the product page.
    applicability:
      conditions: Undated Kinokkusu pages inspected 2027-01-01; unresolved source-version
        difference, not two verified performance trials.
    evidence:
    - source_id: kinokkusu-nameko
      relation: supports
      locator: Opening strain table, N109
    - source_id: kinokkusu-nameko-products
      relation: supports
      locator: 自然栽培用, N109
---

# Plan Japanese nameko logs and plug inoculation

Use this guide to plan the Kinokkusu route for [cultivated nameko](../crops/nameko.md). It closes several material-selection questions but does not replace a delivered-lot inoculation instruction. Record strain, batch, wood identity, dimensions and cutting date. Resolve local outdoor suitability and sourcing before purchase.

## Wood and timing

<a id="wood-size"></a>
Kinokkusu describes logs about 1–2 m long and 10–25 cm thick as manageable, without requiring a fixed length.[^kinokkusu-nameko]

<a id="cut-season"></a>
The supplier cuts wood between autumn leaf coloration and spring bud emergence.[^kinokkusu-nameko]

<a id="inoculation-season"></a>
Autumn-cut logs are inoculated before snowfall; winter-to-early-spring logs by about May.[^kinokkusu-nameko]

<a id="one-metre-count"></a>
For the illustrated 1 m log, the approximate inoculation count is log thickness in centimetres multiplied by four.[^kinokkusu-nameko]

The formula is an approximate count for the stated example, not a complete layout for every length. The original diagram shows staggered positions. Do not treat its projected image as a scale drawing or silently extend the formula to a 2 m log. Obtain a supplier layout matched to the actual log and plug count. Japanese snowfall and May are regional seasonal context, not global calendar deadlines. Confirm the wood species and local timing with the supplier before cutting or inoculating.

## Match plugs and tools

<a id="plug-size"></a>
The nameko product page specifies plugs 8.5 mm thick and 18 mm long.[^kinokkusu-nameko-products]

<a id="plug-bit"></a>
The tool catalogue lists 8.5 mm drill bits for plugs and 12 mm bits for loose spawn.[^kinokkusu-log-tools]

Plug length is not drilling depth. The catalogue distinguishes tools with and without stops but does not give the required stop depth here. Before drilling, obtain the delivered plug's hole-depth, insertion/flush-position and sealing instructions. Do not borrow the Field & Forest bit, hole depth or waxing step and call the resulting combination Kinokkusu's tested method. A general wax listing does not establish that every plug requires wax.

## Keep strain ranges separate

<a id="n108"></a>
N108 is listed for natural log cultivation with a 6–10°C fruiting range.[^kinokkusu-nameko-products]

<a id="n109-conflict"></a>
N109 has an 8–13°C fruiting range on the cultivation page and 8–12°C on the product page.[^kinokkusu-nameko][^kinokkusu-nameko-products]

Ask the supplier which N109 range applies to the delivered lot; neither averaging the endpoints nor substituting N108 resolves the difference. These are supplier strain descriptions, not measured global climate envelopes. No botanical Cultivar entity is inferred from the commercial strain numbers.

## Handoff and investigation

After obtaining a complete matching inoculation instruction, follow the [Japanese seasonal management guide](nameko-japanese-log-management.md) for site, incubation stages and harvest-stage decisions. If plugs fail to establish, compare recorded cutting/inoculation dates, actual tool fit and log condition with the supplier's instructions. Ask for assessment before adding new holes or another culture; record any later response separately. This is an editorial investigation sequence, not a diagnosis or field outcome.

The full route still needs inoculation depth and physical insertion/sealing instructions, local moisture management and Kinokkusu-specific harvest detachment. Separate [Fukushima harvesting](../procedures/harvest-nameko-fukushima.md) and [Yamagata food preparation](../procedures/prepare-nameko-daikon.md) are available; neither closes this supplier’s missing inputs or validated storage endpoints. The existing guide preserves the different movement advice for Kinokkusu and Field & Forest logs. [Original-source inspection](../sources/nameko-japanese-research.md).

[^kinokkusu-nameko]: [Kinokkusu — なめこの自然栽培・原木栽培法(長木); revision unspecified](https://www.kinokkusu.co.jp/saibai/sa-g-name.html).
[^kinokkusu-nameko-products]: [Kinokkusu — なめこの品種; revision unspecified](https://www.kinokkusu.co.jp/shouhin/s-k-name.html).
[^kinokkusu-log-tools]: [Kinokkusu — 原木栽培用接種器具; revision unspecified](https://www.kinokkusu.co.jp/shouhin/s-g-kigu.html).
