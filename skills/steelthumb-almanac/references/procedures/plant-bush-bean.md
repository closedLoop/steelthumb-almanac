---
type: Procedure
title: Plant bush bean
description: Common bush snap beans for fresh pods; Mascotte is the named pot example, provisionally transferred
  to fabric.
status: draft
sources:
- id: mascotte-packet
  title: French Mascotte container bush beans — Renee’s Garden
  resource: https://www.reneesgarden.com/products/bean-bush-container-french-mascotte
- id: umn-bean
  title: Growing beans in home gardens — Minnesota Extension
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-beans
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/bush-bean.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: season-site
    kind: recommendation
    statement: Sow Mascotte in fertile soil and full sun after nights remain above 55°F.
    applicability:
      conditions: Renee’s Garden Mascotte supplier instructions.
    evidence:
    - source_id: mascotte-packet
      relation: supports
      locator: Start Seeds Outdoors
    quantity:
      property: minimum_night_air_temperature
      unit: degF
      value: 55
      basis: Supplier says above this threshold.
  - id: depth-spacing
    kind: recommendation
    statement: Sow Mascotte 1 inch deep and 4 inches apart, with rows 1½ feet apart.
    applicability:
      conditions: Renee’s Garden Mascotte supplier instructions.
    evidence:
    - source_id: mascotte-packet
      relation: supports
      locator: Start Seeds Outdoors
  - id: container
    kind: recommendation
    statement: Mascotte instructions specify pots at least 18–20 inches in diameter and 18 inches tall,
      filled with fresh, moistened potting mix.
    applicability:
      conditions: Renee’s Garden Mascotte supplier instructions.
    evidence:
    - source_id: mascotte-packet
      relation: supports
      locator: For Container Planting
  - id: emergence
    kind: recommendation
    statement: The Mascotte packet gives 5–10 days to germinate, without a specified soil temperature.
    applicability:
      conditions: Renee’s Garden Mascotte supplier instructions.
    evidence:
    - source_id: mascotte-packet
      relation: supports
      locator: Quick Info
    quantity:
      property: germination_time
      unit: d
      min: 5
      max: 10
      basis: After sowing; supplier does not give soil temperature.
  - id: habit
    kind: recommendation
    statement: Common bush beans are upright plants that generally do not need a trellis.
    applicability:
      conditions: Minnesota common bush snap beans.
    evidence:
    - source_id: umn-bean
      relation: supports
      locator: 'Growth habits: Bush beans'
---

# Plant bush bean

Establish the selected crop in the stated ground or container route.

Scope: Common bush snap beans for fresh pods; Mascotte is the named pot example, provisionally transferred to fabric.

## Before starting

Choose seed labeled bush snap bean; the documented container example uses Mascotte. Have a measured pot or bag, fresh potting medium, and access to water. Use the [outdoor grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and recording dimensions. Pot-to-fabric transfer is an editorial adaptation, not a tested bag result.

## Steps and supported decisions

<a id="season-site"></a>
Sow Mascotte in fertile soil and full sun after nights remain above 55°F.[^mascotte-packet]

<a id="depth-spacing"></a>
Sow Mascotte 1 inch deep and 4 inches apart, with rows 1½ feet apart.[^mascotte-packet]

<a id="container"></a>
Mascotte instructions specify pots at least 18–20 inches in diameter and 18 inches tall, filled with fresh, moistened potting mix.[^mascotte-packet]

<a id="emergence"></a>
The Mascotte packet gives 5–10 days to germinate, without a specified soil temperature.[^mascotte-packet]

<a id="habit"></a>
Common bush beans are upright plants that generally do not need a trellis.[^umn-bean]

## Follow-up and limits

The checking sequence below is an editorial application of the cited guidance; proposed observations are not field results.

After emergence or transplant establishment, check spacing and moisture and continue with [care](care-for-bush-bean.md).

For fabric containers, applying the supplier’s general 4-inch seed spacing inside its named pot dimensions is an editorial layout adaptation; an exact supported plants-per-bag count remains unresolved. Ground watering guidance is not a fixed bag irrigation schedule.

[Crop card and unresolved decisions](../crops/bush-bean.md) · [Growing system](../systems/outdoor-grow-bags.md). [Shared evidence limits and source notes](../sources/next-crops-research.md).

[^mascotte-packet]: [French Mascotte container bush beans — Renee’s Garden](https://www.reneesgarden.com/products/bean-bush-container-french-mascotte).
[^umn-bean]: [Growing beans in home gardens — Minnesota Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-beans).
