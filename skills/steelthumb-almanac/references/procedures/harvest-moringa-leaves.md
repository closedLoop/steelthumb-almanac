---
type: Procedure
title: Harvest moringa leaves
description: Physical leaf picking and dense-stand cutting kept as separate branches.
status: draft
sources:
- id: avrdc-moringa2003
  title: M. C. Palada and L. C. Chang — Suggested Cultural Practices for Moringa, AVRDC 03-545 (March
    2003; mirrored PDF)
  resource: https://himalayanblossoms.com/PDF%20Files/Sijan/Suggested%20Cultural%20Practices.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: tree-pick
    kind: recommendation
    statement: For tree-form plants 1.5–2 m tall, snap leaf stems from branches; allow new shoots before
      picking again.
    applicability:
      conditions: Moringa oleifera leaf production; AVRDC practices developed in Taiwan lowlands, March
        2003.
    evidence:
    - source_id: avrdc-moringa2003
      relation: supports
      locator: PDF page 5 — Harvesting, first paragraph
    quantity:
      property: tree_height_at_leaf_harvest
      unit: m
      min: 1.5
      max: 2
      basis: Tree-form harvesting branch, not dense-stand cutting readiness.
  - id: dense-cut
    kind: recommendation
    statement: For closely spaced dense stands, cut plants 10–20 cm above soil.
    applicability:
      conditions: Moringa oleifera leaf production; AVRDC practices developed in Taiwan lowlands, March
        2003.
    evidence:
    - source_id: avrdc-moringa2003
      relation: supports
      locator: PDF page 5 — Harvesting, dense-stand branch
    quantity:
      property: dense_stand_cut_height
      unit: cm
      min: 10
      max: 20
      basis: Height above ground; first-cut readiness not specified here.
  - id: fresh
    kind: recommendation
    statement: Harvest fresh leaves early in the morning and keep bundles shaded.
    applicability:
      conditions: Moringa oleifera leaf production; AVRDC practices developed in Taiwan lowlands, March
        2003.
    evidence:
    - source_id: avrdc-moringa2003
      relation: supports
      locator: PDF page 5 — Harvesting, fresh vegetables paragraph
  relations:
  - predicate: applies_to
    target: /crops/moringa-leaves.md
---

# Harvest moringa leaves

## Purpose and prerequisites

Collect fresh leaves from identified [M. oleifera](../crops/moringa-leaves.md). Record stand form and intended leaf use; have clean collection containers and an appropriate cutting tool for a dense stand. Do not use the tree-height gate as an inferred first-cut gate for intensive beds. Obtain stock/system-specific first-cut readiness before attempting that branch.

## Choose the matching action

<a id="tree-pick"></a>
For tree-form plants 1.5–2 m tall, snap leaf stems from branches; allow new shoots before picking again.[^avrdc-moringa2003]

<a id="dense-cut"></a>
For closely spaced dense stands, cut plants 10–20 cm above soil.[^avrdc-moringa2003]

<a id="fresh"></a>
Harvest fresh leaves early in the morning and keep bundles shaded.[^avrdc-moringa2003]

## Follow-up

Record picked or cut plants, cutting height, leaf condition and subsequent regrowth. Editorial check: distinguish absent regrowth from leaves that regrow but deteriorate; review water, drainage, inputs and damage before shortening harvest intervals. The [Senegal report](../guides/moringa-senegal-leaf-beds.md) describes one seasonal interval, not a universal schedule.

The source's tree-form age wording is not transferred to intensive production. Storage, washing, cooking and safe powder processing require their own evidence; shade alone does not establish a shelf life or food-safety control. No promised harvest mass, repeated-cut count or recovery time. [Source scope](../sources/moringa-leaves-research.md).


[^avrdc-moringa2003]: [M. C. Palada and L. C. Chang — Suggested Cultural Practices for Moringa, AVRDC 03-545 (March 2003; mirrored PDF)](https://himalayanblossoms.com/PDF%20Files/Sijan/Suggested%20Cultural%20Practices.pdf).


[Additional African care and seasonal decisions](../guides/moringa-african-leaf-care.md) now cover qualitative irrigation and shaping; numeric input rates and intensive first-cut readiness remain unresolved.
