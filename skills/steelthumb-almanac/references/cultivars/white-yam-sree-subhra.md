---
type: Cultivar
title: Sree Subhra white yam
description: A Kerala cultivar entry with regional scope and an incomplete growing route.
status: draft
sources:
- id: ctcri-sree-subhra
  title: ICAR-CTCRI — Sree Subhra cultivar record
  resource: https://www.ctcri.org/en/node/1087
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: region
    kind: descriptive
    statement: ICAR-CTCRI lists Sree Subhra as a white-yam cultivar suited to Kerala.
    applicability:
      conditions: Named cultivar; not all white-yam planting stock.
    evidence:
    - source_id: ctcri-sree-subhra
      relation: supports
      locator: Species and Suitable growing region
  - id: habit
    kind: descriptive
    statement: Sree Subhra is described as a climbing plant with a spiny green vine and white-fleshed
      tubers.
    applicability:
      conditions: Cultivar description, not an identification key for unknown plants.
    evidence:
    - source_id: ctcri-sree-subhra
      relation: supports
      locator: Key traits
  - id: duration
    kind: descriptive
    statement: The cultivar record gives Sree Subhra a maturity duration of 9–10 months.
    applicability:
      conditions: Kerala cultivar record; starting event is not specified, so this is not a dated harvest
        forecast.
    evidence:
    - source_id: ctcri-sree-subhra
      relation: supports
      locator: Maturity
    quantity:
      property: reported_maturity_duration
      unit: month
      min: 9
      max: 10
      basis: Source cultivar duration; starting event unstated.
  relations:
  - predicate: cultivar_of
    target: /crops/yam-dioscorea-rotundata.md
---

# Sree Subhra white yam

<a id="region"></a>
ICAR-CTCRI lists Sree Subhra as a white-yam cultivar suited to Kerala.[^ctcri-sree-subhra]

<a id="habit"></a>
Sree Subhra is described as a climbing plant with a spiny green vine and white-fleshed tubers.[^ctcri-sree-subhra]

<a id="duration"></a>
The cultivar record gives Sree Subhra a maturity duration of 9–10 months.[^ctcri-sree-subhra]

This named selection refines the [white Guinea yam crop](../crops/yam-dioscorea-rotundata.md). Obtain true-to-name planting stock and retain its supplier label. A cultivar description cannot identify an unknown tuber. The listed duration does not replace [maturity assessment and careful digging](../procedures/harvest-white-yam-tubers.md).

## Route and unresolved inputs

The [Indian site-preparation task](../procedures/prepare-white-yam-site-india.md) describes a regional layout. Cutting/curing, planting depth, local season, nutrition and cultivar-specific support still need a complete local route. The source's yield figures are not projected onto a home garden. No cold-climate, container, greenhouse or soilless suitability has been established here.

The [white-puna cooking method](../procedures/boil-white-puna-yam.md) does not automatically cover this cultivar: confirm an appropriate local culinary method for the actual Sree Subhra stock. [Source scope](../sources/white-yam-research.md).


[^ctcri-sree-subhra]: [ICAR-CTCRI — Sree Subhra cultivar record](https://www.ctcri.org/en/node/1087).
