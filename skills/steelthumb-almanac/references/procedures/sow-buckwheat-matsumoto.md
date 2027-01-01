---
type: Procedure
title: Sow summer buckwheat in the Matsumoto context
description: A local elevation-limited calendar and field sowing method, with explicit hand-scale adaptation.
status: draft
sources:
- id: matsumoto-buck2024
  title: Matsumoto Agricultural and Rural Support Center — 夏まき そば栽培のポイント (Summer-sown buckwheat cultivation
    points), 19 July 2024
  resource: https://www.pref.nagano.lg.jp/matuchi/nosei-aec/kannai/documents/r6soba.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: drainage
    kind: recommendation
    statement: The Matsumoto bulletin calls for perimeter and, where needed, internal field drainage channels.
    applicability:
      conditions: Matsumoto service-area summer-sown grain buckwheat; 2024 field bulletin. Calendar limited
        to elevations at or below 800 m; not a Japan-wide or protected-system recipe.
    evidence:
    - source_id: matsumoto-buck2024
      relation: supports
      locator: Page 1, section 1 湿害対策
  - id: level
    kind: recommendation
    statement: Prepare a level seedbed to avoid uneven sowing depth and water-holding depressions.
    applicability:
      conditions: Matsumoto service-area summer-sown grain buckwheat; 2024 field bulletin. Calendar limited
        to elevations at or below 800 m; not a Japan-wide or protected-system recipe.
    evidence:
    - source_id: matsumoto-buck2024
      relation: supports
      locator: Page 1, section 2 耕起作業
  - id: season
    kind: recommendation
    statement: For Matsumoto sites at or below 800 m, the bulletin gives late July to early August as
      the sowing window.
    applicability:
      conditions: Matsumoto service-area summer-sown grain buckwheat; 2024 field bulletin. Calendar limited
        to elevations at or below 800 m; not a Japan-wide or protected-system recipe.
    evidence:
    - source_id: matsumoto-buck2024
      relation: supports
      locator: Page 2, section 3 適期播種
    quantity:
      property: calendar_applicability_maximum_elevation
      value: 800
      unit: m
      basis: Upper inclusive elevation boundary for this local calendar, not a species cultivation limit.
  - id: rate
    kind: recommendation
    statement: The regional seed rate is 4–5 kg per 10 a.
    applicability:
      conditions: Matsumoto service-area summer-sown grain buckwheat; 2024 field bulletin. Calendar limited
        to elevations at or below 800 m; not a Japan-wide or protected-system recipe.
    evidence:
    - source_id: matsumoto-buck2024
      relation: supports
      locator: Page 2, section 4 播種量
    quantity:
      property: seed_mass_rate
      min: 4
      max: 5
      unit: kg/10a
      basis: Summer-sown field grain crop; 10 a is 1000 square metres.
  - id: depth
    kind: recommendation
    statement: Aim for a sowing depth of 3–4 cm.
    applicability:
      conditions: Matsumoto service-area summer-sown grain buckwheat; 2024 field bulletin. Calendar limited
        to elevations at or below 800 m; not a Japan-wide or protected-system recipe.
    evidence:
    - source_id: matsumoto-buck2024
      relation: supports
      locator: Page 2, section 5 播種作業
    quantity:
      property: sowing_depth
      min: 3
      max: 4
      unit: cm
      basis: Local summer field sowing target.
  - id: rows
    kind: descriptive
    statement: The bulletin discusses row sowing at about 30 cm between rows.
    applicability:
      conditions: Matsumoto service-area summer-sown grain buckwheat; 2024 field bulletin. Calendar limited
        to elevations at or below 800 m; not a Japan-wide or protected-system recipe.
    evidence:
    - source_id: matsumoto-buck2024
      relation: supports
      locator: Page 2, section 6 雑草対策
    quantity:
      property: between_row_spacing
      value: 30
      unit: cm
      basis: Approximate row context for its weed-management discussion, not a tested optimum.
  relations:
  - predicate: applies_to
    target: /crops/buckwheat.md
---

# Sow summer buckwheat in the Matsumoto context

Use this branch for identified common buckwheat grown for grain. Confirm local cultivar, seed-lot germination, elevation, field history, soil-test nutrition and a water/drainage plan before sowing. The source does not name a cultivar or establish permission to obtain restricted seed. The [Shinano No. 1 profile](../cultivars/buckwheat-shinano-no1.md) offers separate material evidence, not proof it was used in this bulletin. Arrange harvesting and measured drying before allocating the plot.

## Check locality and prepare the field

<a id="season"></a>For Matsumoto sites at or below 800 m, the bulletin gives late July to early August as the sowing window.[^matsumoto-buck2024]

Check the current local season with the support centre. This historical regional window does not set a date for Osaka, other elevations or another hemisphere.

<a id="drainage"></a>The Matsumoto bulletin calls for perimeter and, where needed, internal field drainage channels.[^matsumoto-buck2024]

<a id="level"></a>Prepare a level seedbed to avoid uneven sowing depth and water-holding depressions.[^matsumoto-buck2024]

Plan an effective drainage outlet before making channels; the bulletin gives no universal channel dimensions. Inspect low spots and the prepared sowing layer rather than assuming surface levelling alone resolves drainage. A small garden adaptation requires its own workable outlet and soil preparation.

## Measure and sow

<a id="rate"></a>The regional seed rate is 4–5 kg per 10 a.[^matsumoto-buck2024]

<a id="depth"></a>Aim for a sowing depth of 3–4 cm.[^matsumoto-buck2024]

<a id="rows"></a>The bulletin discusses row sowing at about 30 cm between rows.[^matsumoto-buck2024]

For a measured small plot, 4–5 kg/10 a converts arithmetically to 4–5 g/m² because 10 a = 1000 m². This conversion is not a tested hand-sowing result or plants-per-container count. Editorial adaptation: weigh the lot for the selected area, mark the rows, distribute seed, cover to the target depth and check actual placement at several positions. Do not combine this rate with the Ontario depth without a new local decision.

## Follow establishment

Record sowing date, material, weather and emergence pattern. If emergence is patchy, compare failed spots with the planted depth, shallow dry areas and wet depressions. The bulletin identifies both excessively deep sowing and shallow or insufficiently firm sowing in hot dry conditions as causes of uneven emergence.[^matsumoto-buck2024] Check conditions before resowing; no fixed irrigation volume, pressure for firming or emergence deadline is supplied. Obtain local assessment if the reason remains unclear, then record the action and subsequent stand.

This task does not transfer the bulletin’s conditional weed-control statement into a promise of weed-free growth. Establish nutrition from the actual soil and field history; no fertilizer-product dose or pesticide treatment is added here. The broader [care page](care-for-buckwheat.md) retains separate regional guidance, not an automatically combined Matsumoto recipe. The [Matsumoto combine cue](harvest-buckwheat.md#matsumoto-combine) is a distinct harvest operation, not a validated hand-cutting threshold.

[Crop](../crops/buckwheat.md) · [Regional choices](../guides/buckwheat-grain-and-regions.md) · [Sources](../sources/buckwheat-research.md).

[^matsumoto-buck2024]: [Matsumoto Agricultural and Rural Support Center — 夏まき そば栽培のポイント (Summer-sown buckwheat cultivation points), 19 July 2024](https://www.pref.nagano.lg.jp/matuchi/nosei-aec/kannai/documents/r6soba.pdf).
