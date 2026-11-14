---
type: Procedure
title: Dry upland rice paddy and prepare for milling
description: Nigerian paddy-drying reference with explicit moisture and mill-input gaps.
status: draft
sources:
- id: warda-upland
  title: 'S. O. Oikeh, F. E. Nwilene, T. A. Agunbiade, O. Oladimeji, O. Ajayi, M. Semon, H. Tsunematsu
    and H. Samejima — Growing upland rice: a production handbook, Africa Rice Center (WARDA), FAO-hosted
    copy'
  resource: https://www.fao.org/fileadmin/user_upload/ivc/docs/uplandrice.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: spread
    kind: recommendation
    statement: Spread paddy 2–3 cm thick on clean concrete, mats or tarpaulins, turning it periodically
      during drying.
    applicability:
      conditions: Africa Rice Center upland handbook, Nigerian production context; threshed paddy with
        hull retained. Publication date not confirmed. Grain moisture basis and storage duration are unspecified
        in the inspected passage; equipment and local conditions require qualification.
    evidence:
    - source_id: warda-upland
      relation: supports
      locator: Printed page 30, Drying, first bullet
    quantity:
      property: drying_layer_depth
      unit: cm
      min: 2
      max: 3
      basis: Thickness of threshed paddy with hull retained, not cut stalks or dehulled rice.
  - id: moisture
    kind: descriptive
    statement: The handbook gives 13–14% grain moisture as its drying target.
    applicability:
      conditions: Africa Rice Center upland handbook, Nigerian production context; threshed paddy with
        hull retained. Publication date not confirmed. Grain moisture basis and storage duration are unspecified
        in the inspected passage; equipment and local conditions require qualification.
    evidence:
    - source_id: warda-upland
      relation: supports
      locator: Printed page 30, Drying, first bullet
    quantity:
      property: grain_moisture
      unit: '%'
      min: 13
      max: 14
      basis: Source target for paddy; wet/dry basis and storage duration not explicitly stated, so confirm
        before operational use.
  - id: mill-lots
    kind: recommendation
    statement: Mill one rice variety at a time in a two-stage milling machine.
    applicability:
      conditions: Africa Rice Center upland handbook, Nigerian production context; threshed paddy with
        hull retained. Publication date not confirmed. Grain moisture basis and storage duration are unspecified
        in the inspected passage; equipment and local conditions require qualification.
    evidence:
    - source_id: warda-upland
      relation: supports
      locator: Printed page 32, Milling
  - id: milling-scope
    kind: descriptive
    statement: The handbook describes milling as removing the hull and then the bran from the brown-rice
      kernel.
    applicability:
      conditions: Africa Rice Center upland handbook, Nigerian production context; threshed paddy with
        hull retained. Publication date not confirmed. Grain moisture basis and storage duration are unspecified
        in the inspected passage; equipment and local conditions require qualification.
    evidence:
    - source_id: warda-upland
      relation: supports
      locator: Printed page 32, Milling, first bullet
  relations:
  - predicate: applies_to
    target: /crops/upland-rice.md
---

# Dry upland rice paddy and prepare for milling

## Purpose and prerequisites

Start with an identified, threshed and winnowed paddy lot, with hulls retained. Arrange a clean drying area and suitable weather or a locally supported mechanical dryer. Obtain a rice-calibrated moisture instrument and its instructions, and resolve a moisture target for the intended next use. This reference does not complete a storage or cooking protocol.

## Drying reference

<a id="spread"></a>
Spread paddy 2–3 cm thick on clean concrete, mats or tarpaulins, turning it periodically during drying.[^warda-upland]

<a id="moisture"></a>
The handbook gives 13–14% grain moisture as its drying target.[^warda-upland]

Use the [grain-moisture method](../methods/measure-grain-moisture.md) with the appropriate rice calibration and confirmed unit/basis. The handbook's percentage is preserved as a source statement, not an unconditional storage release test. Resolve its applicability with local postharvest guidance before relying on it.

The handbook describes both slower multi-day drying and a shorter bright-day option. Neither is a guaranteed duration across weather, initial moisture and grain loads. No fixed completion time is adopted. Editorial follow-up: retain sampling locations, readings, weather, rewetting and visible damage; investigate uneven results before moving the lot to storage or a mill.

## Arrange the milling step

<a id="mill-lots"></a>
Mill one rice variety at a time in a two-stage milling machine.[^warda-upland]

<a id="milling-scope"></a>
The handbook describes milling as removing the hull and then the bran from the brown-rice kernel.[^warda-upland]

Decide whether the intended product retains bran or removes it. The inspected source does not supply a complete home brown-rice dehulling method, roller gap, speed, feed rate or cultivar-specific setting. Obtain those from the mill operator or equipment manual and inspect a small lot for remaining hulls and breakage before processing the rest. Threshing, hull removal and bran removal are distinct stages; the earlier threshing instruction to retain hulls does not conflict with later milling.

Food-quality assessment, storage packaging/conditions and preparation remain unresolved. Parboiling is not prescribed here. [Crop](../crops/upland-rice.md) · [Harvest and threshing](harvest-upland-rice.md) · [Source limitations](../sources/upland-rice-research.md).


[^warda-upland]: [S. O. Oikeh, F. E. Nwilene, T. A. Agunbiade, O. Oladimeji, O. Ajayi, M. Semon, H. Tsunematsu and H. Samejima — Growing upland rice: a production handbook, Africa Rice Center (WARDA), FAO-hosted copy](https://www.fao.org/fileadmin/user_upload/ivc/docs/uplandrice.pdf).

A separate [Philippine drying and monitoring route](dry-rice-paddy-philippines.md) supplies additional guidance; its regional transfer and unresolved measurement inputs remain explicit.
