---
type: Procedure
title: Harvest condiment mustard using class-specific seed cues
description: Stage-based cutting with a disclosed hand-scale adaptation and drying limits.
status: draft
sources:
- id: harvest
  title: Saskatchewan Mustard Development Commission — Harvest, updated April 2025
  resource: https://saskmustard.com/production-manual/harvest-storage-and-grading/harvest/index.html
- id: storage
  title: Saskatchewan Mustard Development Commission — Storage, updated April 2025
  resource: https://saskmustard.com/production-manual/harvest-storage-and-grading/storage/index.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seed-check
    kind: recommendation
    statement: Open mustard pods and inspect seed colour rather than judging maturity solely by pod colour.
    applicability:
      conditions: Canadian Prairie condiment-seed production; local cultivar and site applicability must
        be confirmed.
    evidence:
    - source_id: harvest
      relation: supports
      locator: Time of swathing
  - id: yellow-stage
    kind: recommendation
    statement: For yellow and oriental mustard, the manual places swathing at 75% green-to-yellow seed
      colour change.
    applicability:
      conditions: Canadian Prairie condiment-seed production; local cultivar and site applicability must
        be confirmed.
    evidence:
    - source_id: harvest
      relation: supports
      locator: Time of swathing
    quantity:
      property: seed_colour_change_fraction
      unit: '%'
      value: 75
      basis: Seeds changed colour for swathing; not final storage dryness.
  - id: brown-stage
    kind: recommendation
    statement: For brown mustard, the manual places swathing at 60% green-to-brownish-or-red seed colour
      change.
    applicability:
      conditions: Canadian Prairie condiment-seed production; local cultivar and site applicability must
        be confirmed.
    evidence:
    - source_id: harvest
      relation: supports
      locator: Time of swathing
    quantity:
      property: seed_colour_change_fraction
      unit: '%'
      value: 60
      basis: Seeds changed colour for swathing; not a yellow-mustard threshold.
  - id: cut
    kind: recommendation
    statement: When swathing, cut mustard below the lowest pods.
    applicability:
      conditions: Canadian Prairie condiment-seed production; local cultivar and site applicability must
        be confirmed.
    evidence:
    - source_id: harvest
      relation: supports
      locator: Time of swathing
  relations:
  - predicate: applies_to
    target: /crops/mustard-seed.md
---

# Harvest condiment mustard using class-specific seed cues

<a id="seed-check"></a>
Open mustard pods and inspect seed colour rather than judging maturity solely by pod colour.[^harvest]

<a id="yellow-stage"></a>
For yellow and oriental mustard, the manual places swathing at 75% green-to-yellow seed colour change.[^harvest]

<a id="brown-stage"></a>
For brown mustard, the manual places swathing at 60% green-to-brownish-or-red seed colour change.[^harvest]

<a id="cut"></a>
When swathing, cut mustard below the lowest pods.[^harvest]

Have labeled containers, clean collection surfaces and tools. Confirm species and condiment class before selecting a stage. Sample pods across the planting, including areas of differing maturity, and record seed colour and firmness. These are field swathing cues, not a claim that cut seed is ready for sealed storage or eating.

Editorial hand-scale adaptation: once the appropriate cutting stage is confirmed, cut seed-bearing stems over a clean container and retain loose seed. Keep lots separate and plan ventilated drying, threshing and cleaning before collecting a large batch. Exact hand-threshing force, screen sizes and measured drying endpoints require further evidence. Direct-combining guidance is a distinct field method; its settings are not copied to garden tools.

The storage chapter describes moisture/temperature monitoring and spoilage risk in bulk bins.[^storage] Its full drying equipment and monitoring context must be retained before using numerical thresholds; this procedure does not prescribe a household dehydrator or a guaranteed shelf life. Obtain a measured small-batch food-seed process before sealing. Prepared condiment recipes and preservation are separate tasks. [Seedling/plant investigation](care-for-condiment-mustard.md) · [Crop hub](../crops/mustard-seed.md).


[^harvest]: [Saskatchewan Mustard Development Commission — Harvest, updated April 2025](https://saskmustard.com/production-manual/harvest-storage-and-grading/harvest/index.html).

[^storage]: [SaskMustard — Storage](https://saskmustard.com/production-manual/harvest-storage-and-grading/storage/index.html).
