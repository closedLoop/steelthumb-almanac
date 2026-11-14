---
type: Procedure
title: Harvest field pea shoots for regrowth
description: Tip cutting from a shoot-first bed while preserving a leaf node.
status: draft
sources:
- id: pnw-shoots
  title: Miles, O’Dea, Daniels and King — Pea Shoots, PNW567
  resource: https://wpcdn.web.wsu.edu/extension/uploads/sites/25/PNW567.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: For a shoot-first field crop, begin tip harvest when plants are 3–7 inches tall.
    applicability:
      conditions: Pacific Northwest field-grown pea shoots; not a dense tray protocol.
    evidence:
    - source_id: pnw-shoots
      relation: supports
      locator: PDF p. 9 — Harvesting
    quantity:
      property: field_plant_height_at_first_cut
      unit: in
      min: 3
      max: 7
      basis: Shoot-first field branch; not the pod-first branch.
  - id: regrowth
    kind: recommendation
    statement: Retain at least one leaf node on each cut stem if repeat harvest is intended.
    applicability:
      conditions: Pacific Northwest field-grown pea shoots; not a dense tray protocol.
    evidence:
    - source_id: pnw-shoots
      relation: supports
      locator: PDF p. 9 — Harvesting
    quantity:
      property: minimum_retained_leaf_nodes
      unit: node
      value: 1
      basis: Regrowth condition; no guaranteed number of later cuts.
  - id: quality
    kind: recommendation
    statement: Select fresh, crisp, undamaged shoots and avoid crushing them during packing.
    applicability:
      conditions: Pacific Northwest field-grown pea shoots; not a dense tray protocol.
    evidence:
    - source_id: pnw-shoots
      relation: supports
      locator: PDF p. 10 — Harvesting
  relations:
  - predicate: applies_to
    target: /crops/pea-shoots.md
---

# Harvest field pea shoots for regrowth

Start with an established [pea-shoot bed](grow-pea-shoots-in-beds.md), known plant identity and treatment history, clean cutting tools and collection containers. Confirm that the planting is intended for shoots; the pod-first branch uses a different stage and clipping decision.

<a id="stage"></a>
For a shoot-first field crop, begin tip harvest when plants are 3–7 inches tall.[^pnw-shoots]

<a id="regrowth"></a>
Retain at least one leaf node on each cut stem if repeat harvest is intended.[^pnw-shoots]

<a id="quality"></a>
Select fresh, crisp, undamaged shoots and avoid crushing them during packing.[^pnw-shoots]

Editorial action: locate a retained leaf node before cutting. Support the vine and clip the tender upper portion above that node. The source also mentions a low cut above ground; do not follow a soil-height number blindly when it would remove all nodes. Leave the remaining plant undamaged and inspect its new branches before deciding on another harvest.

Keep coarse or damaged material and weeds out of the batch. Move harvested shoots promptly into the planned handling/cooling process. Record cut date, retained growth, shoot texture and subsequent branching. If no regrowth occurs, inspect the remaining stem for a node and assess plant condition rather than applying extra fertilizer by default. Repeated yield is not guaranteed.

RHS describes a separate taller-plant tip-picking example and regrowth; this is corroboration of the task distinction, not an interchangeable maturity schedule. Dense tray shoots cut near the medium are a separate [one-cut route](grow-dwarf-grey-sugar-pea-shoots.md). Commercial precooling, wash-water control and shelf life need a dedicated handling assessment; household rinse guidance is not a commercial wash design. [Crop](../crops/pea-shoots.md) · [Sources](../sources/pea-shoots-research.md).


[^pnw-shoots]: [Miles, O’Dea, Daniels and King — Pea Shoots, PNW567](https://wpcdn.web.wsu.edu/extension/uploads/sites/25/PNW567.pdf).
