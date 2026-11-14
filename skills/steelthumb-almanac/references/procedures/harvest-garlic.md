---
type: Procedure
title: Harvest garlic
description: Planting cloves for bulbs; UK ground/pot route with distinct Minnesota depth and harvest
  cues.
status: draft
sources:
- id: umn-garlic
  title: Growing garlic in home gardens — UMN Extension
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-garlic
- id: rhs-garlic
  title: How to grow garlic — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/garlic/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/garlic.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: readiness
    kind: recommendation
    statement: Begin checking when lower leaves brown but half or slightly more of the upper leaves remain
      green; test bulbs should have cloves filling their skins.
    applicability:
      conditions: Minnesota garlic guidance.
    evidence:
    - source_id: umn-garlic
      relation: supports
      locator: Harvest
  - id: lifting
    kind: recommendation
    statement: Dig bulbs carefully with a fork and handle gently.
    applicability:
      conditions: RHS UK garlic from cloves; cultivar affects season/cold requirement.
    evidence:
    - source_id: rhs-garlic
      relation: supports
      locator: Harvesting
---

# Harvest garlic

Recognize readiness and collect the intended harvest.

Scope: Planting cloves for bulbs; UK ground/pot route with distinct Minnesota depth and harvest cues.

Before starting, identify the route and crop stage from [planting](plant-garlic.md); have water or harvest tools appropriate to the steps below.

## Steps and supported decisions

<a id="readiness"></a>
Begin checking when lower leaves brown but half or slightly more of the upper leaves remain green; test bulbs should have cloves filling their skins.[^umn-garlic]

<a id="lifting"></a>
Dig bulbs carefully with a fork and handle gently.[^rhs-garlic]

## Follow-up and unresolved decisions

Record harvest stage and quality separately from the proposed care checks.

[Crop card and remaining gaps](../crops/garlic.md) · [Growing system](../systems/outdoor-grow-bags.md). [Source context and shared evidence limits](../sources/next-crops2-research.md).

[^umn-garlic]: [Growing garlic in home gardens — UMN Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-garlic).
[^rhs-garlic]: [How to grow garlic — RHS Advice Team](https://www.rhs.org.uk/vegetables/garlic/grow-your-own).
