---
type: Procedure
title: Plant finger millet in rows
description: Separate Ugandan, Zimbabwe and Indian grain-establishment accounts with explicit method and evidence limits.
status: draft
sources:
- id: nasarri-finger
  title: Wanyera et al. — NaSARRI Finger Millet Production Guide (Zenodo record dated 2021)
  resource: https://zenodo.org/records/13889222
- id: lfsp-small-grains
  title: LFSP Zimbabwe — Production Guide for Small Grains; publication date unspecified
  resource: https://lfspzwcom.wordpress.com/wp-content/uploads/2017/05/training-manual-small-grains-with-page-numbers.pdf
- id: agritex-2008
  title: AGRITEX — Farm Management Handbook, Section C Crop Production (April 2008);
    compiled by S. Chikobvu, edited by F. Gamu and S. Mangena
  resource: https://news.pindula.co.zw/wp-content/uploads/2023/02/Zimbabwe-Farm-Management-Handbook-Agritex.pdf
- id: iimr-gap-2025
  title: Gangaiah B and C Tara Satyavathi — Good Agricultural Practices Manual for Sustainable Millets
    Production in India (December 2025), ICAR-IIMR
  resource: https://www.millets.res.in/pub/2026/GAP-English.pdf
- id: iimr-finger-folder
  title: ICAR-IIMR — Finger Millet, Extension Folder 6; Ganapathy KN, Sangappa, Swarna Ronanki and
    Vilas A. Tonapi; date unspecified
  resource: https://millets.res.in/technologies/brochures/Finger_Millet_Brochure.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: NaSARRI recommends sowing at the start of rains.
    applicability:
      conditions: NaSARRI Uganda field guide; rain-onset, direct-sown grain crop.
    evidence:
    - source_id: nasarri-finger
      relation: supports
      locator: PDF page 2, Planting/sowing
  - id: rows
    kind: recommendation
    statement: Use 30 cm furrow spacing and cover sown seed with loose soil.
    applicability:
      conditions: NaSARRI Uganda field guide; rain-onset, direct-sown grain crop.
    evidence:
    - source_id: nasarri-finger
      relation: supports
      locator: PDF page 2, Planting/sowing
    quantity:
      property: row_spacing
      unit: cm
      value: 30
      basis: Between sowing furrows; not final in-row plant spacing.
  - id: fertilizer
    kind: recommendation
    statement: The guide specifies 50 kg/acre of 20:20:0 compound fertilizer along the furrows.
    applicability:
      conditions: NaSARRI Uganda field guide; rain-onset, direct-sown grain crop.
    evidence:
    - source_id: nasarri-finger
      relation: supports
      locator: PDF page 2, Planting/sowing
    quantity:
      property: fertilizer_product_rate
      unit: kg/acre
      value: 50
      basis: Product mass with source analysis 20:20:0; not kilograms of elemental nitrogen.
  - id: seed-rate-heading
    kind: descriptive
    statement: Its Seed rate section gives 5–10 kg/ha.
    applicability:
      conditions: NaSARRI Uganda field guide; rain-onset, direct-sown grain crop.
    evidence:
    - source_id: nasarri-finger
      relation: supports
      locator: PDF page 2, Seed rate
    quantity:
      property: seed_mass_rate
      unit: kg/ha
      min: 5
      max: 10
      basis: Source statement, unresolved against the same guide’s sowing paragraph.
  - id: seed-rate-paragraph
    kind: descriptive
    statement: Its sowing paragraph instead gives 1 kg/acre.
    applicability:
      conditions: NaSARRI Uganda field guide; rain-onset, direct-sown grain crop.
    evidence:
    - source_id: nasarri-finger
      relation: supports
      locator: PDF page 2, Planting/sowing
    quantity:
      property: seed_mass_rate
      unit: kg/acre
      value: 1
      basis: Conflicting source statement; not selected as the recommended rate.
  - id: zimbabwe-layout
    kind: descriptive
    statement: LFSP specifies 45 cm rows with seeds initially 5–10 cm apart.
    applicability:
      conditions: Zimbabwe finger millet grain guidance; source-specific conventional-row account, not the
        Ugandan route.
    evidence:
    - source_id: lfsp-small-grains
      relation: supports
      locator: Printed pp. 9 and 12, Conventional method columns
    quantity:
      property: row_spacing
      unit: cm
      value: 45
      basis: Finger millet rows; initial seed separation is 5–10 cm, not final plant distance.
  - id: zimbabwe-cover
    kind: descriptive
    statement: LFSP specifies 2–3 cm of clod-free soil over the seed.
    applicability:
      conditions: Zimbabwe finger millet grain guidance; source-specific conventional-row account, not the
        Ugandan route.
    evidence:
    - source_id: lfsp-small-grains
      relation: supports
      locator: Printed p. 12, Conventional method column
    quantity:
      property: seed_cover_thickness
      unit: cm
      min: 2
      max: 3
      basis: Reported soil cover; unresolved against AGRITEX surface sowing.
  - id: zimbabwe-surface
    kind: descriptive
    statement: AGRITEX describes finger millet as usually surface-sown.
    applicability:
      conditions: Zimbabwe finger millet grain guidance; source-specific conventional-row account, not the
        Ugandan route.
    evidence:
    - source_id: agritex-2008
      relation: supports
      locator: Printed p. 41 (PDF page 41), Finger Millet — Planting Time/Depth And Method
  - id: india-layout
    kind: recommendation
    statement: ICAR-IIMR gives drill rows 22.5–30 cm apart, thinning to 7.5–10 cm between plants.
    applicability:
      conditions: Indian direct-sown finger millet grain route; local cultivar and season required, not
        an African depth-conflict resolution.
    evidence:
    - source_id: iimr-gap-2025
      relation: supports
      locator: Printed p. 62, Seed rate and sowing / planting
    quantity:
      property: row_spacing
      unit: cm
      min: 22.5
      max: 30
      basis: Drill rows; final in-row spacing is separately 7.5–10 cm.
  - id: india-rate
    kind: recommendation
    statement: Use 10 kg/ha for drill sowing.
    applicability:
      conditions: Indian direct-sown finger millet grain route; local cultivar and season required, not
        an African depth-conflict resolution.
    evidence:
    - source_id: iimr-gap-2025
      relation: supports
      locator: Printed p. 62, Seed rate and sowing / planting
    quantity:
      property: drill_seed_rate
      unit: kg/ha
      value: 10
      basis: Mass of seed per field area; not nursery seed rate.
  - id: india-depth
    kind: recommendation
    statement: The ICAR-IIMR leaflet specifies seed placement 2–3 cm deep.
    applicability:
      conditions: Indian direct-sown finger millet grain route; local cultivar and season required, not
        an African depth-conflict resolution.
    evidence:
    - source_id: iimr-finger-folder
      relation: supports
      locator: PDF page 2, Spacing paragraph
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 3
      basis: Seed placement below soil surface; not transplant setting depth.
  relations:
  - predicate: applies_to
    target: /crops/finger-millet.md
