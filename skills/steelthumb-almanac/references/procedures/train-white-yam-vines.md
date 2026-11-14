---
type: Procedure
title: Train established white-yam vines and repair mounds
description: Limited field-care task adapted from IITA trial management.
status: draft
sources:
- id: iita-trial
  title: 'Alex Edemodu and coauthors — IITA-YM-SOP07-01: Yam Trial Management, 15 July 2022'
  resource: https://data.iita.org/dataset/3728c202-5dee-4dbc-b1f0-56cddb2fc91e/resource/34de9ca3-601b-4566-99ca-8b46464ce8c1/download/iita-yam-sop07-trial-management-validated.docx.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stakes
    kind: recommendation
    statement: For staked trials, IITA uses support materials 2–3 m high.
    applicability:
      conditions: Trial example adapted here for an already established staked crop; anchoring and load
        capacity unspecified.
    evidence:
    - source_id: iita-trial
      relation: supports
      locator: Page 7, Staking and Trailing
    quantity:
      property: support_height
      unit: m
      min: 2
      max: 3
      basis: IITA trial support example, not a universal cultivar optimum.
  - id: train
    kind: recommendation
    statement: Guide vines, especially lateral branches, to their stakes at least twice weekly during
      active growth.
    applicability:
      conditions: IITA trial maintenance frequency; observe local growth and support condition.
    evidence:
    - source_id: iita-trial
      relation: supports
      locator: Page 7, Staking and Trailing
    quantity:
      property: minimum_training_frequency
      unit: session/week
      value: 2
      basis: During active vine growth.
  - id: earth
    kind: recommendation
    statement: Rebuild washed-down ridges or mounds when erosion exposes roots or tubers.
    applicability:
      conditions: Established soil-grown yam; do not infer a container depth.
    evidence:
    - source_id: iita-trial
      relation: supports
      locator: Page 6, Earthing-up or Re-mounding
  relations:
  - predicate: applies_to
    target: /crops/yam-dioscorea-rotundata.md
---

# Train established white-yam vines and repair mounds

For an already established, identified [white-yam](../crops/yam-dioscorea-rotundata.md) crop assigned to a staked growing method, have locally suitable supports and a hoe ready. Confirm the support arrangement and anchoring with local growing guidance before installation. This task does not supply a complete establishment, irrigation or nutrient program.

<a id="stakes"></a>
For staked trials, IITA uses support materials 2–3 m high.[^iita-trial]

<a id="train"></a>
Guide vines, especially lateral branches, to their stakes at least twice weekly during active growth.[^iita-trial]

<a id="earth"></a>
Rebuild washed-down ridges or mounds when erosion exposes roots or tubers.[^iita-trial]

Editorial sequence: inspect supports, guide growing branches without force and keep cultivar rows identifiable. Check after heavy rain for erosion and exposed underground parts, repairing the mound carefully. If a support leans or breaks, secure or replace it before guiding more growth onto it. Record subsequent vine growth and renewed exposure. A cultivar deliberately grown without stakes is a different route, not an automatic failure.

Discolored foliage or arrested growth needs a separate soil/water and plant-health investigation. The SOP's trial fertilizer and pesticide recipes are not adopted as universal home-garden treatments. [Harvest](harvest-white-yam-tubers.md) · [Source boundaries](../sources/white-yam-research.md).


[^iita-trial]: [Alex Edemodu and coauthors — IITA-YM-SOP07-01: Yam Trial Management, 15 July 2022](https://data.iita.org/dataset/3728c202-5dee-4dbc-b1f0-56cddb2fc91e/resource/34de9ca3-601b-4566-99ca-8b46464ce8c1/download/iita-yam-sop07-trial-management-validated.docx.pdf).
