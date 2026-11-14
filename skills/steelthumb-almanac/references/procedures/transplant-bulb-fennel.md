---
type: Procedure
title: Transplant bulb fennel to a bed
description: Italian supplier layout with disclosed RHS hardening and planting-depth instructions.
status: draft
sources:
- id: ortomio-fennel
  title: 'Orto Mio — Finocchio: consigli di coltivazione (undated)'
  resource: https://www.ortomio.it/piante-da-orto/finocchio
- id: rhs-florence-fennel
  title: RHS Advice Team — How to Grow Florence Fennel (undated)
  resource: https://www.rhs.org.uk/vegetables/florence-fennel/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: layout
    kind: descriptive
    statement: Space plants 25 cm apart, with rows 40–60 cm apart; use wider row spacing on more fertile
      ground.
    applicability:
      conditions: Orto Mio Italian guidance for its bulb-fennel transplants; choose variety and local
        season. Not a trial of Orazio or a global schedule.
    evidence:
    - source_id: ortomio-fennel
      relation: supports
      locator: TRAPIANTO — Distanze
    quantity:
      property: plant_spacing
      unit: cm
      value: 25
      basis: Within-row distance; row range 40–60 cm.
  - id: remove-plug
    kind: descriptive
    statement: Thoroughly wet the plug medium, then press the pack from outside to release plants without
      damaging roots.
    applicability:
      conditions: Orto Mio Italian guidance for its bulb-fennel transplants; choose variety and local
        season. Not a trial of Orazio or a global schedule.
    evidence:
    - source_id: ortomio-fennel
      relation: supports
      locator: TRAPIANTO — Tecnica
  - id: harden
    kind: recommendation
    statement: Harden plants to outdoor conditions before transplanting after the last frost.
    applicability:
      conditions: RHS UK transplant guidance, explicitly transferred to this Italian supplier layout.
    evidence:
    - source_id: rhs-florence-fennel
      relation: supports
      locator: Planting
  - id: depth
    kind: recommendation
    statement: Plant at the previous growing depth and water in well.
    applicability:
      conditions: RHS UK planting technique, explicitly transferred to this Italian supplier layout.
    evidence:
    - source_id: rhs-florence-fennel
      relation: supports
      locator: Planting
  relations:
  - predicate: applies_to
    target: /crops/bulb-fennel.md
---

# Transplant bulb fennel to a bed

Use labeled [bulb fennel](../crops/bulb-fennel.md) transplants and a prepared, drained bed, water and a spacing measure. Select the cultivar and a local field window using the [Italian regional guide](../guides/bulb-fennel-italy.md) where applicable. Check the [site preparation](sow-bulb-fennel.md#site) and obtain local fertility instructions before planting.

This procedure combines Orto Mio layout/plug removal with RHS UK hardening and depth instructions. It is an editorial combination, not an independently tested Italian method. Purchased Orto Mio plugs are the primary material context. Applying it to the [Orazio nursery route](raise-bulb-fennel-transplants.md) is an additional cultivar transfer and replaces that supplier’s different plant spacing; do not claim the two layouts are equivalent.

## Acclimatise and place

<a id="harden"></a>
Harden plants to outdoor conditions before transplanting after the last frost.[^rhs-florence-fennel]

<a id="layout"></a>
Space plants 25 cm apart, with rows 40–60 cm apart; use wider row spacing on more fertile ground.[^ortomio-fennel]

<a id="remove-plug"></a>
Thoroughly wet the plug medium, then press the pack from outside to release plants without damaging roots.[^ortomio-fennel]

<a id="depth"></a>
Plant at the previous growing depth and water in well.[^rhs-florence-fennel]

Use local conditions as well as calendar references before planting. Hardening is required, but no fixed duration or temperature progression is established here; obtain nursery-specific instructions if plants have been raised under controlled conditions. Preserve the plug and previous soil mark when placing it in the bed. Do not substitute seed depth for transplant depth.

## Follow establishment

Continue [moisture and diagnostic checks](care-for-bulb-fennel.md), with the [Italian surface-moisture reference](../guides/bulb-fennel-italy.md#water) kept distinct from a measured irrigation dose. Record root disturbance, watering, weather, planting date and later wilting or flowering. Investigate persistent failure to establish rather than automatically adding fertilizer. The [harvest task](harvest-bulb-fennel.md) provides physical removal; select the locally appropriate size endpoint before the crop reaches maturity.

This is an outdoor bed route. Containers, fabric bags and nutrient-solution systems need their own geometry and feeding evidence. [Source inspection](../sources/bulb-fennel-research.md).


[^ortomio-fennel]: [Orto Mio — Finocchio: consigli di coltivazione (undated)](https://www.ortomio.it/piante-da-orto/finocchio).
[^rhs-florence-fennel]: [RHS Advice Team — How to Grow Florence Fennel (undated)](https://www.rhs.org.uk/vegetables/florence-fennel/grow-your-own).
