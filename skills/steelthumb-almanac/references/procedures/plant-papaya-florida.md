---
type: Procedure
title: Plant a nursery papaya in Florida sandy soil
description: Healthy stock selection and final rootball placement in well-drained ground.
status: draft
sources:
- id: uf-papaya
  title: Jonathan H. Crane — Papaya Growing in the Florida Home Landscape, UF/IFAS HS11/MG054
  resource: https://ask.ifas.ufl.edu/publication/MG054
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: recommendation
    statement: Choose healthy stock without crowded circling roots, trunk injury or visible pests.
    applicability:
      conditions: UF/IFAS Florida home-landscape papaya; nursery plants in drained sandy ground, not pots
        or nutrient-water systems.
    evidence:
    - source_id: uf-papaya
      relation: supports
      locator: Planting Papaya Plants
  - id: site
    kind: recommendation
    statement: Choose a warm, sunny, wind-protected site that drains after rain.
    applicability:
      conditions: UF/IFAS Florida home-landscape papaya; nursery plants in drained sandy ground, not pots
        or nutrient-water systems.
    evidence:
    - source_id: uf-papaya
      relation: supports
      locator: Climate; Site Selection
  - id: spacing
    kind: recommendation
    statement: Space papaya plants 7–12 ft apart.
    applicability:
      conditions: UF/IFAS Florida home-landscape papaya; nursery plants in drained sandy ground, not pots
        or nutrient-water systems.
    evidence:
    - source_id: uf-papaya
      relation: supports
      locator: Spacing and Pruning
    quantity:
      property: plant_spacing
      unit: ft
      min: 7
      max: 12
      basis: Florida home-landscape plants; not container count or clearance to power lines.
  - id: hole
    kind: recommendation
    statement: In sandy soil, loosen a hole 3–4 times the pot width and three times its depth.
    applicability:
      conditions: UF/IFAS Florida home-landscape papaya; nursery plants in drained sandy ground, not pots
        or nutrient-water systems.
    evidence:
    - source_id: uf-papaya
      relation: supports
      locator: Planting in Sandy Soil
    quantity:
      property: hole_width_factor
      unit: ratio
      min: 3
      max: 4
      basis: Relative to nursery container; depth factor three retained in statement.
  - id: depth
    kind: recommendation
    statement: Backfill first, then position the rootball top level with or slightly above surrounding
      soil.
    applicability:
      conditions: UF/IFAS Florida home-landscape papaya; nursery plants in drained sandy ground, not pots
        or nutrient-water systems.
    evidence:
    - source_id: uf-papaya
      relation: supports
      locator: Planting in Sandy Soil
  - id: finish
    kind: recommendation
    statement: Fill around the roots, firm lightly and water immediately.
    applicability:
      conditions: UF/IFAS Florida home-landscape papaya; nursery plants in drained sandy ground, not pots
        or nutrient-water systems.
    evidence:
    - source_id: uf-papaya
      relation: supports
      locator: Planting in Sandy Soil
  - id: tie
    kind: recommendation
    statement: If staking, use a slowly degrading natural-fibre tie rather than wire or nylon rope.
    applicability:
      conditions: UF/IFAS Florida home-landscape papaya; nursery plants in drained sandy ground, not pots
        or nutrient-water systems.
    evidence:
    - source_id: uf-papaya
      relation: supports
      locator: Planting in Sandy Soil
  relations:
  - predicate: applies_to
    target: /crops/papaya.md
---

# Plant a nursery papaya in Florida sandy soil

Use an identified [papaya](../crops/papaya.md), suitable nursery stock, spade and water. Resolve local cultivar, plant-sex/pollen arrangement and eventual harvest access before buying. This procedure starts with a nursery plant; it does not substitute unknown-seed progeny for confirmed nursery information.

<a id="stock"></a>
Choose healthy stock without crowded circling roots, trunk injury or visible pests.[^uf-papaya]

<a id="site"></a>
Choose a warm, sunny, wind-protected site that drains after rain.[^uf-papaya]

<a id="spacing"></a>
Space papaya plants 7–12 ft apart.[^uf-papaya]

<a id="hole"></a>
In sandy soil, loosen a hole 3–4 times the pot width and three times its depth.[^uf-papaya]

<a id="depth"></a>
Backfill first, then position the rootball top level with or slightly above surrounding soil.[^uf-papaya]

<a id="finish"></a>
Fill around the roots, firm lightly and water immediately.[^uf-papaya]

<a id="tie"></a>
If staking, use a slowly degrading natural-fibre tie rather than wire or nylon rope.[^uf-papaya]

The excavation depth is not the final planting depth: the backfill step restores the required rootball level. Editorial choice: use the source's unamended native-soil option; a compost layer beneath the rootball is not part of this route. A wet or flood-prone site needs a separate drainage/raised-site design before planting; the sandy-ground steps do not remedy it.

Record stock identity, planting date, final level and support. Reinspect settling, leaning, tie contact and actual root-zone moisture. Continue with [ground care](../guides/papaya-ground-care.md). Seek diagnosis for persistent decline rather than assuming water or fertilizer deficiency. No planting month is invented for an unspecified climate; local cold exposure and growing season remain necessary planning inputs. [Sources](../sources/papaya-research.md).


[^uf-papaya]: [Jonathan H. Crane — Papaya Growing in the Florida Home Landscape, UF/IFAS HS11/MG054](https://ask.ifas.ufl.edu/publication/MG054).
