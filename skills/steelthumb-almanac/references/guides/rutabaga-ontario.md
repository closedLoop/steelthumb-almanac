---
type: Guide
title: Rutabaga in Ontario field production
description: Regional establishment and harvest controls, with a retained storage-source conflict.
status: draft
sources:
- id: ontario-839-2024
  title: 'Ontario Ministry of Agriculture, Food and Rural Affairs — Publication 839: Guide to Vegetable
    Production in Ontario (2024)'
  resource: https://www.ontario.ca/files/2024-02/omafra-guide-to-vegetable-production-in-ontario-en-2024-02-15.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: maincrop-season
    kind: descriptive
    statement: Ontario seeds storage rutabagas from late May to late June.
    applicability:
      conditions: Ontario commercial field rutabaga guidance, Publication 839; not a home-container protocol.
    evidence:
    - source_id: ontario-839-2024
      relation: supports
      locator: Printed p. 309, Seeding and Spacing
  - id: depth
    kind: descriptive
    statement: Ontario specifies 0.6–1.2 cm sowing depth.
    applicability:
      conditions: Ontario commercial field rutabaga guidance, Publication 839; not a home-container protocol.
    evidence:
    - source_id: ontario-839-2024
      relation: supports
      locator: Printed p. 309, Seeding and Spacing
    quantity:
      property: sowing_depth
      unit: cm
      min: 0.6
      max: 1.2
      basis: Main field crop; not transplant depth.
  - id: stand-uniformity
    kind: descriptive
    statement: Ontario links stand gaps with oversized, cracked neighboring roots.
    applicability:
      conditions: Ontario commercial field rutabaga guidance, Publication 839; not a home-container protocol.
    evidence:
    - source_id: ontario-839-2024
      relation: supports
      locator: Printed p. 309, Seeding and Spacing
  - id: handling
    kind: descriptive
    statement: Avoid harvest cuts, scrapes and bruising.
    applicability:
      conditions: Ontario commercial field rutabaga guidance, Publication 839; not a home-container protocol.
    evidence:
    - source_id: ontario-839-2024
      relation: supports
      locator: Printed p. 311, Harvest
  - id: wax-boundary
    kind: descriptive
    statement: Ontario advises against waxing rutabagas before storage.
    applicability:
      conditions: Ontario commercial field rutabaga guidance, Publication 839; not a home-container protocol.
    evidence:
    - source_id: ontario-839-2024
      relation: supports
      locator: Printed p. 311, Waxing and Trimming
  - id: chapter-humidity
    kind: descriptive
    statement: The rutabaga chapter specifies 90–95% storage relative humidity.
    applicability:
      conditions: Ontario commercial field rutabaga guidance, Publication 839; not a home-container protocol.
    evidence:
    - source_id: ontario-839-2024
      relation: supports
      locator: Printed p. 311, storage paragraph
    quantity:
      property: storage_relative_humidity
      unit: '%'
      min: 90
      max: 95
      basis: Chapter recommendation; conflicts with general table, not selected here.
  - id: table-humidity
    kind: descriptive
    statement: The general storage table lists 98–100% relative humidity for rutabagas.
    applicability:
      conditions: Ontario commercial field rutabaga guidance, Publication 839; not a home-container protocol.
    evidence:
    - source_id: ontario-839-2024
      relation: supports
      locator: Printed p. 34, Table 3–1, Rutabagas row
    quantity:
      property: storage_relative_humidity
      unit: '%'
      min: 98
      max: 100
      basis: General commercial-storage table; not averaged with crop chapter.
---

# Rutabaga in Ontario field production

Use this Ontario branch from the [rutabaga hub](../crops/rutabaga.md). It is a commercial-field reference, not evidence that every Ontario location or home system uses the same schedule. Confirm local cultivar and field conditions before choosing a route.

## Establishment

<a id="maincrop-season"></a>
Ontario seeds storage rutabagas from late May to late June.[^ontario-839-2024]

<a id="depth"></a>
Ontario specifies 0.6–1.2 cm sowing depth.[^ontario-839-2024]

<a id="stand-uniformity"></a>
Ontario links stand gaps with oversized, cracked neighboring roots.[^ontario-839-2024]

Keep the regional calendar separate from the [Iowa route](../procedures/sow-rutabaga.md). Record emergence gaps and subsequent root sizes; uniformity is a management objective, not a guarantee of marketability. Crop spacing, local fertility and water management still need a complete Ontario task review before this becomes a stand-alone production procedure.

## Harvest handling

<a id="handling"></a>
Avoid harvest cuts, scrapes and bruising.[^ontario-839-2024]

<a id="wax-boundary"></a>
Ontario advises against waxing rutabagas before storage.[^ontario-839-2024]

For a home-scale lifting action, the existing [fork-harvest procedure](../procedures/harvest-rutabaga.md#dig) is a disclosed transfer. This guide supplies no industrial waxing method or home preservation recipe.

## Unresolved storage discrepancy

<a id="chapter-humidity"></a>
The rutabaga chapter specifies 90–95% storage relative humidity.[^ontario-839-2024]

<a id="table-humidity"></a>
The general storage table lists 98–100% relative humidity for rutabagas.[^ontario-839-2024]

These values appear in different parts of the same manual. Both have counterparts in [other extension storage guidance](../sources/rutabaga-storage-research.md), but that does not resolve this manual’s discrepancy; do not average them. Ask for an applicable corrected storage recommendation before specifying a controlled storage program. Storage temperature, duration and monitoring must be assessed together rather than selecting humidity alone.

[Source inspection](../sources/rutabaga-research.md). This addition does not close Ontario-wide, Nordic or controlled-system coverage.


[^ontario-839-2024]: [Ontario Ministry of Agriculture, Food and Rural Affairs — Publication 839: Guide to Vegetable Production in Ontario (2024)](https://www.ontario.ca/files/2024-02/omafra-guide-to-vegetable-production-in-ontario-en-2024-02-15.pdf).
