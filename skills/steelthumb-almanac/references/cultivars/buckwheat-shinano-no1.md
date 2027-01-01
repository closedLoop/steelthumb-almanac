---
type: Cultivar
title: Shinano No. 1 buckwheat
description: Named Japanese common-buckwheat option with supplier sowing guidance and unresolved lodging
  evidence.
status: draft
sources:
- id: sankyo-shinano
  title: Shinshu Sankyo Seed — 信濃一号そば (Shinano No. 1 buckwheat), product 711; undated supplier page
  resource: https://shop.sankyoseed.co.jp/products/detail/96
- id: nikkoku-shinano
  title: Nikkoku Seifun — 信濃一号, buckwheat glossary; undated
  resource: https://www.nikkoku.co.jp/entertainment/glossary/post-76.php
- id: nagano-kikyo2008
  title: Nagano Chushin Agricultural Experiment Station — 耐倒伏性に優れるそば新品種候補系統そば「桔梗3号」; research period 1992–2008,
    NARO-hosted result
  resource: https://www.naro.go.jp/org/carc/seika/kanto20/09/20_09_09.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: origin
    kind: descriptive
    statement: Nikkoku attributes Shinano No. 1 to selection from Fukushima/Aizu material at Nagano’s
      Kikyogahara station in 1944.
    applicability:
      conditions: Named cultivar source account; supplier directions are product-scoped and not evidence
        of worldwide seasonal fit or comparative performance.
    evidence:
    - source_id: nikkoku-shinano
      relation: supports
      locator: Glossary, first paragraph
  - id: season
    kind: descriptive
    statement: The supplier describes Shinano No. 1 as a summer-to-autumn sowing cultivar unsuitable for
      spring sowing.
    applicability:
      conditions: Named cultivar source account; supplier directions are product-scoped and not evidence
        of worldwide seasonal fit or comparative performance.
    evidence:
    - source_id: sankyo-shinano
      relation: supports
      locator: 特性, second bullet
  - id: duration
    kind: descriptive
    statement: The supplier allows 80 days from sowing to harvest and counts back from the first frost.
    applicability:
      conditions: Named cultivar source account; supplier directions are product-scoped and not evidence
        of worldwide seasonal fit or comparative performance.
    evidence:
    - source_id: sankyo-shinano
      relation: supports
      locator: 栽培法, second bullet and example
    quantity:
      property: supplier_sowing_to_harvest_interval
      value: 80
      unit: day
      basis: Supplier planning interval from sowing; not a local trial or guaranteed maturity.
  - id: cover
    kind: descriptive
    statement: For broadcast seed, the supplier specifies 2–5 cm of soil cover.
    applicability:
      conditions: Named cultivar source account; supplier directions are product-scoped and not evidence
        of worldwide seasonal fit or comparative performance.
    evidence:
    - source_id: sankyo-shinano
      relation: supports
      locator: 栽培法, broadcast-sowing bullet
    quantity:
      property: soil_cover_depth
      min: 2
      max: 5
      unit: cm
      basis: Supplier broadcast method, not Matsumoto row-sowing trial.
  - id: supplier-lodging
    kind: descriptive
    statement: The supplier describes Shinano No. 1 as relatively resistant to lodging.
    applicability:
      conditions: Named cultivar source account; supplier directions are product-scoped and not evidence
        of worldwide seasonal fit or comparative performance.
    evidence:
    - source_id: sankyo-shinano
      relation: supports
      locator: 特性, third bullet
  - id: research-lodging
    kind: descriptive
    statement: The Nagano breeding report identifies lodging susceptibility as a problem in Shinano No.
      1, especially with typhoons or rain.
    applicability:
      conditions: Historical Nagano breeding rationale for improving lodging resistance; qualitative prose,
        not an adopted numerical trial effect.
    evidence:
    - source_id: nagano-kikyo2008
      relation: supports
      locator: 背景・ねらい, second paragraph
  relations:
  - predicate: cultivar_of
    target: /crops/buckwheat.md
