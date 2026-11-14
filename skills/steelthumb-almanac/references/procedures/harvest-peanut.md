---
type: Procedure
title: Harvest peanut for the selected use
description: Purpose-specific pod inspection and lifting, with drying and preparation gaps.
status: draft
sources:
- id: chiba-neo
  title: 青柳伸之介, Chiba agricultural research centre — おおまさりネオ features and cultivation; January
    2024 update
  resource: https://www.pref.chiba.lg.jp/ninaite/network/field-r3/hata-2021-2.html
- id: ja-peanut
  title: JA Aichi-Bitou — ラッカセイ (Peanut), undated
  resource: https://kateisaien-jaab.jp/cultivation/peanut/
- id: usu-peanut
  title: Taun Beddes and Dan Drost — Peanuts in the Garden, USU Extension, May 2020
  resource: https://extension.usu.edu/yardandgarden/research/peanuts-in-the-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: neo-stage
    kind: recommendation
    statement: For Oomasari Neo in Chiba, inspect pod netting by trial digging before the expected boiled-peanut
      harvest, about 85–90 days after flowering.
    applicability:
      conditions: Cultivar-specific boiled-peanut purpose, not days after planting.
    evidence:
    - source_id: chiba-neo
      relation: supports
      locator: Section 2(5), harvest
    quantity:
      property: boiled_harvest_interval
      unit: day
      min: 85
      max: 90
      basis: After flowering period; a guide checked by trial digging.
  - id: pod-check
    kind: recommendation
    statement: JA Aichi-Bitou checks a trial-dug plant for filled pods and developed shell netting.
    applicability:
      conditions: Regional maturity check; not a measured storage endpoint.
    evidence:
    - source_id: ja-peanut
      relation: supports
      locator: 収穫
  - id: lift
    kind: recommendation
    statement: USU lifts plants at autumn leaf yellowing or after first frost, checking the surrounding
      soil for remaining pods.
    applicability:
      conditions: Utah seasonal harvest route; not the Chiba boiled-peanut calendar.
    evidence:
    - source_id: usu-peanut
      relation: supports
      locator: Harvesting and Storage
  relations:
  - predicate: applies_to
    target: /crops/peanut.md
---

# Harvest peanut for the selected use

Retain the cultivar and intended use before assessing readiness. Have a digging fork or spade, clean collection containers and a planned postharvest route. Check samples rather than assigning readiness from the calendar alone.

<a id="neo-stage"></a>
For Oomasari Neo in Chiba, inspect pod netting by trial digging before the expected boiled-peanut harvest, about 85–90 days after flowering.[^chiba-neo]

<a id="pod-check"></a>
JA Aichi-Bitou checks a trial-dug plant for filled pods and developed shell netting.[^ja-peanut]

<a id="lift"></a>
USU lifts plants at autumn leaf yellowing or after first frost, checking the surrounding soil for remaining pods.[^usu-peanut]

Editorial lifting sequence: loosen soil around the sampled plant with the tool, then raise the plant gently while supporting the attached pods. Inspect pod filling and shell features; record the sampled plant and date. When proceeding with the harvest, collect detached pods from the loosened soil and keep the batch labeled. Unexplained early yellowing requires plant-health investigation, not an automatic maturity decision.

This page ends at collection. Fresh-boiled and mature-dry batches need different handling; no complete cooking or drying procedure is adopted here. Obtain a measured drying/storage method appropriate to local humidity before holding mature peanuts long term. Elapsed drying weeks alone do not establish a safe endpoint. Do not transfer a sensory-trial pressure-cooking treatment into a home recipe without its equipment and batch conditions.

[Care and poor-fill checks](care-for-peanut.md) · [Oomasari Neo](../cultivars/peanut-oomasari-neo.md) · [Crop hub](../crops/peanut.md).


[^chiba-neo]: [青柳伸之介, Chiba agricultural research centre — おおまさりネオ features and cultivation; January 2024 update](https://www.pref.chiba.lg.jp/ninaite/network/field-r3/hata-2021-2.html).
[^ja-peanut]: [JA Aichi-Bitou — ラッカセイ (Peanut), undated](https://kateisaien-jaab.jp/cultivation/peanut/).
[^usu-peanut]: [Taun Beddes and Dan Drost — Peanuts in the Garden, USU Extension, May 2020](https://extension.usu.edu/yardandgarden/research/peanuts-in-the-garden).
