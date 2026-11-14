---
type: Procedure
title: Care for runner beans and investigate failed pod set
description: Moisture, container feeding and an observation-led flowering investigation.
status: draft
sources:
- id: rhs-runner
  title: RHS Advice Team — How to grow runner beans
  resource: https://www.rhs.org.uk/vegetables/runner-beans/grow-your-own
- id: rhs-set
  title: 'RHS Advice Team — Runner beans: failure to set pods'
  resource: https://www.rhs.org.uk/problems/runner-beans-failure-to-set-pods
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Water regularly, especially during flowering and pod formation; containers require frequent
      attention.
    applicability:
      conditions: UK runner-bean guidance; climbing plants for tender pods, not a global dry-seed protocol.
    evidence:
    - source_id: rhs-runner
      relation: supports
      locator: Plant Care, Watering
  - id: feed
    kind: recommendation
    statement: Feed container runners fortnightly from first flowers with a high-potassium organic liquid
      fertilizer at its label rate.
    applicability:
      conditions: UK runner-bean guidance; climbing plants for tender pods, not a global dry-seed protocol.
    evidence:
    - source_id: rhs-runner
      relation: supports
      locator: Plant Care, Feeding; Tomato feed definition
    quantity:
      property: container_feed_interval
      unit: week
      value: 2
      basis: From first flowers; concentration must come from the selected label.
  - id: ground
    kind: descriptive
    statement: RHS says ground-grown runner beans do not usually need additional feeding.
    applicability:
      conditions: Prepared-ground UK route; not proof that every soil is nutrient sufficient.
    evidence:
    - source_id: rhs-runner
      relation: supports
      locator: Plant Care, Feeding
  - id: set-causes
    kind: descriptive
    statement: Root-zone dryness, reduced insect visits in cold wet windy weather, and very hot nights
      can contribute to failed pod set.
    applicability:
      conditions: Runner flowers failing to produce pods; hypotheses require observations.
    evidence:
    - source_id: rhs-set
      relation: supports
      locator: What causes the problem?, moisture, insect and hot-weather bullets
  - id: mist
    kind: recommendation
    statement: 'Do not mist flowers to improve pod set: RHS reports no demonstrated benefit and possible
      deterrence of bees.'
    applicability:
      conditions: UK runner-bean guidance; climbing plants for tender pods, not a global dry-seed protocol.
    evidence:
    - source_id: rhs-set
      relation: supports
      locator: Controlling the problem, misting bullet
  - id: damage
    kind: descriptive
    statement: Nectar-robbing bees can make holes at flower bases without pollinating; RHS describes their
      overall cropping effect as usually limited.
    applicability:
      conditions: UK runner-bean guidance; climbing plants for tender pods, not a global dry-seed protocol.
    evidence:
    - source_id: rhs-set
      relation: supports
      locator: What causes the problem?, nectar-robbing bullet
  relations:
  - predicate: applies_to
    target: /crops/runner-bean.md
---

# Care for runner beans and investigate failed pod set

Start with established, labeled plants and secure supports. Keep irrigation access and the fertilizer label. Inspect root-zone moisture and support stability; secure loose shoots. The moisture inspection sequence is an editorial implementation of the source guidance, not a universal water-volume prescription.

<a id="water"></a>
Water regularly, especially during flowering and pod formation; containers require frequent attention.[^rhs-runner]

<a id="feed"></a>
Feed container runners fortnightly from first flowers with a high-potassium organic liquid fertilizer at its label rate.[^rhs-runner]

<a id="ground"></a>
RHS says ground-grown runner beans do not usually need additional feeding.[^rhs-runner]

## Investigate flowers without pods

<a id="set-causes"></a>
Root-zone dryness, reduced insect visits in cold wet windy weather, and very hot nights can contribute to failed pod set.[^rhs-set]

<a id="mist"></a>
Do not mist flowers to improve pod set: RHS reports no demonstrated benefit and possible deterrence of bees.[^rhs-set]

<a id="damage"></a>
Nectar-robbing bees can make holes at flower bases without pollinating; RHS describes their overall cropping effect as usually limited.[^rhs-set]

Editorial sequence: first distinguish absent flowers from existing flowers that fail to form pods. For absent flowers, review cultivar, age and planting history with the supplier; the pod-set diagnosis does not explain every failure to flower. For failed set, record root moisture and recent day/night weather, then observe whether insects enter flowers normally or visit holes at their bases. Check for pecked flowers and for old pods left on the plants. Bee presence alone does not prove effective pollen transfer, and holes alone do not prove the cause of crop loss.

Restore supported moisture care where dry, avoid flower misting, continue [regular harvest](harvest-runner-bean-pods.md), and observe subsequent flowers as conditions change. A sheltered site is part of [establishment](plant-runner-bean-uk.md). Persistent failure, lesions or conspicuous pests need local plant-health assessment; do not apply lime or fertilizer without determining the actual soil/product requirements. No hand-pollination protocol or pesticide treatment is established here. [Moonlight](../cultivars/runner-bean-moonlight.md) has a named supplier self-setting claim; do not transfer it to every cultivar. [Crop hub](../crops/runner-bean.md).


[^rhs-runner]: [RHS Advice Team — How to grow runner beans](https://www.rhs.org.uk/vegetables/runner-beans/grow-your-own).
[^rhs-set]: [RHS Advice Team — Runner beans: failure to set pods](https://www.rhs.org.uk/problems/runner-beans-failure-to-set-pods).
