---
type: GrowingSystem
title: Japanese bucket rice in soil
description: JA educational container method with controlled standing water and a soil substrate.
status: draft
sources:
- id: ja-bucket-prep
  title: 'JA Group — バケツ稲 FAQ 準備 (bucket rice: preparation)'
  resource: https://life.ja-group.jp/education/bucket/faq02
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: volume
    kind: recommendation
    statement: Use a deep bucket with a capacity of 10–15 L.
    applicability:
      conditions: JA Group Japanese bucket-rice educational method, undated publisher pages inspected
        2026-09-28. Soil-based container using its seed/fertilizer instructions; cultivar identity must
        be retained from the actual packet.
    evidence:
    - source_id: ja-bucket-prep
      relation: supports
      locator: Q4, bucket size
    quantity:
      property: container_volume
      unit: L
      min: 10
      max: 15
      basis: JA bucket method; no numeric container depth specified.
  - id: soil
    kind: recommendation
    statement: If paddy soil is unavailable, JA specifies kurotsuchi, medium akadama and small-grain kanuma
      in a 6:3:1 mix.
    applicability:
      conditions: JA Group Japanese bucket-rice educational method, undated publisher pages inspected
        2026-09-28. Soil-based container using its seed/fertilizer instructions; cultivar identity must
        be retained from the actual packet.
    evidence:
    - source_id: ja-bucket-prep
      relation: supports
      locator: Q2, soil types
    quantity:
      property: kurotsuchi_mix_parts
      unit: part
      value: 6
      basis: Kurotsuchi:medium akadama:small kanuma = 6:3:1; source does not explicitly state mass or
        volume basis.
  - id: drain
    kind: recommendation
    statement: A 10–15 L bucket can be emptied by tilting, so a drainage hole is unnecessary for this
      method.
    applicability:
      conditions: JA Group Japanese bucket-rice educational method, undated publisher pages inspected
        2026-09-28. Soil-based container using its seed/fertilizer instructions; cultivar identity must
        be retained from the actual packet.
    evidence:
    - source_id: ja-bucket-prep
      relation: supports
      locator: Q7, holes in bucket
  - id: site
    kind: recommendation
    statement: Place the bucket in a sunny, ventilated location; insulate it from concrete with wood or
      another insulating material.
    applicability:
      conditions: JA Group Japanese bucket-rice educational method, undated publisher pages inspected
        2026-09-28. Soil-based container using its seed/fertilizer instructions; cultivar identity must
        be retained from the actual packet.
    evidence:
    - source_id: ja-bucket-prep
      relation: supports
      locator: Q6, where to place the bucket
---

# Japanese bucket rice in soil

<a id="volume"></a>
Use a deep bucket with a capacity of 10–15 L.[^ja-bucket-prep]

<a id="soil"></a>
If paddy soil is unavailable, JA specifies kurotsuchi, medium akadama and small-grain kanuma in a 6:3:1 mix.[^ja-bucket-prep]

<a id="drain"></a>
A 10–15 L bucket can be emptied by tilting, so a drainage hole is unnecessary for this method.[^ja-bucket-prep]

<a id="site"></a>
Place the bucket in a sunny, ventilated location; insulate it from concrete with wood or another insulating material.[^ja-bucket-prep]

This is a soil-based, water-holding arrangement. It does not establish a nutrient-solution recipe, hydroponic oxygen setting or aquaponic fish compatibility. Retain the Japanese material names: generic “black soil” or any clay product is not proven equivalent. The inspected FAQ does not explicitly state mass versus volume basis for its mix.

Use the [seed-to-transplant procedure](../procedures/establish-japanese-bucket-rice.md). Obtain the actual JA kit or complete matched seed/fertilizer instructions, local sowing season and soil sources before starting. No universal fertilizer dose or cultivar identity is inferred. The [harvest and hanging procedure](../procedures/harvest-japanese-bucket-rice.md) now supplies cutting and initial drying. Use [stage-specific care](../procedures/tend-japanese-bucket-rice.md) between establishment and harvest. [Manual threshing and hull removal](../procedures/thresh-and-hull-bucket-rice.md) now supplies a small-batch processing branch. Numeric container depth, exact kit inputs, complete cleaning, food acceptance, storage and cooking still need further route review.

[Upland rice](../crops/upland-rice.md) is a separate production grouping; its Nigerian dibbling settings do not apply to this bucket. [Inspected sources](../sources/japanese-bucket-rice-research.md).


[^ja-bucket-prep]: [JA Group — バケツ稲 FAQ 準備 (bucket rice: preparation)](https://life.ja-group.jp/education/bucket/faq02).