---

# Shinano No. 1 buckwheat

This entry concerns the supplier’s 信濃一号そば (Shinano ichigō soba), product 711, as a named option within [common buckwheat](../crops/buckwheat.md). Confirm the actual seed-lot label and local growing purpose before sowing. The cultivar name is not proof of where a particular seed lot was produced.

<a id="origin"></a>Nikkoku attributes Shinano No. 1 to selection from Fukushima/Aizu material at Nagano’s Kikyogahara station in 1944.[^nikkoku-shinano]

## Choose a local sowing window

<a id="season"></a>The supplier describes Shinano No. 1 as a summer-to-autumn sowing cultivar unsuitable for spring sowing.[^sankyo-shinano]

<a id="duration"></a>The supplier allows 80 days from sowing to harvest and counts back from the first frost.[^sankyo-shinano]

<a id="cover"></a>For broadcast seed, the supplier specifies 2–5 cm of soil cover.[^sankyo-shinano]

The supplier’s frost-based planning interval does not identify a universal calendar date. Obtain local first-frost expectations and assess whether the intended season permits grain production. Keep sowing date separate from emergence date and inspect seed development through the [harvest task](../procedures/harvest-buckwheat.md). Do not use the day count alone as readiness.

The supplier describes broadcasting; the [Matsumoto summer task](../procedures/sow-buckwheat-matsumoto.md) supplies a separately scoped regional row method and elevation-limited calendar without naming this cultivar. Choosing Shinano No. 1 for that task is a local material decision, not evidence that the bulletin tested it. Resolve lot-specific rate, soil preparation, nutrition and moisture before planting. The supplier’s rendered area figures have missing unit glyphs and are not converted into a rate here.

## Keep lodging uncertainty visible

<a id="supplier-lodging"></a>The supplier describes Shinano No. 1 as relatively resistant to lodging.[^sankyo-shinano]

<a id="research-lodging"></a>The Nagano breeding report identifies lodging susceptibility as a problem in Shinano No. 1, especially with typhoons or rain.[^nagano-kikyo2008]

These statements do not establish the same comparative conditions. Do not present the supplier wording as verified storm resistance. Obtain local cultivar comparisons before relying on lodging resistance to protect a staple harvest. If plants lean or collapse, record the growth stage, stand density, weather and field history; inspect affected and unaffected patches before attributing the problem to identity or changing fertilizer. Seek local assessment and record the subsequent result. No causal diagnosis or tested recovery action is supplied here.

The NARO-hosted report concerns breeding a different line, Kikyo No. 3; it does not make that line interchangeable with Shinano No. 1. Its data table and photograph have not been independently inspected, so no numerical yield, height or resistance advantage is adopted.

## Continue the route

Use the crop hub to reach separately scoped [care](../procedures/care-for-buckwheat.md), [grain drying](../procedures/dry-buckwheat-grain.md) and food processing. The supplier’s broad low-input wording does not supply a local water or nutrient prescription. Seed saving, identity maintenance, container geometry and protected/soilless performance need further evidence. Current stock, shipping eligibility and yield are not asserted. [Source inspection and limits](../sources/buckwheat-research.md).

[^sankyo-shinano]: [Shinshu Sankyo Seed — 信濃一号そば (Shinano No. 1 buckwheat), product 711; undated supplier page](https://shop.sankyoseed.co.jp/products/detail/96).

[^nikkoku-shinano]: [Nikkoku Seifun — 信濃一号, buckwheat glossary; undated](https://www.nikkoku.co.jp/entertainment/glossary/post-76.php).

[^nagano-kikyo2008]: [Nagano Chushin Agricultural Experiment Station — 耐倒伏性に優れるそば新品種候補系統そば「桔梗3号」; research period 1992–2008, NARO-hosted result](https://www.naro.go.jp/org/carc/seika/kanto20/09/20_09_09.html).
