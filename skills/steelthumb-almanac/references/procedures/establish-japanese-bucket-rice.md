---
type: Procedure
title: Establish JA-style bucket rice
description: Presprouting, shallow sowing and selection of a central seedling group.
status: draft
sources:
- id: ja-bucket-seed
  title: JA Group — 芽出しから植え替えまで＆土作りと芽出しのポイント (germination and sowing)
  resource: https://life.ja-group.jp/education/bucket/column/advice02
- id: ja-bucket-seedfaq
  title: JA Group — バケツ稲 FAQ 芽だし～移しかえ (germination to transplanting)
  resource: https://life.ja-group.jp/education/bucket/faq03
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: presprout
    kind: recommendation
    statement: Place seed rice in a shallow dish with just enough water to cover it, replacing the water
      daily.
    applicability:
      conditions: JA Group Japanese bucket-rice educational method, undated publisher pages inspected
        2026-09-28. Soil-based container using its seed/fertilizer instructions; cultivar identity must
        be retained from the actual packet.
    evidence:
    - source_id: ja-bucket-seed
      relation: supports
      locator: Opening germination paragraphs
  - id: mud
    kind: recommendation
    statement: Mix water through the soil to the bucket bottom to make mud, incorporating the prescribed
      fertilizer during mixing.
    applicability:
      conditions: JA Group Japanese bucket-rice educational method, undated publisher pages inspected
        2026-09-28. Soil-based container using its seed/fertilizer instructions; cultivar identity must
        be retained from the actual packet.
    evidence:
    - source_id: ja-bucket-seed
      relation: supports
      locator: 種まきのポイント, first paragraph
  - id: sow
    kind: recommendation
    statement: Plant the sprouted seed evenly at about 6 mm depth.
    applicability:
      conditions: JA Group Japanese bucket-rice educational method, undated publisher pages inspected
        2026-09-28. Soil-based container using its seed/fertilizer instructions; cultivar identity must
        be retained from the actual packet.
    evidence:
    - source_id: ja-bucket-seed
      relation: supports
      locator: 種まきのポイント, second paragraph
    quantity:
      property: sowing_depth
      unit: mm
      value: 6
      basis: Approximate depth in the JA bucket mud; initial seed count/spacing unspecified.
  - id: early-water
    kind: recommendation
    statement: Until seedlings are about 5 cm tall, maintain only small puddles in surface hollows and
      shelter the bucket from accumulating rain.
    applicability:
      conditions: JA Group Japanese bucket-rice educational method, undated publisher pages inspected
        2026-09-28. Soil-based container using its seed/fertilizer instructions; cultivar identity must
        be retained from the actual packet.
    evidence:
    - source_id: ja-bucket-seedfaq
      relation: supports
      locator: Q5, water after sowing
    quantity:
      property: seedling_height_transition
      unit: cm
      value: 5
      basis: Approximate height before established seedlings enter the shallow-standing-water stage.
  - id: water
    kind: recommendation
    statement: Once seedlings stand firmly at about 5 cm tall, maintain 2–3 cm of water.
    applicability:
      conditions: JA Group Japanese bucket-rice educational method, undated publisher pages inspected
        2026-09-28. Soil-based container using its seed/fertilizer instructions; cultivar identity must
        be retained from the actual packet.
    evidence:
    - source_id: ja-bucket-seedfaq
      relation: supports
      locator: Q5, water after sowing
    quantity:
      property: standing_water_depth
      unit: cm
      min: 2
      max: 3
      basis: Early established-seedling stage, not every later growth stage.
  - id: group
    kind: recommendation
    statement: At three or four leaves, select four or five sturdy seedlings and replant them together
      at the bucket center.
    applicability:
      conditions: JA Group Japanese bucket-rice educational method, undated publisher pages inspected
        2026-09-28. Soil-based container using its seed/fertilizer instructions; cultivar identity must
        be retained from the actual packet.
    evidence:
    - source_id: ja-bucket-seedfaq
      relation: supports
      locator: Q2 and Q9, moving seedlings
    quantity:
      property: seedlings_per_group
      unit: seedling
      min: 4
      max: 5
      basis: One central transplanted group at the three- or four-leaf stage.
  relations:
  - predicate: applies_to
    target: /systems/japanese-bucket-rice.md
---

# Establish JA-style bucket rice

## Purpose and prerequisites

Establish the seed supplied for a Japanese bucket-rice method. Confirm actual cultivar, local sowing window and fertilizer instructions; the inspected pages do not identify every distributed seed lot. Prepare the [specified container and soil](../systems/japanese-bucket-rice.md), water, a shallow germination dish and a sunny sheltered location.

The fertilizer is an unresolved product input, not an instruction to use an arbitrary amount. Obtain its label and soil compatibility before preparing the mud. This task ends at establishment, not grain harvest.

## Presprout and sow

<a id="presprout"></a>
Place seed rice in a shallow dish with just enough water to cover it, replacing the water daily.[^ja-bucket-seed]

<a id="mud"></a>
Mix water through the soil to the bucket bottom to make mud, incorporating the prescribed fertilizer during mixing.[^ja-bucket-seed]

<a id="sow"></a>
Plant the sprouted seed evenly at about 6 mm depth.[^ja-bucket-seed]

## Manage seedlings and regroup

<a id="early-water"></a>
Until seedlings are about 5 cm tall, maintain only small puddles in surface hollows and shelter the bucket from accumulating rain.[^ja-bucket-seedfaq]

<a id="water"></a>
Once seedlings stand firmly at about 5 cm tall, maintain 2–3 cm of water.[^ja-bucket-seedfaq]

<a id="group"></a>
At three or four leaves, select four or five sturdy seedlings and replant them together at the bucket center.[^ja-bucket-seedfaq]

The seedling water-depth instruction applies after rooting. Regrouping disturbs roots: the next-stage water transition must follow JA transplant guidance rather than automatically maintaining the earlier standing depth. Continue with [stage-specific care](tend-japanese-bucket-rice.md) for rooting, tillering and reproductive-stage water management.

## Inspect and follow up

Editorial record: seed lot, soaking and sowing dates, germination, sowing depth, rooting, leaf count, group count, water level and rainfall. If seedlings float or emergence fails, check whether water accumulated before rooting, whether seed was buried too deeply, and whether conditions match the seed instructions. Do not infer disease from poor emergence alone.

The source warns that excessive water before rooting can float seeds/seedlings.[^ja-bucket-seed] Correct the observed water setup and record subsequent anchoring and new growth; no fixed recovery time is promised. [System](../systems/japanese-bucket-rice.md) · [Source limits](../sources/japanese-bucket-rice-research.md).


[^ja-bucket-seed]: [JA Group — 芽出しから植え替えまで＆土作りと芽出しのポイント (germination and sowing)](https://life.ja-group.jp/education/bucket/column/advice02).
[^ja-bucket-seedfaq]: [JA Group — バケツ稲 FAQ 芽だし～移しかえ (germination to transplanting)](https://life.ja-group.jp/education/bucket/faq03).
