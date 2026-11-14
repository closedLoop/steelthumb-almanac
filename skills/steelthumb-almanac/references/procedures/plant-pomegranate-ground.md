---
type: Procedure
title: Plant a nursery pomegranate in the ground
description: Site, spacing and root placement for a named fruiting nursery plant.
status: draft
sources:
- id: usu-pomegranate
  title: Heflebower and Morris — Pomegranate, Fruit of the Desert (2013)
  resource: https://extension.usu.edu/yardandgarden/research/pomegranate-fruit-of-the-desert
- id: uc-woody-planting
  title: UC IPM — Plant Properly
  resource: https://ipm.ucanr.edu/home-and-landscape/plant-properly/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use full sun and well-drained soil for fruit production.
    applicability:
      conditions: Dry southwestern-US ground production.
    evidence:
    - source_id: usu-pomegranate
      relation: supports
      locator: Cultivation
  - id: spacing
    kind: recommendation
    statement: The southwestern home-garden example spaces plants 10–12 ft apart and rows 14–16 ft apart.
    applicability:
      conditions: Regional ground planting; not dwarf-container or hedge spacing.
    evidence:
    - source_id: usu-pomegranate
      relation: supports
      locator: Cultivation — home-growing spacing
    quantity:
      property: in_row_plant_spacing
      unit: ft
      min: 10
      max: 12
      basis: Home-growing example; row spacing 14–16 ft remains in the statement.
  - id: level
    kind: recommendation
    statement: Place the root crown level with or slightly above surrounding soil, on settled ground.
    applicability:
      conditions: General container-grown woody-plant guidance applied editorially to nursery pomegranate.
    evidence:
    - source_id: uc-woody-planting
      relation: supports
      locator: Opening paragraph
  - id: roots
    kind: recommendation
    statement: Remove the container, spread circling roots gently and trim broken or encircling roots;
      reject extensively rootbound plants.
    applicability:
      conditions: General nursery woody-plant planting; seek advice when correction would remove much
        of the root system.
    evidence:
    - source_id: uc-woody-planting
      relation: supports
      locator: Second paragraph
  - id: backfill
    kind: recommendation
    statement: Backfill around the positioned plant, leave its container-medium surface uncovered by field
      soil, and water to settle.
    applicability:
      conditions: General container-grown woody-plant guidance applied to ground pomegranate.
    evidence:
    - source_id: uc-woody-planting
      relation: supports
      locator: Second and third paragraphs
  relations:
  - predicate: applies_to
    target: /crops/pomegranate.md
---

# Plant a nursery pomegranate in the ground

## Before planting

Use a healthy, labeled fruiting [pomegranate](../crops/pomegranate.md). Confirm local suitability and mature size/form with the nursery before laying out space. This combines southwestern pomegranate siting with UC IPM's general woody-plant technique; it is an editorial synthesis, not a crop-specific planting trial. Choose a locally suitable establishment season; UC's general preference for container-grown woody plants is fall through spring. This is not a global planting calendar.[^uc-woody-planting]

<a id="site"></a>
Use full sun and well-drained soil for fruit production.[^usu-pomegranate]

<a id="spacing"></a>
The southwestern home-garden example spaces plants 10–12 ft apart and rows 14–16 ft apart.[^usu-pomegranate]

Editorial setup: identify the crown and root extent before digging. Make a hole wide enough to arrange the roots without forcing them, preserving a settled base at the needed level. No exact hole-width multiplier was established here.

<a id="level"></a>
Place the root crown level with or slightly above surrounding soil, on settled ground.[^uc-woody-planting]

<a id="roots"></a>
Remove the container, spread circling roots gently and trim broken or encircling roots; reject extensively rootbound plants.[^uc-woody-planting]

<a id="backfill"></a>
Backfill around the positioned plant, leave its container-medium surface uncovered by field soil, and water to settle.[^uc-woody-planting]

## Follow-up

Editorial checks: recheck crown level after watering and settling. Keep the rootball and adjacent soil under observation as they can dry differently; check below the surface before adding water. Record planting, rainfall, irrigation and new growth. Persistent wetness, wilt or settling needs correction of the actual drainage/root-placement problem rather than automatic extra watering. Use the [care guide](../guides/pomegranate-ground-care.md) for continued moisture decisions.

Exact establishment volume/frequency, fertilizer selection, support and formative pruning require nursery/site inputs. Root cutting does not authorize drastic removal from a severely bound plant. Bare-root planting and permanent pot culture remain separate unresolved routes. [Source scope](../sources/pomegranate-research.md).


[^usu-pomegranate]: [Heflebower and Morris — Pomegranate, Fruit of the Desert (2013)](https://extension.usu.edu/yardandgarden/research/pomegranate-fruit-of-the-desert).
[^uc-woody-planting]: [UC IPM — Plant Properly](https://ipm.ucanr.edu/home-and-landscape/plant-properly/).
