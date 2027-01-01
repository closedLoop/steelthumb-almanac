---
type: Procedure
title: Harvest and thresh finger millet
description: Collect mature heads and distinguish threshing readiness from unresolved storage conditions.
status: draft
sources:
- id: tnau-finger
  title: TNAU Agritech — Crop Production, Ragi
  resource: https://agritech.tnau.ac.in/agriculture/millets_ragi.html
- id: nasarri-finger
  title: Wanyera et al. — NaSARRI Finger Millet Production Guide (Zenodo record dated 2021)
  resource: https://zenodo.org/records/13889222
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: first-maturity
    kind: recommendation
    statement: TNAU starts harvest when the main-shoot head and half the crop’s heads are brown.
    applicability:
      conditions: Indian guidance; applying this cue to the Ugandan route is an untested regional transfer.
    evidence:
    - source_id: tnau-finger
      relation: supports
      locator: V. Harvesting — Decide when to harvest
    quantity:
      property: brown_head_fraction_at_first_harvest
      unit: '%'
      value: 50
      basis: Together with brown main-shoot head; not 50% grain moisture.
  - id: cut
    kind: recommendation
    statement: NaSARRI describes harvesting by hand with small knives.
    applicability:
      conditions: NaSARRI Uganda field guide; rain-onset, direct-sown grain crop.
    evidence:
    - source_id: nasarri-finger
      relation: supports
      locator: PDF page 2, Harvesting
  - id: thresh
    kind: recommendation
    statement: TNAU dries heads to 15% seed moisture before bamboo-stick or mechanical threshing.
    applicability:
      conditions: Indian postharvest guidance, distinct from final storage drying.
    evidence:
    - source_id: tnau-finger
      relation: supports
      locator: V. Harvesting — i. Threshing
    quantity:
      property: head_threshed_seed_moisture
      unit: '%'
      value: 15
      basis: Moisture of seed in dried heads; source does not state wet/dry mass basis.
  - id: uganda-storage
    kind: recommendation
    statement: NaSARRI gives about 13% moisture after sun-drying for storage.
    applicability:
      conditions: NaSARRI Uganda field guide; rain-onset, direct-sown grain crop.
    evidence:
    - source_id: nasarri-finger
      relation: supports
      locator: PDF page 2, Storage
    quantity:
      property: storage_moisture
      unit: '%'
      value: 13
      basis: Approximate source endpoint; no mass basis, meter method or guaranteed duration given.
  - id: india-storage
    kind: recommendation
    statement: TNAU gives 10% moisture for grain-purpose storage.
    applicability:
      conditions: Indian food-grain storage guidance; distinct from seed-purpose chemical treatment.
    evidence:
    - source_id: tnau-finger
      relation: supports
      locator: V. Harvesting — Protection from storage pests, Grain purpose
    quantity:
      property: storage_moisture
      unit: '%'
      value: 10
      basis: Grain moisture; not room relative humidity or household drying time.
  relations:
  - predicate: applies_to
    target: /crops/finger-millet.md
---

# Harvest and thresh finger millet

Arrange clean collection and drying surfaces, a suitable threshing implement or machine, a way to contain separated grain and access to moisture measurement appropriate to finger millet. Identify food-purpose and planting-seed lots separately. The route does not supply a calibrated home moisture meter or sample protocol.

<a id="first-maturity"></a>
TNAU starts harvest when the main-shoot head and half the crop’s heads are brown.[^tnau-finger]

<a id="cut"></a>
NaSARRI describes harvesting by hand with small knives.[^nasarri-finger]

<a id="thresh"></a>
TNAU dries heads to 15% seed moisture before bamboo-stick or mechanical threshing.[^tnau-finger]

<a id="uganda-storage"></a>
NaSARRI gives about 13% moisture after sun-drying for storage.[^nasarri-finger]

<a id="india-storage"></a>
TNAU gives 10% moisture for grain-purpose storage.[^tnau-finger]

Editorial work sequence: inspect maturity across the plot, cut the selected brown heads and retain immature ones for reassessment. NaSARRI supplies the hand-harvest action but not this numerical maturity cue. Using TNAU's cue and threshing direction with Ugandan establishment is a disclosed synthesis that still needs local confirmation. No fixed second-harvest date or induced-maturation heap is adopted for an unspecified cultivar and climate.

Dry the heads and arrange measurement of seed moisture before the selected threshing operation. For hand threshing, use the supported bamboo-stick method over the collection surface; for a machine use its own settings and operating instructions. Inspect output for retained grain and excessive breakage. Winnow and clean the separated grain as described by TNAU.[^tnau-finger] Follow the [blast handling boundary](care-for-finger-millet.md#diseased-thresh) for suspect plants rather than dispersing them during ordinary processing.

<a id="storage-boundary"></a>
## Storage is not completed by threshing

The two final moisture endpoints differ and the inspected sources do not resolve the tradeoff for a given household's duration, climate and packaging. Do not average them or mistake the threshing endpoint for the storage endpoint. Obtain a grain service's moisture method and food-lot acceptance criteria before selecting a storage protocol. Record the method, reading and packaging decision; no shelf-life guarantee follows from these pages.

A [flour-porridge cooking task](cook-finger-millet-porridge.md) is now available. Milling, malting, nutrient composition and handling mold-damaged food remain separate research topics. No seed-treatment chemical is recommended for food grain. [Crop](../crops/finger-millet.md) · [Sources](../sources/finger-millet-research.md).


[^tnau-finger]: [TNAU Agritech — Crop Production, Ragi](https://agritech.tnau.ac.in/agriculture/millets_ragi.html).
[^nasarri-finger]: [Wanyera et al. — NaSARRI Finger Millet Production Guide (Zenodo record dated 2021)](https://zenodo.org/records/13889222).
