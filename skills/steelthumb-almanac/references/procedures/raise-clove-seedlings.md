---
type: Procedure
title: Raise clove seedlings from fresh seed
description: Shaded nursery route, separate from culinary buds and field-stock age.
status: draft
sources:
- id: nparks-clove
  title: NParks — Syzygium aromaticum
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/1/3154
- id: kau-clove
  title: Kerala Agricultural University — Clove
  resource: https://old.celkau.in/Crops/Spices/Clove/clove.aspx
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fresh
    kind: recommendation
    statement: Sow fresh clove seeds promptly because viability declines rapidly.
    applicability:
      conditions: Seed extracted from ripe fruits, not dried spice buds.
    evidence:
    - source_id: nparks-clove
      relation: supports
      locator: Others — Plant Morphology, Propagation
  - id: sow
    kind: recommendation
    statement: In a shaded raised nursery bed, sow seeds flat 2–5 cm deep and 12–15 cm apart.
    applicability:
      conditions: Fertile humus-rich nursery medium.
    evidence:
    - source_id: kau-clove
      relation: supports
      locator: Production of quality planting materials — Seeds and sowing
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 5
      basis: Seed depth; separate 12–15 cm spacing.
  - id: transfer
    kind: recommendation
    statement: KAU allows bed-raised seedlings to be transplanted at 25–30 cm tall.
    applicability:
      conditions: Direct nursery-bed route; distinct from potted older seedlings.
    evidence:
    - source_id: kau-clove
      relation: supports
      locator: Seeds and sowing, seedling routes
    quantity:
      property: transplant_seedling_height
      unit: cm
      min: 25
      max: 30
      basis: Nursery-bed seedling route.
  relations:
  - predicate: applies_to
    target: /crops/clove.md
---

# Raise clove seedlings from fresh seed

Obtain authenticated ripe fruits from a known source, a shaded raised nursery bed, fertile humus-rich medium and water. Record collection date and parent identity. Seedlings do not automatically reproduce a named clone.

<a id="fresh"></a>
Sow fresh clove seeds promptly because viability declines rapidly.[^nparks-clove]

<a id="sow"></a>
In a shaded raised nursery bed, sow seeds flat 2–5 cm deep and 12–15 cm apart.[^kau-clove]

<a id="transfer"></a>
KAU allows bed-raised seedlings to be transplanted at 25–30 cm tall.[^kau-clove]

Editorial sequence: remove fruit flesh, clean the seed without prolonged storage, prepare the bed, mark spacing, lay seeds flat and cover to the selected depth. Water gently, preserving drainage. Label the batch and record emergence rather than assuming one exact germination date.

Inspect medium moisture and seedling condition regularly. Distinguish drying from saturated conditions; drooping with root or collar decay requires nursery diagnosis. Keep suspect plants apart and do not transplant visibly declining material. A height threshold does not by itself establish healthy roots or readiness for an exposed site.

For the [TNAU field procedure](establish-and-care-for-clove.md), obtain its older nursery stock; this short nursery task does not supply a complete potting-on protocol to produce that stock. The direct bed-transplant branch above is a separate KAU option. Final nursery pot dimensions, medium renewal and feeding need further evidence. [Crop](../crops/clove.md).


[^nparks-clove]: [NParks — Syzygium aromaticum](https://www.nparks.gov.sg/florafaunaweb/flora/3/1/3154).
[^kau-clove]: [Kerala Agricultural University — Clove](https://old.celkau.in/Crops/Spices/Clove/clove.aspx).
