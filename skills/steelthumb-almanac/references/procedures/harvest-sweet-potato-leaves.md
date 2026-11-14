---
type: Procedure
title: Harvest sweet-potato leaves and shoots
description: Physical cutting and follow-up with an explicit root-production tradeoff.
status: draft
sources:
- id: nparks-sweet-leaves2023
  title: NParks GardeningSG — Sweet Potato, 18 July 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/sweet-potato/
- id: howe-sweet-leaves2018
  title: Lauren Howe — Sweet potato leaves for family nutrition, 22 August 2018, UC Davis Trellis Fund
    / Send a Cow Ethiopia presentation
  resource: https://horticulture.ucdavis.edu/sites/g/files/dgvnsk1816/files/extension_material_files/Sweet-potato-leaves-family-nutrition-August-2018.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: gloves
    kind: recommendation
    statement: Wear gloves for pruning and leaf harvest because cut sweet-potato stems release potentially
      irritating sap.
    applicability:
      conditions: Sweet-potato leaf collection; Lauren Howe’s 2018 extension presentation for a Wolaita
        Sodo, Ethiopia project, supplemented by Singapore handling advice. This combination is editorial,
        not a trial.
    evidence:
    - source_id: nparks-sweet-leaves2023
      relation: supports
      locator: Harvesting
  - id: start
    kind: recommendation
    statement: Howe gives a first leaf-harvest window of 45–90 days after planting.
    applicability:
      conditions: Sweet-potato leaf collection; Lauren Howe’s 2018 extension presentation for a Wolaita
        Sodo, Ethiopia project, supplemented by Singapore handling advice. This combination is editorial,
        not a trial.
    evidence:
    - source_id: howe-sweet-leaves2018
      relation: supports
      locator: PDF page 18 — Harvesting and handling the leaves
    quantity:
      property: first_leaf_harvest_window
      unit: day
      min: 45
      max: 90
      basis: After planting; presentation guidance, not a cultivar-specific maturity guarantee.
  - id: repeat
    kind: recommendation
    statement: Howe suggests harvesting leaves once or twice per month until root harvest.
    applicability:
      conditions: Sweet-potato leaf collection; Lauren Howe’s 2018 extension presentation for a Wolaita
        Sodo, Ethiopia project, supplemented by Singapore handling advice. This combination is editorial,
        not a trial.
    evidence:
    - source_id: howe-sweet-leaves2018
      relation: supports
      locator: PDF page 18 — Harvesting and handling the leaves
    quantity:
      property: leaf_harvest_frequency
      unit: harvest/month
      min: 1
      max: 2
      basis: Presentation guidance for harvesting while roots remain in production.
  - id: root-tradeoff
    kind: descriptive
    statement: Too-frequent leaf harvest may reduce root growth.
    applicability:
      conditions: Sweet-potato leaf collection; Lauren Howe’s 2018 extension presentation for a Wolaita
        Sodo, Ethiopia project, supplemented by Singapore handling advice. This combination is editorial,
        not a trial.
    evidence:
    - source_id: howe-sweet-leaves2018
      relation: supports
      locator: PDF page 18 — Harvesting and handling the leaves
  - id: cut
    kind: recommendation
    statement: Cut one or two of the longest branches per plant, retaining about 10 cm for regrowth.
    applicability:
      conditions: Sweet-potato leaf collection; Lauren Howe’s 2018 extension presentation for a Wolaita
        Sodo, Ethiopia project, supplemented by Singapore handling advice. This combination is editorial,
        not a trial.
    evidence:
    - source_id: howe-sweet-leaves2018
      relation: supports
      locator: PDF page 19 — Harvesting and handling the leaves
    quantity:
      property: retained_branch_length
      unit: cm
      value: 10
      basis: Approximate length left for regrowth in the presentation; not tip length or a whole-plant
        stripping height.
  - id: handle
    kind: recommendation
    statement: Handle cut foliage gently, keep it cool and shaded, and use or sell it promptly.
    applicability:
      conditions: Sweet-potato leaf collection; Lauren Howe’s 2018 extension presentation for a Wolaita
        Sodo, Ethiopia project, supplemented by Singapore handling advice. This combination is editorial,
        not a trial.
    evidence:
    - source_id: howe-sweet-leaves2018
      relation: supports
      locator: PDF page 19 — Harvesting and handling the leaves
  relations:
  - predicate: applies_to
    target: /crops/sweet-potato.md
---

# Harvest sweet-potato leaves and shoots

## Purpose and prerequisites

Collect foliage from established, correctly identified culinary [sweet potato](../crops/sweet-potato.md). Have gloves, clean cutting tools and a clean collection container. Retain cultivar, planting date, growing conditions and whether roots are also a planned product. Establishment and care are linked from the [leaf-production guide](../guides/sweet-potato-leaf-production.md).

## Readiness and collection

<a id="gloves"></a>
Wear gloves for pruning and leaf harvest because cut sweet-potato stems release potentially irritating sap.[^nparks-sweet-leaves2023]

<a id="start"></a>
Howe gives a first leaf-harvest window of 45–90 days after planting.[^howe-sweet-leaves2018]

<a id="repeat"></a>
Howe suggests harvesting leaves once or twice per month until root harvest.[^howe-sweet-leaves2018]

<a id="root-tradeoff"></a>
Too-frequent leaf harvest may reduce root growth.[^howe-sweet-leaves2018]

<a id="cut"></a>
Cut one or two of the longest branches per plant, retaining about 10 cm for regrowth.[^howe-sweet-leaves2018]

<a id="handle"></a>
Handle cut foliage gently, keep it cool and shaded, and use or sell it promptly.[^howe-sweet-leaves2018]

Treat the time window as planning guidance, not permission to cut a poorly established plant. Confirm that the selected branches are actively growing and that the task can leave the stated retained section; this condition is an editorial safeguard, not a tested vigor threshold. The instruction removes selected branches, not all foliage. This combined task has not been tested as a protocol across cultivars or climates.

## Repeated harvest and investigation

Record branches removed, retained growth and recovery before considering another cut. The frequency above does not guarantee unchanged root yield. If regrowth stalls, stop further picking while checking moisture/drainage, feeding history, visible damage and recent temperature stress. Use the guide’s [leaf-spot investigation](../guides/sweet-potato-leaf-production.md#leaf-spots) and local diagnosis for unresolved symptoms. Compare root and leaf outcomes separately; do not attribute every small root to pruning alone.

## Food and system boundary

This task ends with collected fresh foliage. It does not establish washing, cooking, refrigeration shelf life, preservation or a nutritional treatment. Obtain preparation guidance appropriate to the intended dish. No raw-use or disease-prevention claim is adopted from the presentation. The procedure is not a validated intensive leaf-only harvest schedule, microgreen method or controlled-environment recipe. [Source notes and timing differences](../sources/sweet-potato-leaves-research.md).


[^nparks-sweet-leaves2023]: [NParks GardeningSG — Sweet Potato, 18 July 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/sweet-potato/).
[^howe-sweet-leaves2018]: [Lauren Howe — Sweet potato leaves for family nutrition, 22 August 2018, UC Davis Trellis Fund / Send a Cow Ethiopia presentation](https://horticulture.ucdavis.edu/sites/g/files/dgvnsk1816/files/extension_material_files/Sweet-potato-leaves-family-nutrition-August-2018.pdf).
