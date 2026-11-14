---
type: Procedure
title: Harvest runner-bean pods
description: Tender-pod readiness and two-handed picking, with the cooked-food boundary.
status: draft
sources:
- id: rhs-runner
  title: RHS Advice Team — How to grow runner beans
  resource: https://www.rhs.org.uk/vegetables/runner-beans/grow-your-own
- id: rhs-set
  title: 'RHS Advice Team — Runner beans: failure to set pods'
  resource: https://www.rhs.org.uk/problems/runner-beans-failure-to-set-pods
- id: bc-school
  title: BC Agriculture in the Classroom Foundation — School Garden Resource
  resource: https://www.bcaitc.ca/sites/default/files/resources/School%20Garden%20Resource.pdf
- id: bfr-runner
  title: German Federal Institute for Risk Assessment — Runner Bean
  resource: https://www.bfr.bund.de/en/risk-communication/dialog-formats/bfr-poisonous-plants-garden/runner-bean/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ready
    kind: recommendation
    statement: Pick tender, stringless pods that snap readily while the enclosed seeds remain small and
      pale.
    applicability:
      conditions: UK runner-bean guidance; climbing plants for tender pods, not a global dry-seed protocol.
    evidence:
    - source_id: rhs-runner
      relation: supports
      locator: Harvesting
  - id: interval
    kind: recommendation
    statement: Pick every two or three days to limit mature pods that inhibit further production.
    applicability:
      conditions: UK runner-bean guidance; climbing plants for tender pods, not a global dry-seed protocol.
    evidence:
    - source_id: rhs-set
      relation: supports
      locator: What causes the problem?, infrequent harvesting bullet
    quantity:
      property: harvest_interval
      unit: day
      min: 2
      max: 3
      basis: RHS active tender-pod harvest, not first-harvest timing.
  - id: detach
    kind: recommendation
    statement: Use both hands to break the stem at the top of each runner-bean pod.
    applicability:
      conditions: BC school-garden physical harvest instruction; no transfer of its calendar.
    evidence:
    - source_id: bc-school
      relation: supports
      locator: Printed/PDF page 11, July to September, Scarlet Runner Beans
  - id: raw
    kind: descriptive
    statement: Raw runner-bean fruits and leaves contain poisonous lectins; the fruits are edible when
      cooked.
    applicability:
      conditions: Phaseolus coccineus food boundary; no validated cooking duration supplied.
    evidence:
    - source_id: bfr-runner
      relation: supports
      locator: Description, raw fruits and leaves
  relations:
  - predicate: applies_to
    target: /crops/runner-bean.md
---

# Harvest runner-bean pods

Use correctly labeled food-crop plants and a harvest container. This is the tender whole-pod task, not dry-seed collection. Combining the BC hand action with UK readiness guidance is an editorial synthesis, not a trial.

<a id="ready"></a>
Pick tender, stringless pods that snap readily while the enclosed seeds remain small and pale.[^rhs-runner]

<a id="interval"></a>
Pick every two or three days to limit mature pods that inhibit further production.[^rhs-set]

<a id="detach"></a>
Use both hands to break the stem at the top of each runner-bean pod.[^bc-school]

<a id="raw"></a>
Raw runner-bean fruits and leaves contain poisonous lectins; the fruits are edible when cooked.[^bfr-runner]

Support the attachment while detaching; inspect for vine tearing and adjust hand placement on the next pod. Record pod tenderness and seed development across pickings. Generic pod length is not a universal harvest threshold across cultivars. Do not taste raw pods to test tenderness.

This page ends at harvest. It does not provide a complete cooking, cooling, freezing or canning process. Obtain runner-bean-specific food-preparation guidance before eating; no cooking duration is inferred from a common dry kidney-bean protocol. Neither edible cooked pods nor ornamental use establishes edible raw microgreens, leaves or roots. [Care](care-for-runner-bean.md) · [Crop hub](../crops/runner-bean.md) · [Source limitations](../sources/runner-bean-research.md).


[^rhs-runner]: [RHS Advice Team — How to grow runner beans](https://www.rhs.org.uk/vegetables/runner-beans/grow-your-own).
[^rhs-set]: [RHS Advice Team — Runner beans: failure to set pods](https://www.rhs.org.uk/problems/runner-beans-failure-to-set-pods).
[^bc-school]: [BC Agriculture in the Classroom Foundation — School Garden Resource](https://www.bcaitc.ca/sites/default/files/resources/School%20Garden%20Resource.pdf).
[^bfr-runner]: [German Federal Institute for Risk Assessment — Runner Bean](https://www.bfr.bund.de/en/risk-communication/dialog-formats/bfr-poisonous-plants-garden/runner-bean/).
