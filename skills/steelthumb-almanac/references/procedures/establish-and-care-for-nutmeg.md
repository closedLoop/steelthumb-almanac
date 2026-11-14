---
type: Procedure
title: Establish and care for nutmeg trees
description: Regional field establishment with documented stock and a pollen plan.
status: draft
sources:
- id: kau-nutmeg
  title: Kerala Agricultural University — Nutmeg
  resource: https://old.celkau.in/Crops/Spices/Nutmeg/nutmeg.aspx
- id: tnau-nutmeg
  title: TNAU — Nutmeg
  resource: https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_nutmeg.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose a sheltered, humid tropical site with well-drained soil rich in organic matter and
      partial shade.
    applicability:
      conditions: Initial Kerala field route; not a frost-tolerance threshold.
    evidence:
    - source_id: kau-nutmeg
      relation: supports
      locator: Climate and soil
  - id: layout
    kind: recommendation
    statement: KAU gives an 8 × 8 m field layout with 90 cm cube planting pits.
    applicability:
      conditions: General field branch; pit dimensions are not stem-burial depth.
    evidence:
    - source_id: kau-nutmeg
      relation: supports
      locator: Cultivation practices — Preparation of land and planting
    quantity:
      property: plant_spacing
      unit: m
      value: 8
      basis: Square general field layout, not the separate plagiotropic-graft route.
  - id: pollen
    kind: recommendation
    statement: KAU recommends one male tree for every twenty female trees.
    applicability:
      conditions: Regional field pollen provision; not proof of pollination in an enclosure.
    evidence:
    - source_id: kau-nutmeg
      relation: supports
      locator: Cultivation practices — Preparation of land and planting
    quantity:
      property: female_trees_per_male
      unit: tree
      value: 20
      basis: KAU field ratio; retain a male pollen source.
  - id: shade
    kind: recommendation
    statement: Provide shade for young trees; TNAU suggests establishing shade trees or bananas in advance
      and thinning shade later.
    applicability:
      conditions: Young field trees; no universal mature-canopy shade percentage.
    evidence:
    - source_id: tnau-nutmeg
      relation: supports
      locator: Aftercultivation
  - id: upright
    kind: recommendation
    statement: TNAU specifies upright, orthotropic shoots for graft scions.
    applicability:
      conditions: Selected upright-stock branch; lateral grafts have separate spacing guidance.
    evidence:
    - source_id: tnau-nutmeg
      relation: supports
      locator: Propagation
  relations:
  - predicate: applies_to
    target: /crops/nutmeg-and-mace.md
---

# Establish and care for nutmeg trees

Use authenticated healthy nursery trees, reliable water, a drained sheltered site, shade materials and a local soil-based amendment plan. Record seedling versus graft status, known sex, scion identity and growth habit before allocating space. This task begins with purchased established nursery stock; it is not a grafting protocol.

<a id="site"></a>
Choose a sheltered, humid tropical site with well-drained soil rich in organic matter and partial shade.[^kau-nutmeg]

<a id="layout"></a>
KAU gives an 8 × 8 m field layout with 90 cm cube planting pits.[^kau-nutmeg]

<a id="pollen"></a>
KAU recommends one male tree for every twenty female trees.[^kau-nutmeg]

<a id="shade"></a>
Provide shade for young trees; TNAU suggests establishing shade trees or bananas in advance and thinning shade later.[^tnau-nutmeg]

<a id="upright"></a>
TNAU specifies upright, orthotropic shoots for graft scions.[^tnau-nutmeg]

Editorial sequence: mark planting positions and pollen-source locations, prepare pits and backfill for the local soil, remove nursery containers while preserving roots, and set trees at their previous medium level. Water to settle and label each tree. Do not interpret pit depth as a requirement to bury the collar. Install the planned shade and record planting date and stock size.

Check the root zone and young growth regularly, especially during dry weather. Keep water available through dry periods while preserving drainage; review shade if exposed plants wilt. Choose nutrition from a local soil assessment and the actual fertilizer product. TNAU and KAU nutrient notation and doses are not combined here. Fixed irrigation intervals without soil, rain and delivery context are not a universal watering prescription.

Verify labels again when trees flower. Record male and female flowering overlap and fruit set separately; the field ratio does not establish that pollen moved or fertilization occurred. Unknown nursery sex is an unresolved production constraint. Greenhouse pollen access and hand-pollination methods need separate research.

KAU also describes a closer layout for plagiotropic grafts; that branch is not applied to all grafted trees. TNAU gives smaller pits than the KAU branch selected here and inconsistent transplant ages within its page. Obtain stock-specific nursery readiness guidance rather than averaging ages or dimensions. [Sources](../sources/nutmeg-research.md).

For premature fruit splitting or decay, follow the [harvest investigation](harvest-nutmeg-and-mace.md#premature). For persistent decline, document water conditions, root/collar signs and symptom spread and seek local diagnosis. An intervention is not a recorded recovery. [Crop](../crops/nutmeg-and-mace.md).


[^kau-nutmeg]: [Kerala Agricultural University — Nutmeg](https://old.celkau.in/Crops/Spices/Nutmeg/nutmeg.aspx).
[^tnau-nutmeg]: [TNAU — Nutmeg](https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_nutmeg.html).
