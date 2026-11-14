---
type: GrowingSystem
title: In-ground raspberries in a high tunnel
description: Protected soil-grown rows with bearing-type support and seasonal operating constraints.
status: draft
sources:
- id: umn-rasp-tunnel
  title: Annie Klodd — Growing high tunnel raspberries, UMN Extension (reviewed 2022)
  resource: https://extension.umn.edu/agriculture/specialty-crops/commercial-fruit-production/raspberry-farming/growing-high-tunnel-raspberries
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: support
    kind: recommendation
    statement: Trellis both bearing types; keep canes clear of aisles.
    applicability:
      conditions: UMN advisory for soil-grown high-tunnel raspberries in Minnesota/Great Lakes conditions;
        not hydroponics or a universal climate prescription.
    evidence:
    - source_id: umn-rasp-tunnel
      relation: supports
      locator: Trellising
  - id: primocane-wires
    kind: recommendation
    statement: For primocane-bearing plants, begin with wires near 3 and 6 ft; add support as needed.
    applicability:
      conditions: UMN advisory for soil-grown high-tunnel raspberries in Minnesota/Great Lakes conditions;
        not hydroponics or a universal climate prescription.
    evidence:
    - source_id: umn-rasp-tunnel
      relation: supports
      locator: Trellising — Primocane-bearing
    quantity:
      property: lower_trellis_wire_height
      unit: ft
      value: 3
      basis: Approximate lower wire; upper wire about 6 ft. Minimum two wires, not structural engineering.
  - id: drip-layout
    kind: recommendation
    statement: Provide two drip tapes per row; avoid overhead sprinklers.
    applicability:
      conditions: UMN advisory for soil-grown high-tunnel raspberries in Minnesota/Great Lakes conditions;
        not hydroponics or a universal climate prescription.
    evidence:
    - source_id: umn-rasp-tunnel
      relation: supports
      locator: Nutrient management and irrigation
    quantity:
      property: drip_tapes_per_row
      unit: tape/row
      value: 2
      basis: Soil-grown tunnel row; emitter spacing, flow and runtime unspecified.
  - id: fabric
    kind: recommendation
    statement: Keep landscape fabric in aisles rather than planting rows, where it restricts replacement
      canes.
    applicability:
      conditions: UMN advisory for soil-grown high-tunnel raspberries in Minnesota/Great Lakes conditions;
        not hydroponics or a universal climate prescription.
    evidence:
    - source_id: umn-rasp-tunnel
      relation: supports
      locator: Weed management — In-row; Between rows
---

# In-ground raspberries in a high tunnel

This arrangement grows [raspberries](../crops/raspberry.md) rooted in ground inside a tunnel. Use the [ground planting task](../procedures/plant-raspberry-ground-rows-minnesota.md) for stock distinctions; confirm that the actual structure can accommodate the chosen row spacing, access and cultivar before adopting that layout.

## Layout decisions

<a id="support"></a>
Trellis both bearing types; keep canes clear of aisles.[^umn-rasp-tunnel]

<a id="primocane-wires"></a>
For primocane-bearing plants, begin with wires near 3 and 6 ft; add support as needed.[^umn-rasp-tunnel]

<a id="drip-layout"></a>
Provide two drip tapes per row; avoid overhead sprinklers.[^umn-rasp-tunnel]

<a id="fabric"></a>
Keep landscape fabric in aisles rather than planting rows, where it restricts replacement canes.[^umn-rasp-tunnel]

The wire heights are a crop-support reference, not specifications for posts, anchors, tension or the tunnel frame. Floricane supports need separate attention to fruiting-lateral positions; a completed construction task is still missing. Do not attach crop wires to an unrated frame by inference.

## Operating inputs

Use [seasonal management](../guides/raspberry-tunnel-seasonal-management.md), [measured water/nutrient decisions](../guides/raspberry-ground-water-and-nutrients.md) and the existing [harvest task](../procedures/harvest-raspberries.md). Editorial commissioning checklist: identify stock and bearing strategy, map the wetted root zone, measure emitter delivery, confirm access to vents, and document the structure supplier's cover-removal and winter-load instructions.

This profile does not specify controller temperatures, emitter runtime, nutrient concentration, pollination arrangements or a pest-monitoring protocol. Resolve those inputs before treating it as a complete production plan. It does not establish cultivar performance or transfer to heated greenhouses, containers or recirculating solution culture. [Source scope](../sources/raspberry-tunnel-research.md).


[^umn-rasp-tunnel]: [Annie Klodd — Growing high tunnel raspberries, UMN Extension (reviewed 2022)](https://extension.umn.edu/agriculture/specialty-crops/commercial-fruit-production/raspberry-farming/growing-high-tunnel-raspberries).
