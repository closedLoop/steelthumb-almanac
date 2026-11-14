---
type: Procedure
title: Harvest and hang-dry Japanese bucket rice
description: JA bucket harvest actions with approximate cues and distinct pre/postharvest intervals.
status: draft
sources:
- id: ja-bucket-harvest
  title: JA Group — 収穫の目安とその手順 (harvest cues and procedure)
  resource: https://life.ja-group.jp/education/bucket/column/advice07
- id: ja-bucket-harvestfaq
  title: JA Group — バケツ稲 FAQ 出穂～収穫 (heading to harvest)
  resource: https://life.ja-group.jp/education/bucket/faq06/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: drain
    kind: recommendation
    statement: JA’s harvest column starts drainage when about 85% of the panicle has turned golden.
    applicability:
      conditions: JA Group Japanese educational bucket-rice route; undated original Japanese HTML inspected
        2026-09-28. Approximate stage/handling guidance, not a measured storage release or universal cultivar
        calendar.
    evidence:
    - source_id: ja-bucket-harvest
      relation: supports
      locator: 収穫前の準備の落水, second paragraph
    quantity:
      property: golden_panicle_fraction
      unit: '%'
      value: 85
      basis: Approximate visual drainage cue in the column; not moisture content.
  - id: wait
    kind: recommendation
    statement: Empty the bucket and keep it under a ventilated, rain-sheltered eave for about ten days
      before cutting.
    applicability:
      conditions: JA Group Japanese educational bucket-rice route; undated original Japanese HTML inspected
        2026-09-28. Approximate stage/handling guidance, not a measured storage release or universal cultivar
        calendar.
    evidence:
    - source_id: ja-bucket-harvest
      relation: supports
      locator: 収穫前の準備の落水, second paragraph
    quantity:
      property: preharvest_drainage_interval
      unit: day
      value: 10
      basis: Approximate time after emptying bucket; not postharvest drying time.
  - id: cut
    kind: recommendation
    statement: Cut the rice stems with scissors about 5 cm above the soil.
    applicability:
      conditions: JA Group Japanese educational bucket-rice route; undated original Japanese HTML inspected
        2026-09-28. Approximate stage/handling guidance, not a measured storage release or universal cultivar
        calendar.
    evidence:
    - source_id: ja-bucket-harvest
      relation: supports
      locator: 収獲とその方法
    quantity:
      property: cut_height
      unit: cm
      value: 5
      basis: Above bucket soil, after the drainage interval.
  - id: hang
    kind: recommendation
    statement: Tie the cut stems firmly near their bases and hang them panicles-down for about ten days.
    applicability:
      conditions: JA Group Japanese educational bucket-rice route; undated original Japanese HTML inspected
        2026-09-28. Approximate stage/handling guidance, not a measured storage release or universal cultivar
        calendar.
    evidence:
    - source_id: ja-bucket-harvest
      relation: supports
      locator: 収穫後の稲, first paragraph
    quantity:
      property: postharvest_hanging_interval
      unit: day
      value: 10
      basis: Approximate source interval after cutting, separate from preharvest drainage; not a guaranteed
        moisture endpoint.
  - id: shelter
    kind: recommendation
    statement: Choose a ventilated, rain-sheltered drying location and protect the crop from sparrows
      with netting.
    applicability:
      conditions: JA Group Japanese educational bucket-rice route; undated original Japanese HTML inspected
        2026-09-28. Approximate stage/handling guidance, not a measured storage release or universal cultivar
        calendar.
    evidence:
    - source_id: ja-bucket-harvest
      relation: supports
      locator: 収穫後の稲; スズメ対策を行ってください
  - id: alternate-cue
    kind: descriptive
    statement: JA’s harvest FAQ instead starts drainage at about 80% golden coloration, with deeply drooping
      panicles.
    applicability:
      conditions: JA Group Japanese educational bucket-rice route; undated original Japanese HTML inspected
        2026-09-28. Approximate stage/handling guidance, not a measured storage release or universal cultivar
        calendar.
    evidence:
    - source_id: ja-bucket-harvestfaq
      relation: supports
      locator: Q16, harvest timing
    quantity:
      property: golden_panicle_fraction
      unit: '%'
      value: 80
      basis: Approximate alternate drainage cue; retained separately from the column’s 85%.
  relations:
  - predicate: applies_to
    target: /systems/japanese-bucket-rice.md
---

# Harvest and hang-dry Japanese bucket rice

## Purpose and prerequisites

Harvest a mature JA-style [soil bucket](../systems/japanese-bucket-rice.md) and hang the cut plants for initial drying. Observe panicles across the bucket and retain heading dates. Have scissors, tying cord, a sheltered hanging place and suitable bird protection. Earlier reproductive-stage care is not supplied by this task.

## Drain, cut and hang

<a id="drain"></a>
JA’s harvest column starts drainage when about 85% of the panicle has turned golden.[^ja-bucket-harvest]

<a id="wait"></a>
Empty the bucket and keep it under a ventilated, rain-sheltered eave for about ten days before cutting.[^ja-bucket-harvest]

<a id="cut"></a>
Cut the rice stems with scissors about 5 cm above the soil.[^ja-bucket-harvest]

<a id="hang"></a>
Tie the cut stems firmly near their bases and hang them panicles-down for about ten days.[^ja-bucket-harvest]

<a id="shelter"></a>
Choose a ventilated, rain-sheltered drying location and protect the crop from sparrows with netting.[^ja-bucket-harvest]

The two approximate ten-day periods begin at different events: first emptying the bucket, then cutting the crop. Do not collapse them into one interval or infer that either proves a storage moisture target has been reached.

## Alternative cue in the same program

<a id="alternate-cue"></a>
JA’s harvest FAQ instead starts drainage at about 80% golden coloration, with deeply drooping panicles.[^ja-bucket-harvestfaq]

The column also describes approximately 90% golden coloration at harvest. Drainage and cutting are different stages; the 80% versus 85% drainage guidance nevertheless differs within JA’s material. This procedure follows the detailed harvest column as its working sequence, preserving the FAQ alternative rather than averaging the values. Record which cue was followed and the later grain condition.

## Follow-up and limits

Inspect drying for rewetting, unevenness and bird damage. Record drainage/cutting dates, weather, hanging arrangement and grain condition. For measured moisture, use an actual rice calibration and the [grain-moisture method](../methods/measure-grain-moisture.md); determine the target for the intended processing/storage conditions separately.

Continue with [small-batch threshing and hull removal](thresh-and-hull-bucket-rice.md). Polishing if desired, food-quality assessment, packaging and cooking remain subsequent tasks. Neither golden color nor elapsed hanging time certifies food acceptance or storage life. The source’s approximate storage-moisture statement is not adopted as a universal target.

[Establishment](establish-japanese-bucket-rice.md) · [Source scope](../sources/japanese-bucket-rice-research.md).


[^ja-bucket-harvest]: [JA Group — 収穫の目安とその手順 (harvest cues and procedure)](https://life.ja-group.jp/education/bucket/column/advice07).
[^ja-bucket-harvestfaq]: [JA Group — バケツ稲 FAQ 出穂～収穫 (heading to harvest)](https://life.ja-group.jp/education/bucket/faq06/).
