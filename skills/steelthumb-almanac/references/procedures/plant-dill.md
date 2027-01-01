---
type: Procedure
title: Plant dill for a chosen harvest
description: Direct-sown soil and compact-container establishment; preserve regional and purpose-specific
  layouts.
status: draft
sources:
- id: rhs-dill
  title: How to Grow Dill — RHS Advice Team
  resource: https://www.rhs.org.uk/herbs/dill/grow-your-own
- id: runabergs-dill
  title: Dill — Runåbergs fröer, sowing, spacing and harvest guidance
  resource: https://www.runabergsfroer.se/?sc=78
- id: runabergs-mammuth
  title: Mammuth, ekofrö — Runåbergs fröer, article 2720
  resource: https://www.runabergsfroer.se/?p=715
- id: usu-dill
  title: How to Grow Dill in Your Garden — Adam Oakley and Dan Drost, Utah State University Extension,
    March 2020
  resource: https://extension.usu.edu/yardandgarden/research/dill-in-the-garden
- id: nelson-como-85279
  title: Nelson Garden — Dill Como, article 85279, Swedish product directions
  resource: https://www.nelsongarden.se/produkter/dill-p-l60630
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: For the UK outdoor route, direct-sow in warmed soil from mid-spring to mid-summer, in a
      sunny, sheltered, draining site.
    applicability:
      conditions: RHS UK home-garden dill guidance; outdoor soil or specified compost-filled container.
    evidence:
    - source_id: rhs-dill
      relation: supports
      locator: Sowing outdoors
  - id: uk-layout
    kind: recommendation
    statement: Water the drill base, sow 1 cm deep in rows 30 cm apart and cover; thin seedlings to about
      20 cm apart.
    applicability:
      conditions: RHS UK home-garden dill guidance; outdoor soil or specified compost-filled container.
    evidence:
    - source_id: rhs-dill
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: UK ground route; row and plant distances remain distinct in the statement.
  - id: container
    kind: recommendation
    statement: Choose compact dill for a pot at least 30 cm wide and deep; use peat-free multipurpose
      compost and cover seed by 1 cm.
    applicability:
      conditions: RHS UK home-garden dill guidance; outdoor soil or specified compost-filled container.
    evidence:
    - source_id: rhs-dill
      relation: supports
      locator: Sowing in containers
    quantity:
      property: minimum_container_depth
      unit: cm
      value: 30
      basis: Container width also at least 30 cm; no plants-per-pot optimum established.
  - id: swedish-season
    kind: recommendation
    statement: Runåbergs advises direct sowing when soil is workable; for krondill in southern Sweden
      it advises a somewhat later sowing.
    applicability:
      conditions: Runåbergs Swedish supplier directions; regional calendar requires local soil and season
        assessment.
    evidence:
    - source_id: runabergs-dill
      relation: supports
      locator: Sådd
  - id: mammuth-layout
    kind: recommendation
    statement: Mammuth directions give 1 cm depth, 3–10 cm plant spacing and rows 30–40 cm apart for leaves
      or 40–50 cm for krondill.
    applicability:
      conditions: Runåbergs Swedish supplier directions; regional calendar requires local soil and season
        assessment.
    evidence:
    - source_id: runabergs-mammuth
      relation: supports
      locator: Sådjup; Plantavstånd; Radavstånd
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: Named supplier route; plant and purpose-specific row ranges remain in statement.
  - id: emergence
    kind: recommendation
    statement: USU gives emergence at 7–21 days after sowing, dependent on soil temperature, and repeat
      sowing every 4–6 weeks for leaves.
    applicability:
      conditions: USU Utah home-garden dill guidance; no controlled-environment trial implied.
    evidence:
    - source_id: usu-dill
      relation: supports
      locator: Planting and Spacing
    quantity:
      property: emergence_interval
      unit: day
      min: 7
      max: 21
      basis: After sowing; no specified soil temperature or guaranteed germination.
  - id: nutrition
    kind: recommendation
    statement: For Utah soil, assess fertilizer needs with a soil test and follow its recommendations;
      dill does not need excessively rich soil.
    applicability:
      conditions: USU Utah home-garden dill guidance; no controlled-environment trial implied.
    evidence:
    - source_id: usu-dill
      relation: supports
      locator: Soils/Soil Preparation
  - id: como-season
    kind: recommendation
    statement: For Como, Nelson Garden lists April–August direct sowing, repeat leaf sowings a few weeks
      apart, and sowing by May for krondill.
    applicability:
      conditions: Nelson Garden Swedish Como article 85279; supplier instructions, not all-Sweden field
        validation, a Mammuth synonym or seed-tape depth.
    evidence:
    - source_id: nelson-como-85279
      relation: supports
      locator: Product description; direct-sowing calendar
  - id: como-depth
    kind: recommendation
    statement: The Como product lists a sowing depth of 0.5 cm.
    applicability:
      conditions: Nelson Garden Swedish Como article 85279; supplier instructions, not all-Sweden field
        validation, a Mammuth synonym or seed-tape depth.
    evidence:
    - source_id: nelson-como-85279
      relation: supports
      locator: Sådjup
    quantity:
      property: sowing_depth
      unit: cm
      value: 0.5
      basis: Article 85279 seed depth, not the separate generic seed-tape cover thickness.
  - id: como-layout
    kind: recommendation
    statement: The Como product lists 1 cm plant spacing and 30–50 cm between rows.
    applicability:
      conditions: Nelson Garden Swedish Como article 85279; supplier instructions, not all-Sweden field
        validation, a Mammuth synonym or seed-tape depth.
    evidence:
    - source_id: nelson-como-85279
      relation: supports
      locator: Plantavstånd; Radavstånd
    quantity:
      property: plant_spacing
      unit: cm
      value: 1
      basis: Product field does not separate leaf and head purposes; row distance is a distinct 30–50
        cm field.
  - id: como-rotation
    kind: recommendation
    statement: Nelson Garden advises changing the Como growing location each year.
    applicability:
      conditions: Nelson Garden Swedish Como article 85279; supplier instructions, not all-Sweden field
        validation, a Mammuth synonym or seed-tape depth.
    evidence:
    - source_id: nelson-como-85279
      relation: supports
      locator: Product description
  relations:
  - predicate: applies_to
    target: /crops/dill.md
