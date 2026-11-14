---
type: Procedure
title: Harvest gboma leafy shoots
description: Initial shoot-picking task for established cultivated leaf-purpose gboma.
status: draft
sources:
- id: prota-gboma2004
  title: R. Bukenya-Ziraba and K.O. Bonsu (2004) — Solanum macrocarpon L., PROTA4U
  resource: https://prota.prota4u.org/protav8.asp?h=M4&p=Solanum+macrocarpon&t=Solanum,macrocarpon
- id: inrab-gboma2019
  title: Armel C. G. Mensah et al. (2019) — Les techniques culturales performantes du Gboma pour l’amélioration
    des revenus des maraîchers au Bénin; INRAB/PADMAR/WorldVeg
  resource: https://www.procarbenin.org/wp-content/uploads/2019/12/RTE-Gboma-definitif.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: start
    kind: recommendation
    statement: The account places first leaf harvest 6–9 weeks after transplanting, usually shortly after
      flowering.
    applicability:
      conditions: Cultivated Solanum macrocarpon; PROTA 2004 tropical African account. Select leaf- or
        fruit-purpose material; not S. aethiopicum or unidentified wild plants.
    evidence:
    - source_id: prota-gboma2004
      relation: supports
      locator: Harvesting
    quantity:
      property: first_leaf_harvest_interval
      unit: week
      min: 6
      max: 9
      basis: After transplanting; reported starting interval, not a deadline.
  - id: pick
    kind: recommendation
    statement: Pick the shoot including its terminal bud; later pick side shoots.
    applicability:
      conditions: Cultivated Solanum macrocarpon; PROTA 2004 tropical African account. Select leaf- or
        fruit-purpose material; not S. aethiopicum or unidentified wild plants.
    evidence:
    - source_id: prota-gboma2004
      relation: supports
      locator: Harvesting
  - id: repeat
    kind: recommendation
    statement: The account describes subsequent shoot harvests at two-week intervals.
    applicability:
      conditions: Cultivated Solanum macrocarpon; PROTA 2004 tropical African account. Select leaf- or
        fruit-purpose material; not S. aethiopicum or unidentified wild plants.
    evidence:
    - source_id: prota-gboma2004
      relation: supports
      locator: Harvesting
    quantity:
      property: repeat_harvest_interval
      unit: week
      value: 2
      basis: Reported interval for subsequent side-shoot harvests, subject to actual regrowth.
  - id: benin-cut
    kind: recommendation
    statement: The Benin manual starts cutting 5–6 weeks after transplanting, leaving 10 cm above ground.
    applicability:
      conditions: Benin leafy gboma production, INRAB 2019 regional manual; cultivar not specified in
        selected instructions. Ground nursery and field route; not a hydroponic protocol.
    evidence:
    - source_id: inrab-gboma2019
      relation: supports
      locator: Printed p. 27, 1.4 Récolte
    quantity:
      property: cut_height
      unit: cm
      value: 10
      basis: Height above soil; first-cut timing retained separately in statement.
  - id: benin-repeat
    kind: recommendation
    statement: For this cutting method, the manual gives 3–4 weeks between harvests.
    applicability:
      conditions: Benin leafy gboma production, INRAB 2019 regional manual; cultivar not specified in
        selected instructions. Ground nursery and field route; not a hydroponic protocol.
    evidence:
    - source_id: inrab-gboma2019
      relation: supports
      locator: Printed p. 27, 1.4 Récolte
    quantity:
      property: cutting_interval
      unit: week
      min: 3
      max: 4
      basis: Between successive cuts in the Benin route.
  relations:
  - predicate: applies_to
    target: /crops/gboma-eggplant.md
---

# Harvest gboma leafy shoots

Use an established, identified leaf-purpose [gboma crop](../crops/gboma-eggplant.md). This task does not solve nursery establishment. Record transplant date and cultivar. Use a clean harvest container; distinguish shoots from old individual leaves.

<a id="start"></a>
The account places first leaf harvest 6–9 weeks after transplanting, usually shortly after flowering.[^prota-gboma2004]

<a id="pick"></a>
Pick the shoot including its terminal bud; later pick side shoots.[^prota-gboma2004]

<a id="repeat"></a>
The account describes subsequent shoot harvests at two-week intervals.[^prota-gboma2004]

Editorial follow-up: record the picked shoots and subsequent regrowth. Do not force a scheduled pick where plants have no usable new shoots. If regrowth stops, compare soil moisture, visible feeding damage and the condition of new versus older leaves; obtain local diagnosis when the cause is unclear. No pesticide or fertilizer rescue rate is implied.

Keep the harvest identified for a cultivar-appropriate cooked preparation; an exact preparation procedure is still needed. This task does not authorize eating unknown Solanum plants, selecting fruit from leaf-purpose material, or using medicinal preparations. [Sources and gaps](../sources/gboma-research.md).


[^prota-gboma2004]: [R. Bukenya-Ziraba and K.O. Bonsu (2004) — Solanum macrocarpon L., PROTA4U](https://prota.prota4u.org/protav8.asp?h=M4&p=Solanum+macrocarpon&t=Solanum,macrocarpon).


## Benin cutting alternative

<a id="benin-cut"></a>
The Benin manual starts cutting 5–6 weeks after transplanting, leaving 10 cm above ground.[^inrab-gboma2019]

<a id="benin-repeat"></a>
For this cutting method, the manual gives 3–4 weeks between harvests.[^inrab-gboma2019]

Keep this whole-plant cutting schedule separate from the PROTA shoot-picking schedule above. Neither account establishes which will perform better for a particular landrace. Choose the locally applicable method before recording an attempt; do not average the intervals. Use clean cutting tools as an editorial handling step and inspect actual regrowth before another cut. [Benin nursery](start-gboma-benin-nursery.md).

[^inrab-gboma2019]: [Armel C. G. Mensah et al. (2019) — Les techniques culturales performantes du Gboma pour l’amélioration des revenus des maraîchers au Bénin; INRAB/PADMAR/WorldVeg](https://www.procarbenin.org/wp-content/uploads/2019/12/RTE-Gboma-definitif.pdf).
