---
type: Procedure
title: Harvest and thresh Tamil Nadu paddy rice
description: Panicle and grain maturity checks followed by cutting and grain separation.
status: draft
sources:
- id: tnau-rice-harvest
  title: 'Tamil Nadu Agricultural University — Transplanted Puddled Lowland Rice: Harvesting; publication
    date unspecified'
  resource: https://agritech.tnau.ac.in/agriculture/agri_cropproduction_cereals_rice_tranpudlow_harvesting.html
- id: tnau-rice-postharvest
  title: 'Tamil Nadu Agricultural University — Paddy Expert System: Post Harvest Technology; publication
    date unspecified'
  resource: https://agritech.tnau.ac.in/expert_system/paddy/phtc.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: drain
    kind: recommendation
    statement: Drain the field 7–10 days before expected harvest.
    applicability:
      conditions: TNAU transplanted puddled lowland rice harvest guidance, Tamil Nadu regional context;
        publication date unspecified. Linked to the SRI collection as an editorial task synthesis, not
        a tested combined protocol.
    evidence:
    - source_id: tnau-rice-harvest
      relation: supports
      locator: Harvesting, first bullet
    quantity:
      property: preharvest_drain_lead
      unit: day
      min: 7
      max: 10
      basis: Expected local maturity date; not an unconditional calendar date.
  - id: colour
    kind: recommendation
    statement: Use 80% straw-colored panicles as a harvest cue; some varieties retain green leaves.
    applicability:
      conditions: TNAU transplanted puddled lowland rice harvest guidance, Tamil Nadu regional context;
        publication date unspecified. Linked to the SRI collection as an editorial task synthesis, not
        a tested combined protocol.
    evidence:
    - source_id: tnau-rice-harvest
      relation: supports
      locator: Harvesting, second bullet
    quantity:
      property: straw_panicle_fraction
      unit: '%'
      value: 80
      basis: Panicles, not 80% of every grain or a moisture percentage.
  - id: grain
    kind: recommendation
    statement: Dehusk grains from a mature tiller; check that most basal grains are firm and clear at
      hard dough.
    applicability:
      conditions: TNAU transplanted puddled lowland rice harvest guidance, Tamil Nadu regional context;
        publication date unspecified. Linked to the SRI collection as an editorial task synthesis, not
        a tested combined protocol.
    evidence:
    - source_id: tnau-rice-harvest
      relation: supports
      locator: Harvesting, third and fourth bullets
  - id: cut
    kind: recommendation
    statement: Hand harvest uses knives or sickles to cut and gather panicle-bearing stalks.
    applicability:
      conditions: TNAU transplanted puddled lowland rice harvest guidance, Tamil Nadu regional context;
        publication date unspecified. Linked to the SRI collection as an editorial task synthesis, not
        a tested combined protocol.
    evidence:
    - source_id: tnau-rice-postharvest
      relation: supports
      locator: Harvesting opening; Harvesting methods — Manual harvesting
  - id: thresh
    kind: recommendation
    statement: Thresh promptly after cutting; a manual option strikes stalks against a board, tub or rack.
    applicability:
      conditions: TNAU transplanted puddled lowland rice harvest guidance, Tamil Nadu regional context;
        publication date unspecified. Linked to the SRI collection as an editorial task synthesis, not
        a tested combined protocol.
    evidence:
    - source_id: tnau-rice-postharvest
      relation: supports
      locator: Post Harvest Technologies — Threshing; Manual threshing
  relations:
  - predicate: applies_to
    target: ../crops/lowland-rice.md
---

# Harvest and thresh Tamil Nadu paddy rice

## Prepare

For the [regional rice route](../systems/tamil-nadu-sri-rice.md), arrange drainage, hand tools, a clean grain-catching area, suitable threshing equipment and a drying destination before cutting. These equipment/hygiene choices are editorial implementation details, not a claim that a particular household surface has been tested. Local crop observations are needed to estimate the date used by the drainage step.

<a id="drain"></a>
Drain the field 7–10 days before expected harvest.[^tnau-rice-harvest]

<a id="colour"></a>
Use 80% straw-colored panicles as a harvest cue; some varieties retain green leaves.[^tnau-rice-harvest]

<a id="grain"></a>
Dehusk grains from a mature tiller; check that most basal grains are firm and clear at hard dough.[^tnau-rice-harvest]

<a id="cut"></a>
Hand harvest uses knives or sickles to cut and gather panicle-bearing stalks.[^tnau-rice-postharvest]

<a id="thresh"></a>
Thresh promptly after cutting; a manual option strikes stalks against a board, tub or rack.[^tnau-rice-postharvest]

## Grain handoff and unresolved processing

Record grain stage and cutting/threshing dates, segregate lots, and retain losses or delays in the attempt record. Threshing removes grain from stalks; it does not establish storage dryness or complete dehulling. Arrange cleaning, measured drying and rice-calibrated moisture assessment before treating the harvested lot as stored food.

The source’s storage percentage lacks a stated moisture basis and storage duration, so this page does not turn it into a storage approval. A drying or milling instruction from [upland rice](dry-upland-rice-paddy.md) needs its own applicability check; shared crop names do not supply missing measurement details. The [Japanese small-batch hulling route](thresh-and-hull-bucket-rice.md) is a separate processing example.

Do not replace these panicle/grain cues with leaf color alone. Where grain stages differ across the field, record that variation and seek cultivar-specific harvest advice rather than forcing the whole field into one calendar date. [Crop](../crops/lowland-rice.md) · [Sources](../sources/lowland-rice-research.md).


[^tnau-rice-harvest]: [Tamil Nadu Agricultural University — Transplanted Puddled Lowland Rice: Harvesting; publication date unspecified](https://agritech.tnau.ac.in/agriculture/agri_cropproduction_cereals_rice_tranpudlow_harvesting.html).
[^tnau-rice-postharvest]: [Tamil Nadu Agricultural University — Paddy Expert System: Post Harvest Technology; publication date unspecified](https://agritech.tnau.ac.in/expert_system/paddy/phtc.html).

A separate [Philippine drying and monitoring route](dry-rice-paddy-philippines.md) supplies additional guidance; its regional transfer and unresolved measurement inputs remain explicit.
