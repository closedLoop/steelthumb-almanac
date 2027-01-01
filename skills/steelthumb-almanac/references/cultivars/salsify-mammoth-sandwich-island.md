---
type: Cultivar
title: Salsify Mammoth Sandwich Island
description: Swedish supplier identity, root description and sowing-moisture instruction.
status: draft
sources:
- id: impecta-mammoth
  title: Impecta — Haverrot Mammoth Sandwich Island; undated
  resource: https://www.impecta.se/froer/gronsaker/haverrot-mammoth-sandwich-island
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: descriptive
    statement: Impecta lists Mammoth Sandwich Island as Tragopogon porrifolius with long, pale-yellow
      roots.
    applicability:
      conditions: Supplier description of cultivated root-purpose stock.
    evidence:
    - source_id: impecta-mammoth
      relation: supports
      locator: Product heading and description
  - id: moisture
    kind: recommendation
    statement: Water the soil before sowing and keep it moist during germination.
    applicability:
      conditions: Impecta Mammoth Sandwich Island outdoor sowing; no application volume specified.
    evidence:
    - source_id: impecta-mammoth
      relation: supports
      locator: Odling från frö
  relations:
  - predicate: cultivar_of
    target: /crops/salsify.md
---

# Salsify Mammoth Sandwich Island

This named [salsify](../crops/salsify.md) entry records Impecta's stock description; it does not establish equivalence between suppliers' lots.

<a id="stock"></a>
Impecta lists Mammoth Sandwich Island as Tragopogon porrifolius with long, pale-yellow roots.[^impecta-mammoth]

<a id="moisture"></a>
Water the soil before sowing and keep it moist during germination.[^impecta-mammoth]

Resolve actual depth, layout and local season from the chosen lot before sowing. The [Runåbergs Swedish branch](../procedures/sow-salsify-sweden.md) is a separate supplier account, not a tested Mammoth protocol. Check moisture and emergence by row; uneven wetting is a reason to inspect delivery before blaming the lot. This is an editorial follow-up, not a measured germination outcome.

The supplier's development-time field has no adopted starting event; no maturity guarantee or temperature threshold is supplied. Culinary uses mentioned in its description do not provide measured cooking endpoints. Seed availability, lot quality and regional performance require their own evidence. [Source inspection](../sources/salsify-sweden-research.md).

[^impecta-mammoth]: [Impecta — Haverrot Mammoth Sandwich Island; undated](https://www.impecta.se/froer/gronsaker/haverrot-mammoth-sandwich-island).
