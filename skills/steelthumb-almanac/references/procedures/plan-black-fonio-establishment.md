---
type: Procedure
title: Plan black-fonio sowing and early care
description: Partial Nigerian field route; placement and local inputs must be resolved.
status: draft
sources:
- id: ncri-acha
  title: National Cereals Research Institute — Acha Research Programme
  resource: https://ncribadeggi.org.ng/acha-programme/
- id: fonio-nigeria-2026
  title: 'Muawiyya et al. 2026 — Fonio in Nigeria: Regional cultivation patterns, landrace diversity,
    and farmer knowledge'
  resource: https://nph.onlinelibrary.wiley.com/doi/full/10.1002/ppp3.70256
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: NCRI recommends sowing acha at the onset of local rains.
    applicability:
      conditions: NCRI Nigerian acha guidance covers both cultivated species; not a black-fonio-only spacing
        trial.
    evidence:
    - source_id: ncri-acha
      relation: supports
      locator: Sowing paragraph after maturity classes
  - id: rows
    kind: recommendation
    statement: NCRI gives 30 cm between drilled acha rows as an alternative to broadcasting.
    applicability:
      conditions: NCRI Nigerian acha guidance covers both cultivated species; not a black-fonio-only spacing
        trial.
    evidence:
    - source_id: ncri-acha
      relation: supports
      locator: Sowing paragraph after maturity classes
    quantity:
      property: row_spacing
      unit: cm
      value: 30
      basis: Between drilled rows; no in-row spacing supplied.
  - id: rate
    kind: recommendation
    statement: NCRI gives an acha seed rate of 25–30 kg/ha.
    applicability:
      conditions: NCRI Nigerian acha guidance covers both cultivated species; not a black-fonio-only spacing
        trial.
    evidence:
    - source_id: ncri-acha
      relation: supports
      locator: Sowing paragraph after maturity classes
    quantity:
      property: seed_rate
      unit: kg/ha
      min: 25
      max: 30
      basis: Published field seed rate; not a microgreen density.
  - id: weeding
    kind: descriptive
    statement: Surveyed Nigerian farmers described hand weeding as the preferred method as fonio develops.
    applicability:
      conditions: Reported practice across surveyed fonio localities; not a comparative intervention trial.
    evidence:
    - source_id: fonio-nigeria-2026
      relation: supports
      locator: Results 3.6, cultivation paragraph
  relations:
  - predicate: applies_to
    target: /crops/black-fonio.md
---

# Plan black-fonio sowing and early care

Prepare authenticated black-fonio seed, a measured field area, row markers, a seed scale and local crop advice. For [NCRIACH 1](../cultivars/ncriach-1.md), request its current production sheet. This planning procedure does not fill unknown planting inputs with white-fonio settings.

<a id="season"></a>
NCRI recommends sowing acha at the onset of local rains.[^ncri-acha]

<a id="rows"></a>
NCRI gives 30 cm between drilled acha rows as an alternative to broadcasting.[^ncri-acha]

<a id="rate"></a>
NCRI gives an acha seed rate of 25–30 kg/ha.[^ncri-acha]

<a id="weeding"></a>
Surveyed Nigerian farmers described hand weeding as the preferred method as fonio develops.[^fonio-nigeria-2026]

## Implement after resolving inputs

Editorial sequence: select the drilled branch, mark rows and weigh seed for the actual area. Obtain seedbed preparation, placement depth and covering instructions for the lot before distributing seed along rows. Record actual depth and sowing date. No within-row plant count or thinning target is established. Local rainfall reliability, soil condition, irrigation and soil-test-based nutrition need a regional plan; the institute's ambiguous fertilizer wording is not a complete nutrient prescription.

## Investigate establishment failure

Mark patches with no emergence separately from emerged plants later lost. Check whether seed remains, its actual burial, soil moisture and visible injury; retain a sample and label for local diagnosis. Distinguish crop seedlings from weeds before hand removal. This observation sequence is editorial, not a proven diagnosis. Ask a regional crop adviser about unexplained losses rather than applying historical pesticide recipes. Record the response and subsequent emergence or new growth; no unsupported rescue depth or watering dose is prescribed.

[Black-fonio hub](../crops/black-fonio.md) · [Harvest plan](plan-black-fonio-harvest.md).


[^ncri-acha]: [National Cereals Research Institute — Acha Research Programme](https://ncribadeggi.org.ng/acha-programme/).
[^fonio-nigeria-2026]: [Muawiyya et al. 2026 — Fonio in Nigeria: Regional cultivation patterns, landrace diversity, and farmer knowledge](https://nph.onlinelibrary.wiley.com/doi/full/10.1002/ppp3.70256).
