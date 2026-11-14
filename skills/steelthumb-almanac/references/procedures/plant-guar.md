---
type: Procedure
title: Plant vegetable-purpose guar
description: Keep Florida direct seeding and Tamil Nadu ridge guidance separately scoped.
status: draft
sources:
- id: uf-guar
  title: Craig Frey and colleagues, UF/IFAS — Chapter 11, Legume Production
  resource: https://ask.ifas.ufl.edu/publication/CV125
- id: tnau-guar
  title: TNAU — Clusterbeans, updated December 2022
  resource: https://agritech.tnau.ac.in/horticulture/horti_vegetables_clusterbeans.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: florida-season
    kind: recommendation
    statement: UF/IFAS lists guar sowing in March–April or August in north Florida, February–March or
      August–September centrally, and September–April in south Florida.
    applicability:
      conditions: Florida regional vegetable guidance; not a global calendar.
    evidence:
    - source_id: uf-guar
      relation: supports
      locator: Table 4, Cluster Bean/Guar column
  - id: depth
    kind: recommendation
    statement: For the Florida branch, sow guar 1–1.5 inches deep.
    applicability:
      conditions: Direct-seeded vegetable production.
    evidence:
    - source_id: uf-guar
      relation: supports
      locator: Table 5, Cluster Bean/Guar column, Seeding depth
    quantity:
      property: sowing_depth
      unit: in
      min: 1
      max: 1.5
      basis: Depth below soil surface.
  - id: layout
    kind: recommendation
    statement: UF/IFAS specifies 24-inch rows and 6 inches between guar plants.
    applicability:
      conditions: Florida vegetable branch; no named cultivar supplied.
    evidence:
    - source_id: uf-guar
      relation: supports
      locator: Table 5, Cluster Bean/Guar column, row and plant distances
    quantity:
      property: row_spacing
      unit: in
      value: 24
      basis: Distance between rows; within-row distance retained in statement.
  - id: tamil-season
    kind: recommendation
    statement: TNAU lists June–July and October–November sowing for cluster beans.
    applicability:
      conditions: Tamil Nadu vegetable branch; named varieties include Pusa Mausmi, Pusa Sadabahar, Pusa
        Naubahar and MDU 1.
    evidence:
    - source_id: tnau-guar
      relation: supports
      locator: Season
  - id: ridges
    kind: recommendation
    statement: TNAU places ridge-and-furrow centres 45 cm apart and seeds along ridge sides 15 cm apart.
    applicability:
      conditions: Tamil Nadu field branch; depth is not supplied.
    evidence:
    - source_id: tnau-guar
      relation: supports
      locator: Preparation of field and Sowing
    quantity:
      property: ridge_spacing
      unit: cm
      value: 45
      basis: Between ridges; along-ridge spacing retained in statement.
  relations:
  - predicate: applies_to
    target: /crops/guar.md
---

# Plant vegetable-purpose guar

Have labeled vegetable-purpose seed, a measured plot, a depth marker, labels and water access. Obtain local soil-test nutrition, suitable exposure and a compatible inoculant decision from regional advice and the actual product label. Confirm the cultivar can flower and produce suitable pods in the available season.

<a id="florida-season"></a>
UF/IFAS lists guar sowing in March–April or August in north Florida, February–March or August–September centrally, and September–April in south Florida.[^uf-guar]

<a id="depth"></a>
For the Florida branch, sow guar 1–1.5 inches deep.[^uf-guar]

<a id="layout"></a>
UF/IFAS specifies 24-inch rows and 6 inches between guar plants.[^uf-guar]

<a id="tamil-season"></a>
TNAU lists June–July and October–November sowing for cluster beans.[^tnau-guar]

<a id="ridges"></a>
TNAU places ridge-and-furrow centres 45 cm apart and seeds along ridge sides 15 cm apart.[^tnau-guar]

## Execute and follow up

For the Florida branch, mark rows, sow at the supported depth, cover and label. Establish the stated final plant spacing; determine seeds per station from the actual lot and supplier directions rather than interpreting plant spacing as a guaranteed emergence rate. Check the seed zone and record emergence, missing stations and any decay before deciding to resow.

For the Tamil Nadu branch, prepare and mark ridges and sow along their sides; obtain a locally supported depth before execution. Substituting Florida depth here would be a regional adaptation, not TNAU's instruction. Keep the two layouts distinct.

Resolve watering and nutrition before planting; no universal irrigation amount follows from drought tolerance. The [care page](care-for-guar.md) preserves drainage and support questions. Do not assume the general Florida maturity table gives the first tender-pod picking date. Continue [harvest](harvest-guar-pods.md). [Crop hub](../crops/guar.md).


[^uf-guar]: [Craig Frey and colleagues, UF/IFAS — Chapter 11, Legume Production](https://ask.ifas.ufl.edu/publication/CV125).
[^tnau-guar]: [TNAU — Clusterbeans, updated December 2022](https://agritech.tnau.ac.in/horticulture/horti_vegetables_clusterbeans.html).
