---
type: Procedure
title: Plant raspberry ground rows in the Minnesota route
description: Distinct bare-root and plug placement in prepared accessible rows.
status: draft
sources:
- id: umn-rasp-plant
  title: Annie Klodd — Planting raspberries, UMN (reviewed 2026)
  resource: https://extension.umn.edu/agriculture/specialty-crops/commercial-fruit-production/raspberry-farming/planting-raspberries
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: spacing
    kind: recommendation
    statement: Space plants 2–3 ft apart within rows.
    applicability:
      conditions: Minnesota commercial-row advisory, applied to labeled red/yellow raspberries; local
        nursery material and soil conditions must match.
    evidence:
    - source_id: umn-rasp-plant
      relation: supports
      locator: Plant spacing
    quantity:
      property: plant_spacing
      unit: ft
      min: 2
      max: 3
      basis: Within-row spacing; closer fall-bearing trial claim not adopted.
  - id: aisles
    kind: recommendation
    statement: Use row centers at least 6.5–8 ft apart to retain harvest access as foliage expands.
    applicability:
      conditions: Minnesota commercial-row advisory, applied to labeled red/yellow raspberries; local
        nursery material and soil conditions must match.
    evidence:
    - source_id: umn-rasp-plant
      relation: supports
      locator: Row spacing
    quantity:
      property: row_center_spacing
      unit: ft
      min: 6.5
      max: 8
      basis: Source minimum-layout range; allow more room where access or canopy requires.
  - id: store-bare
    kind: recommendation
    statement: If dormant bare-root stock cannot be planted immediately, refrigerate it with roots moist
      and wrapped.
    applicability:
      conditions: Minnesota commercial-row advisory, applied to labeled red/yellow raspberries; local
        nursery material and soil conditions must match.
    evidence:
    - source_id: umn-rasp-plant
      relation: supports
      locator: Planting bare-root plants
  - id: bare-roots
    kind: recommendation
    statement: Lay bare roots horizontally in a shallow trench with the cane stub above the soil, then
      backfill to cover the roots.
    applicability:
      conditions: Minnesota commercial-row advisory, applied to labeled red/yellow raspberries; local
        nursery material and soil conditions must match.
    evidence:
    - source_id: umn-rasp-plant
      relation: supports
      locator: Planting bare-root plants
  - id: plug
    kind: recommendation
    statement: For plugs, make holes slightly deeper than the plug and keep all roots below soil while
      leaves and stem remain aboveground.
    applicability:
      conditions: Minnesota commercial-row advisory, applied to labeled red/yellow raspberries; local
        nursery material and soil conditions must match.
    evidence:
    - source_id: umn-rasp-plant
      relation: supports
      locator: Planting plug plants
  - id: water-in
    kind: recommendation
    statement: Water immediately after planting either material type.
    applicability:
      conditions: Minnesota commercial-row advisory, applied to labeled red/yellow raspberries; local
        nursery material and soil conditions must match.
    evidence:
    - source_id: umn-rasp-plant
      relation: supports
      locator: Planting bare-root plants; Planting plug plants
  - id: weeds
    kind: recommendation
    statement: Control weeds before planting and keep rows weeded during establishment.
    applicability:
      conditions: Minnesota commercial-row advisory, applied to labeled red/yellow raspberries; local
        nursery material and soil conditions must match.
    evidence:
    - source_id: umn-rasp-plant
      relation: supports
      locator: Final paragraph
  relations:
  - predicate: applies_to
    target: /crops/raspberry.md
---

# Plant raspberry ground rows in the Minnesota route

## Site and material decisions

Use locally suitable, healthy nursery red/yellow [raspberries](../crops/raspberry.md), with bearing type recorded. Start with a sunny, drained site and a suitable water source; this task does not rehabilitate waterlogged land. Arrange an appropriate support plan before plants spread. Trellis construction remains a separate research gap.

The source places planting in May once soil is workable in Minnesota. Match timing and frost/acclimation requirements to the actual stock and nursery directions. Actively growing plugs are not dormant canes. Soil preparation and nutrient amendments should follow [testing decisions](../guides/raspberry-ground-water-and-nutrients.md), not the container feed recipe.

<a id="spacing"></a>
Space plants 2–3 ft apart within rows.[^umn-rasp-plant]

<a id="aisles"></a>
Use row centers at least 6.5–8 ft apart to retain harvest access as foliage expands.[^umn-rasp-plant]

Editorial preparation: mark row centers and plant locations; prepare workable soil in the rows while preserving stable access between them. Have water ready before opening trenches or removing plugs from their cells.

## Choose one stock branch

<a id="store-bare"></a>
If dormant bare-root stock cannot be planted immediately, refrigerate it with roots moist and wrapped.[^umn-rasp-plant]

<a id="bare-roots"></a>
Lay bare roots horizontally in a shallow trench with the cane stub above the soil, then backfill to cover the roots.[^umn-rasp-plant]

<a id="plug"></a>
For plugs, make holes slightly deeper than the plug and keep all roots below soil while leaves and stem remain aboveground.[^umn-rasp-plant]

For bare roots, the source describes several inches of cover sufficient to remain over roots after settling, but also refers to nursery instructions. Resolve that depth for the supplied material before planting; this page does not invent a numeric value or combine it with the conflicting crown-above-ground wording in the home-garden guide. Storage temperature/duration is also unspecified, so get supplier limits if planting is delayed.

For plugs, remove the cell/container and place the intact rooted plug without burying foliage. Editorial execution: backfill gently, then check position after watering; adjust if settling exposes roots or covers the stem. Do not use the plug branch for a large mature potted bush without nursery guidance.

<a id="water-in"></a>
Water immediately after planting either material type.[^umn-rasp-plant]

<a id="weeds"></a>
Control weeds before planting and keep rows weeded during establishment.[^umn-rasp-plant]

## Follow-up

Inspect settling, drainage, moisture in both root material and surrounding soil, and new growth. Record stock type, nursery instructions and planting date. Persistent wilt in moist soil warrants root/site investigation rather than automatic added water.

The farm guide prefers unmulched planting rows to aid cane emergence and avoid excessive wetness; its aisles may have different cover. The [source record](../sources/raspberry-ground-research.md) preserves the difference from home-garden mulching. No soil-sterilization, herbicide or numeric irrigation prescription is included. Continue with [ground care](../guides/raspberry-ground-water-and-nutrients.md), [type-based cane removal](prune-red-yellow-raspberries.md) and [harvest](harvest-raspberries.md). Full density/height management remains incomplete.


[^umn-rasp-plant]: [Annie Klodd — Planting raspberries, UMN (reviewed 2026)](https://extension.umn.edu/agriculture/specialty-crops/commercial-fruit-production/raspberry-farming/planting-raspberries).
