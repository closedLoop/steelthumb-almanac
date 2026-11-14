---
type: Procedure
title: Care for growing melons
description: Moisture, feeding, support and scoped fruit-set investigation.
status: draft
sources:
- id: rhs-melon
  title: RHS Advice Team — How to Grow Melons
  resource: https://www.rhs.org.uk/fruit/melons/grow-your-own
- id: umd-melon
  title: University of Maryland Extension — Growing Melons in a Home Garden, February 20, 2023
  resource: https://extension.umd.edu/resource/growing-melons-home-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Keep soil or compost evenly moist without saturation, watering the growing medium rather
      than leaves.
    applicability:
      conditions: RHS ground/container care; no universal volume.
    evidence:
    - source_id: rhs-melon
      relation: supports
      locator: Watering
  - id: feed
    kind: recommendation
    statement: Feed container melons every 10–14 days, changing from general liquid feed to high-potassium
      feed when fruits reach walnut size.
    applicability:
      conditions: RHS early/mid-summer container route; follow product dilution.
    evidence:
    - source_id: rhs-melon
      relation: supports
      locator: Mulching and feeding
    quantity:
      property: feeding_interval
      unit: day
      min: 10
      max: 14
      basis: RHS container/growing-bag guidance, conditional on stage.
  - id: support
    kind: recommendation
    statement: Support trellised small melons with slings made from material that dries quickly.
    applicability:
      conditions: Maryland small-fruited trellis branch; load design remains local.
    evidence:
    - source_id: umd-melon
      relation: supports
      locator: Growing and caring
  - id: flowers
    kind: descriptive
    statement: Many melon plants have male and perfect flowers, with pollination needed for fruit set.
    applicability:
      conditions: Perfect flowers contain both male and female organs; not every cultivar has identical
        flower expression.
    evidence:
    - source_id: umd-melon
      relation: supports
      locator: Growing and caring
  relations:
  - predicate: applies_to
    target: /crops/melon.md
---

# Care for growing melons

Use the [melon](../crops/melon.md) [establishment](establish-melon-uk-containers.md) route and keep cultivar and planting records. Container feeding below is UK guidance; the sling and flower descriptions are separately scoped Maryland evidence.

<a id="water"></a>
Keep soil or compost evenly moist without saturation, watering the growing medium rather than leaves.[^rhs-melon]

<a id="feed"></a>
Feed container melons every 10–14 days, changing from general liquid feed to high-potassium feed when fruits reach walnut size.[^rhs-melon]

<a id="support"></a>
Support trellised small melons with slings made from material that dries quickly.[^umd-melon]

<a id="flowers"></a>
Many melon plants have male and perfect flowers, with pollination needed for fruit set.[^umd-melon]

Editorial care loop: inspect moisture/drainage before watering, apply the chosen product at its labeled dilution, and check vine and fruit supports as loads change. Adjust decisions with observed weather and plant stage. Prepared ground does not automatically need the container feeding schedule. Ventilate protected growing space during hot weather; a full environmental-control recipe remains unresearched.

<a id="investigate"></a>
## Investigate flowers without fruit

Maryland reports poor set in rainy weather when bees are inactive.[^umd-melon] Check flower type and pollen access, particularly under covers, before treating poor set as a fertilizer shortage. RHS simplifies flower types to male/female while Maryland describes perfect flowers; use the actual cultivar's flowers and instructions. This collection does not adopt a universal hand-pollination recipe from that simplification.

Distinguish dry medium from saturation when plants wilt. Examine roots, leaves and feeding history before adding water or nutrients blindly. These are preliminary editorial checks, not a complete disease diagnosis. Pruning and crop-load methods require a coherent cultivar/system branch and remain open. [Harvest](harvest-melon-by-type.md) · [Sources](../sources/melon-research.md).


[^rhs-melon]: [RHS Advice Team — How to Grow Melons](https://www.rhs.org.uk/fruit/melons/grow-your-own).
[^umd-melon]: [University of Maryland Extension — Growing Melons in a Home Garden, February 20, 2023](https://extension.umd.edu/resource/growing-melons-home-garden).
