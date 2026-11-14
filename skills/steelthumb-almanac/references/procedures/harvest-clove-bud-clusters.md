---
type: Procedure
title: Harvest and separate clove bud clusters
description: Color-stage selection and careful hand collection.
status: draft
sources:
- id: kau-clove
  title: Kerala Agricultural University — Clove
  resource: https://old.celkau.in/Crops/Spices/Clove/clove.aspx
- id: clove-processing
  title: Clove Processing — technical brief hosted by KAU
  resource: https://www.celkau.in/Agrienterprises/enerprise/11.Processing%20of%20spices/5.%20CLOVE%20PROCESSING.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: Harvest when the calyx base turns from green to pink, before flowers open.
    applicability:
      conditions: Culinary unopened flower buds, not ripe seed fruits.
    evidence:
    - source_id: kau-clove
      relation: supports
      locator: Harvesting and curing
  - id: pick
    kind: recommendation
    statement: Hand-pick bud clusters without removing or damaging the branches.
    applicability:
      conditions: Protect future bearing wood.
    evidence:
    - source_id: clove-processing
      relation: supports
      locator: PDF page 1 — Harvesting
  - id: separate
    kind: recommendation
    statement: With clean hands, gently press and twist clusters to separate buds; keep stalks apart.
    applicability:
      conditions: Clean collection before drying.
    evidence:
    - source_id: clove-processing
      relation: supports
      locator: PDF page 1 — Pre-treatment
  relations:
  - predicate: applies_to
    target: /crops/clove.md
---

# Harvest and separate clove bud clusters

Use an authenticated bearing tree, clean collection vessels and safe access to the bud clusters. Have a processing destination arranged before picking. Do not climb unsupported branches to reach high clusters.

<a id="stage"></a>
Harvest when the calyx base turns from green to pink, before flowers open.[^kau-clove]

<a id="pick"></a>
Hand-pick bud clusters without removing or damaging the branches.[^clove-processing]

<a id="separate"></a>
With clean hands, gently press and twist clusters to separate buds; keep stalks apart.[^clove-processing]

Editorial sequence: inspect several clusters, select closed buds at the stated color stage and pick selectively while supporting the twig. Separate buds on a clean surface, sorting opened flowers or damaged material apart. Label collection date and condition. Record subsequent flowering and branch condition rather than assuming the same picking interval everywhere.

The harvest is flower buds; ripe fruits retained for seed are a different endpoint. First-bearing ages differ among sources and stock contexts, so they are not a harvest-readiness substitute.

This task ends before drying. The processing brief supplies a moisture range but no complete measurement method or validated shelf life for a household batch. Controlled drying, hygienic handling, moisture assessment, packaging and storage need a separate researched procedure. No essential-oil extraction or medicinal-use instructions are implied. [Care](establish-and-care-for-clove.md) · [Crop](../crops/clove.md).


[^kau-clove]: [Kerala Agricultural University — Clove](https://old.celkau.in/Crops/Spices/Clove/clove.aspx).
[^clove-processing]: [Clove Processing — technical brief hosted by KAU](https://www.celkau.in/Agrienterprises/enerprise/11.Processing%20of%20spices/5.%20CLOVE%20PROCESSING.pdf).
