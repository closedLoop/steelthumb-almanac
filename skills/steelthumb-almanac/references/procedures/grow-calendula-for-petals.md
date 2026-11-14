---
type: Procedure
title: Grow calendula for fresh petals
description: Direct sowing, maintenance and investigation for a UK spring garden planting.
status: draft
sources:
- id: rhs-sow
  title: 'RHS — Marigolds: Calendula officinalis'
  resource: https://www.rhs.org.uk/education-learning/children-young-people/family-activities/grow-it/marigolds
- id: uw-calendula
  title: Susan Mahr — Calendula, Calendula officinalis; Wisconsin Extension, revised August 7, 2025
  resource: https://hort.extension.wisc.edu/articles/calendula-calendula-officinalis/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: For the RHS UK garden route, sow directly outdoors during March–May.
    applicability:
      conditions: RHS UK spring direct-sowing garden route for Calendula officinalis.
    evidence:
    - source_id: rhs-sow
      relation: supports
      locator: When to grow
  - id: site
    kind: recommendation
    statement: Choose full sun and well-drained soil.
    applicability:
      conditions: RHS UK spring direct-sowing garden route for Calendula officinalis.
    evidence:
    - source_id: rhs-sow
      relation: supports
      locator: Growing conditions
  - id: depth
    kind: recommendation
    statement: Sow into weed-free, finely raked ground in drills 12 mm deep, and cover the seed.
    applicability:
      conditions: RHS UK spring direct-sowing garden route for Calendula officinalis.
    evidence:
    - source_id: rhs-sow
      relation: supports
      locator: How to grow, steps 1–3
    quantity:
      property: sowing_depth
      unit: mm
      value: 12
      basis: RHS direct-sown seed drill depth.
  - id: rows
    kind: recommendation
    statement: Space the sowing rows about 30 cm apart.
    applicability:
      conditions: RHS UK spring direct-sowing garden route for Calendula officinalis.
    evidence:
    - source_id: rhs-sow
      relation: supports
      locator: How to grow, step 2
    quantity:
      property: row_spacing
      unit: cm
      value: 30
      basis: RHS direct-sown garden rows; approximate.
  - id: thin
    kind: recommendation
    statement: Thin crowded seedlings to about 30 cm between plants.
    applicability:
      conditions: RHS UK spring direct-sowing garden route for Calendula officinalis.
    evidence:
    - source_id: rhs-sow
      relation: supports
      locator: How to grow, step 3
    quantity:
      property: plant_spacing
      unit: cm
      value: 30
      basis: RHS final in-row spacing after thinning; approximate.
  - id: care
    kind: recommendation
    statement: Use moderate watering and avoid heavy fertilization for flowering.
    applicability:
      conditions: Wisconsin Extension garden guidance for Calendula officinalis.
    evidence:
    - source_id: uw-calendula
      relation: supports
      locator: General Care of Calendula
  - id: deadhead
    kind: recommendation
    statement: Remove faded flower heads regularly to encourage further bloom.
    applicability:
      conditions: Wisconsin Extension garden guidance for Calendula officinalis.
    evidence:
    - source_id: uw-calendula
      relation: supports
      locator: General Care of Calendula
  - id: heat
    kind: descriptive
    statement: Prolonged summer heat can suppress growth; plants often recover in cooler weather.
    applicability:
      conditions: Wisconsin Extension garden guidance for Calendula officinalis.
    evidence:
    - source_id: uw-calendula
      relation: supports
      locator: General Care of Calendula
  - id: pests
    kind: descriptive
    statement: Potential problems include aphids, powdery mildew and, less often, cucumber mosaic virus.
    applicability:
      conditions: Wisconsin Extension garden guidance for Calendula officinalis.
    evidence:
    - source_id: uw-calendula
      relation: supports
      locator: General Care of Calendula
  relations:
  - predicate: applies_to
    target: /crops/calendula-petals.md
---

# Grow calendula for fresh petals

Use identified Calendula officinalis seed, a prepared outdoor bed, plant labels and access to water. The dated calendar and geometry below belong to the RHS UK route. Wisconsin maintenance guidance is an explicit editorial addition; the combination has not been tested here.

## Establish

<a id="season"></a>
For the RHS UK garden route, sow directly outdoors during March–May.[^rhs-sow]

<a id="site"></a>
Choose full sun and well-drained soil.[^rhs-sow]

<a id="depth"></a>
Sow into weed-free, finely raked ground in drills 12 mm deep, and cover the seed.[^rhs-sow]

<a id="rows"></a>
Space the sowing rows about 30 cm apart.[^rhs-sow]

<a id="thin"></a>
Thin crowded seedlings to about 30 cm between plants.[^rhs-sow]

Label the planting with seed lot, cultivar if supplied, and sowing date. Editorial implementation: check the seed zone as weather changes and gently water when it begins drying, without leaving standing water. Neither source supplies a transferable litres-per-plant schedule. Once seedlings can be distinguished from weeds, retain the selected layout and remove competing weeds without uprooting the retained plants.

## Maintain

<a id="care"></a>
Use moderate watering and avoid heavy fertilization for flowering.[^uw-calendula]

<a id="deadhead"></a>
Remove faded flower heads regularly to encourage further bloom.[^uw-calendula]

Editorial implementation of deadheading: pinch or snip the faded head from its stalk, keeping developing buds and green growth. Keep faded material separate from the [fresh petal harvest](harvest-calendula-petals.md). No quantified feeding rate is established; do not turn the supplier’s contrasting “rich soil” wording into a fertilizer dose.

<a id="investigate"></a>
## Investigate reduced bloom or decline

<a id="heat"></a>
Prolonged summer heat can suppress growth; plants often recover in cooler weather.[^uw-calendula]

<a id="pests"></a>
Potential problems include aphids, powdery mildew and, less often, cucumber mosaic virus.[^uw-calendula]

Record whether the change coincides with sustained heat, drying soil, standing water, visible insects or a surface coating on leaves. These are investigation observations, not a diagnosis from flower count alone. Correct an observed watering or drainage problem, maintain removal of spent heads, and compare new growth and flowering as conditions change. If decline persists or foliage has spreading discoloration/coating or unidentified insects, obtain local plant-diagnostic advice before choosing treatment; a pest list does not identify the cause. Record subsequent growth separately from the proposed response.

This route does not specify insecticide/fungicide products or imply that ornamental treatments are suitable for edible petals. Harvest requires known food-growing history. Complete containers need cultivar-specific dimensions, medium and feeding evidence. Greenhouse, hydroponic, aquaponic and aeroponic production remain unauthored. [Crop](../crops/calendula-petals.md) · [Source differences](../sources/calendula-research.md).


[^rhs-sow]: [RHS — Marigolds: Calendula officinalis](https://www.rhs.org.uk/education-learning/children-young-people/family-activities/grow-it/marigolds).
[^uw-calendula]: [Susan Mahr — Calendula, Calendula officinalis; Wisconsin Extension, revised August 7, 2025](https://hort.extension.wisc.edu/articles/calendula-calendula-officinalis/).
