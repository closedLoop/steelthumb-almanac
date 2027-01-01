---
type: Procedure
title: Harvest parsnip
description: Recognize the UK harvest stage and loosen roots for fresh use.
status: draft
sources:
- id: rhs-parsnip
  title: RHS Advice Team — How to grow parsnips
  resource: https://www.rhs.org.uk/vegetables/parsnips/grow-your-own
- id: isu-parsnip
  title: Aaron Steil, Iowa State University Extension — Growing Carrots and Parsnips (reviewed April 2023)
  resource: https://yardandgarden.extension.iastate.edu/how-to/growing-carrots-and-parsnips
- id: usu-parsnip
  title: Dan Drost, Utah State University Extension — How to Grow Parsnips in Your Garden (June 2020)
  resource: https://extension.usu.edu/yardandgarden/research/parsnips-in-the-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: readiness
    kind: recommendation
    statement: In the UK route, roots are ready to lift as foliage begins dying down in late summer or
      autumn.
    applicability:
      conditions: Cultivated parsnip roots in UK outdoor soil; RHS route, not a global calendar.
    evidence:
    - source_id: rhs-parsnip
      relation: supports
      locator: Harvesting, first paragraph
  - id: lift
    kind: recommendation
    statement: Insert a garden fork alongside the row to loosen the soil, then lift roots carefully to
      limit breakage.
    applicability:
      conditions: Cultivated parsnips, physical harvest action; Iowa guidance.
    evidence:
    - source_id: isu-parsnip
      relation: supports
      locator: Harvesting and Storage, parsnip lifting paragraph
  - id: spring-limit
    kind: recommendation
    statement: For an overwintered Utah crop, harvest before new leaves grow because root quality then
      declines.
    applicability:
      conditions: Utah overwintered field roots only; not a complete overwintering protection protocol.
    evidence:
    - source_id: usu-parsnip
      relation: supports
      locator: Frequently Asked Questions — Can parsnips be left in the soil over winter?
  relations:
  - predicate: applies_to
    target: /crops/parsnip.md
---

# Harvest parsnip

Have a garden fork and collection container; use the [handling precautions](care-for-parsnip.md#handling). Verify that the marked crop is your cultivated parsnip planting. Sample a root at the selected harvest stage and record its size and condition.

<a id="readiness"></a>
In the UK route, roots are ready to lift as foliage begins dying down in late summer or autumn.[^rhs-parsnip]

<a id="lift"></a>
Insert a garden fork alongside the row to loosen the soil, then lift roots carefully to limit breakage.[^isu-parsnip]

<a id="spring-limit"></a>
For an overwintered Utah crop, harvest before new leaves grow because root quality then declines.[^usu-parsnip]

Inspect for cracks, branching, decay and tunnels; refer unexplained damage to [the care checks](care-for-parsnip.md). Do not classify a damaged root as fit to eat from this procedure alone.

The spring endpoint is a boundary for an already overwintered crop, not instructions to overwinter in every climate. Frozen-soil access, mulch specification and waterlogging need local evidence. Refrigerator storage durations differ among the inspected sources; no combined duration is adopted. Use the separately scoped [fresh-root storage task](store-parsnip.md) for handling and condition checks; its unresolved duration is not a long-keeping promise. Food preservation and seed harvest remain separate tasks. [Crop hub](../crops/parsnip.md).


[^rhs-parsnip]: [RHS Advice Team — How to grow parsnips](https://www.rhs.org.uk/vegetables/parsnips/grow-your-own).
[^isu-parsnip]: [Aaron Steil, Iowa State University Extension — Growing Carrots and Parsnips (reviewed April 2023)](https://yardandgarden.extension.iastate.edu/how-to/growing-carrots-and-parsnips).
[^usu-parsnip]: [Dan Drost, Utah State University Extension — How to Grow Parsnips in Your Garden (June 2020)](https://extension.usu.edu/yardandgarden/research/parsnips-in-the-garden).
