---
type: Procedure
title: Grow and harvest a Mori nameko kit
description: Illustrated supplier route for a cased nameko kit, distinct from uncased seasonal blocks.
status: draft
sources:
- id: mori-nameko-kit
  title: Mori Sangyo — もりのなめこ農園 illustrated instructions, hosted by Hyogo Forest; date unspecified
  resource: https://www.hyogoforest.or.jp/koubai/material/saibai.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: temperature
    kind: recommendation
    statement: Use a site maintaining 10–15°C, with night minima at or below 10°C for pin initiation.
    applicability:
      conditions: Mori no Nameko Nouen kit in the inspected leaflet, including supplied casing and outer
        bag. Not Kinokkusu blocks or outdoor logs; confirm instructions match delivered kit.
    evidence:
    - source_id: mori-nameko-kit
      relation: supports
      locator: PDF page 10, step 5 and conditions notes
    quantity:
      property: kit_growing_temperature
      unit: degC
      min: 10
      max: 15
      basis: Mori kit daytime growing conditions; night minimum at or below 10°C specified separately
  - id: open
    kind: recommendation
    statement: Keep the block in its culture bag; cut that bag about 5 cm above the block.
    applicability:
      conditions: Mori no Nameko Nouen kit in the inspected leaflet, including supplied casing and outer
        bag. Not Kinokkusu blocks or outdoor logs; confirm instructions match delivered kit.
    evidence:
    - source_id: mori-nameko-kit
      relation: supports
      locator: PDF page 10, step 1
    quantity:
      property: bag_cut_height
      unit: cm
      value: 5
      basis: Above block top, not cut depth into substrate
  - id: scrape
    kind: recommendation
    statement: Unless small pins are already present, scrape the top white film to expose brown substrate.
    applicability:
      conditions: Mori no Nameko Nouen kit in the inspected leaflet, including supplied casing and outer
        bag. Not Kinokkusu blocks or outdoor logs; confirm instructions match delivered kit.
    evidence:
    - source_id: mori-nameko-kit
      relation: supports
      locator: PDF page 10, step 2
  - id: soak
    kind: recommendation
    statement: Hold water on the block top for about 30 minutes, then drain remaining water.
    applicability:
      conditions: Mori no Nameko Nouen kit in the inspected leaflet, including supplied casing and outer
        bag. Not Kinokkusu blocks or outdoor logs; confirm instructions match delivered kit.
    evidence:
    - source_id: mori-nameko-kit
      relation: supports
      locator: PDF page 10, step 2
    quantity:
      property: surface_soak_duration
      unit: minute
      value: 30
      basis: Top watering within retained culture bag; not whole-block immersion
  - id: case
    kind: recommendation
    statement: Moisten and drain the supplied akadama, then cover the block top with a 1–2 cm layer.
    applicability:
      conditions: Mori no Nameko Nouen kit in the inspected leaflet, including supplied casing and outer
        bag. Not Kinokkusu blocks or outdoor logs; confirm instructions match delivered kit.
    evidence:
    - source_id: mori-nameko-kit
      relation: supports
      locator: PDF page 10, step 3
    quantity:
      property: casing_depth
      unit: cm
      min: 1
      max: 2
      basis: Supplied akadama across block top
  - id: outer
    kind: recommendation
    statement: Put the bagged block into the supplied outer growing bag and keep its top roughly half
      open.
    applicability:
      conditions: Mori no Nameko Nouen kit in the inspected leaflet, including supplied casing and outer
        bag. Not Kinokkusu blocks or outdoor logs; confirm instructions match delivered kit.
    evidence:
    - source_id: mori-nameko-kit
      relation: supports
      locator: PDF page 10, steps 4–5
  - id: mist
    kind: recommendation
    statement: Mist when casing becomes dry and pale, maintaining moist casing; the leaflet suggests roughly
      one or two applications daily.
    applicability:
      conditions: Mori no Nameko Nouen kit in the inspected leaflet, including supplied casing and outer
        bag. Not Kinokkusu blocks or outdoor logs; confirm instructions match delivered kit.
    evidence:
    - source_id: mori-nameko-kit
      relation: supports
      locator: PDF page 10, step 4
    quantity:
      property: approximate_daily_misting_frequency
      unit: event/day
      min: 1
      max: 2
      basis: Mori kit estimate tied to drying casing, not fixed water volume
  - id: ready
    kind: recommendation
    statement: Harvest as caps enlarge and the membrane underneath breaks.
    applicability:
      conditions: Mori no Nameko Nouen kit in the inspected leaflet, including supplied casing and outer
        bag. Not Kinokkusu blocks or outdoor logs; confirm instructions match delivered kit.
    evidence:
    - source_id: mori-nameko-kit
      relation: supports
      locator: PDF page 10, step 6
  - id: cut
    kind: recommendation
    statement: Cut stems at their base with scissors or a craft knife and remove adhering soil before
      eating.
    applicability:
      conditions: Mori no Nameko Nouen kit in the inspected leaflet, including supplied casing and outer
        bag. Not Kinokkusu blocks or outdoor logs; confirm instructions match delivered kit.
    evidence:
    - source_id: mori-nameko-kit
      relation: supports
      locator: PDF page 10, step 6
  - id: repeat
    kind: recommendation
    statement: After harvest, resume the same moisture care; another crop may develop following a rest
      period.
    applicability:
      conditions: Mori no Nameko Nouen kit in the inspected leaflet, including supplied casing and outer
        bag. Not Kinokkusu blocks or outdoor logs; confirm instructions match delivered kit.
    evidence:
    - source_id: mori-nameko-kit
      relation: supports
      locator: PDF page 10, step 6
  relations:
  - predicate: applies_to
    target: ../crops/nameko.md
