---
type: Procedure
title: Choose curing and storage for winter squash
description: A type-aware postharvest branch that excludes acorn squash from curing.
status: draft
sources:
- id: isu-winter-squash
  title: Iowa State Extension — What is the proper way to harvest and store winter squash?, updated December
    3, 2024
  resource: https://yardandgarden.extension.iastate.edu/faq/what-proper-way-harvest-and-store-winter-squash
- id: osu-squash-storage
  title: Nellie Oehler and Jared Hibbard-Swanson — Preserving pumpkins and winter squash, SP 50-767, revised
    November 2024
  resource: https://extension.oregonstate.edu/catalog/sp-50-767-preserving-pumpkins-winter-squash
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: acorn
    kind: recommendation
    statement: 'Do not cure acorn squash: the hot, humid curing treatment reduces its quality and storage
      life.'
    applicability:
      conditions: Acorn-type exception; identify the harvested type before treatment.
    evidence:
    - source_id: isu-winter-squash
      relation: supports
      locator: Curing
  - id: cure
    kind: recommendation
    statement: For types suited to curing, Oregon describes 5–7 days at 80–85°F with good airflow.
    applicability:
      conditions: Many types, not all squash; exclude acorn using the separate Iowa guidance.
    evidence:
    - source_id: osu-squash-storage
      relation: supports
      locator: Harvesting
    quantity:
      property: curing_temperature
      unit: degF
      min: 80
      max: 85
      basis: Postharvest air; 5–7 days with airflow, not storage temperature.
  - id: store
    kind: recommendation
    statement: Store sound fruit at 50–55°F and 50–70% relative humidity, away from apples and pears.
    applicability:
      conditions: Whole winter squash; cultivar storage duration is not established here.
    evidence:
    - source_id: osu-squash-storage
      relation: supports
      locator: Storage
    quantity:
      property: storage_temperature
      unit: degF
      min: 50
      max: 55
      basis: Storage air; relative humidity 50–70%.
  relations:
  - predicate: applies_to
    target: /crops/winter-squash.md
---

# Choose curing and storage for winter squash

Start with correctly labeled [winter squash](../crops/winter-squash.md) from the [harvest task](harvest-winter-squash.md), suitable space, thermometer and humidity measurement. Resolve the type before choosing a treatment.

<a id="acorn"></a>
Do not cure acorn squash: the hot, humid curing treatment reduces its quality and storage life.[^isu-winter-squash]

<a id="cure"></a>
For types suited to curing, Oregon describes 5–7 days at 80–85°F with good airflow.[^osu-squash-storage]

<a id="store"></a>
Store sound fruit at 50–55°F and 50–70% relative humidity, away from apples and pears.[^osu-squash-storage]

For an unfamiliar type, obtain specific postharvest guidance before applying the curing branch. The Oregon duration plus Iowa acorn exclusion is an editorial synthesis, not a tested combined protocol. Iowa also specifies curing humidity; that setting is not silently combined with the Oregon schedule. Do not confuse curing humidity with the lower storage humidity above.

Move cured fruit to storage after the specified interval; acorn bypasses curing. Editorial follow-up: record the treatment, periodically inspect for deterioration and separate affected fruit for assessment. Adjust the environment if measurements depart from the selected route. No guaranteed shelf life, decay salvage method, canning or freezing recipe is supplied. [Evidence and differences](../sources/winter-squash-research.md).


[^isu-winter-squash]: [Iowa State Extension — What is the proper way to harvest and store winter squash?, updated December 3, 2024](https://yardandgarden.extension.iastate.edu/faq/what-proper-way-harvest-and-store-winter-squash).
[^osu-squash-storage]: [Nellie Oehler and Jared Hibbard-Swanson — Preserving pumpkins and winter squash, SP 50-767, revised November 2024](https://extension.oregonstate.edu/catalog/sp-50-767-preserving-pumpkins-winter-squash).
