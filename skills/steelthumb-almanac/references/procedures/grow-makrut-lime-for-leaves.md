---
type: Procedure
title: Grow makrut lime for culinary leaves
description: Nursery-tree container care with tropical and seasonal-climate branches.
status: draft
sources:
- id: sg-makrut
  title: GardeningSG — Limau Purut
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/limau-purut/
- id: umd-citrus
  title: University of Maryland Extension — Growing Dwarf Citrus
  resource: https://www.extension.umd.edu/resource/growing-dwarf-citrus
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: light
    kind: recommendation
    statement: GardeningSG recommends at least six hours of direct sun for limau purut.
    applicability:
      conditions: Singapore outdoor garden guidance.
    evidence:
    - source_id: sg-makrut
      relation: supports
      locator: Sun and soil needs
    quantity:
      property: minimum_direct_sun
      unit: h/day
      value: 6
      basis: Outdoor Singapore recommendation, not a grow-light duration or measured leaf-yield optimum.
  - id: pot
    kind: recommendation
    statement: For pots, GardeningSG recommends at least 50 cm of loamy soil depth and effective drainage.
    applicability:
      conditions: Species-specific tropical container guidance; width and volume not specified.
    evidence:
    - source_id: sg-makrut
      relation: supports
      locator: Sun and soil needs
    quantity:
      property: minimum_soil_depth
      unit: cm
      value: 50
      basis: Depth of soil, not nominal outside pot height.
  - id: move
    kind: recommendation
    statement: Move container citrus outside after frost risk passes and indoors before frost, changing
      light exposure gradually.
    applicability:
      conditions: Maryland seasonal citrus method adapted to makrut lime; not a species-specific cold
        threshold.
    evidence:
    - source_id: umd-citrus
      relation: supports
      locator: Light
  - id: water
    kind: recommendation
    statement: Let the surface dry between waterings, then water thoroughly and empty the drainage saucer.
    applicability:
      conditions: Container citrus adaptation; use medium condition rather than a fixed schedule.
    evidence:
    - source_id: umd-citrus
      relation: supports
      locator: Water
  - id: feed
    kind: recommendation
    statement: Fertilize container citrus during active growth according to the chosen product label.
    applicability:
      conditions: Seasonal container route; no leaf-production nitrogen dose established.
    evidence:
    - source_id: umd-citrus
      relation: supports
      locator: Soil & fertilizer
  - id: leaf-drop
    kind: descriptive
    statement: Leaf drop can follow temperature, water or indoor-transition stress.
    applicability:
      conditions: Possible causes, not a single-cause diagnosis.
    evidence:
    - source_id: umd-citrus
      relation: supports
      locator: Common problems of indoor citrus — Leaves drop off
  - id: chewing
    kind: recommendation
    statement: Large leaf holes with dark fecal pellets suggest caterpillar feeding; remove caterpillars
      and protect plants with netting.
    applicability:
      conditions: Confirm the animal and damage before responding.
    evidence:
    - source_id: sg-makrut
      relation: supports
      locator: Common problems & solutions
  relations:
  - predicate: applies_to
    target: /crops/makrut-lime-leaves.md
---

# Grow makrut lime for culinary leaves

Use a healthy identified nursery tree, a stable drained container or suitable tropical ground site, reliable water and clean potting materials. Keep the nursery label and graft details. For a movable pot, plan its filled weight and shelter access before planting; depth alone does not establish volume or mature root capacity.

<a id="light"></a>
GardeningSG recommends at least six hours of direct sun for limau purut.[^sg-makrut]

<a id="pot"></a>
For pots, GardeningSG recommends at least 50 cm of loamy soil depth and effective drainage.[^sg-makrut]

Editorial establishment: select a pot suited to the current root ball and planned growth, remove the nursery container without breaking roots, set at the previous medium level and keep the graft union above the medium. Backfill and water to settle, allowing excess to escape. Label the plant. This is a purchased-tree route; seed sowing, rooting and grafting protocols remain separate research.

## Where winter shelter is needed

<a id="move"></a>
Move container citrus outside after frost risk passes and indoors before frost, changing light exposure gradually.[^umd-citrus]

<a id="water"></a>
Let the surface dry between waterings, then water thoroughly and empty the drainage saucer.[^umd-citrus]

<a id="feed"></a>
Fertilize container citrus during active growth according to the chosen product label.[^umd-citrus]

Provide a bright indoor position; use supplemental plant lighting when available light is inadequate. The linked [general citrus care](care-for-dwarf-citrus.md) gives background, but its fruiting and pollination tasks are not prerequisites for foliage harvest. Reduce watering to actual indoor demand rather than continuing a summer calendar. Product dose must account for the medium and existing nutrients.

## Inspect and respond

<a id="leaf-drop"></a>
Leaf drop can follow temperature, water or indoor-transition stress.[^umd-citrus]

<a id="chewing"></a>
Large leaf holes with dark fecal pellets suggest caterpillar feeding; remove caterpillars and protect plants with netting.[^sg-makrut]

Check moisture below the surface, drainage, recent moves, light changes and both leaf surfaces before acting on decline. Keep netting off tender growth and inspect beneath it. Maintain observation access; when flowers are wanted for fruit, consider pollinator access separately. Confirm persistent symptoms locally instead of diagnosing every yellow leaf as nitrogen shortage.

Remove rootstock suckers below a documented graft using clean tools; do not harvest their leaves as the named scion. Prune only as needed for access and plant form in this initial route. A published severe harvest-pruning experiment used special graft and soil-banking conditions; do not copy its cut height or bury a home plant's graft. See [study limits](../sources/makrut-lime-research.md).

Track new growth and the amount removed at each [leaf harvest](harvest-makrut-lime-leaves.md). Pause harvesting when the plant is declining and investigate. Record recovery separately from the intervention. [Crop](../crops/makrut-lime-leaves.md).


[^sg-makrut]: [GardeningSG — Limau Purut](https://gardeningsg.nparks.gov.sg/gardening-resource-library/limau-purut/).
[^umd-citrus]: [University of Maryland Extension — Growing Dwarf Citrus](https://www.extension.umd.edu/resource/growing-dwarf-citrus).
