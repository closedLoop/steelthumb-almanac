---
type: Procedure
title: Inoculate Japanese tamogitake short logs
description: Kinokkusu wood, short-log geometry and plug pattern, with missing drilling
  and wood-conditioning inputs retained.
status: draft
sources:
- id: kinokkusu-tamogi-logs
  title: Kinokkusu — たもぎたけの自然栽培・原木栽培法 (short-log instructions in body)
  resource: https://www.kinokkusu.co.jp/saibai/sa-g-tamo.html
- id: kinokkusu-other-spawn
  title: Kinokkusu — その他のきのこの品種, plug-spawn specifications
  resource: https://www.kinokkusu.co.jp/shouhin/s-k-hoka.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: wood
    kind: recommendation
    statement: Kinokkusu favors elm wood for this method and also lists konara oak
      (コナラ), alder (ハンノキ), tochi (トチ), cherry (サクラ) and maple (カエデ).
    applicability:
      conditions: Kinokkusu Japanese tamogitake short-log plug-spawn route; locally
        suitable site, identified wood and confirmed compatible product required.
    evidence:
    - source_id: kinokkusu-tamogi-logs
      relation: supports
      locator: 1 栽培可能な原木
  - id: cut-length
    kind: recommendation
    statement: Cut the wood into sections approximately 15 cm long.
    applicability:
      conditions: Kinokkusu Japanese tamogitake short-log plug-spawn route; locally
        suitable site, identified wood and confirmed compatible product required.
    evidence:
    - source_id: kinokkusu-tamogi-logs
      relation: supports
      locator: 2 玉切り
  - id: inoculate-pattern
    kind: recommendation
    statement: Drill staggered holes and insert plug spawn; the example for a log
      10 cm in diameter and 15 cm long uses about 12 holes.
    applicability:
      conditions: Kinokkusu Japanese tamogitake short-log plug-spawn route; locally
        suitable site, identified wood and confirmed compatible product required.
    evidence:
    - source_id: kinokkusu-tamogi-logs
      relation: supports
      locator: 3 接種
  - id: japan-season
    kind: recommendation
    statement: The supplier recommends inoculation in March–April for this Japanese
      seasonal method.
    applicability:
      conditions: Kinokkusu Japanese tamogitake short-log plug-spawn route; locally
        suitable site, identified wood and confirmed compatible product required.
    evidence:
    - source_id: kinokkusu-tamogi-logs
      relation: supports
      locator: 3 接種
  - id: plug-size
    kind: descriptive
    statement: The supplier’s general plug-spawn specification is 8.5 mm diameter
      by 18 mm length.
    applicability:
      conditions: Kinokkusu Japanese tamogitake short-log plug-spawn route; locally
        suitable site, identified wood and confirmed compatible product required.
    evidence:
    - source_id: kinokkusu-other-spawn
      relation: supports
      locator: 販売品目, 種駒500個
  relations:
  - predicate: applies_to
    target: /crops/golden-oyster.md
---

# Inoculate Japanese tamogitake short logs

Prepare labeled cultivated [tamogitake/golden oyster](../crops/golden-oyster.md) logs using Kinokkusu's Japanese short-log method. Its webpage heading says long logs, but the body explicitly introduces short-log cultivation; the dimensions below belong to that body. This is not a transfer of outdoor cultivation advice to every region. First resolve [regional suitability](../guides/golden-oyster-regional-planning.md), site permission and eventual spent-wood handling locally.

## Confirm material and tools

Obtain compatible plug spawn from the supplier, retain the delivered strain/lot and confirm wood identification, felling-to-inoculation interval, wood moisture and bark condition. The inspected method does not specify those timing/condition limits. Have a suitable saw, drill and depth control, the supplier-matched insertion tools and the materials for [initial covered incubation](care-for-golden-oyster-logs-japan.md). Use the tools according to their instructions.

<a id="wood"></a>
Kinokkusu favors elm wood for this method and also lists konara oak (コナラ), alder (ハンノキ), tochi (トチ), cherry (サクラ) and maple (カエデ).[^kinokkusu-tamogi-logs]

<a id="plug-size"></a>
The supplier’s general plug-spawn specification is 8.5 mm diameter by 18 mm length.[^kinokkusu-other-spawn]

The plug measurement is not a drill-bit specification. Obtain hole diameter, depth, insertion seating and any sealing requirement from the supplier before drilling. Do not copy a different mushroom's hole dimensions merely because the plugs look similar.

## Cut and inoculate

<a id="cut-length"></a>
Cut the wood into sections approximately 15 cm long.[^kinokkusu-tamogi-logs]

<a id="inoculate-pattern"></a>
Drill staggered holes and insert plug spawn; the example for a log 10 cm in diameter and 15 cm long uses about 12 holes.[^kinokkusu-tamogi-logs]

<a id="japan-season"></a>
The supplier recommends inoculation in March–April for this Japanese seasonal method.[^kinokkusu-tamogi-logs]

The twelve-hole count applies to the stated example, not all log diameters. No inter-hole distance or scaling formula is supplied. Translate 千鳥 as a staggered arrangement, not a numeric spacing. The calendar is local seasonal guidance, not a worldwide March–April requirement; confirm its fit to the site before scheduling.

## Handoff and checks

Label each batch with actual wood, dimensions, strain/lot and inoculation date; record plug count and departures from the matched instructions. These recordkeeping steps are editorial. If the plugs do not seat as the supplier describes, stop and verify the tool/plug match rather than enlarging every hole by guesswork. Refer suspect spawn or wood condition before inoculation.

Move prepared logs into [the supplier's covered incubation and burial sequence](care-for-golden-oyster-logs-japan.md). Missing drill/wood specifications prevent this page from being an independently complete inoculation recipe. [Japanese source record](../sources/golden-oyster-japan-research.md).

[^kinokkusu-tamogi-logs]: [Kinokkusu — たもぎたけの自然栽培・原木栽培法 (short-log instructions in body)](https://www.kinokkusu.co.jp/saibai/sa-g-tamo.html).
[^kinokkusu-other-spawn]: [Kinokkusu — その他のきのこの品種, plug-spawn specifications](https://www.kinokkusu.co.jp/shouhin/s-k-hoka.html).
