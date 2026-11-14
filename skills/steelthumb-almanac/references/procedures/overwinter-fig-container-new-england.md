---
type: Procedure
title: Overwinter a container fig using New England guidance
description: Dormant-pot moisture care and gradual spring return, with storage-temperature limits.
status: draft
sources:
- id: unh-container-fig
  title: UNH Extension Yard and Garden Infoline — Is it possible to grow an edible fig in a container?
    January 19, 2021
  resource: https://extension.unh.edu/blog/2021/01/it-possible-grow-edible-fig-container
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: move
    kind: recommendation
    statement: Move the container into protected storage when leaves begin turning, or before the first
      killing frost.
    applicability:
      conditions: UNH New Hampshire container-fig guidance; dormant winter storage of movable plants in
        a protected location.
    evidence:
    - source_id: unh-container-fig
      relation: supports
      locator: Move figs indoors during the cool months
  - id: moisture
    kind: recommendation
    statement: Reduce watering indoors; wait until the upper two inches of mix are dry before watering.
    applicability:
      conditions: UNH New Hampshire container-fig guidance; dormant winter storage of movable plants in
        a protected location.
    evidence:
    - source_id: unh-container-fig
      relation: supports
      locator: Move figs indoors during the cool months
    quantity:
      property: dry_surface_depth_before_watering
      unit: in
      value: 2
      basis: Dormant container potting mix; not a requirement to dry the entire rootball.
  - id: avoid-dryout
    kind: recommendation
    statement: Keep roots from drying completely, but avoid overwatering dormant plants.
    applicability:
      conditions: UNH New Hampshire container-fig guidance; dormant winter storage of movable plants in
        a protected location.
    evidence:
    - source_id: unh-container-fig
      relation: supports
      locator: Move figs indoors during the cool months
  - id: acclimate
    kind: recommendation
    statement: In spring, start with a few outdoor hours daily and increase sun exposure gradually over
      several weeks.
    applicability:
      conditions: UNH New Hampshire container-fig guidance; dormant winter storage of movable plants in
        a protected location.
    evidence:
    - source_id: unh-container-fig
      relation: supports
      locator: Gradually reintroduce figs outside during the spring
  - id: frost
    kind: recommendation
    statement: Return plants indoors overnight while frost remains possible; leave them outdoors after
      frost risk passes.
    applicability:
      conditions: UNH New Hampshire container-fig guidance; dormant winter storage of movable plants in
        a protected location.
    evidence:
    - source_id: unh-container-fig
      relation: supports
      locator: Gradually reintroduce figs outside during the spring
  relations:
  - predicate: applies_to
    target: /crops/fig.md
---

# Overwinter a container fig using New England guidance

Start with a labeled, movable [fig](../crops/fig.md), a suitable protected storage space, a way to monitor temperature, water and a safe route for moving the pot. Resolve the storage environment using the [cold-storage decision guide](../guides/fig-cold-storage-decisions.md) before relying on an unheated building. This is dormant storage, not winter fruit production.

<a id="move"></a>
Move the container into protected storage when leaves begin turning, or before the first killing frost.[^unh-container-fig]

<a id="moisture"></a>
Reduce watering indoors; wait until the upper two inches of mix are dry before watering.[^unh-container-fig]

<a id="avoid-dryout"></a>
Keep roots from drying completely, but avoid overwatering dormant plants.[^unh-container-fig]

<a id="acclimate"></a>
In spring, start with a few outdoor hours daily and increase sun exposure gradually over several weeks.[^unh-container-fig]

<a id="frost"></a>
Return plants indoors overnight while frost remains possible; leave them outdoors after frost risk passes.[^unh-container-fig]

Editorial execution: move the entire pot without lifting by the trunk, keep drainage unobstructed and label its entry date. Inspect mix depth and the remaining rootball moisture before adding water, then reassess after watering; the surface check is not permission to saturate an already wet lower rootball. Record temperatures, watering, leaf fall and any bud growth. No universal litre dose or fixed watering interval is supported.

If growth resumes while frost still prevents outdoor placement, the plant no longer fits the dormant-care assumptions. Reassess light, temperature and water needs with local advice rather than continuing minimal watering in darkness. If roots remain wet, check drainage and conditions before adding more water. Persistent damage requires diagnosis.

For spring acclimation, keep the pot movable and review actual frost forecasts rather than treating a historic last-frost date as certainty. Once the plant is outdoors for the season, return to the active-season moisture guidance associated with its actual medium and regional route. The [existing UK care guide](../guides/fig-container-care.md) is a different context.

This task does not establish a cultivar-wide minimum/maximum storage temperature, safe duration of freezing, humidity/ventilation settings or an Ontario/Sweden guarantee. [Source record](../sources/fig-winter-research.md) preserves timing disagreements and the separate research storage example. No field outcome is claimed.


[^unh-container-fig]: [UNH Extension Yard and Garden Infoline — Is it possible to grow an edible fig in a container? January 19, 2021](https://extension.unh.edu/blog/2021/01/it-possible-grow-edible-fig-container).
