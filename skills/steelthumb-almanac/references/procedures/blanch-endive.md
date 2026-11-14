---
type: Procedure
title: Blanch mature endive heads
description: Exclude light from dry mature leaves, monitor quality and harvest promptly.
status: draft
sources:
- id: rhs-endive
  title: RHS Advice Team — How to Grow Endive (undated)
  resource: https://www.rhs.org.uk/vegetables/endive/grow-your-own
- id: johnny-endive
  title: 'Johnny’s Selected Seeds — Chicory: Endive & Escarole, Key Growing Information'
  resource: https://www.johnnyseeds.com/growers-library/vegetables/chicory/chicory-endive-escarole-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: dry
    kind: recommendation
    statement: Begin blanching mature plants only when leaves are dry, to reduce rotting.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: rhs-endive
      relation: supports
      locator: Blanching endive
  - id: tie
    kind: recommendation
    statement: Loosely tie the leaves together with soft twine to exclude light.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: rhs-endive
      relation: supports
      locator: Blanching endive
  - id: ready
    kind: recommendation
    statement: RHS expects roughly two weeks, longer in cool autumn conditions; look for paler, tender
      central leaves.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: rhs-endive
      relation: supports
      locator: Blanching endive
    quantity:
      property: blanching_reference_duration
      unit: week
      value: 2
      basis: Approximate; readiness and season modify timing.
  - id: inspect
    kind: recommendation
    statement: Check for slugs and snails, blanch few heads at once, and use promptly.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: rhs-endive
      relation: supports
      locator: Blanching endive
  - id: supplier-alternative
    kind: recommendation
    statement: For its self-blanching varieties, Johnny’s describes a central cardboard disk or tied leaves
      about three days before harvest.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: johnny-endive
      relation: supports
      locator: BLANCHING
    quantity:
      property: supplier_blanching_lead_time
      unit: day
      value: 3
      basis: Separate supplier-specific forced-blanching branch, not a universal duration.
  relations:
  - predicate: applies_to
    target: /crops/endive.md
---

# Blanch mature endive heads

This optional task applies to mature [Cichorium endivia heads](../crops/endive.md), not forcing Belgian-endive roots. Select a few healthy heads and soft twine, and plan near-term use. The initial route follows RHS; it is not a trial of every self-blanching cultivar.

<a id="dry"></a>
Begin blanching mature plants only when leaves are dry, to reduce rotting.[^rhs-endive]

<a id="tie"></a>
Loosely tie the leaves together with soft twine to exclude light.[^rhs-endive]

<a id="ready"></a>
RHS expects roughly two weeks, longer in cool autumn conditions; look for paler, tender central leaves.[^rhs-endive]

<a id="inspect"></a>
Check for slugs and snails, blanch few heads at once, and use promptly.[^rhs-endive]

Check the centre during the process. Do not treat soft, deteriorating tissue as successful blanching merely because it is pale. Investigate excessive wetness and observed pests before repeating; no rescue or edibility conclusion is provided for decayed heads. Move ready heads to [harvest](harvest-endive.md), and record covering date, weather, colour, texture and losses.

## Supplier-specific alternative

<a id="supplier-alternative"></a>
For its self-blanching varieties, Johnny’s describes a central cardboard disk or tied leaves about three days before harvest.[^johnny-endive]

The shorter supplier interval differs from RHS. It is not a correction to the general UK method, nor permission to leave every cultivar covered for an averaged duration. Use instructions for the actual selection and inspect readiness; the [Benefine reference](../cultivars/endive-benefine.md#self-blanch) now supplies a named self-blanching description, without independent field validation. [Source notes](../sources/endive-research.md).


[^rhs-endive]: [RHS Advice Team — How to Grow Endive (undated)](https://www.rhs.org.uk/vegetables/endive/grow-your-own).
[^johnny-endive]: [Johnny’s Selected Seeds — Chicory: Endive & Escarole, Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/chicory/chicory-endive-escarole-key-growing-information.html).
