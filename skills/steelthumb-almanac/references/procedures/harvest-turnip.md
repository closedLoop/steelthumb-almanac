---
type: Procedure
title: Harvest turnip roots and selected greens
description: Root-size cues, physical lifting and conservative leaf picking.
status: draft
sources:
- id: iowa-turnip
  title: Aaron Steil and Richard Jauron — Growing Turnips and Rutabagas in the Home Garden (reviewed July
    2024)
  resource: https://yardandgarden.extension.iastate.edu/how-to/growing-turnips-and-rutabagas-home-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: root-size
    kind: recommendation
    statement: Iowa harvests turnip roots at 2–3 inches in diameter.
    applicability:
      conditions: Iowa home-garden turnips; generic root endpoint, not every salad cultivar.
    evidence:
    - source_id: iowa-turnip
      relation: supports
      locator: Harvest and Storage, Turnips
    quantity:
      property: root_harvest_diameter
      unit: in
      min: 2
      max: 3
      basis: Root width; cultivar-purpose differences remain relevant.
  - id: lift
    kind: recommendation
    statement: Loosen soil with a fork or spade, then gently pull roots by their tops.
    applicability:
      conditions: Soil-grown turnip root harvest.
    evidence:
    - source_id: iowa-turnip
      relation: supports
      locator: Harvest and Storage, Turnips
  - id: greens
    kind: recommendation
    statement: Cut young outer leaves with scissors, preserving the growing point and most foliage.
    applicability:
      conditions: Incidental leaf harvest while retaining the root crop.
    evidence:
    - source_id: iowa-turnip
      relation: supports
      locator: Harvest and Storage, Turnips
  relations:
  - predicate: applies_to
    target: /crops/turnip.md
---

# Harvest turnip roots and selected greens

Use this Iowa harvest branch as an explicit transfer to the [UK sowing route](sow-turnip.md). Have a ruler, fork or spade, clean scissors and a clean collection container. Confirm that the seed was selected for roots; a leaf-purpose crop needs its own picking plan.

<a id="root-size"></a>
Iowa harvests turnip roots at 2–3 inches in diameter.[^iowa-turnip]

<a id="lift"></a>
Loosen soil with a fork or spade, then gently pull roots by their tops.[^iowa-turnip]

<a id="greens"></a>
Cut young outer leaves with scissors, preserving the growing point and most foliage.[^iowa-turnip]

Inspect a representative root before lifting the rest. Record actual size, texture and any holes or woody tissue separately from the proposed explanation. Return to [care and investigation](care-for-turnip.md) when quality is poor. Root and leaf purposes compete for the same plant; the conservative leaf rule above is not a maximum-yield experiment.

This task ends at harvest for fresh use. Washing, refrigerated duration, root-cellar methods, pickling and other preservation require separate food-handling guidance. No generic storage duration is transferred from rutabaga.

[Crop hub](../crops/turnip.md) · [Sources](../sources/turnip-research.md).


[^iowa-turnip]: [Aaron Steil and Richard Jauron — Growing Turnips and Rutabagas in the Home Garden (reviewed July 2024)](https://yardandgarden.extension.iastate.edu/how-to/growing-turnips-and-rutabagas-home-garden).


[Japanese small-turnip field and container branches](../guides/turnip-japan.md).
