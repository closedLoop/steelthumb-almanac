---
type: Procedure
title: Establish tea in a Hawai‘i field
description: Regional nursery-stock route with acidic soil, moisture and wind protection.
status: draft
sources:
- id: hawaii-tea
  title: Zee, Sato, Keith, Follett and Hamasaki — Small-scale Tea Growing and Processing in Hawaii, NPH-9,
    September 2003
  resource: https://www.ctahr.hawaii.edu/oc/freepubs/pdf/NPH-9.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soil
    kind: recommendation
    statement: The Hawai‘i guide specifies well-drained, aerated soil at pH 4.5–5.0.
    applicability:
      conditions: Hawai‘i small-scale production guidance, September 2003; regional context.
    evidence:
    - source_id: hawaii-tea
      relation: supports
      locator: PDF p. 4 — Environment
    quantity:
      property: soil_pH
      unit: pH
      min: 4.5
      max: 5.0
      basis: Hawai‘i field guidance, not an unmeasured amendment dose.
  - id: layout
    kind: recommendation
    statement: Its suggested field layout is 20 inches within rows and 6 ft between rows.
    applicability:
      conditions: Hawai‘i small-scale production guidance, September 2003; regional context.
    evidence:
    - source_id: hawaii-tea
      relation: supports
      locator: PDF pp. 6–7 — Field planting
    quantity:
      property: within_row_spacing
      unit: in
      value: 20
      basis: Hawai‘i field layout with 6-ft row spacing; not container dimensions.
  - id: planting-moisture
    kind: recommendation
    statement: Plant into soil moistened by rain or irrigation and maintain uniform moisture after transplanting.
    applicability:
      conditions: Hawai‘i small-scale production guidance, September 2003; regional context.
    evidence:
    - source_id: hawaii-tea
      relation: supports
      locator: PDF p. 6 — Field planting
  - id: wind
    kind: recommendation
    statement: Protect new field plantings with appropriate windbreaks.
    applicability:
      conditions: Hawai‘i small-scale production guidance, September 2003; regional context.
    evidence:
    - source_id: hawaii-tea
      relation: supports
      locator: PDF p. 7 — Field planting continuation
  - id: young-pruning
    kind: recommendation
    statement: Limit young-plant pruning to shaping and training while the root system is small.
    applicability:
      conditions: Hawai‘i small-scale production guidance, September 2003; regional context.
    evidence:
    - source_id: hawaii-tea
      relation: supports
      locator: PDF p. 7 — Nursery and young grove pruning
  - id: aphid-check
    kind: descriptive
    statement: Aphids feeding on terminal tea buds and young leaves can accompany curled, distorted growth.
    applicability:
      conditions: Hawai‘i small-scale production guidance, September 2003; regional context.
    evidence:
    - source_id: hawaii-tea
      relation: supports
      locator: PDF p. 11 — Insect and mite pests
  relations:
  - predicate: applies_to
    target: /crops/tea.md
---

# Establish tea in a Hawai‘i field

Start with healthy, identified, hardened nursery stock, a local soil assessment and irrigation access. Record cultivar, propagation method and previous nursery exposure. The guide allows full-sun field sites; its observation that tea also grows in fog is not a requirement to mist every plant. Resolve drainage and soil chemistry before planting rather than applying an acidifier by guesswork.

<a id="soil"></a>
The Hawai‘i guide specifies well-drained, aerated soil at pH 4.5–5.0.[^hawaii-tea]

<a id="layout"></a>
Its suggested field layout is 20 inches within rows and 6 ft between rows.[^hawaii-tea]

<a id="planting-moisture"></a>
Plant into soil moistened by rain or irrigation and maintain uniform moisture after transplanting.[^hawaii-tea]

<a id="wind"></a>
Protect new field plantings with appropriate windbreaks.[^hawaii-tea]

<a id="young-pruning"></a>
Limit young-plant pruning to shaping and training while the root system is small.[^hawaii-tea]

<a id="aphid-check"></a>
Aphids feeding on terminal tea buds and young leaves can accompany curled, distorted growth.[^hawaii-tea]

Editorial planting sequence: mark an accessible layout, prepare holes for the intact root systems, remove nursery containers, set at the prior growing depth, backfill and water to settle. Amendments and fertilizer must match the actual soil and current product instructions; the older publication's fixed preplant phosphorus dose is not reproduced as a universal recipe.

Check moisture, drainage, wind injury and new growth through establishment. Use labeled nutrition suited to the soil assessment and expected leaf harvest. Do not apply mature-bush renovation pruning to a small establishing plant. A complete plucking-table training and renewal schedule remains a separate research task.

## Investigate distorted growth

Inspect affected terminal leaves for visible aphid colonies, webbing or other damage. Curled leaves without visible aphids do not prove the same cause; check water stress and seek local diagnosis for persistent injury. Record affected flushes and compare later growth after a supported intervention. The historical Hawai‘i pest list is not a current treatment or quarantine clearance.

Continue to [shoot picking](pick-tea-shoots.md) only after the plant is established and supports removal of new growth. Ground spacing is not a productive pot volume. [Crop](../crops/tea.md) · [Sources](../sources/tea-research.md).


[^hawaii-tea]: [Zee, Sato, Keith, Follett and Hamasaki — Small-scale Tea Growing and Processing in Hawaii, NPH-9, September 2003](https://www.ctahr.hawaii.edu/oc/freepubs/pdf/NPH-9.pdf).
