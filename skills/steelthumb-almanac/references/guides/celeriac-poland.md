---
type: Guide
title: Celeriac in Poland
description: Regional field-transplant and care evidence for an autumn celeriac crop.
status: draft
sources:
- id: inhort-celeriac-2023
  title: InHort / GIORiN — Integrowana produkcja selera korzeniowego (January 2023)
  resource: https://www.gov.pl/attachment/36182ca1-8eca-49e1-9dc3-5d1d3bdf3034
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: plant-stage
    kind: descriptive
    statement: Transplants should have 3–5 true leaves.
    applicability:
      conditions: Polish 2023 field celeriac methodology; autumn/storage crop where specified, not a universal
        calendar or Brilliant-specific trial.
    evidence:
    - source_id: inhort-celeriac-2023
      relation: supports
      locator: Printed p. 7, section 2.3
    quantity:
      property: transplant_true_leaf_count
      unit: leaf
      min: 3
      max: 5
      basis: Polish field-transplant readiness.
  - id: autumn-season
    kind: descriptive
    statement: For autumn harvest, the Polish planting window is late May to early June, weather permitting.
    applicability:
      conditions: Polish 2023 field celeriac methodology; autumn/storage crop where specified, not a universal
        calendar or Brilliant-specific trial.
    evidence:
    - source_id: inhort-celeriac-2023
      relation: supports
      locator: Printed pp. 7–8, section 2.3
  - id: storage-layout
    kind: descriptive
    statement: For storage production, the manual specifies a 45 × 30–40 cm layout.
    applicability:
      conditions: Polish 2023 field celeriac methodology; autumn/storage crop where specified, not a universal
        calendar or Brilliant-specific trial.
    evidence:
    - source_id: inhort-celeriac-2023
      relation: supports
      locator: Printed p. 8, section 2.3
    quantity:
      property: planting_layout_fixed_dimension
      unit: cm
      value: 45
      basis: Other dimension 30–40 cm; axes are not explicitly labeled in this passage.
  - id: plant-depth
    kind: descriptive
    statement: Excessively deep planting can produce elongated, narrow swollen bases.
    applicability:
      conditions: Polish 2023 field celeriac methodology; autumn/storage crop where specified, not a universal
        calendar or Brilliant-specific trial.
    evidence:
    - source_id: inhort-celeriac-2023
      relation: supports
      locator: Printed p. 8, section 2.3
  - id: weed-care
    kind: descriptive
    statement: During mechanical weeding, avoid deep cultivation and root injury.
    applicability:
      conditions: Polish 2023 field celeriac methodology; autumn/storage crop where specified, not a universal
        calendar or Brilliant-specific trial.
    evidence:
    - source_id: inhort-celeriac-2023
      relation: supports
      locator: Printed p. 8, section 2.3
  - id: soil-test
    kind: descriptive
    statement: Base mineral fertilization on chemical soil analysis.
    applicability:
      conditions: Polish 2023 field celeriac methodology; autumn/storage crop where specified, not a universal
        calendar or Brilliant-specific trial.
    evidence:
    - source_id: inhort-celeriac-2023
      relation: supports
      locator: Printed p. 8, section 2.5
  - id: water-season
    kind: descriptive
    statement: Irrigate throughout growth; July–October enlargement receives particular attention, with
      frequency and volume adjusted to weather.
    applicability:
      conditions: Polish 2023 field celeriac methodology; autumn/storage crop where specified, not a universal
        calendar or Brilliant-specific trial.
    evidence:
    - source_id: inhort-celeriac-2023
      relation: supports
      locator: Printed p. 9, section 2.6
  - id: hardening-difference
    kind: descriptive
    statement: The Polish manual hardens seedlings through reduced watering and gradual exposure to lower
      temperatures.
    applicability:
      conditions: Polish 2023 field celeriac methodology; autumn/storage crop where specified, not a universal
        calendar or Brilliant-specific trial.
    evidence:
    - source_id: inhort-celeriac-2023
      relation: supports
      locator: Printed p. 7, section 2.3
---

# Celeriac in Poland

This reference extends the [celeriac collection](../crops/celeriac.md) with Polish institutional guidance. It is a partial regional route, not an integrated-production certification checklist. Choose a locally suitable labeled cultivar before applying these settings; the manual does not establish performance of the collection’s [Brilliant selection](../cultivars/celeriac-brilliant.md).

## Field establishment

<a id="plant-stage"></a>
Transplants should have 3–5 true leaves.[^inhort-celeriac-2023]

<a id="autumn-season"></a>
For autumn harvest, the Polish planting window is late May to early June, weather permitting.[^inhort-celeriac-2023]

<a id="storage-layout"></a>
For storage production, the manual specifies a 45 × 30–40 cm layout.[^inhort-celeriac-2023]

<a id="plant-depth"></a>
Excessively deep planting can produce elongated, narrow swollen bases.[^inhort-celeriac-2023]

Use these settings as a distinct branch. Do not silently replace the [existing UK layout](../procedures/sow-and-plant-celeriac.md#plant-layout) or treat the calendar as a frost guarantee. The depth warning supplies no numerical depth; the UK crown-at-soil-level instruction is an explicitly external reference if used here.

## Care and hardening boundary

<a id="weed-care"></a>
During mechanical weeding, avoid deep cultivation and root injury.[^inhort-celeriac-2023]

<a id="soil-test"></a>
Base mineral fertilization on chemical soil analysis.[^inhort-celeriac-2023]

<a id="water-season"></a>
Irrigate throughout growth; July–October enlargement receives particular attention, with frequency and volume adjusted to weather.[^inhort-celeriac-2023]

<a id="hardening-difference"></a>
The Polish manual hardens seedlings through reduced watering and gradual exposure to lower temperatures.[^inhort-celeriac-2023]

The [supplier nursery route](../procedures/sow-and-plant-celeriac.md#harden) explicitly avoids lowering temperature during hardening. These instructions differ; no compromise temperature is inferred. Obtain nursery guidance for the actual cultivar and local planting conditions before selecting a hardening method.

A soil test still needs locally interpreted amendment/product instructions. No fertilizer dose is supplied here. Irrigation percentages in the source lack a clear measurement basis in the inspected passage, so they are not controller setpoints. These field instructions do not establish container, hydroponic, aquaponic or aeroponic settings.

## Finish the route

The maintained [harvest procedure](../procedures/harvest-celeriac.md) supplies size and lifting references from other regions. Using those actions with this planting branch is an editorial transfer, not a Polish trial. Complete local cultivar selection, nursery conditions, fertility interpretation, diagnostic follow-up and storage before treating this as a stand-alone regional production program. Record dates, actual weather, plant stage, deviations and harvested quality when an attempt occurs. No attempt or outcome has been supplied.

[Source inspection](../sources/celeriac-research.md).


[^inhort-celeriac-2023]: [InHort / GIORiN — Integrowana produkcja selera korzeniowego (January 2023)](https://www.gov.pl/attachment/36182ca1-8eca-49e1-9dc3-5d1d3bdf3034).


For the Polish harvest window and holding conditions, see [storage evidence](celeriac-storage-evidence.md). A complete storage procedure remains unfinished.
