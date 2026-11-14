---
type: Procedure
title: Care for collards and investigate wilting
description: Moisture, fertility and flowering checks for soil-grown collards.
status: draft
sources:
- id: clemson-collard
  title: Clemson Extension — Collards, HGIC 1307, updated 23 January 2023
  resource: https://hgic.clemson.edu/factsheet/collards/
- id: nc-collard
  title: NC State Extension — Collard Greens, AG-808-02, 1 May 2026
  resource: https://content.ces.ncsu.edu/collard-greens
- id: nc-collard-identity
  title: NC State Extension Gardener Plant Toolbox — Brassica oleracea Collards Group
  resource: https://plants.ces.ncsu.edu/plants/brassica-oleracea-collards-group/common-name/collard/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Maintain even moisture; water enough to wet soil at least 6 inches deep, preferably early
      in the day.
    applicability:
      conditions: Clemson South Carolina outdoor soil-bed collards guidance; direct sowing for fall leaf
        harvest.
    evidence:
    - source_id: clemson-collard
      relation: supports
      locator: Watering
    quantity:
      property: minimum_wetted_soil_depth
      unit: inch
      value: 6
      basis: Soil wetting depth, not an irrigation-water layer.
  - id: wilt
    kind: descriptive
    statement: Insufficient soil moisture can produce limp, wilted collard leaves.
    applicability:
      conditions: Clemson South Carolina outdoor soil-bed collards guidance; direct sowing for fall leaf
        harvest.
    evidence:
    - source_id: clemson-collard
      relation: supports
      locator: Watering
  - id: feed
    kind: recommendation
    statement: Use soil-test recommendations to determine fertilizer types and amounts.
    applicability:
      conditions: NC State outdoor collard growing guidance; soil beds, not a container or hydroponic
        recipe.
    evidence:
    - source_id: nc-collard
      relation: supports
      locator: Soil Requirements
  - id: bolting
    kind: recommendation
    statement: For a longer picking season, select a slow-bolting cultivar; flavor declines when flowers
      develop.
    applicability:
      conditions: NC State outdoor collard growing guidance; soil beds, not a container or hydroponic
        recipe.
    evidence:
    - source_id: nc-collard-identity
      relation: supports
      locator: Description
  relations:
  - predicate: applies_to
    target: /crops/collard.md
---

# Care for collards and investigate wilting

Use this with the [direct-sown route](sow-collards.md); retain cultivar, soil-test and planting records. Have access to irrigation and the actual fertilizer label and test recommendations.

<a id="water"></a>
Maintain even moisture; water enough to wet soil at least 6 inches deep, preferably early in the day.[^clemson-collard]

<a id="wilt"></a>
Insufficient soil moisture can produce limp, wilted collard leaves.[^clemson-collard]

<a id="feed"></a>
Use soil-test recommendations to determine fertilizer types and amounts.[^nc-collard]

<a id="bolting"></a>
For a longer picking season, select a slow-bolting cultivar; flavor declines when flowers develop.[^nc-collard-identity]

## Distinguish the problem and follow up

Editorial check: for wilt, examine moisture below the surface rather than assuming every limp leaf needs water. If soil is dry, apply the supported watering route and record subsequent leaf condition. If already wet, or if damage persists after moisture correction, inspect roots, stems and leaf lesions and request local diagnosis before changing fertilizer or applying a treatment. Wilt alone does not identify drought, a pathogen or an insect.

Record flower development separately from unexplained leaf collapse. Cultivar selection is a next-crop decision; this reference does not promise reversal of established bolting. Soil-test guidance still requires the actual product label, not an invented universal dose. Detailed pest differentials and crop-specific exclusion methods need further research.

[Harvest](harvest-collards.md) · [Crop hub](../crops/collard.md) · [Sources](../sources/collard-research.md).


[^clemson-collard]: [Clemson Extension — Collards, HGIC 1307, updated 23 January 2023](https://hgic.clemson.edu/factsheet/collards/).
[^nc-collard]: [NC State Extension — Collard Greens, AG-808-02, 1 May 2026](https://content.ces.ncsu.edu/collard-greens).
[^nc-collard-identity]: [NC State Extension Gardener Plant Toolbox — Brassica oleracea Collards Group](https://plants.ces.ncsu.edu/plants/brassica-oleracea-collards-group/common-name/collard/).