---

# Grow and harvest a Mori nameko kit

## Match the product

Use an identified [nameko](../crops/nameko.md) Mori no Nameko Nouen kit matching the inspected leaflet: colonized block in its culture bag, separate outer growing bag and supplied akadama casing. Retain the lot and instructions; if packaging or directions differ, resolve that with the supplier first. Have clean cutting tools, a spoon, water, a mister and temperature measurements. This task starts with a prepared block, not raw substrate or spawn.

## Set up

<a id="temperature"></a>
Use a site maintaining 10–15°C, with night minima at or below 10°C for pin initiation.[^mori-nameko-kit]

<a id="open"></a>
Keep the block in its culture bag; cut that bag about 5 cm above the block.[^mori-nameko-kit]

<a id="scrape"></a>
Unless small pins are already present, scrape the top white film to expose brown substrate.[^mori-nameko-kit]

<a id="soak"></a>
Hold water on the block top for about 30 minutes, then drain remaining water.[^mori-nameko-kit]

<a id="case"></a>
Moisten and drain the supplied akadama, then cover the block top with a 1–2 cm layer.[^mori-nameko-kit]

<a id="outer"></a>
Put the bagged block into the supplied outer growing bag and keep its top roughly half open.[^mori-nameko-kit]

Editorial handling sequence: check for existing pins before scraping. The source tells readers to skip scraping when pins are already present and begin with its watering stage. Keep the inner bag around the block throughout setup; the outer bag serves a different role. Do not substitute Kinokkusu's cap-loosening and later bag-removal sequence.

## Care, harvest and follow-up

<a id="mist"></a>
Mist when casing becomes dry and pale, maintaining moist casing; the leaflet suggests roughly one or two applications daily.[^mori-nameko-kit]

<a id="ready"></a>
Harvest as caps enlarge and the membrane underneath breaks.[^mori-nameko-kit]

<a id="cut"></a>
Cut stems at their base with scissors or a craft knife and remove adhering soil before eating.[^mori-nameko-kit]

<a id="repeat"></a>
After harvest, resume the same moisture care; another crop may develop following a rest period.[^mori-nameko-kit]

If pins are absent, log both daytime and nighttime temperatures, casing condition and bag opening before changing care. Confirm the kit experienced the specified cool-night condition with the supplier. A missing pinning date alone does not prove contamination or a dead culture. For unexpected growth, odor or deterioration, stop food use and ask the supplier to assess the actual kit; this reference is not a contaminant-identification key.

Harvest timing is a development cue for this kit, not a species-identification test. Keep unexpected mushrooms separate pending reliable identification. Record actual harvest date/mass and later pinning separately; repeat flushes and yield are not guaranteed. The leaflet's cooked-recipe example on PDF page 9 boils nameko before combining it with grated daikon; this is a culinary example, not a quantified cooking or preservation validation. For a separately sourced culinary task, see [Yamagata-style nameko with daikon](prepare-nameko-daikon.md). It is not a Mori-tested recipe and establishes no raw-eating or kit-specific storage-life claim.

[Source and visual inspection](../sources/nameko-kit-research.md).


[^mori-nameko-kit]: [Mori Sangyo — もりのなめこ農園 illustrated instructions, hosted by Hyogo Forest; date unspecified](https://www.hyogoforest.or.jp/koubai/material/saibai.pdf).
