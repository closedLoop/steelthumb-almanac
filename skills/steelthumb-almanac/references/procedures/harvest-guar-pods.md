---
type: Procedure
title: Harvest tender guar pods
description: Repeated vegetable-pod collection with an explicit preparation boundary.
status: draft
sources:
- id: prosea-guar
  title: L. J. Wong and C. Parmar — Cyamopsis tetragonoloba, PROSEA; Pl@ntUse hosted monograph
  resource: https://plantuse.plantnet.org/en/Cyamopsis_tetragonoloba_(PROSEA)
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pick
    kind: recommendation
    statement: Pick tender guar pods every 2–3 days during the green-pod harvest period.
    applicability:
      conditions: Vegetable-purpose harvest, not grain or fodder maturity.
    evidence:
    - source_id: prosea-guar
      relation: supports
      locator: Harvesting, final paragraph
    quantity:
      property: picking_interval
      unit: day
      min: 2
      max: 3
      basis: Interval between pickings while suitable tender pods are developing.
  - id: preparation
    kind: descriptive
    statement: PROSEA calls for thorough boiling of green pods in its discussion of hydrocyanic acid.
    applicability:
      conditions: Source warning; it does not give a validated household time, water ratio or endpoint.
    evidence:
    - source_id: prosea-guar
      relation: supports
      locator: Properties, first paragraph
  relations:
  - predicate: applies_to
    target: /crops/guar.md
---

# Harvest tender guar pods

<a id="pick"></a>
Pick tender guar pods every 2–3 days during the green-pod harvest period.[^prosea-guar]

<a id="preparation"></a>
PROSEA calls for thorough boiling of green pods in its discussion of hydrocyanic acid.[^prosea-guar]

Have clean containers, labels and scissors if needed. Editorial physical method: support the plant with one hand and detach or clip tender pods at their stalks without pulling the plant. Inspect successive clusters and record tenderness and collection dates. This hand-scale method is an adaptation of the source's picking instruction, not a comparative technique trial.

Use actual pod condition rather than treating a maturity interval as a universal deadline. Exact pod size and tenderness criteria should come from the selected vegetable cultivar. Do not mix pods retained for mature seed with the vegetable lot.

Obtain a complete food-preparation method before serving; this page does not establish that a brief blanch, drying, frying or raw tasting meets the source's boiling requirement. No numerical toxin concentration or guaranteed detoxification endpoint is adopted. Home storage duration, preservation and mature-grain preparation require separate evidence. [Care investigation](care-for-guar.md) · [Crop hub](../crops/guar.md).


[^prosea-guar]: [L. J. Wong and C. Parmar — Cyamopsis tetragonoloba, PROSEA; Pl@ntUse hosted monograph](https://plantuse.plantnet.org/en/Cyamopsis_tetragonoloba_(PROSEA)).
