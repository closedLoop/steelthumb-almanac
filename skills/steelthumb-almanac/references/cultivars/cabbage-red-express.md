---
type: Cultivar
title: Red Express cabbage
description: OSC’s small-garden red cabbage description and cultivar-specific spacing.
status: draft
sources:
- id: osc-catalogue-2026
  title: OSC Seeds — 2026 Seed Catalogue, printed p. 10
  resource: https://www.oscseeds.com/wp-content/uploads/2025/11/OSC_Guide_2026_web.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: head
    kind: descriptive
    statement: OSC describes Red Express as dark purple-red, with tightly packed heads around 12 cm in
      diameter and an average mass of 1–1.8 kg.
    applicability:
      conditions: OSC 2026 Red Express supplier description; estimated head traits, not measured household
        yield.
    evidence:
    - source_id: osc-catalogue-2026
      relation: supports
      locator: p. 10, item 1332 Red Express
  - id: spacing
    kind: descriptive
    statement: OSC gives Red Express spacing of 20–30 cm between plants.
    applicability:
      conditions: OSC 2026 named cultivar offering; row distance or square-grid layout is not specified
        in this cultivar passage.
    evidence:
    - source_id: osc-catalogue-2026
      relation: supports
      locator: p. 10, item 1332 Red Express
  relations:
  - predicate: cultivar_of
    target: /crops/cabbage.md
---

# Red Express cabbage

A named red selection within [heading cabbage](../crops/cabbage.md). Match the actual seed packet to this supplier offering before applying its traits.

<a id="head"></a>
OSC describes Red Express as dark purple-red, with tightly packed heads around 12 cm in diameter and an average mass of 1–1.8 kg.[^osc-catalogue-2026]

<a id="spacing"></a>
OSC gives Red Express spacing of 20–30 cm between plants.[^osc-catalogue-2026]

## Planning limits

The specific plant interval is closer than [OSC’s general cabbage layout](../guides/cabbage-ontario-seed-guidance.md#spacing). Do not silently attach the general row distance to the cultivar claim or use it to calculate a tested plant population. The source does not establish pot capacity, hydroponic spacing or yield per area.

The catalog prints a maturity-day number without an origin stated in this entry; it is not adopted as days from sowing or transplanting. Confirm the packet’s maturity basis and local season. Head size/mass is a supplier estimate, not a required threshold overriding the [firmness check](../procedures/harvest-cabbage-osc.md#ready). [Evidence scope](../sources/cabbage-ontario-research.md).


[^osc-catalogue-2026]: [OSC Seeds — 2026 Seed Catalogue, printed p. 10](https://www.oscseeds.com/wp-content/uploads/2025/11/OSC_Guide_2026_web.pdf).
