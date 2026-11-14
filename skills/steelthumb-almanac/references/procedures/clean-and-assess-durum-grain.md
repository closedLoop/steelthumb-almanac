---
type: Procedure
title: Clean and assess harvested durum grain
description: Cleaning tasks and moisture basis before a locally specified storage process.
status: draft
sources:
- id: ndsu-durum2026
  title: Field Guide to Sustainable Production of High-quality Durum Wheat in North Dakota — NDSU A1825,
    revised March 2026
  resource: https://www.ndsu.edu/agriculture/extension/publications/field-guide-sustainable-production-high-quality-durum-wheat-north-dakota
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: clean-store
    kind: recommendation
    statement: Remove old grain, dust and fines from storage surfaces and avoid mixing old and new grain.
    applicability:
      conditions: NDSU North Dakota durum field guidance, revised March 2026; not all climates or a home-grain
        processing validation.
    evidence:
    - source_id: ndsu-durum2026
      relation: supports
      locator: Drying and Storage — Clean Bins Before Harvest
  - id: remove-fines
    kind: recommendation
    statement: Use handling equipment that limits grain breakage and consider a grain cleaner to remove
      fines before storage.
    applicability:
      conditions: NDSU North Dakota durum field guidance, revised March 2026; not all climates or a home-grain
        processing validation.
    evidence:
    - source_id: ndsu-durum2026
      relation: supports
      locator: Drying and Storage — Manage Fines
  - id: moisture
    kind: descriptive
    statement: NDSU gives 13.5% wet-basis moisture as the maximum recommended for durum storage.
    applicability:
      conditions: NDSU North Dakota durum field guidance, revised March 2026; not all climates or a home-grain
        processing validation.
    evidence:
    - source_id: ndsu-durum2026
      relation: supports
      locator: Drying and Storage — Control Moisture
    quantity:
      property: maximum_storage_moisture
      unit: '%'
      value: 13.5
      basis: Wet basis; North Dakota grain-storage recommendation, not a complete food-quality acceptance
        criterion.
  - id: inspect
    kind: recommendation
    statement: Inspect stored grain for temperature, moisture, mold, discoloration, crusting and insects.
    applicability:
      conditions: NDSU North Dakota durum field guidance, revised March 2026; not all climates or a home-grain
        processing validation.
    evidence:
    - source_id: ndsu-durum2026
      relation: supports
      locator: Drying and Storage — Check Stored Grain Regularly
  relations:
  - predicate: applies_to
    target: /crops/durum-wheat.md
---

# Clean and assess harvested durum grain

Use this task after [durum grain](../crops/durum-wheat.md) has been harvested and separated from heads. Record lot, cultivar, harvest date, recent weather and any abnormal heads or grain. Arrange suitable cleaning equipment and a grain processor or adviser able to assess the lot. This is not a cutting, threshing or milling recipe.

## Clean the handling and storage arrangement

<a id="clean-store"></a>
Remove old grain, dust and fines from storage surfaces and avoid mixing old and new grain.[^ndsu-durum2026]

<a id="remove-fines"></a>
Use handling equipment that limits grain breakage and consider a grain cleaner to remove fines before storage.[^ndsu-durum2026]

For a home lot, transfer of commercial-bin cleaning to smaller equipment is an editorial adaptation; confirm appropriate surfaces and equipment with the processor. Check collected material and rejected fractions for retained kernels and foreign matter. Mechanical cleaning is not a declaration that suspect grain is suitable for food.

The [Saskatchewan harvest branch](harvest-durum-wheat.md#direct-harvest) reports different storage-related moisture guidance. It is not silently substituted for the NDSU value below; resolve conditions and measurement basis locally.

## Establish the drying endpoint and monitor

<a id="moisture"></a>
NDSU gives 13.5% wet-basis moisture as the maximum recommended for durum storage.[^ndsu-durum2026]

<a id="inspect"></a>
Inspect stored grain for temperature, moisture, mold, discoloration, crusting and insects.[^ndsu-durum2026]

Before relying on a moisture reading, obtain a durum-appropriate instrument calibration, sampling procedure and temperature correction from its manufacturer or grain laboratory. These inputs remain unresolved here. The wet-basis threshold does not supply a drying temperature, airflow, duration or shelf life, and does not establish absence of contamination.

Arrange a locally appropriate drying/cooling process and inspection schedule before loading storage. If moisture, temperature or visible condition changes, separate the affected lot and get a grain-quality assessment before processing or mixing it. Record readings, sampling locations, any corrective action and subsequent observations. Do not extend commercial-bin airflow settings to a paper bag or kitchen oven.

[Source review](../sources/durum-wheat-research.md) names the unadopted dryer tables and remaining handling work.


[^ndsu-durum2026]: [Field Guide to Sustainable Production of High-quality Durum Wheat in North Dakota — NDSU A1825, revised March 2026](https://www.ndsu.edu/agriculture/extension/publications/field-guide-sustainable-production-high-quality-durum-wheat-north-dakota).
