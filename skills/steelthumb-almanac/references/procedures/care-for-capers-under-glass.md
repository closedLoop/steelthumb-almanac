---
type: Procedure
title: Care for capers under glass
description: RHS protected-care branch for an established potted common caper.
status: draft
sources:
- id: rhs-caper
  title: RHS — Capparis spinosa
  resource: https://www.rhs.org.uk/plants/92942/capparis-spinosa/details
- id: rhs-mealybug
  title: RHS Advice Team — Mealybug
  resource: https://www.rhs.org.uk/biodiversity/mealybug
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Grow common caper in full sun with good drainage.
    applicability:
      conditions: RHS common-caper guidance.
    evidence:
    - source_id: rhs-caper
      relation: supports
      locator: Growing Conditions; Position
  - id: medium
    kind: recommendation
    statement: Under glass, use peat-free loam-based compost with extra grit.
    applicability:
      conditions: UK protected growing; no mature container volume supplied.
    evidence:
    - source_id: rhs-caper
      relation: supports
      locator: Cultivation
  - id: water
    kind: recommendation
    statement: Water moderately in the growing season and sparingly in winter.
    applicability:
      conditions: UK under-glass seasonal care; inspect actual medium moisture.
    evidence:
    - source_id: rhs-caper
      relation: supports
      locator: Cultivation
  - id: feed
    kind: recommendation
    statement: Apply high-potash fertilizer monthly during the growing season.
    applicability:
      conditions: RHS under-glass guidance; product dilution and quantity require its label.
    evidence:
    - source_id: rhs-caper
      relation: supports
      locator: Cultivation
    quantity:
      property: feeding_frequency
      unit: application/month
      value: 1
      basis: Growing season under glass, not year-round or a fertilizer dose.
  - id: inspect-pest
    kind: descriptive
    statement: Inspect white waxy patches in sheltered leaf joints for insects or eggs; honeydew and sooty
      growth can accompany mealybugs.
    applicability:
      conditions: General protected-plant diagnostic guidance, applied to caper.
    evidence:
    - source_id: rhs-mealybug
      relation: supports
      locator: Symptoms; What are glasshouse mealybugs?
  - id: hygiene
    kind: recommendation
    statement: Inspect incoming greenhouse plants and remove dead leaves and prunings that may harbor
      mealybugs.
    applicability:
      conditions: General greenhouse hygiene; not a guarantee of pest exclusion.
    evidence:
    - source_id: rhs-mealybug
      relation: supports
      locator: Management
  relations:
  - predicate: applies_to
    target: /crops/capers.md
---

# Care for capers under glass

Begin with identified established potted stock, drainage outlets, room for its spreading growth, suitable light and winter protection. Obtain a mature container recommendation from the nursery; these sources do not establish one. This care task does not claim a complete container-establishment or controlled-environment production design.

<a id="site"></a>
Grow common caper in full sun with good drainage.[^rhs-caper]

<a id="medium"></a>
Under glass, use peat-free loam-based compost with extra grit.[^rhs-caper]

<a id="water"></a>
Water moderately in the growing season and sparingly in winter.[^rhs-caper]

<a id="feed"></a>
Apply high-potash fertilizer monthly during the growing season.[^rhs-caper]

<a id="inspect-pest"></a>
Inspect white waxy patches in sheltered leaf joints for insects or eggs; honeydew and sooty growth can accompany mealybugs.[^rhs-mealybug]

<a id="hygiene"></a>
Inspect incoming greenhouse plants and remove dead leaves and prunings that may harbor mealybugs.[^rhs-mealybug]

Editorial care: inspect the root zone before watering, allow drainage and record seasonal changes in moisture use. Select a fertilizer labeled for the intended use and follow its dilution rather than guessing a concentration from the word monthly. Monitor actual protected-space conditions; a hardiness category is not a flowering or yield temperature setpoint.

For weak growth, separate poor light, dry medium, saturation and visible pests in the observation record. If wax and sticky leaves occur, inspect sheltered joints rather than assuming the black surface growth is the primary problem. Isolate suspect new material while seeking identification. Remove infested debris and compare pest presence and new growth at subsequent checks. Biological-control choice requires species identification, supplier conditions and compatibility with other treatments; no generic pesticide dose is supplied.

[Harvest buds](harvest-caper-buds.md) once the plant produces them. Bud-production reliability, pot renewal, pruning, exact root volume and winter environmental targets remain open. [Crop](../crops/capers.md) · [Sources](../sources/capers-research.md).


[^rhs-caper]: [RHS — Capparis spinosa](https://www.rhs.org.uk/plants/92942/capparis-spinosa/details).
[^rhs-mealybug]: [RHS Advice Team — Mealybug](https://www.rhs.org.uk/biodiversity/mealybug).
