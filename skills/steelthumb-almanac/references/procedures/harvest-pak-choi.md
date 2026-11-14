---
type: Procedure
title: Harvest pak choi leaves or whole rosettes
description: Different physical actions for repeated leaves and a whole-plant harvest.
status: draft
sources:
- id: rhs-pak
  title: RHS Advice Team — How to grow pak choi
  resource: https://www.rhs.org.uk/vegetables/pak-choi/grow-your-own
- id: uh-pak
  title: University of Hawaiʻi CTAHR Get Local — Pak Choy
  resource: https://manoa.hawaii.edu/ctahr/getlocal/wp-content/uploads/2017/11/pak-choy.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: baby-pick
    kind: recommendation
    statement: For repeated baby leaves, snip a few individual leaves per plant; flowering ends this picking
      route.
    applicability:
      conditions: RHS UK home-garden pak choi; harvest stage and cultivar must be selected.
    evidence:
    - source_id: rhs-pak
      relation: supports
      locator: Harvesting, baby leaves
  - id: whole-cut
    kind: recommendation
    statement: Harvest compact, firm rosettes by cutting through the stem base with a sharp knife.
    applicability:
      conditions: RHS UK home-garden pak choi; harvest stage and cultivar must be selected.
    evidence:
    - source_id: rhs-pak
      relation: supports
      locator: Harvesting, semi-mature/full-sized plants
  - id: handling
    kind: recommendation
    statement: Handle pak choi gently, remove damaged or yellow leaves, keep it out of heat and cool promptly.
    applicability:
      conditions: Fresh pak choi handling; not a food-safety validation.
    evidence:
    - source_id: uh-pak
      relation: supports
      locator: Harvest and Storage
  - id: storage
    kind: recommendation
    statement: CTAHR specifies 0–1°C storage for pak choi.
    applicability:
      conditions: Fresh harvested pak choi; duration and RH unspecified.
    evidence:
    - source_id: uh-pak
      relation: supports
      locator: Harvest and Storage
    quantity:
      property: storage_temperature
      unit: degC
      min: 0
      max: 1
      basis: Source also gives rounded 32–34°F.
  - id: wash
    kind: recommendation
    statement: Separate the leaves and rinse under clean running water before preparation.
    applicability:
      conditions: Pak choi culinary preparation.
    evidence:
    - source_id: uh-pak
      relation: supports
      locator: Selection and Preparation
  relations:
  - predicate: applies_to
    target: /crops/pak-choi.md
---

# Harvest pak choi leaves or whole rosettes

Choose the intended stage from [sowing](sow-pak-choi.md), and use clean scissors or a sharp knife and a clean harvest container. Keep cultivar and growing dates with the batch. The [Joi Choi calendar](../cultivars/pak-choi-joi-choi.md#maturity) is a scoped expectation, not a requirement to wait if flowering begins.

<a id="baby-pick"></a>
For repeated baby leaves, snip a few individual leaves per plant; flowering ends this picking route.[^rhs-pak]

<a id="whole-cut"></a>
Harvest compact, firm rosettes by cutting through the stem base with a sharp knife.[^rhs-pak]

<a id="handling"></a>
Handle pak choi gently, remove damaged or yellow leaves, keep it out of heat and cool promptly.[^uh-pak]

<a id="storage"></a>
CTAHR specifies 0–1°C storage for pak choi.[^uh-pak]

<a id="wash"></a>
Separate the leaves and rinse under clean running water before preparation.[^uh-pak]

For baby leaves, record regrowth before scheduling another picking; no fixed number of cuts or yield is established. For a rosette cut, this procedure does not promise a second full head. Inspect developing flower stalks using [care guidance](care-for-pak-choi.md) and choose prompt harvest rather than assuming the original leaf phase resumes.

No fresh-storage duration, humidity target, packaging trial or preserved-food process was established. The temperature is quality guidance and does not prove a batch safe or supply a shelf-life guarantee. [Crop hub](../crops/pak-choi.md) · [Sources](../sources/pak-choi-research.md).


[^rhs-pak]: [RHS Advice Team — How to grow pak choi](https://www.rhs.org.uk/vegetables/pak-choi/grow-your-own).
[^uh-pak]: [University of Hawaiʻi CTAHR Get Local — Pak Choy](https://manoa.hawaii.edu/ctahr/getlocal/wp-content/uploads/2017/11/pak-choy.pdf).