---
# Plant dill for a chosen harvest


## Before sowing

Have labeled dill seed, a chosen leaf/head/seed purpose, a prepared bed or draining pot, suitable medium, water and a dated label. Record location and seed lot. The routes below are alternatives: do not combine Mammuth's dense layout with UK row distances and call it one tested recipe.

<a id="site"></a>
For the UK outdoor route, direct-sow in warmed soil from mid-spring to mid-summer, in a sunny, sheltered, draining site.[^rhs-dill]

<a id="uk-layout"></a>
Water the drill base, sow 1 cm deep in rows 30 cm apart and cover; thin seedlings to about 20 cm apart.[^rhs-dill]

<a id="container"></a>
Choose compact dill for a pot at least 30 cm wide and deep; use peat-free multipurpose compost and cover seed by 1 cm.[^rhs-dill]

<a id="swedish-season"></a>
Runåbergs advises direct sowing when soil is workable; for krondill in southern Sweden it advises a somewhat later sowing.[^runabergs-dill]

<a id="mammuth-layout"></a>
Mammuth directions give 1 cm depth, 3–10 cm plant spacing and rows 30–40 cm apart for leaves or 40–50 cm for krondill.[^runabergs-mammuth]

<a id="emergence"></a>
USU gives emergence at 7–21 days after sowing, dependent on soil temperature, and repeat sowing every 4–6 weeks for leaves.[^usu-dill]

<a id="nutrition"></a>
For Utah soil, assess fertilizer needs with a soil test and follow its recommendations; dill does not need excessively rich soil.[^usu-dill]

## Como supplier branch

Choose [Como article 85279](../cultivars/dill-como.md) and check its current packet before using this branch. Calendar months describe the Swedish supplier's planning window, not frost-free or workable-soil dates for every Swedish location.

<a id="como-season"></a>
For Como, Nelson Garden lists April–August direct sowing, repeat leaf sowings a few weeks apart, and sowing by May for krondill.[^nelson-como-85279]

<a id="como-depth"></a>
The Como product lists a sowing depth of 0.5 cm.[^nelson-como-85279]

<a id="como-layout"></a>
The Como product lists 1 cm plant spacing and 30–50 cm between rows.[^nelson-como-85279]

<a id="como-rotation"></a>
Nelson Garden advises changing the Como growing location each year.[^nelson-como-85279]

The page does not separate the listed plant distance into leaf and krondill stands or give a thinning stage. Retain it as the supplier field, but confirm a final head-production stand with the supplier before prescribing it for krondill. Do not substitute the Mammuth layout or infer a plants-per-pot count. The annual location-change instruction is not a proven disease-control interval or a guarantee against infection.

For leaves, use the selected depth and row layout with the establishment sequence below. Keep leaf succession and plants reserved for heads separately labeled. This branch does not import another product's seed-tape covering depth. [Evidence limits](../sources/dill-como-research.md).

## Establish and follow up

Editorial sequence: prepare a fine sowing surface as RHS describes, removing weeds first.[^rhs-dill] Mark the selected layout, sow and cover at that route's depth, label, then check moisture as described in [care](care-for-dill.md). For the compact pot, using the UK ground thinning distance is a disclosed layout adaptation; no optimized pot count or Mammuth pot trial was inspected. Keep drainage outlets functional and avoid leaving the medium saturated.

Record emergence rather than treating the Utah interval as a deadline for Swedish seed. If emergence fails, examine seed lot, sowing depth, surface drying, cold/wet soil and disturbance before resowing; these are investigation prompts, not a diagnosis. Retain the actual temperatures if measured. A named packet is the next evidence for germination at those conditions.

This task uses direct seed. Transplanting, autumn overwintering and an indoor production calendar need separate decisions; they are not implied by this route. Choose container feeding from the medium/product directions because the ground soil-test route is not a pot fertilizer recipe.

[Crop card](../crops/dill.md) · [Mammuth](../cultivars/dill-mammuth.md) · [Harvest](harvest-dill.md) · [Sources](../sources/dill-research.md).


[^rhs-dill]: [How to Grow Dill — RHS Advice Team](https://www.rhs.org.uk/herbs/dill/grow-your-own).
[^runabergs-dill]: [Dill — Runåbergs fröer, sowing, spacing and harvest guidance](https://www.runabergsfroer.se/?sc=78).
[^runabergs-mammuth]: [Mammuth, ekofrö — Runåbergs fröer, article 2720](https://www.runabergsfroer.se/?p=715).
[^usu-dill]: [How to Grow Dill in Your Garden — Adam Oakley and Dan Drost, Utah State University Extension, March 2020](https://extension.usu.edu/yardandgarden/research/dill-in-the-garden).

[^nelson-como-85279]: [Nelson Garden — Dill Como, article 85279, Swedish product directions](https://www.nelsongarden.se/produkter/dill-p-l60630).