---

# Plant finger millet in rows

Before sowing: obtain identified grain seed, a local season decision, soil/fertilizer advice and access to harvest drying and threshing. Prepare and mark the plot; the guide calls for ploughing and harrowing before rains.[^nasarri-finger] Using hand tools on a small plot is an editorial scale adaptation, not a validated tillage equivalence.

<a id="season"></a>
NaSARRI recommends sowing at the start of rains.[^nasarri-finger]

<a id="rows"></a>
Use 30 cm furrow spacing and cover sown seed with loose soil.[^nasarri-finger]

<a id="fertilizer"></a>
The guide specifies 50 kg/acre of 20:20:0 compound fertilizer along the furrows.[^nasarri-finger]

<a id="seed-rate-heading"></a>
Its Seed rate section gives 5–10 kg/ha.[^nasarri-finger]

<a id="seed-rate-paragraph"></a>
Its sowing paragraph instead gives 1 kg/acre.[^nasarri-finger]

## Indian direct-drill branch

Use labeled Eleusine coracana grain seed, a locally selected season and cultivar, prepared fine seedbed, and a soil-based nutrient plan. This branch combines the 2025 manual's drill layout/rate with the separate extension leaflet's seed depth. That combination is editorial, not a reported trial, and does not settle the Zimbabwe covering conflict.

<a id="india-layout"></a>
ICAR-IIMR gives drill rows 22.5–30 cm apart, thinning to 7.5–10 cm between plants.[^iimr-gap-2025]

<a id="india-rate"></a>
Use 10 kg/ha for drill sowing.[^iimr-gap-2025]

<a id="india-depth"></a>
The ICAR-IIMR leaflet specifies seed placement 2–3 cm deep.[^iimr-finger-folder]

