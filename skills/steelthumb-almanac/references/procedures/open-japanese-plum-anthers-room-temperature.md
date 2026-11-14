---
type: Procedure
title: Open Japanese plum anthers at room temperature
description: Release pollen from previously separated anthers using the Yamanashi room-temperature branch.
status: draft
sources:
- id: yamanashi-anthers
  title: Yamanashi Fruit Tree Experiment Station — 花粉の確保（採取から開葯）
  resource: https://www.pref.yamanashi.jp/documents/37076/h230331kafunnokakuhonimukete.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: spread
    kind: recommendation
    statement: Spread separated anthers thinly without overlap on paper to which they will not stick.
    applicability:
      conditions: Yamanashi pollen preparation; begins with identified, separated anthers, not whole flowers.
    evidence:
    - source_id: yamanashi-anthers
      relation: supports
      locator: Page 1, section 6, room-temperature branch
  - id: opening
    kind: recommendation
    statement: At 15–20°C room temperature, away from direct sunlight, the sheet expects anthers to open
      in about two days.
    applicability:
      conditions: Room-temperature alternative for collected fruit-tree anthers including plum; approximate
        opening time is not a viability result.
    evidence:
    - source_id: yamanashi-anthers
      relation: supports
      locator: Page 1, section 6, room-temperature branch
    quantity:
      property: room_air_temperature
      unit: degC
      min: 15
      max: 20
      basis: Source room-air range; accompanying approximate two-day opening duration retained in statement.
  relations:
  - predicate: applies_to
    target: /crops/japanese-plum.md
---

# Open Japanese plum anthers at room temperature

## Starting material

Use separated anthers from an identified donor compatible with the [recipient plum](../crops/japanese-plum.md). Keep donor identity, collection date and handling history with the material. This task starts after collection and separation: the source illustrates machinery for those stages, which is not silently replaced with an invented hand-extraction method.

Use a shaded indoor work area with a thermometer and suitable paper. If the donor or prior heat/moisture exposure is unknown, resolve it before relying on the batch.

<a id="spread"></a>
Spread separated anthers thinly without overlap on paper to which they will not stick.[^yamanashi-anthers]

<a id="opening"></a>
At 15–20°C room temperature, away from direct sunlight, the sheet expects anthers to open in about two days.[^yamanashi-anthers]

Editorial sequence: label the paper/batch, check actual room temperature, and inspect for anther opening rather than treating elapsed time as proof. Keep batches separately identified. If the room exceeds the supported range or material clumps or deteriorates, stop and seek a pollen-preparation assessment; do not raise the temperature to force the expected deadline.

## Endpoint and next task

Record opening and pollen release. Opened anthers are not proof of viable pollen. Arrange locally supported viability assessment, use timing and application before preparing a batch; long-term storage and germination testing are not supplied here. Use the [pollination guide's working-pollen shade advice](../guides/japanese-plum-pollination-japan.md#shade) during subsequent handling. This task is separate from the [direct alternating-flower method](hand-pollinate-japanese-plum-alternating-flowers.md), which does not require anther extraction. [Source scope](../sources/japanese-plum-pollination-methods.md).


[^yamanashi-anthers]: [Yamanashi Fruit Tree Experiment Station — 花粉の確保（採取から開葯）](https://www.pref.yamanashi.jp/documents/37076/h230331kafunnokakuhonimukete.pdf).
