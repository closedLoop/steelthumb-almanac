---
type: Cultivar
title: Bhagwa pomegranate
description: Named Indian fruiting selection with a conditional fruit-set maturity interval.
status: draft
sources:
- id: icar-pom-faq
  title: ICAR-NRCP — Frequently Asked Questions on Pomegranate (September 2018)
  resource: https://publications.nrcpomegranate.in/wp-content/uploads/2025/09/FAQ-English.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: maturity
    kind: descriptive
    statement: ICAR gives approximately six months from fruit set to maturity for Bhagwa, varying with
      climate and management.
    applicability:
      conditions: ICAR-NRCP 2018 Indian orchard advisory; local disease and season context required.
    evidence:
    - source_id: icar-pom-faq
      relation: supports
      locator: Printed p.7, Q38
    quantity:
      property: fruit_set_to_maturity
      unit: month
      value: 6
      basis: Approximate Bhagwa interval from fruit set, not planting or flowering; variation of weeks
        noted by source.
  relations:
  - predicate: cultivar_of
    target: /crops/pomegranate.md
---

# Bhagwa pomegranate

<a id="maturity"></a>
ICAR gives approximately six months from fruit set to maturity for Bhagwa, varying with climate and management.[^icar-pom-faq]

A cultivar of [pomegranate](../crops/pomegranate.md). Retain the nursery label and [planting-material evidence](../guides/pomegranate-india-material-and-seasons.md); the cultivar name does not certify health or propagation method. The maturity interval is a planning cue, not a harvest command. Use [maturity observations and physical picking](../procedures/harvest-pomegranates.md), noting that its picking guidance is from separate US sources, not a Bhagwa trial.

Named nursery identity, fruit-color thresholds, seed texture, regional performance, pollination response, cold tolerance and container care remain unverified here. No economic superiority, yield or storage-life claim is adopted. [Indian source inspection](../sources/pomegranate-india-research.md).


[^icar-pom-faq]: [ICAR-NRCP — Frequently Asked Questions on Pomegranate (September 2018)](https://publications.nrcpomegranate.in/wp-content/uploads/2025/09/FAQ-English.pdf).
