---
type: Procedure
title: Grow and harvest a Mori enoki kit
description: Leaflet-specific setup, casing, cool conditions and harvest, with website differences retained.
status: draft
sources:
- id: mori-enoki-leaflet
  title: Mori Sangyo — もりのえのきたけ農園, illustrated leaflet; revision unspecified, hosted by Hyogo Forest
  resource: https://www.hyogoforest.or.jp/koubai/material/saibai.pdf
- id: fda-enoki
  title: FDA — Sun Hong enoki advisory, updated 27 January 2023; general cooking advice in Audience
  resource: https://www.fda.gov/food/alerts-advisories-safety-information/fda-advises-restaurants-and-retailers-not-serve-or-sell-and-consumers-not-eat-product-labeled-sun
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: temperature
    kind: recommendation
    statement: Use 10–18°C growing conditions and night minima at or below 15°C for pin initiation.
    applicability:
      conditions: Mori no Enokitake Nouen illustrated kit route, PDF page 6; not other mushrooms, Kinokkusu
        blocks or commercial bottle cultivation.
    evidence:
    - source_id: mori-enoki-leaflet
      relation: supports
      locator: PDF page 6, step 5 and condition notes
    quantity:
      property: kit_growing_temperature
      unit: degC
      min: 10
      max: 18
      basis: Enoki kit; night-minimum threshold stated separately
  - id: open
    kind: recommendation
    statement: Retain the inner culture bag and cut it about 5 cm above the block.
    applicability:
      conditions: Mori no Enokitake Nouen illustrated kit route, PDF page 6; not other mushrooms, Kinokkusu
        blocks or commercial bottle cultivation.
    evidence:
    - source_id: mori-enoki-leaflet
      relation: supports
      locator: PDF page 6, step 1
    quantity:
      property: bag_cut_height
      unit: cm
      value: 5
      basis: Above block top
  - id: scrape
    kind: recommendation
    statement: If pins are absent, scrape away the top white film; existing pins bypass scraping.
    applicability:
      conditions: Mori no Enokitake Nouen illustrated kit route, PDF page 6; not other mushrooms, Kinokkusu
        blocks or commercial bottle cultivation.
    evidence:
    - source_id: mori-enoki-leaflet
      relation: supports
      locator: PDF page 6, step 2
  - id: soak
    kind: recommendation
    statement: Hold water on the top for about 30 minutes, then drain it.
    applicability:
      conditions: Mori no Enokitake Nouen illustrated kit route, PDF page 6; not other mushrooms, Kinokkusu
        blocks or commercial bottle cultivation.
    evidence:
    - source_id: mori-enoki-leaflet
      relation: supports
      locator: PDF page 6, step 2
    quantity:
      property: top_soak_duration
      unit: minute
      value: 30
      basis: Retained inner bag; not whole-block immersion
  - id: case
    kind: recommendation
    statement: Moisten and drain supplied akadama, then spread it 1–2 cm deep across the top.
    applicability:
      conditions: Mori no Enokitake Nouen illustrated kit route, PDF page 6; not other mushrooms, Kinokkusu
        blocks or commercial bottle cultivation.
    evidence:
    - source_id: mori-enoki-leaflet
      relation: supports
      locator: PDF page 6, step 3
    quantity:
      property: casing_depth
      unit: cm
      min: 1
      max: 2
      basis: Supplied kit akadama
  - id: outer
    kind: recommendation
    statement: Place the bagged block inside the outer growing bag, leaving that bag roughly half open.
    applicability:
      conditions: Mori no Enokitake Nouen illustrated kit route, PDF page 6; not other mushrooms, Kinokkusu
        blocks or commercial bottle cultivation.
    evidence:
    - source_id: mori-enoki-leaflet
      relation: supports
      locator: PDF page 6, steps 4–5
  - id: mist
    kind: recommendation
    statement: Mist as casing dries and pales; the leaflet suggests roughly one or two daily applications.
    applicability:
      conditions: Mori no Enokitake Nouen illustrated kit route, PDF page 6; not other mushrooms, Kinokkusu
        blocks or commercial bottle cultivation.
    evidence:
    - source_id: mori-enoki-leaflet
      relation: supports
      locator: PDF page 6, step 4
    quantity:
      property: approximate_misting_frequency
      unit: event/day
      min: 1
      max: 2
      basis: Drying-dependent estimate; no fixed water volume
  - id: harvest
    kind: recommendation
    statement: When caps begin opening, cut close to the block and remove adhering soil.
    applicability:
      conditions: Mori no Enokitake Nouen illustrated kit route, PDF page 6; not other mushrooms, Kinokkusu
        blocks or commercial bottle cultivation.
    evidence:
    - source_id: mori-enoki-leaflet
      relation: supports
      locator: PDF page 6, step 6
  - id: repeat
    kind: recommendation
    statement: After harvest, continue the same moisture care while waiting for possible further pinning.
    applicability:
      conditions: Mori no Enokitake Nouen illustrated kit route, PDF page 6; not other mushrooms, Kinokkusu
        blocks or commercial bottle cultivation.
    evidence:
    - source_id: mori-enoki-leaflet
      relation: supports
      locator: PDF page 6, step 6
  - id: cook
    kind: recommendation
    statement: Cook enoki thoroughly; this advice is not a way to salvage recalled or potentially contaminated
      mushrooms.
    applicability:
      conditions: General FDA enoki cooking advice; not evidence that this Mori kit is contaminated or
        implicated in the historical alert.
    evidence:
    - source_id: fda-enoki
      relation: supports
      locator: Audience, second bullet
  relations:
  - predicate: applies_to
    target: ../crops/enoki-cultivated.md
