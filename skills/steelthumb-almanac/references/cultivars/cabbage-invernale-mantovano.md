---
type: Cultivar
title: Invernale Mantovano savoy cabbage
description: Named large winter selection with supplier layout and harvest, retaining seasonal uncertainty.
status: draft
sources:
- id: rhs-mantovano
  title: RHS Plants — cabbage (savoy) Invernale Mantovano; product SD30000243
  resource: https://rhs.crocdn.co.uk/plants/_/cabbage-of-mantova/classid.2000007366/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: The supplier identifies Invernale Mantovano as a late, large-headed Brassica oleracea Capitata
      Group savoy.
    applicability:
      conditions: RHS Plants UK retail instructions for Invernale Mantovano savoy cabbage, SD30000243;
        supplier guidance, not an independently inspected cultivar trial.
    evidence:
    - source_id: rhs-mantovano
      relation: supports
      locator: Product heading and description
  - id: spacing
    kind: recommendation
    statement: The supplier spaces plants 40–45 cm apart, with 45–60 cm between rows.
    applicability:
      conditions: RHS Plants UK retail instructions for Invernale Mantovano savoy cabbage, SD30000243;
        supplier guidance, not an independently inspected cultivar trial.
    evidence:
    - source_id: rhs-mantovano
      relation: supports
      locator: Sowing instructions
    quantity:
      property: plant_spacing
      unit: cm
      min: 40
      max: 45
      basis: Named cultivar field plants; row distance separately 45–60 cm.
  - id: harvest
    kind: recommendation
    statement: Harvest firm, filled heads by cutting the base with a sharp knife.
    applicability:
      conditions: RHS Plants UK retail instructions for Invernale Mantovano savoy cabbage, SD30000243;
        supplier guidance, not an independently inspected cultivar trial.
    evidence:
    - source_id: rhs-mantovano
      relation: supports
      locator: How to care for cabbage of Mantova
  relations:
  - predicate: cultivar_of
    target: /crops/savoy-cabbage.md
---

# Invernale Mantovano savoy cabbage

<a id="identity"></a>
The supplier identifies Invernale Mantovano as a late, large-headed Brassica oleracea Capitata Group savoy.[^rhs-mantovano]

<a id="spacing"></a>
The supplier spaces plants 40–45 cm apart, with 45–60 cm between rows.[^rhs-mantovano]

<a id="harvest"></a>
Harvest firm, filled heads by cutting the base with a sharp knife.[^rhs-mantovano]

Within [savoy cabbage](../crops/savoy-cabbage.md). Use the exact supplier label; the retailer also displays Mantova and “of Mantova,” but no broader synonym or origin history is asserted here.

Follow [winter planning](../guides/savoy-winter-crop.md) and the linked general cabbage sowing/transplant tasks. The supplier's January-under-glass and protected October sowing branches are not adopted as broadly applicable schedules; obtain a local seasonal packet before using either. No fixed cold tolerance, head mass or pot count is established.

For splitting or decline, use the [cabbage investigation](../procedures/care-for-cabbage.md) with cultivar, soil-moisture and recent-weather records. Observe subsequent head development; do not assume a feeding change repairs a split head. [Fertilizer timing discrepancy](../sources/savoy-research.md#feeding) remains unresolved.


[^rhs-mantovano]: [RHS Plants — cabbage (savoy) Invernale Mantovano; product SD30000243](https://rhs.crocdn.co.uk/plants/_/cabbage-of-mantova/classid.2000007366/).
