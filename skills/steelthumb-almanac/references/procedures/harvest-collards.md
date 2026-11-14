---
type: Procedure
title: Harvest collard leaves repeatedly
description: Leaf readiness and physical picking for an ongoing soil-bed harvest.
status: draft
sources:
- id: clemson-collard
  title: Clemson Extension — Collards, HGIC 1307, updated 23 January 2023
  resource: https://hgic.clemson.edu/factsheet/collards/
- id: nc-collard-identity
  title: NC State Extension Gardener Plant Toolbox — Brassica oleracea Collards Group
  resource: https://plants.ces.ncsu.edu/plants/brassica-oleracea-collards-group/common-name/collard/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: timing
    kind: descriptive
    statement: Clemson estimates harvest 60–80 days after direct sowing, depending on cultivar.
    applicability:
      conditions: Clemson South Carolina outdoor soil-bed collards guidance; direct sowing for fall leaf
        harvest.
    evidence:
    - source_id: clemson-collard
      relation: supports
      locator: Harvesting & Storage
    quantity:
      property: time_to_harvest
      unit: day
      min: 60
      max: 80
      basis: From direct sowing; not transplant age.
  - id: readiness
    kind: recommendation
    statement: Pick leaves before full size for better texture.
    applicability:
      conditions: NC State outdoor collard growing guidance; soil beds, not a container or hydroponic
        recipe.
    evidence:
    - source_id: nc-collard-identity
      relation: supports
      locator: Description
  - id: pick
    kind: recommendation
    statement: Break off a few lower leaves per plant, moving upward over successive harvests and allowing
      recovery.
    applicability:
      conditions: Clemson South Carolina outdoor soil-bed collards guidance; direct sowing for fall leaf
        harvest.
    evidence:
    - source_id: clemson-collard
      relation: supports
      locator: Harvesting & Storage
  relations:
  - predicate: applies_to
    target: /crops/collard.md
---

# Harvest collard leaves repeatedly

Start with an established, correctly labeled [collard crop](../crops/collard.md). Choose repeated leaf picking rather than a whole-plant cut for this procedure.

<a id="timing"></a>
Clemson estimates harvest 60–80 days after direct sowing, depending on cultivar.[^clemson-collard]

<a id="readiness"></a>
Pick leaves before full size for better texture.[^nc-collard-identity]

<a id="pick"></a>
Break off a few lower leaves per plant, moving upward over successive harvests and allowing recovery.[^clemson-collard]

Editorial follow-up: record leaves taken, remaining growth, texture and the plant's subsequent recovery before another picking. The sources establish no universal number of leaves per picking or interval between cuts. Use condition and growth rather than the calendar estimate alone. Continue [care checks](care-for-collards.md).

Market washing/cooling, storage duration and preservation are separate unfinished tasks; no shelf-life guarantee is supplied. [Source notes](../sources/collard-research.md).


[^clemson-collard]: [Clemson Extension — Collards, HGIC 1307, updated 23 January 2023](https://hgic.clemson.edu/factsheet/collards/).
[^nc-collard-identity]: [NC State Extension Gardener Plant Toolbox — Brassica oleracea Collards Group](https://plants.ces.ncsu.edu/plants/brassica-oleracea-collards-group/common-name/collard/).
