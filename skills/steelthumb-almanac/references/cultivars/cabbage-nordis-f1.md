---
type: Cultivar
title: Nordis F1 savoy cabbage
description: Breeder-identified savoy selection with seasonal positioning and unresolved local growing
  inputs.
status: draft
sources:
- id: takii-nordis
  title: Takii Europe — Nordis F1
  resource: https://takii.eu/products/casa-tca-591-f1/
- id: takii-savoy2026
  title: Takii Seed — Savoy Cabbage, 2026 file, printed pages 12–13
  resource: https://assets.ctfassets.net/4cfzl03ox4yc/5Gib2UzZnY9KC0Jgr4FXHO/2a43ef6e3107f25e79627f0e4f428b3a/Takii_Seed_Savoy_Cabbage_2026.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Takii identifies Nordis F1 as a savoy cabbage variety.
    applicability:
      conditions: Takii Europe Nordis F1 breeder description; leaflet calendar has no precise climatic
        location, so season labels are descriptive rather than local planting instructions.
    evidence:
    - source_id: takii-nordis
      relation: supports
      locator: Specifications, Crop Segmentation and Variety
  - id: harvest-season
    kind: descriptive
    statement: Takii’s savoy leaflet lists Nordis F1 for spring harvest.
    applicability:
      conditions: Takii Europe Nordis F1 breeder description; leaflet calendar has no precise climatic
        location, so season labels are descriptive rather than local planting instructions.
    evidence:
    - source_id: takii-savoy2026
      relation: supports
      locator: Printed p. 13, Nordis F1 panel, Harvest
  relations:
  - predicate: cultivar_of
    target: /crops/savoy-cabbage.md
---

# Nordis F1 savoy cabbage

<a id="identity"></a>
Takii identifies Nordis F1 as a savoy cabbage variety.[^takii-nordis]

<a id="harvest-season"></a>
Takii’s savoy leaflet lists Nordis F1 for spring harvest.[^takii-savoy2026]

Within [savoy cabbage](../crops/savoy-cabbage.md). This named alternative broadens material selection; it does not inherit Invernale Mantovano's spacing, UK sowing window or winter performance. Retain seed supplier and lot, and obtain a local sowing/transplant plan before using the breeder calendar.

The shared [cabbage module and transplant tasks](../procedures/plant-cabbage.md) explain handling; cultivar-specific field geometry and fertility remain inputs to resolve. Use [firm-head harvest](../procedures/harvest-cabbage.md) and the [split-head investigation](../procedures/care-for-cabbage.md) only within their stated general-cabbage scope. A cultivar claim does not remove the need to investigate actual damage.

The breeder's maturity duration lacks a stated starting event in the inspected specification. No fixed days-to-harvest value, resistance guarantee, fertilizer dose, yield or pot/soilless layout is adopted. [Source limits](../sources/savoy-research.md#takii).


[^takii-nordis]: [Takii Europe — Nordis F1](https://takii.eu/products/casa-tca-591-f1/).
[^takii-savoy2026]: [Takii Seed — Savoy Cabbage, 2026 file, printed pages 12–13](https://assets.ctfassets.net/4cfzl03ox4yc/5Gib2UzZnY9KC0Jgr4FXHO/2a43ef6e3107f25e79627f0e4f428b3a/Takii_Seed_Savoy_Cabbage_2026.pdf).
