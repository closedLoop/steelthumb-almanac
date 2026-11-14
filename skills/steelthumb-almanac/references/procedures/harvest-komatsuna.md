---
type: Procedure
title: Harvest komatsuna leafy plants
description: Whole-plant harvesting with distinct named-cultivar and regional size cues.
status: draft
sources:
- id: sakata-wakami
  title: 寒くても伸びる小松菜「わかみ」— Sakata Seed, product 922707
  resource: https://www.sakataseed.co.jp/product/item/?code=922707
- id: takii-komatsuna
  title: タキイのコマツナ栽培マニュアル — Takii Seed
  resource: https://www.takii.co.jp/tsk/manual/komatsuna.html
- id: osaka-leafy-2025
  title: 軟弱野菜における有機栽培マニュアル — Osaka Prefecture (March 2025)
  resource: https://www.pref.osaka.lg.jp/documents/7685/nannzyakuyasai.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: wakami-size
    kind: recommendation
    statement: Sakata gives a 15–30 cm plant-height window for successive harvesting of Wakami.
    applicability:
      conditions: Wakami supplier readiness range, not a fixed sowing-to-harvest time.
    evidence:
    - source_id: sakata-wakami
      relation: supports
      locator: 収穫 (Harvest)
    quantity:
      property: harvest_plant_height
      unit: cm
      min: 15
      max: 30
      basis: Whole-plant height; the source says harvest in succession, not repeated cuts from the same
        plant.
  - id: pull
    kind: recommendation
    statement: Takii’s general komatsuna method pulls plants with their roots when they are about 20–25
      cm tall.
    applicability:
      conditions: General Takii whole-plant harvest; physical action used with the named route is an editorial
        combination.
    evidence:
    - source_id: takii-komatsuna
      relation: supports
      locator: 収穫 — 抜き取り収穫
    quantity:
      property: harvest_plant_height
      unit: cm
      min: 20
      max: 25
      basis: Takii general readiness range, distinct from Wakami and Osaka market targets.
  - id: osaka-size
    kind: recommendation
    statement: Osaka’s production manual uses about 25–30 cm plant height for its komatsuna market harvest.
    applicability:
      conditions: Regional commercial presentation target; not a universal minimum edible size.
    evidence:
    - source_id: osaka-leafy-2025
      relation: supports
      locator: p. 9, 収穫
    quantity:
      property: market_harvest_height
      unit: cm
      min: 25
      max: 30
      basis: Plant height in the Osaka production manual.
  - id: timely
    kind: recommendation
    statement: Takii warns that delayed harvest above about 30 cm can produce more fibrous leaves and
      poorer eating quality.
    applicability:
      conditions: Japanese komatsuna leaf-and-petiole crop; source-specific soil production, not a worldwide
        calendar.
    evidence:
    - source_id: takii-komatsuna
      relation: supports
      locator: 収穫 — paragraph after 抜き取り収穫
    quantity:
      property: delayed_harvest_height
      unit: cm
      value: 30
      basis: Approximate height warning in Takii’s general route; not an absolute cutoff for every cultivar.
  relations:
  - predicate: applies_to
    target: /crops/komatsuna.md
---

# Harvest komatsuna leafy plants

Identify the cultivar and the intended small home portion or larger market bunch before choosing a readiness cue. Check plants regularly as they approach the selected size; the source calendars and growth intervals do not establish one global deadline.

<a id="wakami-size"></a>
Sakata gives a 15–30 cm plant-height window for successive harvesting of Wakami.[^sakata-wakami]

<a id="pull"></a>
Takii’s general komatsuna method pulls plants with their roots when they are about 20–25 cm tall.[^takii-komatsuna]

<a id="osaka-size"></a>
Osaka’s production manual uses about 25–30 cm plant height for its komatsuna market harvest.[^osaka-leafy-2025]

<a id="timely"></a>
Takii warns that delayed harvest above about 30 cm can produce more fibrous leaves and poorer eating quality.[^takii-komatsuna]

For the Wakami route, use its supplier’s readiness range and the general Takii pulling action as a disclosed editorial combination. Pull selected plants out with their roots; this ends the growing cycle for those plants. Taking plants successively is not a claim that each uprooted plant regrows. Leave younger remaining plants to reach the chosen size and inspect them using the [care route](care-for-komatsuna.md).

Do not average the three height ranges into a purported optimum. They reflect different source contexts and intended produce. Record actual height, condition and date; future local observations can test whether the packet’s timing suited the site. Food preparation, commercial wash/pack practice, cold storage and preservation require their own evidence. [Crop hub](../crops/komatsuna.md) · [Source alternatives](../sources/komatsuna-japan-research.md).


[^sakata-wakami]: [寒くても伸びる小松菜「わかみ」— Sakata Seed, product 922707](https://www.sakataseed.co.jp/product/item/?code=922707).
[^takii-komatsuna]: [タキイのコマツナ栽培マニュアル — Takii Seed](https://www.takii.co.jp/tsk/manual/komatsuna.html).
[^osaka-leafy-2025]: [軟弱野菜における有機栽培マニュアル — Osaka Prefecture (March 2025)](https://www.pref.osaka.lg.jp/documents/7685/nannzyakuyasai.pdf).
