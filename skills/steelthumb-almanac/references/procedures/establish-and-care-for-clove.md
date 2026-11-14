---
type: Procedure
title: Establish and care for a clove tree
description: Regional seedling field route with moisture and decline checks.
status: draft
sources:
- id: nparks-clove
  title: NParks — Syzygium aromaticum
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/1/3154
- id: tnau-clove
  title: TNAU — Clove
  resource: https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_clove.html
- id: kau-clove
  title: Kerala Agricultural University — Clove
  resource: https://old.celkau.in/Crops/Spices/Clove/clove.aspx
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use deep fertile soil that stays moist but drains freely.
    applicability:
      conditions: Tropical clove; water demand is not permission to waterlog.
    evidence:
    - source_id: nparks-clove
      relation: supports
      locator: Cultivation
  - id: layout
    kind: recommendation
    statement: TNAU spaces field plants 6 m apart in both directions.
    applicability:
      conditions: Selected Indian field branch.
    evidence:
    - source_id: tnau-clove
      relation: supports
      locator: Planting
    quantity:
      property: plant_spacing
      unit: m
      value: 6
      basis: Square 6 × 6 m field layout.
  - id: planting
    kind: recommendation
    statement: TNAU plants two-year-old seedlings in 30 cm cube pits.
    applicability:
      conditions: Pit preparation, not stem-burial depth.
    evidence:
    - source_id: tnau-clove
      relation: supports
      locator: Planting
    quantity:
      property: field_seedling_age
      unit: year
      value: 2
      basis: Age of nursery stock in selected TNAU branch.
  - id: young-care
    kind: recommendation
    statement: Provide young seedlings with partial shade and mulch basins with dry leaves.
    applicability:
      conditions: Initial establishment; not a fixed mature-canopy shade percentage.
    evidence:
    - source_id: tnau-clove
      relation: supports
      locator: Aftercultivation
  - id: water-stress
    kind: descriptive
    statement: Prolonged drought and stagnant water can impair clove root growth.
    applicability:
      conditions: Investigate root-zone state before prescribing more water.
    evidence:
    - source_id: tnau-clove
      relation: supports
      locator: Quick wilt
  - id: decay
    kind: descriptive
    statement: Drooping seedlings with discolored, decaying roots or collars warrant a wilt investigation.
    applicability:
      conditions: Signs do not identify a pathogen by themselves.
    evidence:
    - source_id: kau-clove
      relation: supports
      locator: Diseases — Seedling wilt
  relations:
  - predicate: applies_to
    target: /crops/clove.md
---

# Establish and care for a clove tree

Use identified healthy nursery stock, a site with reliable water and drainage, temporary shade materials, leaf mulch and a local soil-based amendment plan. Plan future harvest access as the tree grows. This is a field route, not a container-size prescription.

<a id="site"></a>
Use deep fertile soil that stays moist but drains freely.[^nparks-clove]

<a id="layout"></a>
TNAU spaces field plants 6 m apart in both directions.[^tnau-clove]

<a id="planting"></a>
TNAU plants two-year-old seedlings in 30 cm cube pits.[^tnau-clove]

<a id="young-care"></a>
Provide young seedlings with partial shade and mulch basins with dry leaves.[^tnau-clove]

Editorial planting: mark the layout, prepare pits and backfill appropriate to the soil, remove the nursery container while keeping roots intact, and set the seedling at its existing medium level. Water to settle, shade and label. Pit depth does not mean burying the stem that deeply. Keep water available during rain breaks and dry periods.

Inspect moisture, weeds and shade regularly; prevent weeds from crowding young plants. Choose nutrient inputs from the site assessment and actual product. TNAU and KAU use different rates and nutrient notation; do not sum them or turn hectare/tree doses into pot recipes. Exact irrigation volume/frequency remains site-dependent.

## Investigate decline

<a id="water-stress"></a>
Prolonged drought and stagnant water can impair clove root growth.[^tnau-clove]

<a id="decay"></a>
Drooping seedlings with discolored, decaying roots or collars warrant a wilt investigation.[^kau-clove]

Check whether the root zone is dry, saturated or moist with effective drainage. Water a dry root zone, correct water stagnation and review exposure; neither action diagnoses a disease. Document root/collar changes, pest signs and symptom spread, and obtain local diagnosis when decline persists. Do not propagate suspect material or respond to every wilt with more irrigation. Record subsequent new growth separately from interventions.

[Harvest bud clusters](harvest-clove-bud-clusters.md) · [Crop](../crops/clove.md).


[^nparks-clove]: [NParks — Syzygium aromaticum](https://www.nparks.gov.sg/florafaunaweb/flora/3/1/3154).
[^tnau-clove]: [TNAU — Clove](https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_clove.html).
[^kau-clove]: [Kerala Agricultural University — Clove](https://old.celkau.in/Crops/Spices/Clove/clove.aspx).