Editorial small-plot implementation: measure the planted area and seed mass, mark rows, set and check the drill's placement, cover, and record sowing conditions. Hand placement at this scale is an untested adaptation; retain the specified seed mass and row layout rather than substituting a handful measure. Inspect emergence at several row positions, record actual seed depth and moisture where it fails, and thin the established stand to this branch's final spacing. The manual does not specify a thinning date here; use actual stand development and local advice instead of borrowing the Zimbabwe calendar. Follow the [Indian care branch](care-for-finger-millet.md#india-weed). Nursery and transplant operations are outside this direct-sown task.

## Zimbabwe row-method evidence

This is a separate, conditional branch for identified Eleusine coracana grain stock. Confirm local cultivar, season, nutrient plan and the depth decision below before sowing. The source's basin method expressly excludes finger millet; do not inherit pearl-millet basin geometry.

<a id="zimbabwe-layout"></a>
LFSP specifies 45 cm rows with seeds initially 5–10 cm apart.[^lfsp-small-grains]

<a id="zimbabwe-cover"></a>
LFSP specifies 2–3 cm of clod-free soil over the seed.[^lfsp-small-grains]

<a id="zimbabwe-surface"></a>
AGRITEX describes finger millet as usually surface-sown.[^agritex-2008]

The covering instructions conflict and neither inspected passage explains which cultivar, soil or method difference resolves them. Obtain current seed-lot or local extension directions; do not average a surface placement with a burial depth. The existence of numerical guidance does not close this decision.

Once that input is resolved, the editorial sequence is to mark the selected rows, place seed, apply the confirmed covering method, and record lot, date and actual depth. Inspect emergence, crusting and moisture; compare failed positions with emerged ones before resowing. Use [LFSP's own thinning branch](care-for-finger-millet.md#zimbabwe-thin) rather than the Uganda spacing. This remains a partial regional establishment route; it does not resolve the Ugandan seed-rate conflict or supply a calibrated irrigation schedule.

<a id="seed-rate-conflict"></a>
## Resolve the seed-lot decision

The two rates above are not unit equivalents: converting the per-acre statement gives approximately 2.47 kg/ha (editorial unit conversion). Do not average them. Obtain the actual cultivar/lot's row-sowing recommendation from the seed provider or local extension service before measuring the batch. The guide gives no numerical sowing depth. Its loose-soil cover is the supported action; a requested precise depth remains a local instruction to obtain, not a value borrowed from pearl millet or nursery transplant depth.

The fertilizer rate is a source-specific product direction, not a prescription for every soil. Confirm the local product analysis, plot area and appropriateness before measuring it. The guide's handful/step estimates are not adopted as calibrated measures. Its manure alternative lacks a quantity; this page therefore does not silently replace the compound fertilizer with a manure dose. Chemical seed-dressing instructions are not reproduced.

Sow the agreed seed quantity along marked rows, cover, label cultivar/lot/date and inspect emergence distribution. Suggested investigation for patchy emergence: compare sowing depth, exposed seed, crusting and wet/dry patches; record the observations before deciding to resow. Irrigation volumes and rescue sowing dates require local evidence. Final spacing is established during the [care procedure](care-for-finger-millet.md). [Crop](../crops/finger-millet.md).


[^nasarri-finger]: [Wanyera et al. — NaSARRI Finger Millet Production Guide (Zenodo record dated 2021)](https://zenodo.org/records/13889222).

[^lfsp-small-grains]: [LFSP Zimbabwe — Production Guide for Small Grains](https://lfspzwcom.wordpress.com/wp-content/uploads/2017/05/training-manual-small-grains-with-page-numbers.pdf), printed pp. 9, 12–13.
[^agritex-2008]: [AGRITEX — Farm Management Handbook, Section C Crop Production (April 2008)](https://news.pindula.co.zw/wp-content/uploads/2023/02/Zimbabwe-Farm-Management-Handbook-Agritex.pdf), compiled by S. Chikobvu, edited by F. Gamu and S. Mangena.

[^iimr-gap-2025]: [Gangaiah B and C Tara Satyavathi (December 2025) — Good Agricultural Practices Manual for Sustainable Millets Production in India](https://www.millets.res.in/pub/2026/GAP-English.pdf), ICAR-IIMR, printed p. 62.
[^iimr-finger-folder]: [ICAR-IIMR — Finger Millet, Extension Folder 6](https://millets.res.in/technologies/brochures/Finger_Millet_Brochure.pdf), compiled by Ganapathy KN, Sangappa, Swarna Ronanki and Vilas A. Tonapi; date unspecified.
