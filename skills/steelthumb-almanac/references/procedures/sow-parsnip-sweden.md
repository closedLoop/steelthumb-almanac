---
type: Procedure
title: 'Sow parsnip: Swedish supplier branch'
description: A row-sown White Gem branch with initial seed rate distinct from final
  stand.
status: draft
sources:
- id: lindbloms-white-gem
  title: Lindbloms Frö — White Gem, ekologiskt frö; product description and Odla palsternacka;
    undated
  resource: https://www.lindbloms.se/gronsaker/palsternacka/white-gem-ekologiskt-fro/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Sow when the ground becomes workable.
    applicability:
      conditions: Lindbloms Swedish outdoor guidance accompanying White Gem seed;
        not a regional trial or container protocol.
    evidence:
    - source_id: lindbloms-white-gem
      relation: supports
      locator: Odla palsternacka, Såtid
  - id: depth
    kind: recommendation
    statement: Cover seed 1–1.5 cm deep.
    applicability:
      conditions: Lindbloms Swedish outdoor guidance accompanying White Gem seed;
        not a regional trial or container protocol.
    evidence:
    - source_id: lindbloms-white-gem
      relation: supports
      locator: Odla palsternacka, Sådjup
    quantity:
      property: sowing_depth
      unit: cm
      min: 1
      max: 1.5
      basis: Soil cover for direct sowing.
  - id: seed-rate
    kind: recommendation
    statement: Use approximately 25 seeds per metre of row.
    applicability:
      conditions: Lindbloms Swedish outdoor guidance accompanying White Gem seed;
        not a regional trial or container protocol.
    evidence:
    - source_id: lindbloms-white-gem
      relation: supports
      locator: Odla palsternacka, Utsädesmängd
    quantity:
      property: linear_sowing_rate
      unit: seed/m
      value: 25
      basis: Initial seeds per linear metre; not final plants or an area rate.
  - id: layout
    kind: recommendation
    statement: Space rows about 50 cm apart and final plants 8–12 cm apart.
    applicability:
      conditions: Lindbloms Swedish outdoor guidance accompanying White Gem seed;
        not a regional trial or container protocol.
    evidence:
    - source_id: lindbloms-white-gem
      relation: supports
      locator: Odla palsternacka, Plantavstånd and Radavstånd
    quantity:
      property: final_in_row_spacing
      unit: cm
      min: 8
      max: 12
      basis: Between retained plants; row spacing is separately 50 cm.
  relations:
  - predicate: applies_to
    target: /crops/parsnip.md
  - predicate: applies_to
    target: /cultivars/parsnip-white-gem.md
---

# Sow parsnip: Swedish supplier branch

Start with labeled [White Gem](../cultivars/parsnip-white-gem.md) seed for cultivated [parsnip roots](../crops/parsnip.md), water, a ruler and row markers. This task selects Lindbloms' spring row-sowing branch. It is not a planting calendar for every Swedish latitude.

Prepare the rooting site using the [existing bed-preparation guidance](sow-parsnip.md#site), fresh-seed check and local soil-test decision. These UK/Utah links are explicit editorial adaptations, not Lindbloms trial results. Preserve the existing amendment-timing distinction instead of combining conflicting compost instructions.

<a id="season"></a>
Sow when the ground becomes workable.[^lindbloms-white-gem]

<a id="layout"></a>
Space rows about 50 cm apart and final plants 8–12 cm apart.[^lindbloms-white-gem]

<a id="depth"></a>
Cover seed 1–1.5 cm deep.[^lindbloms-white-gem]

<a id="seed-rate"></a>
Use approximately 25 seeds per metre of row.[^lindbloms-white-gem]

Editorial sequence: mark rows, make shallow drills, distribute the seed at the initial rate, cover to the stated depth and label the sowing. Follow the [moisture and careful weeding task](care-for-parsnip.md); its source scope remains UK/US. Thin established seedlings to the final plant spacing, using the linked [handling protection](care-for-parsnip.md#handling). Initial sowing density is not the final stand.

Record seed lot/year, date, emergence and thinning. If a row remains sparse, distinguish seeds that never emerged from seedlings subsequently lost. Check seed age, surface drying and crusting before deciding on replacement sowing; obtain local seasonal advice before resowing. No rescue deadline or seed-lot germination guarantee is supplied.

Continue [care](care-for-parsnip.md) and [root lifting](harvest-parsnip.md), retaining their regional qualifications. The existing UK harvest calendar is not imported as a Swedish maturity date. This task ends at establishment; local nutrition/water amounts, autumn sowing, overwinter survival, storage and protected/soilless routes remain unresolved. [Swedish source comparison](../sources/parsnip-sweden-research.md).

[^lindbloms-white-gem]: [Lindbloms — White Gem](https://www.lindbloms.se/gronsaker/palsternacka/white-gem-ekologiskt-fro/).
