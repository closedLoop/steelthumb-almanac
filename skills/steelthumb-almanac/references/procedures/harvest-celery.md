---
type: Procedure
title: Harvest stalk celery
description: Whole-plant harvest and an explicitly separate outer-stalk option.
status: draft
sources:
- id: rhs-celery
  title: RHS Advice Team — How to Grow Celery (undated)
  resource: https://www.rhs.org.uk/vegetables/celery/grow-your-own
- id: usu-celery
  title: Brandon West and Dan Drost — How to Grow Celery in Your Garden (April 2020)
  resource: https://extension.usu.edu/yardandgarden/research/celery-in-the-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: whole-ready
    kind: recommendation
    statement: Harvest self-blanching or green celery before leaf yellowing and finish before the first
      frost.
    applicability:
      conditions: UK self-blanching or green stalk celery in outdoor soil; Utah transfers identified.
        Not trench celery, celeriac or leaf-celery production.
    evidence:
    - source_id: rhs-celery
      relation: supports
      locator: Harvesting
  - id: whole-action
    kind: recommendation
    statement: Dig up whole plants as needed.
    applicability:
      conditions: UK self-blanching or green stalk celery in outdoor soil; Utah transfers identified.
        Not trench celery, celeriac or leaf-celery production.
    evidence:
    - source_id: rhs-celery
      relation: supports
      locator: Harvesting
  - id: outer-stalks
    kind: recommendation
    statement: USU permits removing outer petioles when they reach at least one foot long.
    applicability:
      conditions: UK self-blanching or green stalk celery in outdoor soil; Utah transfers identified.
        Not trench celery, celeriac or leaf-celery production.
    evidence:
    - source_id: usu-celery
      relation: supports
      locator: Harvest and Storage
    quantity:
      property: minimum_outer_petiole_length
      unit: ft
      value: 1
      basis: Utah individual outer-stalk harvest; not whole-plant height.
  relations:
  - predicate: applies_to
    target: /crops/celery.md
---

# Harvest stalk celery

Confirm the [celery type](../crops/celery.md) and decide whether to harvest the whole plant or selected outer stalks. Have a digging tool for the whole-plant route, and follow the [handling precaution](care-for-celery.md#handling). Do not use the outer-stalk length as a whole-plant maturity measurement.

<a id="whole-ready"></a>
Harvest self-blanching or green celery before leaf yellowing and finish before the first frost.[^rhs-celery]

<a id="whole-action"></a>
Dig up whole plants as needed.[^rhs-celery]

<a id="outer-stalks"></a>
USU permits removing outer petioles when they reach at least one foot long.[^usu-celery]

The whole-plant route follows RHS; individual outer petioles are a Utah alternative. No guaranteed number of repeated cuts or regrowth yield is supplied. Record cultivar, date, chosen method, stalk texture and any bolting or discoloration. Storage duration, preservation and food composition require separate evidence; no medicinal benefit is claimed.

Return to [care](care-for-celery.md) for plants retained in the bed. [Source inspection](../sources/celery-research.md).


[^rhs-celery]: [RHS Advice Team — How to Grow Celery (undated)](https://www.rhs.org.uk/vegetables/celery/grow-your-own).
[^usu-celery]: [Brandon West and Dan Drost — How to Grow Celery in Your Garden (April 2020)](https://extension.usu.edu/yardandgarden/research/celery-in-the-garden).
