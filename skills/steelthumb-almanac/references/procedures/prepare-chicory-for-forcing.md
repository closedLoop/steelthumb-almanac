---
type: Procedure
title: Lift and prepare forcing-chicory roots
description: Select, trim and hold outdoor-grown roots for the RHS home forcing route.
status: draft
sources:
- id: rhs-chicory
  title: RHS Advice Team — How to Grow Chicory
  resource: https://www.rhs.org.uk/vegetables/chicory/grow-your-own
- id: johnny-witloof-pdf
  title: Johnny’s Selected Seeds — Belgian Endive Production, revision 3 April 2024
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw3f3a1c79/assets/information/belgian-endive-production.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: lift
    kind: recommendation
    statement: For the RHS UK route, lift roots in November and exclude crowns under 2.5 cm across.
    applicability:
      conditions: RHS UK home-garden forcing chicory route; labeled forcing type, outdoor roots followed
        by dark indoor pot forcing.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Plant Care — Forcing and blanching chicory, first bullet
    quantity:
      property: minimum_crown_diameter
      unit: cm
      value: 2.5
      basis: RHS selection threshold at November lifting, not root length.
  - id: trim
    kind: recommendation
    statement: Cut foliage to 2.5 cm above the crown.
    applicability:
      conditions: RHS UK home-garden forcing chicory route; labeled forcing type, outdoor roots followed
        by dark indoor pot forcing.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Plant Care — Forcing and blanching chicory, first bullet
    quantity:
      property: retained_leaf_height
      unit: cm
      value: 2.5
      basis: Above crown before holding/forcing.
  - id: hold
    kind: recommendation
    statement: Hold roots horizontally in sand in a cool shed until needed.
    applicability:
      conditions: RHS UK home-garden forcing chicory route; labeled forcing type, outdoor roots followed
        by dark indoor pot forcing.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Plant Care — Forcing and blanching chicory, second bullet
  - id: damage
    kind: recommendation
    statement: Use a digging fork for small batches; handle gently and discard visibly damaged roots.
    applicability:
      conditions: Supplier Belgian endive root handling; supplements RHS seasonal selection.
    evidence:
    - source_id: johnny-witloof-pdf
      relation: supports
      locator: Page 2 — HARVEST OF ROOTS, final paragraph
  relations:
  - predicate: applies_to
    target: /crops/chicory-forcing.md
---

# Lift and prepare forcing-chicory roots

Begin with a labeled [root crop](grow-forcing-chicory-roots.md). Have a digging fork, ruler, cutting tool, sand and an appropriate holding location. The seasonal selection and holding branch below is RHS; handling/discard advice comes from Johnny’s.

<a id="lift"></a>
For the RHS UK route, lift roots in November and exclude crowns under 2.5 cm across.[^rhs-chicory]

<a id="trim"></a>
Cut foliage to 2.5 cm above the crown.[^rhs-chicory]

<a id="hold"></a>
Hold roots horizontally in sand in a cool shed until needed.[^rhs-chicory]

<a id="damage"></a>
Use a digging fork for small batches; handle gently and discard visibly damaged roots.[^johnny-witloof-pdf]

## Handoff and unresolved storage precision

Keep lifting date and root identity with each batch. Editorial follow-up: inspect stored roots for visible deterioration and record losses before [forcing](force-chicory-chicons.md). The RHS shed instruction supplies no numeric temperature, humidity or maximum duration. It therefore does not establish a controlled long-storage protocol. Before scheduling extended holding or commercial batches, obtain cultivar-specific storage and vernalization requirements; do not assume any room called a shed provides them.

Johnny’s gives a different [cold-storage procedure](store-chicory-roots.md), with its [source notes](../sources/chicory-forcing-research.md). These are separate instructions, not values to average or silently append to RHS. Roots with uncertain condition require assessment before use. [Crop hub](../crops/chicory-forcing.md).


[^rhs-chicory]: [RHS Advice Team — How to Grow Chicory](https://www.rhs.org.uk/vegetables/chicory/grow-your-own).
[^johnny-witloof-pdf]: [Johnny’s Selected Seeds — Belgian Endive Production, revision 3 April 2024](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw3f3a1c79/assets/information/belgian-endive-production.pdf).
