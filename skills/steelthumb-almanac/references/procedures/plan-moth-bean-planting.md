---
type: Procedure
title: Plan a dryland moth-bean planting
description: Resolve cultivar, soil, season and missing establishment inputs before sowing.
status: draft
sources:
- id: cazri-moth
  title: D. Kumar, compiler — Production Technology for Moth bean in India, CAZRI, citation 2002
  resource: https://cazri.res.in/English/publications/KrishiKosh/92.pdf
- id: niti-moth
  title: NITI Aayog — Strategies and Pathways for Accelerating Growth in Pulses towards the Goal of Atmanirbharta,
    2025
  resource: https://www.niti.gov.in/node/1853
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soil
    kind: recommendation
    statement: CAZRI describes well-drained sandy ground for moth bean.
    applicability:
      conditions: Northwestern Indian arid production; not a container medium specification.
    evidence:
    - source_id: cazri-moth
      relation: supports
      locator: PDF page 20, printed page 12, Soil
  - id: rows
    kind: recommendation
    statement: CAZRI gives erect moth-bean types rows 30–35 cm apart.
    applicability:
      conditions: Historical branch listing RMO-40, RMO-257, RMO-225 and RMO-435; not all cultivars.
    evidence:
    - source_id: cazri-moth
      relation: supports
      locator: PDF page 24, printed page 13, Seed Rate and Sowing Methods
    quantity:
      property: row_spacing
      unit: cm
      min: 30
      max: 35
      basis: Inter-row spacing for named erect-type branch.
  - id: season
    kind: recommendation
    statement: NITI places regional sowing near monsoon onset, between the first and second showers, typically
      in July’s second or third week.
    applicability:
      conditions: Indian rainfed moth-bean discussion, particularly western Rajasthan; not a global calendar.
    evidence:
    - source_id: niti-moth
      relation: supports
      locator: Section 3.5.10, printed page 107
  relations:
  - predicate: applies_to
    target: /crops/moth-bean.md
---

# Plan a dryland moth-bean planting

## Purpose and prerequisites

Prepare a locally applicable planting plan from a labeled grain-purpose cultivar, seed-lot germination information, site/soil assessment, rainfall history and supplier or regional extension advice. Have a measured plot and record the intended use. This task produces a plan; it does not claim to provide every input needed to sow.

<a id="soil"></a>
CAZRI describes well-drained sandy ground for moth bean.[^cazri-moth]

<a id="rows"></a>
CAZRI gives erect moth-bean types rows 30–35 cm apart.[^cazri-moth]

<a id="season"></a>
NITI places regional sowing near monsoon onset, between the first and second showers, typically in July’s second or third week.[^niti-moth]

Editorial planning sequence: identify the actual growth habit and regional maturity fit; choose the applicable row branch; assess drainage and expected establishment moisture; obtain the exact planting depth and within-row stand or germination-adjusted seed rate from a current cultivar-specific source. Resolve light/exposure, soil-test nutrition, compatible inoculant and any label restrictions. Write these inputs into the plan before sowing. Fodder seed rates do not substitute for grain density.

The older bulletin has a separate wider-row branch for spreading material; the ICAR drought demonstration also used a different cultivar/layout package. Neither is averaged into the erect-type setting. A missed rainfall window calls for a local timing decision, not copying a calendar from another region. The inspected planting sources do not establish depth or a complete per-station seed count, so those remain blocking inputs for execution.

Once local advice supplies the missing inputs, record sowing and emergence separately. For poor emergence, inspect whether seed is missing, buried under shifted sand, dry or decayed and compare unaffected rows before resowing. Continue [care](care-for-moth-bean.md) and [harvest](harvest-moth-bean.md). [Crop hub](../crops/moth-bean.md).


[^cazri-moth]: [D. Kumar, compiler — Production Technology for Moth bean in India, CAZRI, citation 2002](https://cazri.res.in/English/publications/KrishiKosh/92.pdf).
[^niti-moth]: [NITI Aayog — Strategies and Pathways for Accelerating Growth in Pulses towards the Goal of Atmanirbharta, 2025](https://www.niti.gov.in/node/1853).
