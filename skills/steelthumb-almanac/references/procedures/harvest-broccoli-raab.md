---
type: Procedure
title: Harvest broccoli raab greens and shoots
description: UF/IFAS cutting branch with a bud-closure cue and explicit regrowth uncertainty.
status: draft
sources:
- id: uf-raab
  title: James M. Stephens, UF/IFAS — Broccoli, Raab, HS566 (reviewed 2018), publisher-authored PDF mirrored
    by Growables
  resource: https://www.growables.org/informationVeg/documents/BroccoliRaab.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: buds
    kind: recommendation
    statement: Harvest leaves and flower shoots before the buds open.
    applicability:
      conditions: UF/IFAS raab guidance reviewed 2018; source’s greens-harvest context.
    evidence:
    - source_id: uf-raab
      relation: supports
      locator: PDF page 1, Description
  - id: cut
    kind: recommendation
    statement: At 10–15 inches tall, cut at ground level or at the transition from tough to succulent
      stem tissue.
    applicability:
      conditions: UF/IFAS raab greens-harvest branch; not a guarantee of regrowth.
    evidence:
    - source_id: uf-raab
      relation: supports
      locator: PDF page 2, Harvesting and Use
    quantity:
      property: harvest_plant_height
      unit: in
      min: 10
      max: 15
      basis: Whole plant height at harvest in the Florida guide; not cut stem length.
  relations:
  - predicate: applies_to
    target: /crops/broccoli-raab.md
---

# Harvest broccoli raab greens and shoots

Use identified [broccoli raab](../crops/broccoli-raab.md), a cutting tool and a harvest container. This is the Florida guide’s greens-cutting branch. Combining it with the [supplier direct-sowing layout](sow-broccoli-raab.md) is an editorial transfer between source routes, not a documented comparative trial.

<a id="buds"></a>
Harvest leaves and flower shoots before the buds open.[^uf-raab]

<a id="cut"></a>
At 10–15 inches tall, cut at ground level or at the transition from tough to succulent stem tissue.[^uf-raab]

<a id="follow-up"></a>
## Follow up and investigate

Record whether the cut removed the whole plant or retained a lower stem; observe subsequent growth before planning another harvest. This collection does not promise repeated cuts after ground-level removal.

Editorial check: flowering buds indicate a missed harvest stage, while holes or missing leaf tissue call for pest inspection and review of the [young-plant exclusion cover](sow-broccoli-raab.md#protect). For fast flowering, record cultivar, sowing date and weather, then consult a local seasonal route. The [Florida warmth warning](../sources/broccoli-raab-research.md#season) is region-specific. Do not apply Burgundy pinching merely because both crops bear small buds. Food preparation, storage and seed saving are outside this procedure.


[^uf-raab]: [James M. Stephens, UF/IFAS — Broccoli, Raab, HS566 (reviewed 2018), publisher-authored PDF mirrored by Growables](https://www.growables.org/informationVeg/documents/BroccoliRaab.pdf).
