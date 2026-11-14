---
type: Procedure
title: Plant stalk-celery transplants
description: Establish labeled self-blanching or green celery in outdoor prepared ground.
status: draft
sources:
- id: rhs-celery
  title: RHS Advice Team — How to Grow Celery (undated)
  resource: https://www.rhs.org.uk/vegetables/celery/grow-your-own
- id: usu-celery
  title: Brandon West and Dan Drost — How to Grow Celery in Your Garden (April 2020)
  resource: https://extension.usu.edu/yardandgarden/research/celery-in-the-garden
- id: sd-celery
  title: 'Joyce Gemmell — Winter Vegetable Gardening Tips: Celery, Master Gardener Association of San
    Diego County (undated)'
  resource: https://www.mastergardenersd.org/wp-content/uploads/2017/05/Celery.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use a sunny site with fertile, moisture-retentive soil.
    applicability:
      conditions: UK self-blanching or green stalk celery in outdoor soil; Utah transfers identified.
        Not trench celery, celeriac or leaf-celery production.
    evidence:
    - source_id: rhs-celery
      relation: supports
      locator: Preparing The Ground
  - id: readiness
    kind: recommendation
    statement: USU specifies transplants with 3–4 mature leaves and established roots.
    applicability:
      conditions: UK self-blanching or green stalk celery in outdoor soil; Utah transfers identified.
        Not trench celery, celeriac or leaf-celery production.
    evidence:
    - source_id: usu-celery
      relation: supports
      locator: Plants
    quantity:
      property: transplant_leaf_count
      unit: leaf
      min: 3
      max: 4
      basis: Mature leaves; Utah transplant-readiness transfer.
  - id: harden
    kind: recommendation
    statement: Harden plants before planting outside after local frost risk ends.
    applicability:
      conditions: UK self-blanching or green stalk celery in outdoor soil; Utah transfers identified.
        Not trench celery, celeriac or leaf-celery production.
    evidence:
    - source_id: rhs-celery
      relation: supports
      locator: Planting
  - id: cold
    kind: recommendation
    statement: Until establishment, RHS cautions against temperatures below 10°C lasting over 12 hours.
    applicability:
      conditions: UK self-blanching or green stalk celery in outdoor soil; Utah transfers identified.
        Not trench celery, celeriac or leaf-celery production.
    evidence:
    - source_id: rhs-celery
      relation: supports
      locator: Planting
    quantity:
      property: cold_threshold
      unit: degC
      value: 10
      basis: Below threshold for more than 12 hours; young plants before establishment.
  - id: spacing
    kind: recommendation
    statement: Plant self-blanching or green celery in blocks about 23 cm apart both ways.
    applicability:
      conditions: UK self-blanching or green stalk celery in outdoor soil; Utah transfers identified.
        Not trench celery, celeriac or leaf-celery production.
    evidence:
    - source_id: rhs-celery
      relation: supports
      locator: Planting
    quantity:
      property: plant_spacing
      unit: cm
      value: 23
      basis: Approximate spacing in both directions; block arrangement.
  - id: depth
    kind: recommendation
    statement: Set celery transplants at the same depth they occupied in their containers.
    applicability:
      conditions: San Diego home-garden celery transplant instruction; transfer to the initial UK layout
        is editorial.
    evidence:
    - source_id: sd-celery
      relation: supports
      locator: PDF p. 1, final paragraph
  relations:
  - predicate: applies_to
    target: /crops/celery.md
---

# Plant stalk-celery transplants

Begin with labeled [stalk celery](../crops/celery.md), a prepared bed, water and a local weather forecast. The root/leaf readiness criterion is a Utah transfer; the layout and cold guidance follow RHS. Seed raising is not included in this transplant task.

<a id="site"></a>
Use a sunny site with fertile, moisture-retentive soil.[^rhs-celery]

<a id="readiness"></a>
USU specifies transplants with 3–4 mature leaves and established roots.[^usu-celery]

<a id="harden"></a>
Harden plants before planting outside after local frost risk ends.[^rhs-celery]

<a id="cold"></a>
Until establishment, RHS cautions against temperatures below 10°C lasting over 12 hours.[^rhs-celery]

<a id="spacing"></a>
Plant self-blanching or green celery in blocks about 23 cm apart both ways.[^rhs-celery]

Before planting, resolve amendments using the [soil-test step](care-for-celery.md#soil-test). Use the relative depth below; no fixed centimetre depth is needed for different root-ball sizes. Editorial handling: keep the root ball intact, settle the soil around it and water in; do not bury foliage to create a blanching trench. The source block layout is for the selected celery types, not a generic rule for every cultivar.

Record planting date, label, recent cold exposure and whether the root ball is moist. Continue [care](care-for-celery.md) immediately. For seed-raised Tango, use the [supplier nursery and hardening branch](raise-celery-seedlings.md); its row layout remains separate. Pots and fabric bags remain open.


[^rhs-celery]: [RHS Advice Team — How to Grow Celery (undated)](https://www.rhs.org.uk/vegetables/celery/grow-your-own).
[^usu-celery]: [Brandon West and Dan Drost — How to Grow Celery in Your Garden (April 2020)](https://extension.usu.edu/yardandgarden/research/celery-in-the-garden).


<a id="depth"></a>
Set celery transplants at the same depth they occupied in their containers.[^sd-celery]

[^sd-celery]: [Joyce Gemmell — Winter Vegetable Gardening Tips: Celery, Master Gardener Association of San Diego County (undated)](https://www.mastergardenersd.org/wp-content/uploads/2017/05/Celery.pdf).
