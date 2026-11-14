---
type: Procedure
title: Harvest young hyacinth-bean pods
description: Tender-pod collection with explicit cooking and mature-seed boundaries.
status: draft
sources:
- id: umn-lablab
  title: Marissa Schuh and Jill MacKenzie — Growing beans in home gardens, UMN Extension, reviewed 2024
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-beans
- id: nc-lablab
  title: NC State Extension Plant Toolbox — Lablab purpureus, undated
  resource: https://plants.ces.ncsu.edu/plants/lablab-purpureus/common-name/lablab/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: UMN recommends harvesting hyacinth-bean pods while juicy and tender, as for snap beans.
    applicability:
      conditions: Young vegetable pods, not dry seeds or florist stems.
    evidence:
    - source_id: umn-lablab
      relation: supports
      locator: Other kinds of beans, Hyacinth beans
  - id: cook
    kind: recommendation
    statement: UMN instructs gardeners to cook hyacinth bean before eating.
    applicability:
      conditions: Cooking requirement; no duration, temperature or batch method supplied.
    evidence:
    - source_id: umn-lablab
      relation: supports
      locator: Other kinds of beans, Hyacinth beans
  - id: mature-seed
    kind: descriptive
    statement: NC State describes mature dried seeds as requiring thorough boiling with repeated changes
      of water.
    applicability:
      conditions: Attributed preparation requirement, not a complete validated cooking procedure.
    evidence:
    - source_id: nc-lablab
      relation: supports
      locator: Attributes, Edibility
  relations:
  - predicate: applies_to
    target: /crops/hyacinth-bean.md
---

# Harvest young hyacinth-bean pods

Use a known vegetable-purpose planting and have a clean collection container. Inspect several pods for stage rather than treating colour alone or a calendar date as readiness.

<a id="stage"></a>
UMN recommends harvesting hyacinth-bean pods while juicy and tender, as for snap beans.[^umn-lablab]

Editorial collection sequence: support the vine while removing selected pods; if a pod resists gentle picking, cut its stalk with clean snips rather than pulling the vine off its support. Label the batch and date. Reinspect developing pods later; no fixed picking interval or expected mass is established.

<a id="food-boundary"></a>
## Preparation boundary

<a id="cook"></a>
UMN instructs gardeners to cook hyacinth bean before eating.[^umn-lablab]

<a id="mature-seed"></a>
NC State describes mature dried seeds as requiring thorough boiling with repeated changes of water.[^nc-lablab]

This task ends at collection for cooking. The inspected material does not establish a complete preparation method for either a specific young-pod dish or mature seed. Obtain a reliable lablab-specific food-preparation method for the chosen plant part before eating; do not turn “thoroughly” into an invented cooking time. Ordinary raw snap-bean use and florist pod-harvest cues are not transferred to this crop’s food route.

Drying, measured storage endpoints, fermentation, canning and other preservation methods remain outside the supported procedure. A mature pod does not automatically enter the young-pod route. [Crop](../crops/hyacinth-bean.md) · [Care](care-for-hyacinth-bean.md) · [Evidence review](../sources/hyacinth-bean-research.md).


[^umn-lablab]: [Marissa Schuh and Jill MacKenzie — Growing beans in home gardens, UMN Extension, reviewed 2024](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-beans).
[^nc-lablab]: [NC State Extension Plant Toolbox — Lablab purpureus, undated](https://plants.ces.ncsu.edu/plants/lablab-purpureus/common-name/lablab/).
