---
type: Procedure
title: 'Plant edamame: Utah ground route'
description: Direct sowing after frost with the original regional spacing.
status: draft
sources:
- id: usu-eda
  title: Dennis Worwood — What is Edamame and Should I Grow It?, 1 May 2013
  resource: https://extension.usu.edu/archive/what-is-edamame-and-should-i-grow-it
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: frost
    kind: recommendation
    statement: For the Utah route, sow edamame after frost danger has passed.
    applicability:
      conditions: Utah home-garden guidance.
    evidence:
    - source_id: usu-eda
      relation: supports
      locator: First cultivation bullet
  - id: layout
    kind: recommendation
    statement: Space seeds 2 inches apart, about 1½ inches deep, in rows 12–18 inches apart.
    applicability:
      conditions: Utah direct-sown ground route.
    evidence:
    - source_id: usu-eda
      relation: supports
      locator: First cultivation bullet
    quantity:
      property: sowing_depth
      unit: in
      value: 1.5
      basis: About this depth; seed and row spacing retained in statement.
  - id: moist
    kind: recommendation
    statement: Keep soil moist until seedlings emerge.
    applicability:
      conditions: Utah establishment, not a fixed irrigation interval.
    evidence:
    - source_id: usu-eda
      relation: supports
      locator: First cultivation bullet
  relations:
  - predicate: applies_to
    target: /crops/edamame.md
---

# Plant edamame: Utah ground route

Prepare labeled vegetable-soybean seed, a locally suitable garden site, water and soil-based nutrient advice. Select a cultivar whose season fits the location. This branch does not borrow the Japanese multi-seed station density.

<a id="frost"></a>
For the Utah route, sow edamame after frost danger has passed.[^usu-eda]

<a id="layout"></a>
Space seeds 2 inches apart, about 1½ inches deep, in rows 12–18 inches apart.[^usu-eda]

<a id="moist"></a>
Keep soil moist until seedlings emerge.[^usu-eda]

Editorial steps: mark rows, sow and cover at the selected settings, water to establish moisture and inspect emergence. For gaps, check seed condition and root-zone dryness, persistent wetness or crusting before resowing. Final thinning, inoculant strain and nutrient product/dose require actual seed and site advice; no generic bean inoculant is assumed appropriate.

Continue [care](care-for-edamame.md) and [harvest](harvest-edamame.md). [Japanese alternative](plant-edamame-japan.md) · [Crop](../crops/edamame.md). Container dimensions cannot be derived from row distance.


[^usu-eda]: [Dennis Worwood — What is Edamame and Should I Grow It?, 1 May 2013](https://extension.usu.edu/archive/what-is-edamame-and-should-i-grow-it).
