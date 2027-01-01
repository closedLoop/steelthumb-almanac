---
type: Guide
title: Plan a Polish redcurrant ground planting
description: Soil-test method, free-standing layout and distinct sensor and wetting
  depths.
status: draft
sources:
- id: dodr-2021
  title: Magdalena Kuryś / DODR — Zakładanie plantacji porzeczki (Wrocław, 2021)
  resource: https://dodr.pl/sites/default/files/userfiles/contents/publikacje/159/zakladanie-plantacji-porzeczki.pdf
- id: inhort-2016
  title: Instytut Ogrodnictwa — Metodyka integrowanej ochrony porzeczki, adviser edition
    (2013, updated 2016)
  resource: https://www.agrofagi.com.pl/plik,915,metodyka-integrowanej-ochrony-porzeczki-materialy-dla-doradcow.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ph
    kind: recommendation
    statement: DODR gives a soil pH target of 6.2–6.7 measured in KCl.
    applicability:
      conditions: Attributed Polish ground-currant guidance applied here to redcurrant
        planning; not a named-cultivar trial or container/soilless protocol.
    evidence:
    - source_id: dodr-2021
      relation: supports
      locator: PDF page 3, Wymagania glebowe
    quantity:
      property: soil_ph
      unit: pH
      min: 6.2
      max: 6.7
      basis: KCl extraction, not an unspecified water-extraction or substrate reading.
  - id: layout
    kind: recommendation
    statement: DODR lists 2.0 × 2.0 m as one free-standing currant-bush layout.
    applicability:
      conditions: Attributed Polish ground-currant guidance applied here to redcurrant
        planning; not a named-cultivar trial or container/soilless protocol.
    evidence:
    - source_id: dodr-2021
      relation: supports
      locator: PDF page 3, Sadzenie krzewów
    quantity:
      property: square_bush_spacing
      unit: m
      value: 2
      basis: Both dimensions of one free-standing alternative; cultivar adjustment
        required.
  - id: sensor
    kind: recommendation
    statement: The institute places soil-moisture sensors or tensiometers 15–20 cm
      deep; for drip systems, about 15–20 cm from an emitter along the row.
    applicability:
      conditions: Attributed Polish ground-currant guidance applied here to redcurrant
        planning; not a named-cultivar trial or container/soilless protocol.
    evidence:
    - source_id: inhort-2016
      relation: supports
      locator: Printed page 7, section 2.5 continuation
    quantity:
      property: sensor_depth
      unit: cm
      min: 15
      max: 20
      basis: Depth below soil surface; separate horizontal emitter offset of about
        15–20 cm along the row is also specified.
  - id: wetting
    kind: recommendation
    statement: The institute advises wetting the currant root zone to approximately
      30–40 cm depth.
    applicability:
      conditions: Attributed Polish ground-currant guidance applied here to redcurrant
        planning; not a named-cultivar trial or container/soilless protocol.
    evidence:
    - source_id: inhort-2016
      relation: supports
      locator: Printed page 7, Nawadnianie kroplowe, closing paragraphs
    quantity:
      property: soil_wetting_depth
      unit: cm
      min: 30
      max: 40
      basis: Approximate ground root-zone wetting depth, not irrigation volume, sensor
        depth or pot height.
---

# Plan a Polish redcurrant ground planting

Use this guide to prepare a soil, layout and water-monitoring plan for identified [redcurrant](../crops/redcurrant.md) bushes. It translates selected Polish ground-currant advice into questions for a local nursery and soil laboratory. A separately attributed [household planting task](../procedures/plant-redcurrant-polish-ground.md) is available; this guide is not a complete irrigation procedure.

## Soil test and bush form

<a id="ph"></a>
DODR gives a soil pH target of 6.2–6.7 measured in KCl.[^dodr-2021]

Retain the laboratory extraction method with the result. Do not use an unqualified meter reading to calculate a lime dose from this range. Ask the laboratory for a crop- and soil-specific interpretation before choosing amendments; this guide provides no conversion between pH methods or amendment rate.

<a id="layout"></a>
DODR lists 2.0 × 2.0 m as one free-standing currant-bush layout.[^dodr-2021]

The leaflet separately treats trellised and machine-harvest layouts and says to adjust spacing for cultivar.[^dodr-2021] Use the stated square alternative only as a provisional free-standing plan. Confirm mature cultivar size, access and training form with the nursery before marking planting positions. Do not borrow a machine-row density merely because it appears in the same document.

## Monitor the ground water profile

<a id="sensor"></a>
The institute places soil-moisture sensors or tensiometers 15–20 cm deep; for drip systems, about 15–20 cm from an emitter along the row.[^inhort-2016]

<a id="wetting"></a>
The institute advises wetting the currant root zone to approximately 30–40 cm depth.[^inhort-2016]

These are different measurements: a sensor location does not itself prove the whole rooting zone has been wetted. The institute warns against prolonged root-zone flooding.[^inhort-2016]

Editorial commissioning workflow: record soil type, planting age, sensor depth and distance from the outlet; use the instrument’s installation and calibration instructions. Compare readings before and after an observed irrigation with a soil-profile check at the intended rooting depth. If the sensor changes but deeper soil remains dry, inspect the wetted pattern and outlet operation before deciding on a longer run. If water stands or the profile remains saturated, investigate drainage before applying more. Recheck the profile after any adjustment and retain the observation separately from the proposed explanation.

No trigger tension, volumetric-water threshold, emitter flow, duration or liters per bush is established here. Obtain those values for the actual soil, instrument and system before automating irrigation. These ground depths do not define container dimensions or hydroponic settings.

## Choose the rest of the route explicitly

Existing [planting](../procedures/plant-redcurrant.md), [care](../procedures/care-for-redcurrant.md), [pruning](../procedures/prune-redcurrant.md) and [harvest](../procedures/harvest-redcurrant.md) pages retain Ontario/UK branches. Reading this guide does not turn those branches into a tested Polish production package. Use the household task for its scoped planting depth/timing and initial cut; resolve local stock, establishment watering, nutrition and continuing training separately. Cultivar performance, containers, winter protection and protected systems remain open. [Source inspection and differences](../sources/redcurrant-polish-ground-research.md).

[^dodr-2021]: [Magdalena Kuryś / DODR — Zakładanie plantacji porzeczki (Wrocław, 2021)](https://dodr.pl/sites/default/files/userfiles/contents/publikacje/159/zakladanie-plantacji-porzeczki.pdf).

[^inhort-2016]: [Instytut Ogrodnictwa — Metodyka integrowanej ochrony porzeczki, adviser edition (2013, updated 2016)](https://www.agrofagi.com.pl/plik,915,metodyka-integrowanej-ochrony-porzeczki-materialy-dla-doradcow.pdf).

