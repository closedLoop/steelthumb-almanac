---
type: Procedure
title: Plant zucchini
description: Outdoor zucchini for immature fruit; Astia is the compact container example, provisionally
  adapted to fabric.
status: draft
sources:
- id: umd-zucchini
  title: Growing summer squash (zucchini) in a home garden — Maryland Extension
  resource: https://www.extension.umd.edu/resource/growing-summer-squash-zucchini-home-garden
- id: astia-packet
  title: Astia container zucchini — Renee’s Garden
  resource: https://www.reneesgarden.com/products/squash-zucchini-container-astia
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/zucchini.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: frost
    kind: recommendation
    statement: Sow zucchini outdoors after frost risk has passed and soil has warmed.
    applicability:
      conditions: Maryland summer-squash guidance; pollination-dependent route unless cultivar evidence
        establishes otherwise.
    evidence:
    - source_id: umd-zucchini
      relation: supports
      locator: Planting summer squash facts
  - id: sowing
    kind: recommendation
    statement: For Astia, wait for nights above 50°F; in full sun sow 1 inch deep in mounds 3 feet wide
      and 3 feet apart, thinning to three plants per mound.
    applicability:
      conditions: Renee’s Garden Astia container zucchini.
    evidence:
    - source_id: astia-packet
      relation: supports
      locator: Start Seeds Outdoors
  - id: container
    kind: recommendation
    statement: For Astia in a pot 15 inches across and 12 inches deep, sow two or three seeds centrally
      and thin to one when seedlings are 3–4 inches tall.
    applicability:
      conditions: Renee’s Garden Astia container zucchini.
    evidence:
    - source_id: astia-packet
      relation: supports
      locator: For Containers
  - id: emergence
    kind: recommendation
    statement: Astia’s packet lists 7–10 days to germinate; temperature is not specified.
    applicability:
      conditions: Renee’s Garden Astia container zucchini.
    evidence:
    - source_id: astia-packet
      relation: supports
      locator: Quick Info
    quantity:
      property: germination_time
      unit: d
      min: 7
      max: 10
      basis: After sowing Astia; temperature unspecified.
---

# Plant zucchini

Establish the selected crop in the stated ground or container route.

Scope: Outdoor zucchini for immature fruit; Astia is the compact container example, provisionally adapted to fabric.

## Before starting

Choose zucchini seed; the measured compact pot route uses Astia. Have potting medium, water, and sufficient outdoor space. Mound and container plant counts are different routes. Use the [outdoor grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and recording dimensions. Pot-to-fabric transfer is an editorial adaptation, not a tested bag result.

## Steps and supported decisions

<a id="frost"></a>
Sow zucchini outdoors after frost risk has passed and soil has warmed.[^umd-zucchini]

<a id="sowing"></a>
For Astia, wait for nights above 50°F; in full sun sow 1 inch deep in mounds 3 feet wide and 3 feet apart, thinning to three plants per mound.[^astia-packet]

<a id="container"></a>
For Astia in a pot 15 inches across and 12 inches deep, sow two or three seeds centrally and thin to one when seedlings are 3–4 inches tall.[^astia-packet]

<a id="emergence"></a>
Astia’s packet lists 7–10 days to germinate; temperature is not specified.[^astia-packet]

## Follow-up and limits

The checking sequence below is an editorial application of the cited guidance; proposed observations are not field results.

After emergence or transplant establishment, check spacing and moisture and continue with [care](care-for-zucchini.md).

[Crop card and unresolved decisions](../crops/zucchini.md) · [Growing system](../systems/outdoor-grow-bags.md). [Shared evidence limits and source notes](../sources/next-crops-research.md).

[^umd-zucchini]: [Growing summer squash (zucchini) in a home garden — Maryland Extension](https://www.extension.umd.edu/resource/growing-summer-squash-zucchini-home-garden).
[^astia-packet]: [Astia container zucchini — Renee’s Garden](https://www.reneesgarden.com/products/squash-zucchini-container-astia).
