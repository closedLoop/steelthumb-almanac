---
type: Procedure
title: Care for leaf parsley
description: Moisture, conditional fertility and flowering-stage checks.
status: draft
sources:
- id: rhs-parsley
  title: RHS Advice Team — How to Grow Parsley
  resource: https://www.rhs.org.uk/herbs/parsley/grow-your-own
- id: johnny-parsley
  title: Johnny’s Selected Seeds — Parsley Key Growing Information
  resource: https://www.johnnyseeds.com/growers-library/herbs/parsley/parsley-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site-water
    kind: recommendation
    statement: RHS grows parsley in sun or partial shade, maintaining moist but not waterlogged soil or
      compost and checking containers regularly.
    applicability:
      conditions: RHS soil and pot guidance; irrigation volume varies with conditions.
    evidence:
    - source_id: rhs-parsley
      relation: supports
      locator: Planting; Watering
  - id: feed
    kind: recommendation
    statement: RHS normally omits ground feeding; container plants needing a boost may receive a balanced
      liquid feed during growth.
    applicability:
      conditions: RHS ground versus container distinction; product dose is not specified.
    evidence:
    - source_id: rhs-parsley
      relation: supports
      locator: Feeding
  - id: supplier-feed
    kind: recommendation
    statement: Johnny’s advises compost or balanced fertilizer side-dressing once or twice during growth
      if needed.
    applicability:
      conditions: Supplier soil-grown parsley; conditional frequency, not a universal nutrient requirement.
    evidence:
    - source_id: johnny-parsley
      relation: supports
      locator: SOIL REQUIREMENTS
    quantity:
      property: conditional_side_dressings
      unit: application
      min: 1
      max: 2
      basis: During the growing period if needed; no product mass specified.
  - id: second-year
    kind: descriptive
    statement: RHS describes second-year parsley shifting from leaf cropping to flowering and seed production.
    applicability:
      conditions: Biennial life-cycle guidance; not every case of yellowing or weak growth.
    evidence:
    - source_id: rhs-parsley
      relation: supports
      locator: Harvesting — second-year paragraph
  relations:
  - predicate: applies_to
    target: /crops/parsley.md
---

# Care for leaf parsley

## Maintain established plants

Start with [established seed-grown or nursery plants](sow-parsley.md). Record the soil or compost used, recent rain/watering and any fertilizer already applied. For pots, have the compost’s feeding guidance and any chosen product label.

<a id="site-water"></a>
RHS grows parsley in sun or partial shade, maintaining moist but not waterlogged soil or compost and checking containers regularly.[^rhs-parsley]

<a id="feed"></a>
RHS normally omits ground feeding; container plants needing a boost may receive a balanced liquid feed during growth.[^rhs-parsley]

<a id="supplier-feed"></a>
Johnny’s advises compost or balanced fertilizer side-dressing once or twice during growth if needed.[^johnny-parsley]

<a id="second-year"></a>
RHS describes second-year parsley shifting from leaf cropping to flowering and seed production.[^rhs-parsley]

The two feeding accounts are source-specific, conditional guidance; they do not justify automatic fertilizer addition. Resolve nutrient need from growing-medium information or soil results and local crop advice. Apply a selected product only at its relevant labeled rate; no unspecified concentrate dilution is invented here.

## Investigate and follow up

When usable leaves decline, first check for an elongating flowering stem and the plant’s age. If a second-year flowering transition fits, plan a replacement sowing using the [establishment route](sow-parsley.md) rather than expect extra feed to restore a first-year crop. Keep any seed-saving plant separate in the garden record; seed production is not covered by this leaf procedure.

Without a flowering stem, inspect moisture, drainage, root crowding and visible feeding damage before assigning a cause. Correct observed drying or saturation using the moisture branch, then track new leaves. Persistent yellowing, leaf mines or distortion needs local diagnosis; this page does not identify a pest from symptoms alone.

Follow [outer-stalk harvest](harvest-parsley.md). Indoor winter production and greenhouse continuation need light, temperature and watering settings beyond these outdoor directions. [Crop](../crops/parsley.md).


[^rhs-parsley]: [RHS Advice Team — How to Grow Parsley](https://www.rhs.org.uk/herbs/parsley/grow-your-own).
[^johnny-parsley]: [Johnny’s Selected Seeds — Parsley Key Growing Information](https://www.johnnyseeds.com/growers-library/herbs/parsley/parsley-key-growing-information.html).