---

# Grow and harvest a Mori enoki kit

## Match the kit before setup

Start with labeled [cultivated enoki](../crops/enoki-cultivated.md), supplied casing and both bags matching Mori's illustrated leaflet. Have scissors, spoon, water, mister and temperature measurements. Retain the delivered directions: the supplier web page differs from this leaflet on opening, watering and restart. If your instructions differ, resolve the appropriate version with Mori before combining steps.

## Establish and maintain

<a id="temperature"></a>
Use 10–18°C growing conditions and night minima at or below 15°C for pin initiation.[^mori-enoki-leaflet]

<a id="open"></a>
Retain the inner culture bag and cut it about 5 cm above the block.[^mori-enoki-leaflet]

<a id="scrape"></a>
If pins are absent, scrape away the top white film; existing pins bypass scraping.[^mori-enoki-leaflet]

<a id="soak"></a>
Hold water on the top for about 30 minutes, then drain it.[^mori-enoki-leaflet]

<a id="case"></a>
Moisten and drain supplied akadama, then spread it 1–2 cm deep across the top.[^mori-enoki-leaflet]

<a id="outer"></a>
Place the bagged block inside the outer growing bag, leaving that bag roughly half open.[^mori-enoki-leaflet]

<a id="mist"></a>
Mist as casing dries and pales; the leaflet suggests roughly one or two daily applications.[^mori-enoki-leaflet]

Editorial check: inspect for pins before scraping, keep the inner bag around the block and distinguish it from the partly open outer bag. Record setup date and actual day/night conditions. An air reading is not a substrate sterilization temperature. Do not use nameko's temperature limit or invent CO₂/light settings for a commercial long-stem crop.

If no pins appear, review cool-night exposure, casing moisture and the supplied bag arrangement with the supplier. Record these observations before assuming the culture has failed. For unexpected growth, odor or deterioration, withhold food use pending assessment; this reference does not identify contaminants by appearance or prescribe salvage.

## Harvest and food handoff

<a id="harvest"></a>
When caps begin opening, cut close to the block and remove adhering soil.[^mori-enoki-leaflet]

<a id="repeat"></a>
After harvest, continue the same moisture care while waiting for possible further pinning.[^mori-enoki-leaflet]

<a id="cook"></a>
Cook enoki thoroughly; this advice is not a way to salvage recalled or potentially contaminated mushrooms.[^fda-enoki]

Use clean cutting tools and retain actual harvest date/mass in the grow record. The source also permits pulling from the lower stem; the cut option is selected here. Harvest cues do not identify an unknown mushroom. Obtain reliable identification for unexpected fruit bodies.

A brief rinse or placement on hot food is not documented here as an adequate cooking process. Use the separate [fresh-enoki handling and cooking task](handle-cook-fresh-enoki.md) for source-specific boiling and temperature/time instructions. The kit leaflet itself does not establish thermal validation, storage or preservation. No current recall status or current product availability is asserted.

For later flushes, follow the matching delivered instructions. The supplier web page removes casing and re-scrapes the block, while this leaflet continues moisture care; neither becomes a silent amendment to the other. [Inspected sources and version limits](../sources/enoki-research.md).


[^mori-enoki-leaflet]: [Mori Sangyo — もりのえのきたけ農園, illustrated leaflet; revision unspecified, hosted by Hyogo Forest](https://www.hyogoforest.or.jp/koubai/material/saibai.pdf).
[^fda-enoki]: [FDA — Sun Hong enoki advisory, updated 27 January 2023; general cooking advice in Audience](https://www.fda.gov/food/alerts-advisories-safety-information/fda-advises-restaurants-and-retailers-not-serve-or-sell-and-consumers-not-eat-product-labeled-sun).
