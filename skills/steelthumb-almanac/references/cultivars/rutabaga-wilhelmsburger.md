---
type: Cultivar
title: Wilhelmsburger rutabaga
description: Swedish supplier-listed rutabaga with a named sowing layout and qualified maturity estimate.
status: draft
sources:
- id: lindbloms-wilhelmsburger
  title: Lindbloms Frö — Wilhelmsburger, demeter/ekologiskt frö, article 1986
  resource: https://www.lindbloms.se/gronsaker/kalrot/wilhelmsburger-demeter-ekologiskt-fro/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Lindbloms lists Wilhelmsburger as a German rutabaga variety with a green shoulder.
    applicability:
      conditions: Swedish supplier listing for Wilhelmsburger; confirm actual seed-lot and local-season
        instructions.
    evidence:
    - source_id: lindbloms-wilhelmsburger
      relation: supports
      locator: Produktbeskrivning
  - id: maturity
    kind: descriptive
    statement: The supplier estimates harvest readiness at about 75 days.
    applicability:
      conditions: Supplier estimate; starting event, harvest size, season and trial conditions unspecified.
    evidence:
    - source_id: lindbloms-wilhelmsburger
      relation: supports
      locator: Produktbeskrivning, Skördefärdig sentence
  - id: depth
    kind: descriptive
    statement: The listed sowing depth is 1–2 cm.
    applicability:
      conditions: Swedish supplier listing for Wilhelmsburger; confirm actual seed-lot and local-season
        instructions.
    evidence:
    - source_id: lindbloms-wilhelmsburger
      relation: supports
      locator: Odla kålrot, Sådjup
  - id: spacing
    kind: descriptive
    statement: The listed spacing is about 15 cm between plants and 50 cm between rows.
    applicability:
      conditions: Swedish supplier listing for Wilhelmsburger; confirm actual seed-lot and local-season
        instructions.
    evidence:
    - source_id: lindbloms-wilhelmsburger
      relation: supports
      locator: Odla kålrot, Plantavstånd and Radavstånd
  relations:
  - predicate: cultivar_of
    target: /crops/rutabaga.md
---

# Wilhelmsburger rutabaga

<a id="identity"></a>
Lindbloms lists Wilhelmsburger as a German rutabaga variety with a green shoulder.[^lindbloms-wilhelmsburger]

<a id="maturity"></a>
The supplier estimates harvest readiness at about 75 days.[^lindbloms-wilhelmsburger]

<a id="depth"></a>
The listed sowing depth is 1–2 cm.[^lindbloms-wilhelmsburger]

<a id="spacing"></a>
The listed spacing is about 15 cm between plants and 50 cm between rows.[^lindbloms-wilhelmsburger]

Use the named seed lot with the [Swedish rutabaga branch](../guides/rutabaga-sweden.md). The layout is one supplier option; do not average it with archived field layouts or assume it defines container geometry. Confirm whether the intended harvest is young fresh roots or winter-storage roots before selecting a local sowing date.

Treat the maturity estimate as a planning lead, not a measured duration from emergence or a guarantee at northern latitudes. Record sowing and any transplanting separately. Inspect root development and use the existing [harvest guidance](../procedures/harvest-rutabaga.md); full Ontario storage conditions are not established by this cultivar description.

Before sowing, resolve lot-specific rate, soil preparation, moisture and thinning stage. [Care guidance](../procedures/care-for-rutabaga.md) supplies separately scoped soil and water decisions; it is not a Swedish cultivar trial. If roots stay small or crack, record spacing, root stage and moisture history and use the [regional investigation](../guides/rutabaga-sweden.md) before attributing the problem to cultivar identity.

No supplier inventory, disease resistance, fertilizer response, yield, broad Nordic suitability or protected-system performance is asserted. [Crop hub](../crops/rutabaga.md) · [Source inspection](../sources/rutabaga-research.md).

[^lindbloms-wilhelmsburger]: [Lindbloms Frö — Wilhelmsburger, demeter/ekologiskt frö, article 1986](https://www.lindbloms.se/gronsaker/kalrot/wilhelmsburger-demeter-ekologiskt-fro/).
