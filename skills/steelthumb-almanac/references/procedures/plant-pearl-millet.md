---
type: Procedure
title: Plant pearl millet for grain
description: Select grain material, season and a regional field layout.
status: draft
sources:
- id: icar-pearl
  title: ICAR-AICRP on Pearl Millet — Technologies
  resource: https://www.aicpmip.res.in/technologies.html
- id: uga-pearl
  title: UGA Extension B1216 — Pearl Millet for Grain, reviewed April 9, 2024
  resource: https://fieldreport.caes.uga.edu/publications/B1216/pearl-millet-for-grain/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: ICAR places north/central Indian kharif sowing at monsoon onset, usually early July.
    applicability:
      conditions: Indian field grain production; ICAR guidance, not a universal home-container or African
        recommendation.
    evidence:
    - source_id: icar-pearl
      relation: supports
      locator: Sowing time
  - id: depth
    kind: recommendation
    statement: ICAR specifies sowing 2.5–3 cm deep.
    applicability:
      conditions: Indian field grain production; ICAR guidance, not a universal home-container or African
        recommendation.
    evidence:
    - source_id: icar-pearl
      relation: supports
      locator: Sowing depth
    quantity:
      property: sowing_depth
      unit: cm
      min: 2.5
      max: 3
      basis: Depth below soil surface.
  - id: layout
    kind: recommendation
    statement: For zones A/B above 450 mm rainfall, ICAR gives 45 cm rows and 10–15 cm plant spacing.
    applicability:
      conditions: Indian field grain production; ICAR guidance, not a universal home-container or African
        recommendation.
    evidence:
    - source_id: icar-pearl
      relation: supports
      locator: Crop Geometry
    quantity:
      property: in_row_spacing
      unit: cm
      min: 10
      max: 15
      basis: Final plants; row distance and regional rainfall criterion remain in statement.
  - id: seedbed
    kind: recommendation
    statement: UGA recommends a firm, weed-free seedbed and avoiding waterlogged sites.
    applicability:
      conditions: Southeastern US field grain guidance.
    evidence:
    - source_id: uga-pearl
      relation: supports
      locator: Seed Bed Preparation; Growth Habits and Requirements
  - id: georgia-depth
    kind: recommendation
    statement: Georgia guidance uses ½–¾ inch sowing depth, with soil firmed over seed.
    applicability:
      conditions: UGA field grain guidance; distinct from the ICAR depth.
    evidence:
    - source_id: uga-pearl
      relation: supports
      locator: Seeding Depth
    quantity:
      property: sowing_depth
      unit: in
      min: 0.5
      max: 0.75
      basis: Georgia route, not a conversion of Indian depth.
  relations:
  - predicate: applies_to
    target: /crops/pearl-millet.md
---

# Plant pearl millet for grain

Prerequisites: identified grain-producing pearl millet, a locally suitable cultivar and season, a soil/fertility plan, prepared ground, and access to the eventual threshing and drying equipment. Arrange these before sowing; this collection does not select a cultivar for an unspecified location.

<a id="season"></a>
ICAR places north/central Indian kharif sowing at monsoon onset, usually early July.[^icar-pearl]

<a id="depth"></a>
ICAR specifies sowing 2.5–3 cm deep.[^icar-pearl]

<a id="layout"></a>
For zones A/B above 450 mm rainfall, ICAR gives 45 cm rows and 10–15 cm plant spacing.[^icar-pearl]

<a id="seedbed"></a>
UGA recommends a firm, weed-free seedbed and avoiding waterlogged sites.[^uga-pearl]

<a id="georgia-depth"></a>
Georgia guidance uses ½–¾ inch sowing depth, with soil firmed over seed.[^uga-pearl]

## Work sequence and applicability

For the documented Indian branch, first confirm that the site's regional classification and rainfall match the selected layout. Arid-zone spacing is a separate unresolved branch here. Do not infer African season or spacing from an Indian monsoon calendar. Choose one regional depth; the Georgia setting above is a retained difference, not an interchangeable alternative within the Indian recipe.

Editorial small-plot adaptation: clear existing weeds and prepare the chosen area to the stated seedbed condition, mark rows and use a depth guide while placing seed. Cover and record the actual depth. Using the Georgia seedbed description with Indian geometry is a disclosed synthesis, not a tested combined protocol. Final plant spacing does not establish seeds per hole or a universal sowing mass; follow the actual cultivar/seed-lot establishment directions for oversowing and thinning.

Record sowing date, rainfall or watering, emergence distribution and final stand. For poor emergence, inspect a few failed positions for actual seed depth and condition and compare wet versus dry areas before attributing failure to seed quality. Obtain local establishment guidance if the stand remains inadequate; no unsupported reseeding date is prescribed.

[Care](care-for-pearl-millet.md) owns moisture and nutrition follow-up. Nursery transplanting, container dimensions, germination targets and transplant recovery are not supplied by this direct-sown branch. [Crop](../crops/pearl-millet.md).


[^icar-pearl]: [ICAR-AICRP on Pearl Millet — Technologies](https://www.aicpmip.res.in/technologies.html).
[^uga-pearl]: [UGA Extension B1216 — Pearl Millet for Grain, reviewed April 9, 2024](https://fieldreport.caes.uga.edu/publications/B1216/pearl-millet-for-grain/).
