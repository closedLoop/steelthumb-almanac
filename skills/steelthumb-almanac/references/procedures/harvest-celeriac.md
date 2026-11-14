---
type: Procedure
title: Harvest celeriac
description: Assess swollen-base size and lift plants with winter-soil limits retained.
status: draft
sources:
- id: johnny-brilliant-celeriac
  title: Johnny’s Selected Seeds — Brilliant Celeriac Seed, 245 (undated)
  resource: https://www.johnnyseeds.com/vegetables/celery-and-celeriac/celeriac-celery-root/brilliant-celeriac-seed-245.html
- id: rhs-celeriac
  title: RHS Advice Team — How to Grow Celeriac (undated)
  resource: https://www.rhs.org.uk/vegetables/celeriac/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: size
    kind: recommendation
    statement: Johnny’s celeriac harvest target is 3–5 inches in diameter.
    applicability:
      conditions: Celeriac swollen-base harvest; initial Johnny’s Brilliant nursery with UK RHS field-layout/care
        transfer. Not stalk celery or a worldwide schedule.
    evidence:
    - source_id: johnny-brilliant-celeriac
      relation: supports
      locator: HARVEST
    quantity:
      property: harvest_diameter
      unit: in
      min: 3
      max: 5
      basis: Swollen edible base, not plant height; product-page target.
  - id: lift
    kind: recommendation
    statement: Ease individual plants from the soil with a fork.
    applicability:
      conditions: Celeriac swollen-base harvest; initial Johnny’s Brilliant nursery with UK RHS field-layout/care
        transfer. Not stalk celery or a worldwide schedule.
    evidence:
    - source_id: rhs-celeriac
      relation: supports
      locator: Harvesting
  - id: winter-limit
    kind: recommendation
    statement: In heavy or winter-waterlogged soil, RHS advises lifting in late autumn for storage.
    applicability:
      conditions: Celeriac swollen-base harvest; initial Johnny’s Brilliant nursery with UK RHS field-layout/care
        transfer. Not stalk celery or a worldwide schedule.
    evidence:
    - source_id: rhs-celeriac
      relation: supports
      locator: Storing
  relations:
  - predicate: applies_to
    target: /crops/celeriac.md
---

# Harvest celeriac

Identify the [celeriac crop](../crops/celeriac.md) and cultivar. Have a ruler and garden fork; use the [handling precaution](care-for-celeriac.md#handling). This fresh-harvest procedure combines the supplier’s size cue with RHS lifting, not a tested integrated trial.

<a id="size"></a>
Johnny’s celeriac harvest target is 3–5 inches in diameter.[^johnny-brilliant-celeriac]

<a id="lift"></a>
Ease individual plants from the soil with a fork.[^rhs-celeriac]

<a id="winter-limit"></a>
In heavy or winter-waterlogged soil, RHS advises lifting in late autumn for storage.[^rhs-celeriac]

Measure the swollen base, not the leaves. Use actual quality and local conditions alongside [Brilliant’s maturity estimate](../cultivars/celeriac-brilliant.md#maturity). Do not assume the UK in-ground winter practice works through every climate’s freezes. A storage requirement is not a complete storage method: the [storage evidence guide](../guides/celeriac-storage-evidence.md) supplies temperature/humidity references, while sanitation, packing and equipment-specific operation still need a complete plan before holding a large crop.

Record date, size, texture and any pest or internal damage. Containers, preservation, household storage lifespan and repeated harvest from a lifted plant are not established. [Source inspection](../sources/celeriac-research.md).


[^johnny-brilliant-celeriac]: [Johnny’s Selected Seeds — Brilliant Celeriac Seed, 245 (undated)](https://www.johnnyseeds.com/vegetables/celery-and-celeriac/celeriac-celery-root/brilliant-celeriac-seed-245.html).
[^rhs-celeriac]: [RHS Advice Team — How to Grow Celeriac (undated)](https://www.rhs.org.uk/vegetables/celeriac/grow-your-own).
