---
type: Procedure
title: Direct-sow collards
description: Establish a fall collard soil-bed crop while preserving distinct regional depth recommendations.
status: draft
sources:
- id: nc-collard-identity
  title: NC State Extension Gardener Plant Toolbox — Brassica oleracea Collards Group
  resource: https://plants.ces.ncsu.edu/plants/brassica-oleracea-collards-group/common-name/collard/
- id: nc-collard
  title: NC State Extension — Collard Greens, AG-808-02, 1 May 2026
  resource: https://content.ces.ncsu.edu/collard-greens
- id: clemson-collard
  title: Clemson Extension — Collards, HGIC 1307, updated 23 January 2023
  resource: https://hgic.clemson.edu/factsheet/collards/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: light
    kind: recommendation
    statement: Choose full sun.
    applicability:
      conditions: NC State outdoor collard growing guidance; soil beds, not a container or hydroponic
        recipe.
    evidence:
    - source_id: nc-collard-identity
      relation: supports
      locator: Description
  - id: soil
    kind: recommendation
    statement: Use well-drained soil rich in organic matter; base amendments on a soil test.
    applicability:
      conditions: NC State outdoor collard growing guidance; soil beds, not a container or hydroponic
        recipe.
    evidence:
    - source_id: nc-collard
      relation: supports
      locator: Soil Requirements
  - id: season
    kind: recommendation
    statement: Clemson recommends late-summer direct sowing for fall harvest.
    applicability:
      conditions: Clemson South Carolina outdoor soil-bed collards guidance; direct sowing for fall leaf
        harvest.
    evidence:
    - source_id: clemson-collard
      relation: supports
      locator: Planting — direct seeding paragraph
  - id: depth
    kind: recommendation
    statement: Sow in moist soil ¼–½ inch deep.
    applicability:
      conditions: Clemson South Carolina outdoor soil-bed collards guidance; direct sowing for fall leaf
        harvest.
    evidence:
    - source_id: clemson-collard
      relation: supports
      locator: Planting — direct seeding paragraph
    quantity:
      property: sowing_depth
      unit: inch
      min: 0.25
      max: 0.5
      basis: Depth covering direct-sown seed.
  - id: spacing
    kind: recommendation
    statement: Space plants 6–18 inches apart in rows 18–36 inches apart.
    applicability:
      conditions: Clemson South Carolina outdoor soil-bed collards guidance; direct sowing for fall leaf
        harvest.
    evidence:
    - source_id: clemson-collard
      relation: supports
      locator: Planting — spacing paragraph
    quantity:
      property: within_row_spacing
      unit: inch
      min: 6
      max: 18
      basis: Final plants; between-row spacing 18–36 inches.
  - id: thin
    kind: recommendation
    statement: Thin at the three-leaf stage.
    applicability:
      conditions: Clemson South Carolina outdoor soil-bed collards guidance; direct sowing for fall leaf
        harvest.
    evidence:
    - source_id: clemson-collard
      relation: supports
      locator: Planting — direct seeding paragraph
    quantity:
      property: thinning_leaf_stage
      unit: leaf
      value: 3
      basis: Source says three-leaf stage without specifying cotyledon counting.
  - id: nc-depth
    kind: recommendation
    statement: NC State instead recommends sowing ½–¾ inch deep, never deeper than 1 inch.
    applicability:
      conditions: NC State outdoor collard growing guidance; soil beds, not a container or hydroponic
        recipe.
    evidence:
    - source_id: nc-collard
      relation: supports
      locator: How to Plant
    quantity:
      property: sowing_depth
      unit: inch
      min: 0.5
      max: 0.75
      basis: NC recommendation; separate maximum 1 inch.
  relations:
  - predicate: applies_to
    target: /crops/collard.md
---

# Direct-sow collards

## Choose the route

Have labeled collard seed, a locally selected planting window, prepared soil, water and a way to measure depth/spacing. This initial route uses Clemson's late-summer direct sowing, supplemented by NC site guidance as an editorial synthesis. Choose final spacing within the source range using the named cultivar and intended leaf size; no optimum density is established here. Spring transplant production needs separate nursery and planting instructions.

## Site and sowing

<a id="light"></a>
Choose full sun.[^nc-collard-identity]

<a id="soil"></a>
Use well-drained soil rich in organic matter; base amendments on a soil test.[^nc-collard]

<a id="season"></a>
Clemson recommends late-summer direct sowing for fall harvest.[^clemson-collard]

<a id="depth"></a>
Sow in moist soil ¼–½ inch deep.[^clemson-collard]

<a id="spacing"></a>
Space plants 6–18 inches apart in rows 18–36 inches apart.[^clemson-collard]

<a id="thin"></a>
Thin at the three-leaf stage.[^clemson-collard]

Keep the seedbed moist while plants establish, using the [care procedure](care-for-collards.md). Editorial follow-up: record seed lot, sowing depth, date, emergence and thinning. For poor emergence, check actual depth and moisture against the selected route before resowing. Exact emergence time remains a packet/site input.

## Regional depth difference

<a id="nc-depth"></a>
NC State instead recommends sowing ½–¾ inch deep, never deeper than 1 inch.[^nc-collard]

This differs from Clemson's shallower range and its warning about deeper planting. The inspected sources do not explain the disagreement. Use the selected regional route or obtain local soil/seed guidance; do not merge the endpoints into a new range. This page selects Clemson's depth for its South Carolina route.

Continue with [care](care-for-collards.md) and [harvest](harvest-collards.md). [Crop hub](../crops/collard.md) · [Sources](../sources/collard-research.md).


[^nc-collard-identity]: [NC State Extension Gardener Plant Toolbox — Brassica oleracea Collards Group](https://plants.ces.ncsu.edu/plants/brassica-oleracea-collards-group/common-name/collard/).
[^nc-collard]: [NC State Extension — Collard Greens, AG-808-02, 1 May 2026](https://content.ces.ncsu.edu/collard-greens).
[^clemson-collard]: [Clemson Extension — Collards, HGIC 1307, updated 23 January 2023](https://hgic.clemson.edu/factsheet/collards/).
