---
type: Procedure
title: 'Direct sow bitter gourd: Taiwan lowland reference'
description: A separately scoped direct-seed alternative from AVRDC’s 2003 guide.
status: draft
sources:
- id: avrdc-bitter-2003
  title: M.C. Palada and L.C. Chang, edited T. Kalb — Suggested Cultural Practices for Bitter Gourd, AVRDC
    03-547, May 2003
  resource: https://himalayanblossoms.com/PDF%20Files/Carailla/Suggested%20Cultural%20Practices.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soil
    kind: recommendation
    statement: The AVRDC guide favors well-drained sandy loam rich in organic matter.
    applicability:
      conditions: Taiwan lowland guidance, 2003; not a container recipe.
    evidence:
    - source_id: avrdc-bitter-2003
      relation: supports
      locator: Page 1 — Climate and soil requirements
  - id: sow
    kind: recommendation
    statement: Sow two or three seeds per hole, 2 cm deep, in raised beds.
    applicability:
      conditions: Historical Taiwan lowland branch, separate from supplier nursery.
    evidence:
    - source_id: avrdc-bitter-2003
      relation: supports
      locator: Page 2 — Option 1. Direct seeding
    quantity:
      property: sowing_depth
      unit: cm
      value: 2
      basis: Two or three seeds per hole.
  - id: spacing
    kind: recommendation
    statement: Space holes 40–60 cm apart and rows 1.2–1.5 m apart.
    applicability:
      conditions: Cultivar-dependent regional layout; no per-hectare density inferred.
    evidence:
    - source_id: avrdc-bitter-2003
      relation: supports
      locator: Page 2 — Option 1. Direct seeding
    quantity:
      property: plant_spacing
      unit: cm
      min: 40
      max: 60
      basis: Hole interval; rows 1.2–1.5 m apart.
  - id: thin
    kind: recommendation
    statement: Thin to one seedling per hole at four true leaves.
    applicability:
      conditions: Retained plants, not sowing rate.
    evidence:
    - source_id: avrdc-bitter-2003
      relation: supports
      locator: Page 2 — Option 1. Direct seeding
    quantity:
      property: retained_seedlings
      unit: plant/hole
      value: 1
      basis: Thin at four true leaves.
  - id: water
    kind: recommendation
    statement: Maintain root-zone moisture and provide drainage during the rainy season.
    applicability:
      conditions: Regional ground-crop principle; no fixed pot-watering interval.
    evidence:
    - source_id: avrdc-bitter-2003
      relation: supports
      locator: Page 4 — Irrigating
  relations:
  - predicate: applies_to
    target: /crops/bitter-gourd.md
---

# Direct sow bitter gourd: Taiwan lowland reference

Use labeled [bitter-gourd](../crops/bitter-gourd.md) seed suitable for local conditions, a prepared bed, water, labels and a trellis plan. This is an older regional reference, not the inaccessible later edition or a universal planting calendar. Confirm local seasonal suitability before using it.

<a id="soil"></a>
The AVRDC guide favors well-drained sandy loam rich in organic matter.[^avrdc-bitter-2003]

<a id="sow"></a>
Sow two or three seeds per hole, 2 cm deep, in raised beds.[^avrdc-bitter-2003]

<a id="spacing"></a>
Space holes 40–60 cm apart and rows 1.2–1.5 m apart.[^avrdc-bitter-2003]

<a id="thin"></a>
Thin to one seedling per hole at four true leaves.[^avrdc-bitter-2003]

<a id="water"></a>
Maintain root-zone moisture and provide drainage during the rainy season.[^avrdc-bitter-2003]

Mark holes, sow and cover seed, then monitor emergence and moisture before thinning. Editorial failure check: distinguish failed emergence from emerged seedlings lost to feeding or water stress; inspect the seed zone and surviving plants before resowing. Keep irrigation records and adjust to actual soil wetness and rainfall. The guide’s seasonal furrow-irrigation intervals are not supplied as transferable garden settings.

For subsequent support and pollination observation, use the [care section](establish-care-bitter-gourd.md#investigate); do not return to that page’s nursery spacing after selecting this route. Nutrition must be matched to local soil and product guidance. The old guide’s fertilizer table is not adopted. Follow [immature-fruit harvest](harvest-bitter-gourd.md).

Bed dimensions, trellis loading, a local water budget and current nutrient recommendations still need design inputs. The source does not resolve container width/count or the separate nursery placement-depth gap. [Source inspection](../sources/bitter-gourd-research.md).


[^avrdc-bitter-2003]: [M.C. Palada and L.C. Chang, edited T. Kalb — Suggested Cultural Practices for Bitter Gourd, AVRDC 03-547, May 2003](https://himalayanblossoms.com/PDF%20Files/Carailla/Suggested%20Cultural%20Practices.pdf).
