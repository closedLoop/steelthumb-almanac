---
type: Procedure
title: Care for garlic chives and assess clump renewal
description: Recovery between cuts, nutrient inputs and investigation of declining leaf quality.
status: draft
sources:
- id: zennoh-nira
  title: ZEN-NOH Apron — ニラ, February 2022; supervised by 山崎弘一郎
  resource: https://apron-web.jp/garden/saien/10586/
- id: takii-hirohaba
  title: Takii — 広巾にら, catalog 00000405
  resource: https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000405
- id: takii-nira
  title: Takii Q&A 993 — Maintaining tender nira leaves
  resource: https://shop.takii.co.jp/s/qa/detail/993
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: feed
    kind: recommendation
    statement: ZEN-NOH topdresses with about 20 g/m² of 8-8-8 fertilizer roughly every four weeks after
      tillering starts, adjusting to growth.
    applicability:
      conditions: Japanese home-garden nira (Allium tuberosum); not a universal cultivar or climate prescription.
    evidence:
    - source_id: zennoh-nira
      relation: supports
      locator: 追肥
    quantity:
      property: fertilizer_product_area_rate
      unit: g/m2
      value: 20
      basis: 8-8-8 product, not grams of elemental nitrogen; approximately four-week interval.
  - id: recovery
    kind: recommendation
    statement: Takii’s Hirohaba guidance calls for watering, feeding, weeding and early flower-stem removal
      during recovery.
    applicability:
      conditions: Takii 広巾にら recovery guidance; transfer to Green Road is editorial.
    evidence:
    - source_id: takii-hirohaba
      relation: supports
      locator: 栽培の要点
  - id: crowding
    kind: descriptive
    statement: Takii associates crowded older clumps with narrower, thinner leaves and recommends renewal.
    applicability:
      conditions: Japanese home-garden nira (Allium tuberosum); not a universal cultivar or climate prescription.
    evidence:
    - source_id: takii-nira
      relation: supports
      locator: Answer, crowded clumps paragraph
  - id: divide
    kind: recommendation
    statement: In spring or autumn, lift a large root mass with minimal root cutting, divide it, trim
      stems to 4–5 cm and replant groups of 4–5 shoots.
    applicability:
      conditions: Japanese home-garden nira (Allium tuberosum); not a universal cultivar or climate prescription.
    evidence:
    - source_id: takii-nira
      relation: supports
      locator: Answer, division paragraph
    quantity:
      property: division_stem_trim_height
      unit: cm
      min: 4
      max: 5
      basis: Renewal preparation, not the Green Road harvest stubble setting.
  relations:
  - predicate: applies_to
    target: /crops/garlic-chives.md
---

# Care for garlic chives and assess clump renewal

Use the [establishment task](plant-garlic-chives.md). Retain plant age, cultivar, cuts taken and recent growth. These general Japanese care observations complement the named Green Road sequence; the combined route is editorial, not a tested package.

<a id="feed"></a>
ZEN-NOH topdresses with about 20 g/m² of 8-8-8 fertilizer roughly every four weeks after tillering starts, adjusting to growth.[^zennoh-nira]

<a id="recovery"></a>
Takii’s Hirohaba guidance calls for watering, feeding, weeding and early flower-stem removal during recovery.[^takii-hirohaba]

<a id="crowding"></a>
Takii associates crowded older clumps with narrower, thinner leaves and recommends renewal.[^takii-nira]

<a id="divide"></a>
In spring or autumn, lift a large root mass with minimal root cutting, divide it, trim stems to 4–5 cm and replant groups of 4–5 shoots.[^takii-nira]

The ZEN-NOH fertilizer is one scoped topdress program, not a complete basal soil prescription or pot dose. Confirm product analysis and local soil needs, and account for nutrients already applied. Sakata's Green Road page instead schedules feeding around harvests and avoids the local midsummer period; do not stack schedules. A local nutrient decision is required before use.

Suggested moisture check: inspect soil and drainage before watering, recording prolonged drying or saturation. No calibrated irrigation volume is supplied. For tougher or smaller leaves, distinguish crowded clumps from premature repeated cutting, flowering and unexplained disease symptoms. Let the plants recover, review actual cut history and nutrient/moisture conditions, and compare subsequent leaves rather than treating every quality decline as a fertilizer deficiency.

The division claim describes renewal material but not a complete new-bed recipe. Use an identified healthy clump and obtain replanting depth/layout and recovery guidance for the actual division route; the seedling layout is not automatically validated for divisions. Persistent diseased or decayed tissue requires diagnosis before propagation. No plant-health outcome is claimed.

[Harvest](harvest-garlic-chives.md) · [Crop hub](../crops/garlic-chives.md) · [Source distinctions](../sources/garlic-chives-research.md).


[^zennoh-nira]: [ZEN-NOH Apron — ニラ, February 2022; supervised by 山崎弘一郎](https://apron-web.jp/garden/saien/10586/).
[^takii-hirohaba]: [Takii — 広巾にら, catalog 00000405](https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000405).
[^takii-nira]: [Takii Q&A 993 — Maintaining tender nira leaves](https://shop.takii.co.jp/s/qa/detail/993).
