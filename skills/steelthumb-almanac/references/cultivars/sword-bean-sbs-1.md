---
type: Cultivar
title: Sword bean SBS 1
description: TNAU’s named bushy sword-bean selection and regional field settings.
status: draft
sources:
- id: tnau-sword
  title: Tamil Nadu Agricultural University — Sword bean and SBS 1, updated 23 August 2013
  resource: https://agritech.tnau.ac.in/agriculture/pulses_swordbean.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selection
    kind: descriptive
    statement: TNAU places SBS 1 under Canavalia gladiata and describes it as dwarf, erect, bushy and
      photoperiod-insensitive.
    applicability:
      conditions: TNAU SBS 1, not all sword beans; retain source classification pending planting-stock
        authentication.
    evidence:
    - source_id: tnau-sword
      relation: supports
      locator: Crop Improvement; Description of Variety — Plant habit
  - id: layout
    kind: recommendation
    statement: TNAU gives SBS 1 spacing of 45 × 30 cm irrigated or 30 × 20 cm rainfed.
    applicability:
      conditions: Tamil Nadu field alternatives; source does not label row versus within-row axes.
    evidence:
    - source_id: tnau-sword
      relation: supports
      locator: Management of Field Operations — Spacing
    quantity:
      property: irrigated_layout_first_dimension
      unit: cm
      value: 45
      basis: First dimension of source’s 45 × 30 cm layout; axes unspecified.
  - id: pods
    kind: descriptive
    statement: TNAU reports tender SBS 1 pods from 75 days after sowing.
    applicability:
      conditions: Regional cultivar guidance; observe actual pod stage.
    evidence:
    - source_id: tnau-sword
      relation: supports
      locator: Crop Improvement
    quantity:
      property: tender_pod_start
      unit: day
      value: 75
      basis: From sowing, SBS 1 in TNAU guidance; not from transplanting.
  relations:
  - predicate: cultivar_of
    target: /crops/sword-bean.md
---

# Sword bean SBS 1

<a id="selection"></a>
TNAU places SBS 1 under Canavalia gladiata and describes it as dwarf, erect, bushy and photoperiod-insensitive.[^tnau-sword]

<a id="layout"></a>
TNAU gives SBS 1 spacing of 45 × 30 cm irrigated or 30 × 20 cm rainfed.[^tnau-sword]

<a id="pods"></a>
TNAU reports tender SBS 1 pods from 75 days after sowing.[^tnau-sword]

These are attributed cultivar descriptors, not an independent taxonomic identification or performance trial. Ask the supplier for the cultivar name, species and lot provenance. A bushy or white-seeded plant alone does not authenticate SBS 1.

Choose the water-regime branch before planning a bed. The source does not supply sowing depth here; do not quietly append the general [INRAE sowing settings](../procedures/grow-sword-bean.md#sow) and call the resulting package tested. Obtain cultivar-specific depth and clarify the layout axes. The [growing procedure](../procedures/grow-sword-bean.md) provides an observation/collection sequence and its limits; the [food guide](../guides/canavalia-food-boundaries.md) explains the unresolved preparation decision. [Crop hub](../crops/sword-bean.md).


[^tnau-sword]: [Tamil Nadu Agricultural University — Sword bean and SBS 1, updated 23 August 2013](https://agritech.tnau.ac.in/agriculture/pulses_swordbean.html).
