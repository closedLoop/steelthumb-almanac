---
type: Cultivar
title: Hickman black walnut
description: Nut-purpose breeder selection with explicit flowering and performance limits.
status: draft
sources:
- id: hickman-patent
  title: Coggeshall, Revord and Meier — Walnut tree named Hickman, USPP36382P2; published January 14,
    2025
  resource: https://patents.google.com/patent/USPP36382P2/en
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Hickman is a Juglans nigra selection from Sparks 127 as female parent and Football as male
      parent.
    applicability:
      conditions: Breeder-record identity; parents are not a pollen-partner recommendation.
    evidence:
    - source_id: hickman-patent
      relation: supports
      locator: Brief Summary of the Invention; Detailed Botanical Description
  - id: spur
    kind: descriptive
    statement: The breeder describes extensive nut-bearing spurs retained in grafted Hickman trees.
    applicability:
      conditions: Observed breeding material at New Franklin, Missouri; no universal yield forecast.
    evidence:
    - source_id: hickman-patent
      relation: supports
      locator: Brief Summary; Detailed Botanical Description, Plant
  - id: flowering
    kind: descriptive
    statement: 'Hickman is protogynous: female flowering precedes male pollen shedding in the reported
      Missouri evaluations.'
    applicability:
      conditions: Flowering order is not a guarantee of overlap with any named pollen source.
    evidence:
    - source_id: hickman-patent
      relation: supports
      locator: Abstract; Detailed Botanical Description, Inflorescence
  - id: bearing-limit
    kind: descriptive
    statement: The breeder reports alternate bearing and notes that interrupted plot management limits
      assessment of its extent.
    applicability:
      conditions: Reported evaluation limitation; no dependable annual yield or return-on-investment claim.
    evidence:
    - source_id: hickman-patent
      relation: supports
      locator: Detailed Botanical Description, Plant, alternate-bearing paragraph
  relations:
  - predicate: cultivar_of
    target: /crops/black-walnut.md
---

# Hickman black walnut

<a id="identity"></a>
Hickman is a Juglans nigra selection from Sparks 127 as female parent and Football as male parent.[^hickman-patent]

<a id="spur"></a>
The breeder describes extensive nut-bearing spurs retained in grafted Hickman trees.[^hickman-patent]

<a id="flowering"></a>
Hickman is protogynous: female flowering precedes male pollen shedding in the reported Missouri evaluations.[^hickman-patent]

<a id="bearing-limit"></a>
The breeder reports alternate bearing and notes that interrupted plot management limits assessment of its extent.[^hickman-patent]

## Before choosing trees

Obtain the exact cultivar and rootstock label, current nursery availability, mature-space expectations and local pollen plan. Use the [pollen-source guide](../guides/black-walnut-pollen-selection.md). Ask for flowering evidence showing a candidate donor sheds pollen while Hickman female flowers are receptive. Its parents are not automatically suitable donors. No fixed spacing, transplant size, local ripening date or guaranteed age to bearing is established here.

The breeder publication reports an evaluation, not an independent multi-region comparison. Patent publication does not by itself establish agronomic superiority. This profile gives no propagation-permission or current legal-status determination; obtain nursery terms for supplied material.

If a planting flowers but sets few nuts, record both flower phases, donor overlap and bloom weather using the [orchard decision guide](../guides/black-walnut-orchard-decisions.md). Compare subsequent set after an advised correction; do not infer the cause from one poor year. The [black-walnut hub](../crops/black-walnut.md) links establishment and postharvest routes. Container/protected culture, cold-region performance, disease susceptibility and complete training remain unresearched. [Source scope](../sources/hickman-black-walnut-research.md).


[^hickman-patent]: [Coggeshall, Revord and Meier — Walnut tree named Hickman, USPP36382P2; published January 14, 2025](https://patents.google.com/patent/USPP36382P2/en).
