---
type: Procedure
title: 'Plant and care for mashua: maritime ground route'
description: Pacific Northwest grower layout with local climate and stock decisions.
status: draft
sources:
- id: cv-mashua
  title: Cultivariable — Mashua (Tropaeolum tuberosum), grower guidance
  resource: https://www.cultivariable.com/instructions/andean-roots-tubers/how-to-grow-mashua/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Plant in spring after frost risk has passed.
    applicability:
      conditions: Cultivariable Pacific Northwest grower guidance, ground-grown mashua; not an Andean
        or protected-system prescription.
    evidence:
    - source_id: cv-mashua
      relation: supports
      locator: Planting
  - id: depth
    kind: recommendation
    statement: Plant whole tubers 5–7.5 cm deep, with smaller material shallower.
    applicability:
      conditions: Cultivariable Pacific Northwest grower guidance, ground-grown mashua; not an Andean
        or protected-system prescription.
    evidence:
    - source_id: cv-mashua
      relation: supports
      locator: Planting Tubers
    quantity:
      property: planting_depth
      unit: cm
      min: 5
      max: 7.5
      basis: Source rounded metric depth; top/base datum unspecified.
  - id: spacing
    kind: recommendation
    statement: Space plants 76 cm apart within rows.
    applicability:
      conditions: Cultivariable Pacific Northwest grower guidance, ground-grown mashua; not an Andean
        or protected-system prescription.
    evidence:
    - source_id: cv-mashua
      relation: supports
      locator: Planting
    quantity:
      property: in_row_spacing
      unit: cm
      value: 76
      basis: Source rounded equivalent of 30 inches.
  - id: rows
    kind: recommendation
    statement: Allow 2.1 m between rows for a comfortable walkway.
    applicability:
      conditions: Cultivariable Pacific Northwest grower guidance, ground-grown mashua; not an Andean
        or protected-system prescription.
    evidence:
    - source_id: cv-mashua
      relation: supports
      locator: Planting
    quantity:
      property: row_spacing
      unit: m
      value: 2.1
      basis: Source wider walkway option, rounded from seven feet.
  - id: water
    kind: recommendation
    statement: Provide consistent water where rainfall is irregular.
    applicability:
      conditions: Cultivariable Pacific Northwest grower guidance, ground-grown mashua; not an Andean
        or protected-system prescription.
    evidence:
    - source_id: cv-mashua
      relation: supports
      locator: Climate Tolerance
  - id: light
    kind: recommendation
    statement: Choose full sun in mild climates.
    applicability:
      conditions: Cultivariable Pacific Northwest grower guidance, ground-grown mashua; not an Andean
        or protected-system prescription.
    evidence:
    - source_id: cv-mashua
      relation: supports
      locator: Climate Tolerance
  relations:
  - predicate: applies_to
    target: /crops/mashua.md
---

# Plant and care for mashua: maritime ground route

Begin with labeled [mashua](../crops/mashua.md) planting tubers and a locally suitable frost-free growing window. Have a prepared bed, water supply, labels and a locally specified nutrient plan. This task uses whole tubers; cutting, true-seed propagation and trellised production need separate protocols.

<a id="season"></a>
Plant in spring after frost risk has passed.[^cv-mashua]

<a id="depth"></a>
Plant whole tubers 5–7.5 cm deep, with smaller material shallower.[^cv-mashua]

<a id="spacing"></a>
Space plants 76 cm apart within rows.[^cv-mashua]

<a id="rows"></a>
Allow 2.1 m between rows for a comfortable walkway.[^cv-mashua]

<a id="water"></a>
Provide consistent water where rainfall is irregular.[^cv-mashua]

<a id="light"></a>
Choose full sun in mild climates.[^cv-mashua]

Resolve the supplier’s depth datum before planting. The wide ground layout is not a trellis spacing or container-volume recommendation. Keep it separate from [INIA’s field layout](plant-care-mashua-andes.md). Do not transfer dates between regions without checking cultivar and season.

## Observe and investigate

Editorial checks: record emergence, vine spread, moisture and weather exposure. Distinguish heat-associated daytime wilting from decline continuing overnight or in adequately moist soil; seek local diagnosis for persistent symptoms. Confirm water status before increasing irrigation. Record any change and the subsequent response.

Before relying on a harvest, obtain the actual cultivar’s seasonal instructions. The source describes earlier tuber initiation for some stock, so a single autumn threshold is not a crop-wide rule. Review upcoming cold and sample tubers rather than importing its Pacific Northwest harvest date elsewhere. The [INIA harvest task](harvest-mashua-andes.md) supplies an explicitly editorial physical lifting adaptation; its maturity context remains Peruvian.

Container dimensions/nutrition, protected climates and nutrient-solution cultivation remain unassessed. Food preparation, preservation and storage require separate evidence. [Source notes](../sources/mashua-research.md).


[^cv-mashua]: [Cultivariable — Mashua (Tropaeolum tuberosum), grower guidance](https://www.cultivariable.com/instructions/andean-roots-tubers/how-to-grow-mashua/).
