---
type: Procedure
title: Harvest and thresh grain sorghum
description: Cut mature heads, dry on a protected surface and separate grain.
status: draft
sources:
- id: fibl-sorghum-harvest
  title: FiBL Organic Africa — Minimising losses at harvest and in storage
  resource: https://www.organic-africa.net/organic-agriculture/organic-agriculture/crop-management/sorghum/minimising-losses-at-harvest-and-in-storage.html
- id: uganda-sorghum
  title: Lubadde et al. 2019 — Sorghum Production Handbook for Uganda
  resource: https://nru.uncst.go.ug/server/api/core/bitstreams/88a89fa4-1f85-4e85-841c-f7a34c3d2721/content
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: recommendation
    statement: Harvest mature rainfed sorghum when grain has become hard.
    applicability:
      conditions: FiBL rainfed African guidance; hardness is not a storage-moisture measurement.
    evidence:
    - source_id: fibl-sorghum-harvest
      relation: supports
      locator: Timely harvesting
  - id: cut
    kind: recommendation
    statement: Cut the panicle below its attachment to the peduncle using a knife or sickle.
    applicability:
      conditions: Ugandan hand-harvest method.
    evidence:
    - source_id: uganda-sorghum
      relation: supports
      locator: 3.8 Harvesting of sorghum, printed page 17 (PDF page 26)
  - id: dry
    kind: recommendation
    statement: Spread harvested material on a mat or tarpaulin; exclude animals and protect it from rain.
    applicability:
      conditions: Selected clean-surface drying branch; no universal drying duration.
    evidence:
    - source_id: fibl-sorghum-harvest
      relation: supports
      locator: Proper drying
  - id: thresh
    kind: recommendation
    statement: Gently beat dried panicles inside sacks with a stick, then winnow the grain.
    applicability:
      conditions: Manual grain separation; inspect for damage during the operation.
    evidence:
    - source_id: fibl-sorghum-harvest
      relation: supports
      locator: Threshing and winnowing
  - id: moisture
    kind: recommendation
    statement: The Ugandan handbook specifies 12% grain moisture in its storage direction.
    applicability:
      conditions: Ugandan grain storage; no measurement protocol stated.
    evidence:
    - source_id: uganda-sorghum
      relation: supports
      locator: 5.2 Threshing and winnowing, printed page 33 (PDF page 42)
    quantity:
      property: storage_grain_moisture
      unit: '%'
      value: 12
      basis: Grain moisture, not ambient RH; mass basis not explicit in source.
  relations:
  - predicate: applies_to
    target: /crops/sorghum-grain.md
---

# Harvest and thresh grain sorghum

Before harvest, arrange clean collection vessels, a mat or tarpaulin, a rain-protected drying location, suitable sacks and a stick for hand threshing. Arrange grain-moisture measurement and the intended food processor's acceptance criteria before deciding on storage. Food grain and chemically treated planting seed must remain distinct lots.

<a id="ready"></a>
Harvest mature rainfed sorghum when grain has become hard.[^fibl-sorghum-harvest]

<a id="cut"></a>
Cut the panicle below its attachment to the peduncle using a knife or sickle.[^uganda-sorghum]

<a id="dry"></a>
Spread harvested material on a mat or tarpaulin; exclude animals and protect it from rain.[^fibl-sorghum-harvest]

<a id="thresh"></a>
Gently beat dried panicles inside sacks with a stick, then winnow the grain.[^fibl-sorghum-harvest]

<a id="moisture"></a>
The Ugandan handbook specifies 12% grain moisture in its storage direction.[^uganda-sorghum]

Editorial work sequence: inspect heads across the plot and retain their cultivar identity. Cut selected mature heads into collection vessels; keep visibly abnormal material identifiable for assessment. Applying the Ugandan cutting method and FiBL drying/threshing instructions after Nigerian establishment is a disclosed regional synthesis. No household field outcome validates it here.

Dry, thresh gently and inspect separated grain for breakage and heads for retained grain. Winnow using a suitable vessel and retain clean grain separately from debris. Record harvested and cleaned masses rather than counting whole heads as edible grain weight. The route reaches separated grain, not a ready-to-eat food product.

<a id="storage-boundary"></a>
## Measurement and packaging remain open

The Ugandan drying section also gives a broader 11–13% range, while the specific storage paragraph uses the endpoint above.[^uganda-sorghum] These are overlapping, differently precise statements rather than a reason to invent a new target. Neither a fixed number of sunny days nor grain hardness supplies the missing calibrated measurement.

Packaging guidance differs too: Uganda discusses hermetic bags, while FiBL describes ventilated jute/sisal storage.[^uganda-sorghum][^fibl-sorghum-harvest] Obtain a complete protocol for the actual moisture, climate, duration and container instead of combining their assumptions. Until a suitable meter/service and storage method are arranged, this collection does not complete long-term home storage. Suspect mold or other abnormal material requires assessment; further drying is not claimed to restore food suitability.

Milling, cooking, malting, syrup extraction, feeding foliage and ratoon harvest are separate research tasks. [Crop](../crops/sorghum-grain.md) · [Source boundaries](../sources/sorghum-grain-research.md).


[^fibl-sorghum-harvest]: [FiBL Organic Africa — Minimising losses at harvest and in storage](https://www.organic-africa.net/organic-agriculture/organic-agriculture/crop-management/sorghum/minimising-losses-at-harvest-and-in-storage.html).
[^uganda-sorghum]: [Lubadde et al. 2019 — Sorghum Production Handbook for Uganda](https://nru.uncst.go.ug/server/api/core/bitstreams/88a89fa4-1f85-4e85-841c-f7a34c3d2721/content).
