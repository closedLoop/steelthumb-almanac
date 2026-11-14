---
type: Procedure
title: Collect mature vanilla pods
description: Readiness-based green-pod harvest before curing.
status: draft
sources:
- id: tnau-vanilla
  title: TNAU — Vanilla
  resource: https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_vanilla.html
- id: uf-pollination
  title: Liu and Wu — Fundamentals in growing vanilla, Part III, 21 August 2025
  resource: https://blogs.ifas.ufl.edu/miamidadeco/2025/08/21/fundamentals-in-growing-vanilla-as-a-cash-crop-part-iii-flower-pollination-and-vanillin-extraction/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: readiness
    kind: recommendation
    statement: TNAU selects pods when the distal tip turns yellow.
    applicability:
      conditions: V. planifolia green-pod harvest endpoint.
    evidence:
    - source_id: tnau-vanilla
      relation: supports
      locator: Harvesting
  - id: cut
    kind: recommendation
    statement: Cut ready pods with a knife and inspect daily for newly mature pods.
    applicability:
      conditions: Selective physical collection; not all pods at once.
    evidence:
    - source_id: tnau-vanilla
      relation: supports
      locator: Harvesting
  - id: splitting
    kind: descriptive
    statement: Overmature vanilla pods split and lose processing quality.
    applicability:
      conditions: Quality risk; splitting alone does not establish food safety.
    evidence:
    - source_id: uf-pollination
      relation: supports
      locator: Flowering and pollination
  relations:
  - predicate: applies_to
    target: /crops/vanilla.md
---

# Collect mature vanilla pods

<a id="readiness"></a>
TNAU selects pods when the distal tip turns yellow.[^tnau-vanilla]

<a id="cut"></a>
Cut ready pods with a knife and inspect daily for newly mature pods.[^tnau-vanilla]

<a id="splitting"></a>
Overmature vanilla pods split and lose processing quality.[^uf-pollination]

Have identified bearing vines, a clean knife and collection vessel, and a curing destination arranged before harvest. Editorial method: inspect each pod's tip, support the selected pod and cut its attachment without pulling the vine or nearby fruit. Keep immature pods on the plant. Record date, condition and quantity, separating split or damaged pods for assessment.

Published flower-to-harvest intervals differ; the color cue and actual development take precedence over a calendar promise. This collection has not reconciled those intervals across climates, stock and maturity definitions.

Do not equate a harvested green pod with cured vanilla ready for storage or extraction. Curing changes aroma and requires its own controlled process and quality checks. No hot-water treatment, sweating, drying, fermentation, alcohol-extraction recipe or shelf life is inferred here. [Pollination](hand-pollinate-vanilla.md) · [Crop](../crops/vanilla.md).


[^tnau-vanilla]: [TNAU — Vanilla](https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_vanilla.html).
[^uf-pollination]: [Liu and Wu — Fundamentals in growing vanilla, Part III, 21 August 2025](https://blogs.ifas.ufl.edu/miamidadeco/2025/08/21/fundamentals-in-growing-vanilla-as-a-cash-crop-part-iii-flower-pollination-and-vanillin-extraction/).
