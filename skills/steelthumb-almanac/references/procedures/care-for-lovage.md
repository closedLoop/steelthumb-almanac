---
type: Procedure
title: Care for lovage and investigate leaf damage
description: Moisture, leaf-purpose management and an internal-mining versus scorch check.
status: draft
sources:
- id: rhs-lovage
  title: RHS Advice Team — How to Grow Lovage
  resource: https://www.rhs.org.uk/herbs/lovage/grow-your-own
- id: rhs-celery-miner
  title: RHS Advice Team — Celery leaf mining fly
  resource: https://www.rhs.org.uk/biodiversity/celery-leaf-mining-fly
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Water newly planted lovage regularly in its first season; keep pot compost evenly moist
      without waterlogging.
    applicability:
      conditions: Lovage, RHS UK garden guidance.
    evidence:
    - source_id: rhs-lovage
      relation: supports
      locator: Watering
  - id: flowers
    kind: recommendation
    statement: For leaf production, remove flower stems as they begin forming.
    applicability:
      conditions: Lovage, RHS UK garden guidance.
    evidence:
    - source_id: rhs-lovage
      relation: supports
      locator: Cutting back
  - id: mulch
    kind: recommendation
    statement: Apply organic mulch around ground-grown clumps each spring.
    applicability:
      conditions: Lovage, RHS UK garden guidance.
    evidence:
    - source_id: rhs-lovage
      relation: supports
      locator: Mulching
  - id: mines
    kind: descriptive
    statement: Celery leaf mining fly can affect lovage, producing pale-green blotches that dry into brown,
      papery areas.
    applicability:
      conditions: UK lovage leaf-miner candidate pattern, not a definitive diagnosis.
    evidence:
    - source_id: rhs-celery-miner
      relation: supports
      locator: Quick facts; Symptoms
  - id: miner-response
    kind: recommendation
    statement: Some mining damage can be tolerated; check susceptible plants regularly and pinch out affected
      leaf portions on uncovered plants.
    applicability:
      conditions: UK celery leaf mining fly management on susceptible crops including lovage.
    evidence:
    - source_id: rhs-celery-miner
      relation: supports
      locator: Management
  relations:
  - predicate: applies_to
    target: /crops/lovage.md
---

# Care for lovage and investigate leaf damage

Start with the [planting record](establish-lovage.md). Note plant age, ground versus container placement, weather and actual watering. This care task supports a leaf crop; retaining flowers for seed requires a different purpose.

<a id="water"></a>
Water newly planted lovage regularly in its first season; keep pot compost evenly moist without waterlogging.[^rhs-lovage]

<a id="flowers"></a>
For leaf production, remove flower stems as they begin forming.[^rhs-lovage]

<a id="mulch"></a>
Apply organic mulch around ground-grown clumps each spring.[^rhs-lovage]

<a id="mines"></a>
Celery leaf mining fly can affect lovage, producing pale-green blotches that dry into brown, papery areas.[^rhs-celery-miner]

<a id="miner-response"></a>
Some mining damage can be tolerated; check susceptible plants regularly and pinch out affected leaf portions on uncovered plants.[^rhs-celery-miner]

## Check damaged or declining foliage

Editorial investigation: inspect pale or papery patches for internal feeding and larvae, comparing them with missing leaf edges, whole-leaf wilting and generalized drying. Record patch progression, moisture and photographs. The source describes a recognizable candidate; scorch alone cannot identify the insect. Apply the limited response above only to the matching problem and watch new leaves for further mines. Existing papery tissue is not a recovery indicator.

For wet or dry roots without evidence of mining, apply the system-specific moisture check rather than removing leaves as an insect treatment. Refer widespread collapse or an uncertain pest to local plant-health advice. No pesticide, disease cure, watering volume or pest threshold is established.

Pot feeding and annual ground nutrient needs remain dependent on medium/soil and local guidance. The mulch claim is not a complete fertilizer programme. Perennial division and winter protection outside the source context are open. [Harvest timing and action](harvest-lovage-leaves.md) · [Crop](../crops/lovage.md) · [Sources](../sources/lovage-research.md).


[^rhs-lovage]: [RHS Advice Team — How to Grow Lovage](https://www.rhs.org.uk/herbs/lovage/grow-your-own).
[^rhs-celery-miner]: [RHS Advice Team — Celery leaf mining fly](https://www.rhs.org.uk/biodiversity/celery-leaf-mining-fly).
