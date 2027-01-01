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
- id: dube-zimbabwe-2023
  title: Dube, Nyoni, Bhebhe, Sibanda, Maphosa and Bombom — Pearl millet production guide in Zimbabwe (2023)
  resource: https://www.researchgate.net/publication/370265041_PEARL_MILLET_PRODUCTION_GUIDE_IN_ZIMBABWE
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
  - id: zimbabwe-rain
    kind: recommendation
    statement: Plant after effective rains have moistened the soil.
    applicability:
      conditions: Zimbabwe soil-grown pearl millet; standard layout branch, excluding the manual’s low-fertility/dry-condition
        spacing alternatives. Named cultivar and seed-covering depth require local confirmation.
    evidence:
    - source_id: dube-zimbabwe-2023
      relation: supports
      locator: Printed p. 5, section 4.0 Cultural practices
  - id: zimbabwe-layout
    kind: recommendation
    statement: The standard Zimbabwe layout uses 75 cm rows and 20 cm between stations.
    applicability:
      conditions: Zimbabwe soil-grown pearl millet; standard layout branch, excluding the manual’s low-fertility/dry-condition
        spacing alternatives. Named cultivar and seed-covering depth require local confirmation.
    evidence:
    - source_id: dube-zimbabwe-2023
      relation: supports
      locator: Printed p. 5, section 4.0 Cultural practices
    quantity:
      property: station_spacing
      unit: cm
      value: 20
      basis: Within rows; distinct from final individual-plant spacing. Row separation is 75 cm.
  - id: zimbabwe-seed
    kind: recommendation
    statement: Sow five to eight good-quality seeds per station.
    applicability:
      conditions: Zimbabwe soil-grown pearl millet; standard layout branch, excluding the manual’s low-fertility/dry-condition
        spacing alternatives. Named cultivar and seed-covering depth require local confirmation.
    evidence:
    - source_id: dube-zimbabwe-2023
      relation: supports
      locator: Printed p. 5, section 4.0 Cultural practices
    quantity:
      property: seeds_per_station
      unit: seed
      min: 5
      max: 8
      basis: Initial sowing count per hill, before thinning.
  - id: zimbabwe-thin
    kind: recommendation
    statement: Thin to two plants per station after adequate moisture supply.
    applicability:
      conditions: Zimbabwe soil-grown pearl millet; standard layout branch, excluding the manual’s low-fertility/dry-condition
        spacing alternatives. Named cultivar and seed-covering depth require local confirmation.
    evidence:
    - source_id: dube-zimbabwe-2023
      relation: supports
      locator: Printed p. 6, section 4.5.0 Thinning
    quantity:
      property: retained_plants_per_station
      unit: plant
      value: 2
      basis: After thinning; not seeds initially sown.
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

## Zimbabwe planting-station branch

Use identified grain seed and obtain local cultivar, seed-covering depth and nutrient directions before sowing. This branch supplies station layout and stand adjustment; it is not yet a complete local establishment prescription. Do not substitute the Indian or Georgia depth without regional evidence.

<a id="zimbabwe-rain"></a>
Plant after effective rains have moistened the soil.[^dube-zimbabwe-2023]

<a id="zimbabwe-layout"></a>
The standard Zimbabwe layout uses 75 cm rows and 20 cm between stations.[^dube-zimbabwe-2023]

<a id="zimbabwe-seed"></a>
Sow five to eight good-quality seeds per station.[^dube-zimbabwe-2023]

<a id="zimbabwe-thin"></a>
Thin to two plants per station after adequate moisture supply.[^dube-zimbabwe-2023]

Editorial sequence: mark the rows and stations, confirm the unresolved covering depth, sow, record emergence, then check moisture before thinning. Record retained plants at each station, rather than treating stations as individual plants. If emergence is uneven, compare depth and moisture at failed positions with successful ones before resowing. The source gives wider alternatives for dry, low-fertility conditions; this standard branch does not select among them. Its basin/ripper dimensions are not seed-covering depths. The existing care and harvest pages remain separately attributed regional guidance, not validation of this combined Zimbabwe route.

## Work sequence and applicability

For the documented Indian branch, first confirm that the site's regional classification and rainfall match the selected layout. Arid-zone spacing is a separate unresolved branch here. Do not infer African season or spacing from an Indian monsoon calendar. Choose one regional depth; the Georgia setting above is a retained difference, not an interchangeable alternative within the Indian recipe.

Editorial small-plot adaptation: clear existing weeds and prepare the chosen area to the stated seedbed condition, mark rows and use a depth guide while placing seed. Cover and record the actual depth. Using the Georgia seedbed description with Indian geometry is a disclosed synthesis, not a tested combined protocol. Final plant spacing does not establish seeds per hole or a universal sowing mass; follow the actual cultivar/seed-lot establishment directions for oversowing and thinning.

Record sowing date, rainfall or watering, emergence distribution and final stand. For poor emergence, inspect a few failed positions for actual seed depth and condition and compare wet versus dry areas before attributing failure to seed quality. Obtain local establishment guidance if the stand remains inadequate; no unsupported reseeding date is prescribed.

[Care](care-for-pearl-millet.md) owns moisture and nutrition follow-up. Nursery transplanting, container dimensions, germination targets and transplant recovery are not supplied by this direct-sown branch. [Crop](../crops/pearl-millet.md).


[^icar-pearl]: [ICAR-AICRP on Pearl Millet — Technologies](https://www.aicpmip.res.in/technologies.html).
[^uga-pearl]: [UGA Extension B1216 — Pearl Millet for Grain, reviewed April 9, 2024](https://fieldreport.caes.uga.edu/publications/B1216/pearl-millet-for-grain/).

[^dube-zimbabwe-2023]: [Dube, Nyoni, Bhebhe, Sibanda, Maphosa and Bombom (2023) — Pearl millet production guide in Zimbabwe](https://www.researchgate.net/publication/370265041_PEARL_MILLET_PRODUCTION_GUIDE_IN_ZIMBABWE), Lupane State University; DOI 10.13140/RG.2.2.12680.29440. Author-uploaded full text.
