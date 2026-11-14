---
type: Procedure
title: Harvest young or mature rakkyo
description: Purpose-specific Japanese harvest windows with an explicit source disagreement.
status: draft
sources:
- id: takii-rakkyo
  title: Takii — ラッキョウ特集, Satoshi Fujita
  resource: https://shop.takii.co.jp/selection/rakkyou1308.html
- id: zennoh-rakkyo
  title: ZEN-NOH Apron — ラッキョウ, August 2023, supervised by Koichiro Yamazaki
  resource: https://apron-web.jp/garden/saien/13021/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: young
    kind: recommendation
    statement: Takii describes lifting a few plants in late March to early April for the young leafy rakkyo
      harvest.
    applicability:
      conditions: Japanese container route; separate purpose from mature bulbs.
    evidence:
    - source_id: takii-rakkyo
      relation: supports
      locator: POINT4 葉つきラッキョウの収穫
  - id: mature
    kind: recommendation
    statement: In Takii’s route, harvest from mid-June as leaves begin dying back, choosing dry soil.
    applicability:
      conditions: Regional route; not a universal maturity interval.
    evidence:
    - source_id: takii-rakkyo
      relation: supports
      locator: POINT5 収穫
  - id: lift
    kind: recommendation
    statement: Loosen soil with a trowel inserted away from the clump, then hold the base and pull it
      free.
    applicability:
      conditions: Takii physical lifting method.
    evidence:
    - source_id: takii-rakkyo
      relation: supports
      locator: POINT5 収穫
  - id: alternative
    kind: descriptive
    statement: ZEN-NOH describes June-onward lifting before leaves have withered.
    applicability:
      conditions: Alternative wording differs from Takii’s onset-of-dieback cue; not reconciled by a comparative
        trial.
    evidence:
    - source_id: zennoh-rakkyo
      relation: supports
      locator: 収穫 first paragraph
  relations:
  - predicate: applies_to
    target: /crops/rakkyo.md
---

# Harvest young or mature rakkyo

For established labeled [rakkyo](../crops/rakkyo.md), retain the planting record and decide whether to take young leafy plants or wait for developed bulbs. Have a trowel and collection tray ready.

<a id="young"></a>
Takii describes lifting a few plants in late March to early April for the young leafy rakkyo harvest.[^takii-rakkyo]

<a id="mature"></a>
In Takii’s route, harvest from mid-June as leaves begin dying back, choosing dry soil.[^takii-rakkyo]

<a id="lift"></a>
Loosen soil with a trowel inserted away from the clump, then hold the base and pull it free.[^takii-rakkyo]

<a id="alternative"></a>
ZEN-NOH describes June-onward lifting before leaves have withered.[^zennoh-rakkyo]

Editorial sequence: inspect a sample before taking the whole planter, record leaf stage and bulb development, loosen and lift without forcing against firm soil. Keep young and mature harvest records separate. Removing a clump is not a cut-and-regrow leaf harvest.

The calendar applies to the stated [planting route](plant-care-rakkyo-container-japan.md). Obtain local stock guidance if leaf-stage cues conflict; do not wait for complete decay merely to match a month. The sources do not establish an optimum common to every purpose or growing region.

Harvested material needs prompt handling, but curing, pickling, antimicrobial dips, seed-bulb storage and food shelf life are not supplied here. They require a separately supported protocol. [Source comparison](../sources/rakkyo-research.md).


[^takii-rakkyo]: [Takii — ラッキョウ特集, Satoshi Fujita](https://shop.takii.co.jp/selection/rakkyou1308.html).
[^zennoh-rakkyo]: [ZEN-NOH Apron — ラッキョウ, August 2023, supervised by Koichiro Yamazaki](https://apron-web.jp/garden/saien/13021/).
