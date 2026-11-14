---
type: Procedure
title: Pick small-cardamom capsules for spice processing
description: Readiness-based repeat collection with separate curing requirements.
status: draft
sources:
- id: iisr-cardamom
  title: ICAR-IISR — Cardamom, Extension Pamphlet 2022/01, March 2022
  resource: https://spices.res.in/storage/app/public/pdfs/CARDAMOM/1ENG-2022.pdf
- id: nparks-cardamom
  title: NParks — Elettaria cardamomum
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/8/6/8648
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: maturity
    kind: recommendation
    statement: IISR selects physiologically mature capsules with dark-green rind and black seeds, before
      overripe splitting.
    applicability:
      conditions: Small-cardamom quality endpoint before curing.
    evidence:
    - source_id: iisr-cardamom
      relation: supports
      locator: Printed page 23 — Harvesting and processing
  - id: hand-pick
    kind: recommendation
    statement: Cardamom capsules are harvested by hand.
    applicability:
      conditions: Physical picking; this source uses broader immature terminology.
    evidence:
    - source_id: nparks-cardamom
      relation: supports
      locator: Ethnobotanical Uses — Food
  - id: repeat
    kind: recommendation
    statement: IISR describes repeat harvests at 15–30-day intervals.
    applicability:
      conditions: Producing southern-Indian plantations; inspect readiness at each pass.
    evidence:
    - source_id: iisr-cardamom
      relation: supports
      locator: Printed page 23 — Harvesting and processing
    quantity:
      property: harvest_interval
      unit: day
      min: 15
      max: 30
      basis: Repeat picking during bearing season; not time from planting.
  relations:
  - predicate: applies_to
    target: /crops/cardamom.md
---

# Pick small-cardamom capsules for spice processing

<a id="maturity"></a>
IISR selects physiologically mature capsules with dark-green rind and black seeds, before overripe splitting.[^iisr-cardamom]

<a id="hand-pick"></a>
Cardamom capsules are harvested by hand.[^nparks-cardamom]

<a id="repeat"></a>
IISR describes repeat harvests at 15–30-day intervals.[^iisr-cardamom]

Have a bearing authenticated plant, clean collection vessel and a processing plan. Editorial picking method: inspect capsule development along the flower panicles, sample a capsule to assess seed color, and detach ready capsules individually while leaving developing ones and the rooted clump. Record picking date, condition and quantity. Do not wait for every capsule on a panicle to reach the same stage.

The sources use “immature,” “ripe” and “physiologically mature” differently. This procedure follows IISR's observable rind/seed cue, without averaging those terms. Suvasini's [flower-to-fruit interval](../cultivars/kodagu-cardamom-suvasini.md#fruit-clock) is distinct from first bearing after planting and from the repeat-picking interval.

Inspect damaged or rotting capsules separately and seek diagnosis for repeated losses; appearance alone does not establish food safety. Collection is not completion of a shelf-stable spice: controlled drying, moisture measurement, hygiene, packaging and storage still require a supported procedure. The source catalogs differing curing descriptions; no casual sun-drying or household oven recipe is inferred here.

[Care and clump checks](establish-and-care-for-small-cardamom.md) · [Crop hub](../crops/cardamom.md).


[^iisr-cardamom]: [ICAR-IISR — Cardamom, Extension Pamphlet 2022/01, March 2022](https://spices.res.in/storage/app/public/pdfs/CARDAMOM/1ENG-2022.pdf).
[^nparks-cardamom]: [NParks — Elettaria cardamomum](https://www.nparks.gov.sg/florafaunaweb/flora/8/6/8648).
