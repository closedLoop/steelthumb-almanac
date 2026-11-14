---
type: Procedure
title: Collect black-pepper spikes by intended use
description: Fresh green and black-pepper processing endpoints kept separate.
status: draft
sources:
- id: sg-pepper
  title: GardeningSG — Common Pepper, 17 August 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/common-pepper/
- id: iisr-gap
  title: ICAR-IISR — Good Agricultural Practices for Black Pepper, 2026
  resource: https://www.spices.res.in/storage/app/public/media/Good_Agricultural_Practices_for_Black_Pepper__11_.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: green-use
    kind: recommendation
    statement: For green pepper use, GardeningSG selects green fruits that fill out the spike.
    applicability:
      conditions: Fresh immature fruit; not canned or shelf-stable green pepper.
    evidence:
    - source_id: sg-pepper
      relation: supports
      locator: Harvesting
  - id: black-use
    kind: recommendation
    statement: For black pepper, IISR selects mature spikes with one or two berries starting to turn yellow
      to red.
    applicability:
      conditions: Black-pepper processing endpoint, not fully ripe white-pepper route.
    evidence:
    - source_id: iisr-gap
      relation: supports
      locator: Printed page 30 — Table 5, Black pepper row
    quantity:
      property: color_changing_berries
      unit: count
      min: 1
      max: 2
      basis: Berries per mature spike at the stated harvest cue.
  - id: pick
    kind: recommendation
    statement: Nip off the selected spikes by hand and collect them in clean bags.
    applicability:
      conditions: Physical spike harvest before processing.
    evidence:
    - source_id: iisr-gap
      relation: supports
      locator: Printed page 30 — opening paragraph
  relations:
  - predicate: applies_to
    target: /crops/black-pepper.md
---

# Collect black-pepper spikes by intended use

<a id="green-use"></a>
For green pepper use, GardeningSG selects green fruits that fill out the spike.[^sg-pepper]

<a id="black-use"></a>
For black pepper, IISR selects mature spikes with one or two berries starting to turn yellow to red.[^iisr-gap]

<a id="pick"></a>
Nip off the selected spikes by hand and collect them in clean bags.[^iisr-gap]

Have a bearing authenticated plant, clean collection vessels and an intended use. Editorial sequence: inspect representative spikes, choose the matching color/development cue, detach the spike without pulling the supporting vine, and record date, purpose and quantity. Keep damaged or soil-contaminated fruit separate for assessment. Do not collect all spikes merely because one has changed color.

The Singapore guide's opening and harvest paragraphs use conflicting stages for black pepper. This procedure selects IISR's explicit product-specific cue; it does not equate fully red fruit, immature green fruit and the onset of color change. First bearing after seed sowing is also distinct from the flower-to-fruit interval.

Collection is not a preservation process. Drying, moisture measurement, hygienic cleaning, white-pepper retting, brining, canning and storage need separate evidence-backed procedures. No shelf life or safe processing endpoint is inferred from color alone. [Pot care](grow-black-pepper-vine-in-a-pot.md) · [Field care](establish-black-pepper-on-living-supports.md) · [Crop hub](../crops/black-pepper.md).


[^sg-pepper]: [GardeningSG — Common Pepper, 17 August 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/common-pepper/).
[^iisr-gap]: [ICAR-IISR — Good Agricultural Practices for Black Pepper, 2026](https://www.spices.res.in/storage/app/public/media/Good_Agricultural_Practices_for_Black_Pepper__11_.pdf).
