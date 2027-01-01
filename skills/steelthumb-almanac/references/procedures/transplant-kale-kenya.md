---
type: Procedure
title: Transplant kale using Kenyan field guidance
description: Local handling and nursery-depth placement combined with a separately sourced field layout.
status: draft
sources:
- id: shep-kale-2019
  title: MOALF, AFA/HCD and JICA — SHEP PLUS Kale Production, revised 2019, version 6
  resource: https://www.jica.go.jp/activities/issues/agricul/shep/materials/__icsFiles/afieldfile/2025/07/09/KAMISHIBAI-Kenya_9.pdf
- id: greenlife-kale
  title: Greenlife Crop Protection Africa — Kale Production; HTML publication metadata 1 November 2026
  resource: https://www.greenlife.co.ke/kale-production/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: readiness
    kind: recommendation
    statement: Use healthy, strong seedlings; Greenlife describes transplant readiness at three to four
      leaves, with timing dependent on local conditions.
    applicability:
      conditions: Identified Brassica oleracea leafy kale in a prepared Kenyan outdoor bed; combined-source
        handling task, not a tested cultivar package.
    evidence:
    - source_id: greenlife-kale
      relation: supports
      locator: Transplanting and Tips
  - id: time
    kind: recommendation
    statement: Transplant early in the morning or late in the evening.
    applicability:
      conditions: Identified Brassica oleracea leafy kale in a prepared Kenyan outdoor bed; combined-source
        handling task, not a tested cultivar package.
    evidence:
    - source_id: shep-kale-2019
      relation: supports
      locator: Kale 3.3.1, slide 12/26, PDF p. 394
  - id: layout
    kind: recommendation
    statement: Use 60 cm between rows and 40–60 cm between plants, according to variety.
    applicability:
      conditions: Identified Brassica oleracea leafy kale in a prepared Kenyan outdoor bed; combined-source
        handling task, not a tested cultivar package.
    evidence:
    - source_id: shep-kale-2019
      relation: supports
      locator: Kale 3.3.2, slide 12/26, PDF p. 394
  - id: wet
    kind: recommendation
    statement: Irrigate the nursery before lifting seedlings and wet the prepared beds before planting.
    applicability:
      conditions: Identified Brassica oleracea leafy kale in a prepared Kenyan outdoor bed; combined-source
        handling task, not a tested cultivar package.
    evidence:
    - source_id: greenlife-kale
      relation: supports
      locator: Nursery ending and Transplanting — Procedure
  - id: depth
    kind: recommendation
    statement: Plant seedlings at the depth at which they grew in the nursery.
    applicability:
      conditions: Identified Brassica oleracea leafy kale in a prepared Kenyan outdoor bed; combined-source
        handling task, not a tested cultivar package.
    evidence:
    - source_id: greenlife-kale
      relation: supports
      locator: Transplanting — Procedure
  relations:
  - predicate: applies_to
    target: /crops/kale.md
---

# Transplant kale using Kenyan field guidance

Use identified [Brassica oleracea kale](../crops/kale.md) seedlings, including a recorded cultivar and nursery history. This task starts after [nursery hardening](raise-kale-kenya-nursery.md#harden) and field preparation and ends with a labeled planted stand. Confirm soil preparation, local fertility, available irrigation and the variety’s selected spacing before starting. Resolve nutrient inputs with local advice; the [SHEP dose discrepancy](../sources/kale-kenya-research.md#can-basis-conflict) is not a usable feeding recipe.

## Select and place seedlings

<a id="readiness"></a>
Use healthy, strong seedlings; Greenlife describes transplant readiness at three to four leaves, with timing dependent on local conditions.[^greenlife-kale]

<a id="time"></a>
Transplant early in the morning or late in the evening.[^shep-kale-2019]

<a id="layout"></a>
Use 60 cm between rows and 40–60 cm between plants, according to variety.[^shep-kale-2019]

<a id="wet"></a>
Irrigate the nursery before lifting seedlings and wet the prepared beds before planting.[^greenlife-kale]

<a id="depth"></a>
Plant seedlings at the depth at which they grew in the nursery.[^greenlife-kale]

Mark the chosen row and plant positions, lift seedlings carefully, make each hole large enough to accommodate the roots at the supported depth, and return soil around them. Label the lot, date and spacing. This implementation sequence is editorial; no root-pruning, extra burial depth or starter solution is inferred.

The leaf count is reported as “leaves,” not explicitly “true leaves” in Greenlife. Confirm usable seedling stage with the local nursery; do not silently replace it with a true-leaf count. SHEP’s age-based advice is not added as a second mandatory test. This combines two guidance sources and is not a validated comparative trial.

## Check establishment

Use the agreed local aftercare plan and inspect placement, soil moisture and plant condition. If a seedling leans or wilts, check root seating and moisture before deciding that more water or fertilizer is needed. Record failures and seek local diagnosis for persistent collapse; do not infer a pathogen from wilting alone. These are editorial checks, not measured outcomes.

The sources do not establish one irrigation volume or interval for every soil. A complete nutrient/water program and pest-management plan remain local prerequisites. Later use the [Kenyan leaf-harvest task](harvest-kale-kenya.md) after confirming crop readiness. Containers, other species called kale and recirculating systems are outside this task.

[Source inspection](../sources/kale-kenya-research.md).

[^shep-kale-2019]: [MOALF, AFA/HCD and JICA — SHEP PLUS Kale Production, revised 2019, version 6](https://www.jica.go.jp/activities/issues/agricul/shep/materials/__icsFiles/afieldfile/2025/07/09/KAMISHIBAI-Kenya_9.pdf).

[^greenlife-kale]: [Greenlife Crop Protection Africa — Kale Production; HTML publication metadata 1 November 2026](https://www.greenlife.co.ke/kale-production/).
