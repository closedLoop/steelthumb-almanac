---
type: Procedure
title: Care for and investigate stalk celery
description: Maintain moisture, manage weeds and assess stalk quality in the initial outdoor route.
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
  - id: water
    kind: recommendation
    statement: Prevent the soil from drying out; water shortage produces stringy, strongly flavoured stalks.
    applicability:
      conditions: UK self-blanching or green stalk celery in outdoor soil; Utah transfers identified.
        Not trench celery, celeriac or leaf-celery production.
    evidence:
    - source_id: rhs-celery
      relation: supports
      locator: Watering
  - id: soil-test
    kind: recommendation
    statement: Before planting, determine fertilizer needs from a soil test and follow its recommendations.
    applicability:
      conditions: UK self-blanching or green stalk celery in outdoor soil; Utah transfers identified.
        Not trench celery, celeriac or leaf-celery production.
    evidence:
    - source_id: usu-celery
      relation: supports
      locator: Soil Preparation
  - id: feed
    kind: recommendation
    statement: RHS normally requires no additional feed after adequate soil preparation.
    applicability:
      conditions: UK self-blanching or green stalk celery in outdoor soil; Utah transfers identified.
        Not trench celery, celeriac or leaf-celery production.
    evidence:
    - source_id: rhs-celery
      relation: supports
      locator: Feeding
  - id: weed
    kind: recommendation
    statement: Control weeds with frequent shallow cultivation, avoiding the near-surface roots.
    applicability:
      conditions: UK self-blanching or green stalk celery in outdoor soil; Utah transfers identified.
        Not trench celery, celeriac or leaf-celery production.
    evidence:
    - source_id: usu-celery
      relation: supports
      locator: Weeds
  - id: handling
    kind: recommendation
    statement: Wear gloves and long sleeves when tending celery because it can cause a skin rash.
    applicability:
      conditions: UK self-blanching or green stalk celery in outdoor soil; Utah transfers identified.
        Not trench celery, celeriac or leaf-celery production.
    evidence:
    - source_id: rhs-celery
      relation: supports
      locator: Safety first
  - id: blanch
    kind: recommendation
    statement: At 30 cm height, sleeve outer-block stems with newspaper or corrugated cardboard, leaving
      the top third exposed.
    applicability:
      conditions: UK self-blanching or green stalk celery in outdoor soil; Utah transfers identified.
        Not trench celery, celeriac or leaf-celery production.
    evidence:
    - source_id: rhs-celery
      relation: supports
      locator: Blanching stems
    quantity:
      property: blanching_plant_height
      unit: cm
      value: 30
      basis: Self-blanching/green outdoor crop; RHS mid-to-late summer context.
  relations:
  - predicate: applies_to
    target: /crops/celery.md
---

# Care for and investigate stalk celery

Use this with the [planted stalk-celery route](plant-celery.md) and [crop hub](../crops/celery.md). Keep the cultivar label, soil-test report, water source and observations of soil moisture and temperature. Soil-test and shallow-weeding guidance below are disclosed Utah transfers.

<a id="water"></a>
Prevent the soil from drying out; water shortage produces stringy, strongly flavoured stalks.[^rhs-celery]

<a id="soil-test"></a>
Before planting, determine fertilizer needs from a soil test and follow its recommendations.[^usu-celery]

<a id="feed"></a>
RHS normally requires no additional feed after adequate soil preparation.[^rhs-celery]

<a id="weed"></a>
Control weeds with frequent shallow cultivation, avoiding the near-surface roots.[^usu-celery]

<a id="handling"></a>
Wear gloves and long sleeves when tending celery because it can cause a skin rash.[^rhs-celery]

<a id="blanch"></a>
At 30 cm height, sleeve outer-block stems with newspaper or corrugated cardboard, leaving the top third exposed.[^rhs-celery]

For fertility, apply the local test and product directions to the actual bed. The RHS prepared-ground statement does not mean every soil needs no nutrients. The Utah article gives a separate side-dress program, while its summary conflicts with its detailed sections; that program is not combined into this route.

Editorial investigation: separate a flowering stalk from thin/stringy edible stalks and from spotted or mined leaves. For flowering, review the [young-plant cold condition](plant-celery.md#cold); for poor stalk texture, review drying and age. Restore steady moisture and record later growth, without claiming damaged tissue recovers. Unexplained leaf injury or a blackened center requires diagnosis; do not automatically add calcium from appearance alone.

Blanching here means excluding light around growing stalks. It is not hot-water food preparation. Inspect wrapped plants during normal care and follow the [harvest endpoint](harvest-celery.md). No full leaf-disease or blackheart treatment protocol is established. Irrigation volume, named fertilizer rates and container feeding require applicable local/product evidence.


[^rhs-celery]: [RHS Advice Team — How to Grow Celery (undated)](https://www.rhs.org.uk/vegetables/celery/grow-your-own).
[^usu-celery]: [Brandon West and Dan Drost — How to Grow Celery in Your Garden (April 2020)](https://extension.usu.edu/yardandgarden/research/celery-in-the-garden).
