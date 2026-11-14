---
type: Procedure
title: Collect Indian long-pepper spikes
description: Stage-based collection with explicit processing limits.
status: draft
sources:
- id: kau-long
  title: Kerala Agricultural University — Thippali
  resource: https://old.celkau.in/Crops/Medicinal%20Plants/Thippali.aspx
- id: tnau-long
  title: TNAU — Indian long pepper (Tippili)
  resource: https://agritech.tnau.ac.in/horticulture/horti_medicinal%20crops_tippili.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: KAU selects fully grown but unripe fruiting spikes for harvest.
    applicability:
      conditions: Spice-spike collection, not medicinal root harvest.
    evidence:
    - source_id: kau-long
      relation: supports
      locator: Harvesting and yield
  - id: color
    kind: recommendation
    statement: TNAU uses dark-green fruit color as its harvest cue.
    applicability:
      conditions: Regional color cue; not black-pepper yellow/red berries.
    evidence:
    - source_id: tnau-long
      relation: supports
      locator: Harvest
  relations:
  - predicate: applies_to
    target: /crops/long-pepper.md
---

# Collect Indian long-pepper spikes

<a id="stage"></a>
KAU selects fully grown but unripe fruiting spikes for harvest.[^kau-long]

<a id="color"></a>
TNAU uses dark-green fruit color as its harvest cue.[^tnau-long]

Have authenticated bearing plants, clean scissors and a clean collection vessel. Editorial physical method: inspect developing female spikes, select fully developed green spikes, support each spike and clip its short attachment without pulling the main vine or uprooting the plant. This implements the source's harvest endpoint; the sources do not prescribe a cutting tool or comparative picking method.

Leave undersized spikes for later inspection. Label each collection with date and condition, and keep damaged material separate for assessment. Inspect subsequent spike development rather than assuming a fixed repeat interval. The source's time after planting and time after spike formation are distinct clocks; neither replaces the observable stage.

Drying, final moisture measurement, food hygiene, packaging and storage require additional evidence before a shelf-stable spice procedure can be claimed. A description of several days in the sun does not establish a validated endpoint for every climate. No medicinal root, extract or dosing procedure is supplied. [Care](establish-indian-long-pepper.md) · [Crop](../crops/long-pepper.md) · [Source notes](../sources/long-pepper-research.md).


[^kau-long]: [Kerala Agricultural University — Thippali](https://old.celkau.in/Crops/Medicinal%20Plants/Thippali.aspx).
[^tnau-long]: [TNAU — Indian long pepper (Tippili)](https://agritech.tnau.ac.in/horticulture/horti_medicinal%20crops_tippili.html).
