---
type: Cultivar
title: Florida Broadleaf mustard — Starke Ayres
description: Named supplier selection with limited direct-sowing evidence from packaging artwork.
status: draft
sources:
- id: starke-florida2022
  title: Starke Ayres — Mustard Spinach Florida Broadleaf, packaging proof (06-06-2022)
  resource: https://www.starkeayres.com/uploads/files/MUSTARD-SPINACH-FLORIDA-BROADLEAF.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Starke Ayres labels this selection Mustard Spinach Florida Broadleaf and describes a large
      plant with oval leaves.
    applicability:
      conditions: Starke Ayres Florida Broadleaf packaging artwork, proof dated 06-06-2022; confirm current
        purchased packet before use.
    evidence:
    - source_id: starke-florida2022
      relation: supports
      locator: Page 1, product title and English description
  - id: direct-depth
    kind: recommendation
    statement: The artwork selects direct sowing and full sun, shows a 0.5–1 cm sowing depth, and instructs
      keeping the planting moist.
    applicability:
      conditions: Starke Ayres Florida Broadleaf packaging artwork, proof dated 06-06-2022; confirm current
        purchased packet before use.
    evidence:
    - source_id: starke-florida2022
      relation: supports
      locator: Page 1, checked sun and sowing icons, depth graphic and watering panel
    quantity:
      property: sowing_depth
      unit: cm
      min: 0.5
      max: 1
      basis: Direct-sowing graphic, not packet dimensions.
  - id: treated-seed
    kind: descriptive
    statement: The artwork identifies chemically treated seed and prohibits using that seed for food,
      feed or processing.
    applicability:
      conditions: Starke Ayres Florida Broadleaf packaging artwork, proof dated 06-06-2022; confirm current
        purchased packet before use.
    evidence:
    - source_id: starke-florida2022
      relation: supports
      locator: Page 1, warning beside watering panel
  relations:
  - predicate: cultivar_of
    target: /crops/mustard-greens.md
---

# Florida Broadleaf mustard — Starke Ayres

<a id="identity"></a>
Starke Ayres labels this selection Mustard Spinach Florida Broadleaf and describes a large plant with oval leaves.[^starke-florida2022]

<a id="direct-depth"></a>
The artwork selects direct sowing and full sun, shows a 0.5–1 cm sowing depth, and instructs keeping the planting moist.[^starke-florida2022]

<a id="treated-seed"></a>
The artwork identifies chemically treated seed and prohibits using that seed for food, feed or processing.[^starke-florida2022]

This is a named selection in the [mustard-greens collection](../crops/mustard-greens.md). The packet's common name does not make it true spinach. The inspected artwork does not state a botanical species; this navigation relationship does not independently resolve taxonomy.

## Before using the packet branch

Inspect the current seed packet and retain its identity and treatment label. Do not use the treated seed represented here for edible sprouts. The linked [African transplant guide](../guides/mustard-african-leaf-production.md) is separate evidence and is not a cultivar trial.

The PDF explicitly calls itself a proof. Its spacing panel gives 35 × 15 cm without clear row/plant axis labels; that pair is not converted into a working layout. The frost-free calendar row is blank. No complete local sowing calendar or maturity countdown is adopted. Printed artwork dimensions refer to packaging, not cultivation containers.

A full procedure still needs current regional timing, resolved row and plant spacing, local nutrient inputs and cultivar-specific harvest guidance. No germination, yield, nutrition or repeated-harvest guarantee is inferred from this artwork. [Inspection notes](../sources/mustard-greens-research.md#africa).


[^starke-florida2022]: [Starke Ayres — Mustard Spinach Florida Broadleaf, packaging proof (06-06-2022)](https://www.starkeayres.com/uploads/files/MUSTARD-SPINACH-FLORIDA-BROADLEAF.pdf).
