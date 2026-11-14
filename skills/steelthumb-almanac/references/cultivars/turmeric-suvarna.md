---
type: Cultivar
title: Suvarna turmeric
description: Named Indian turmeric selection with scoped duration and unresolved quality figures.
status: draft
sources:
- id: iisr-suvarna
  title: ICAR-IISR — Suvarna (Turmeric)
  resource: https://www.spices.res.in/pages/suvarna-turmeric
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selection
    kind: descriptive
    statement: Suvarna is an ICAR-IISR selection from Assam germplasm PCT-8, released in 1987 for Kerala,
      Karnataka and Andhra Pradesh.
    applicability:
      conditions: Suvarna cultivar release description, not local availability or universal adaptation.
    evidence:
    - source_id: iisr-suvarna
      relation: supports
      locator: Attribute Details
  - id: duration
    kind: descriptive
    statement: ICAR-IISR lists Suvarna crop duration as 200 days and its rhizome color as deep orange.
    applicability:
      conditions: Suvarna in its release guidance; actual maturity depends on growing conditions.
    evidence:
    - source_id: iisr-suvarna
      relation: supports
      locator: Crop Duration; Morphological Characters
    quantity:
      property: crop_duration
      unit: day
      value: 200
      basis: Publisher cultivar description, not guaranteed harvest date.
  relations:
  - predicate: cultivar_of
    target: /crops/turmeric.md
---

# Suvarna turmeric

<a id="selection"></a>
Suvarna is an ICAR-IISR selection from Assam germplasm PCT-8, released in 1987 for Kerala, Karnataka and Andhra Pradesh.[^iisr-suvarna]

<a id="duration"></a>
ICAR-IISR lists Suvarna crop duration as 200 days and its rhizome color as deep orange.[^iisr-suvarna]

Use this selection only with an actual identified stock source. Retain the stock label; this page does not establish that every spelling of a similar trade name refers to PCT-8. [Planting](../procedures/plant-turmeric.md), [care](../procedures/care-for-turmeric.md) and [harvest](../procedures/harvest-turmeric.md) belong to the [turmeric crop](../crops/turmeric.md), with their own regional scopes. A Florida growing method is not a Suvarna trial.

The publisher cultivar page and 2019 handbook differ on dry recovery and curcumin values. Those composition/yield figures are withheld pending reconciliation of trial, analytical basis and provisional status. No health efficacy or superior performance is inferred from rhizome color. See [source notes](../sources/turmeric-research.md).


[^iisr-suvarna]: [ICAR-IISR — Suvarna (Turmeric)](https://www.spices.res.in/pages/suvarna-turmeric).
