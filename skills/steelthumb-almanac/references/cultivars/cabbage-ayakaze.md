---
type: Cultivar
title: Ayakaze cabbage (彩風)
description: Named Japanese cabbage material with source-specific maturity and applicability limits.
status: draft
sources:
- id: takii-ayakaze
  title: Takii Seed — Ayakaze cultivar catalog, undated
  resource: https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000030
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: type
    kind: descriptive
    statement: Takii describes Ayakaze as a medium-early winter-head type with a flattened-round head.
    applicability:
      conditions: Takii Ayakaze catalog; suitable Japanese production season, not a bag trial or global
        calendar.
    evidence:
    - source_id: takii-ayakaze
      relation: supports
      locator: Headline and 特長
  - id: maturity
    kind: descriptive
    statement: Takii gives 70–75 days from transplanting to harvest when Ayakaze is grown in its suitable
      season.
    applicability:
      conditions: Takii Ayakaze catalog; suitable Japanese production season, not a bag trial or global
        calendar.
    evidence:
    - source_id: takii-ayakaze
      relation: supports
      locator: 特長, second bullet
  - id: nutrition-caution
    kind: descriptive
    statement: Takii warns that excessive early outer-leaf growth can produce oversized, poorly firmed
      heads; it favors restrained basal fertilizer and later feeding for Ayakaze.
    applicability:
      conditions: Takii Ayakaze catalog; suitable Japanese production season, not a bag trial or global
        calendar.
    evidence:
    - source_id: takii-ayakaze
      relation: supports
      locator: 栽培の要点
  relations:
  - predicate: cultivar_of
    target: /crops/cabbage.md
---

# Ayakaze cabbage (彩風)

Named material within [heading cabbage](../crops/cabbage.md). Supplier descriptions are not independent field validation.

<a id="type"></a>
Takii describes Ayakaze as a medium-early winter-head type with a flattened-round head.[^takii-ayakaze]

<a id="maturity"></a>
Takii gives 70–75 days from transplanting to harvest when Ayakaze is grown in its suitable season.[^takii-ayakaze]

<a id="nutrition-caution"></a>
Takii warns that excessive early outer-leaf growth can produce oversized, poorly firmed heads; it favors restrained basal fertilizer and later feeding for Ayakaze.[^takii-ayakaze]

## Using this information

The maturity interval begins at transplanting, not sowing. The fertilizer caution is qualitative: no product, analysis, dose or timing is supplied here. Resolve these for the actual soil or medium before applying it. The catalog calendar was inspected, but no precise planting dates are adopted from its graphic. Do not treat the winter-head category as a universal winter planting instruction.

The [bag comparison](../guides/cabbage-takii-bags.md) records why a cultivar name alone does not settle container volume, medium or nutrition. See the [source review](../sources/cabbage-japanese-cultivars-research.md) for inspected material and remaining decisions.

[^takii-ayakaze]: [Takii Seed — Ayakaze cultivar catalog, undated](https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000030).
