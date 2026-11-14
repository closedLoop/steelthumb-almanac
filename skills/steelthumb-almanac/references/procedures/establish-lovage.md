---
type: Procedure
title: Establish lovage
description: Raise seedlings for a ground layout or plant one rooted lovage in a stable pot.
status: draft
sources:
- id: johnny-lovage
  title: 'Johnny’s Selected Seeds — Lovage: Key Growing Information'
  resource: https://www.johnnyseeds.com/growers-library/herbs/lovage/lovage-key-growing-information.html
- id: rhs-lovage
  title: RHS Advice Team — How to Grow Lovage
  resource: https://www.rhs.org.uk/herbs/lovage/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seed
    kind: recommendation
    statement: Start seed 6–8 weeks before the last spring frost, sowing ¼ inch deep in flats.
    applicability:
      conditions: Lovage, Johnny’s temperate seed/transplant route; local frost date required.
    evidence:
    - source_id: johnny-lovage
      relation: supports
      locator: 'Sowing: Transplant'
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: Indoor seedling route; frost-relative interval preserved in statement.
  - id: pot-on
    kind: recommendation
    statement: Move seedlings into individual containers at four true leaves.
    applicability:
      conditions: Lovage, Johnny’s temperate seed/transplant route; local frost date required.
    evidence:
    - source_id: johnny-lovage
      relation: supports
      locator: 'Sowing: Transplant'
    quantity:
      property: potting_leaf_stage
      unit: true_leaf
      value: 4
      basis: True leaves, excluding cotyledons.
  - id: field
    kind: recommendation
    statement: Transplant in spring or early summer, 18–24 inches apart in rows 3 feet apart.
    applicability:
      conditions: Lovage, Johnny’s temperate seed/transplant route; local frost date required.
    evidence:
    - source_id: johnny-lovage
      relation: supports
      locator: 'Sowing: Transplant'
    quantity:
      property: plant_spacing
      unit: in
      min: 18
      max: 24
      basis: Initial transplant layout; rows 3 ft apart.
  - id: site
    kind: recommendation
    statement: Use sun or partial shade and moist, fertile soil.
    applicability:
      conditions: Lovage, Johnny’s temperate seed/transplant route; local frost date required.
    evidence:
    - source_id: johnny-lovage
      relation: supports
      locator: Light Preference; Soil Requirements
  - id: container
    kind: recommendation
    statement: Plant one lovage centrally in a heavy, draining pot at least 30 cm wide and deep, using
      peat-free soil-based compost; retain its previous growing level, firm and water.
    applicability:
      conditions: Lovage, RHS UK garden guidance.
    evidence:
    - source_id: rhs-lovage
      relation: supports
      locator: Planting in containers
    quantity:
      property: minimum_container_width_and_depth
      unit: cm
      value: 30
      basis: Both minimum dimensions, one plant; pot weight prevents instability.
  relations:
  - predicate: applies_to
    target: /crops/lovage.md
---

# Establish lovage

Have labeled seed, seed-starting medium, flats and individual pots for the seed branch; alternatively use a rooted nursery plant. Keep supplier and sowing date. Obtain packet-specific germination temperature and moisture instructions; the inspected supplier guide does not supply a temperature target.

<a id="seed"></a>
Start seed 6–8 weeks before the last spring frost, sowing ¼ inch deep in flats.[^johnny-lovage]

<a id="pot-on"></a>
Move seedlings into individual containers at four true leaves.[^johnny-lovage]

<a id="field"></a>
Transplant in spring or early summer, 18–24 inches apart in rows 3 feet apart.[^johnny-lovage]

<a id="site"></a>
Use sun or partial shade and moist, fertile soil.[^johnny-lovage]

<a id="container"></a>
Plant one lovage centrally in a heavy, draining pot at least 30 cm wide and deep, using peat-free soil-based compost; retain its previous growing level, firm and water.[^rhs-lovage]

## Move into the selected system

For indoor-raised plants, resolve hardening-off before outdoor transfer. RHS advises waiting until plants are well rooted and growing strongly; its UK transfer window is late spring/early summer. This qualitative readiness is retained as a source-specific instruction, not a numeric root-volume threshold.[^rhs-lovage]

For ground planting, place the root ball at its nursery growing level and water in as explicit editorial implementation; the supplier supplies spacing but not insertion depth. For the pot branch follow the sourced placement above. The seedling source and RHS pot method are a disclosed combined route, not one production trial. Continue [moisture care](care-for-lovage.md) and check new growth after planting.

The supplier's initial spacing is not permanent mature-clump clearance. RHS notes that established plants can become much broader; assess the selected plant and available space before keeping a crowded perennial stand. Local mature layout and thinning/renewal need further evidence. Fabric-bag stability, pot fertilizer inputs and direct autumn sowing are not completed routes here.

[Crop](../crops/lovage.md) · [Sources](../sources/lovage-research.md).


[^johnny-lovage]: [Johnny’s Selected Seeds — Lovage: Key Growing Information](https://www.johnnyseeds.com/growers-library/herbs/lovage/lovage-key-growing-information.html).
[^rhs-lovage]: [RHS Advice Team — How to Grow Lovage](https://www.rhs.org.uk/herbs/lovage/grow-your-own).
