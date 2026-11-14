---
type: Procedure
title: Care for grain lentils
description: Observe weeds, water stress and distinct disease signs in a grain crop.
status: draft
sources:
- id: nrcs-lentil
  title: Pavek and McGee — USDA NRCS Plant Guide for lentil (January 2016)
  resource: https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_lecu2.pdf
- id: victoria-lentil
  title: Agriculture Victoria — Growing lentil in Victoria (updated July 2026)
  resource: https://agriculture.vic.gov.au/crops-and-horticulture/grains-pulses-and-cereals/growing-grains-pulses-and-cereals/growing-lentil-in-victoria
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: weeds
    kind: recommendation
    statement: Control weeds before establishment; lentils compete poorly and can be damaged by cultivation
      after sowing.
    applicability:
      conditions: US NRCS field-production synthesis for cultivated grain lentil; local cultivar and soil
        advice required.
    evidence:
    - source_id: nrcs-lentil
      relation: supports
      locator: PDF page 3, Management, first paragraph
  - id: water-stage
    kind: descriptive
    statement: Drought and heat during flowering and seed set can reduce lentil yield.
    applicability:
      conditions: US NRCS field-production synthesis for cultivated grain lentil; local cultivar and soil
        advice required.
    evidence:
    - source_id: nrcs-lentil
      relation: supports
      locator: PDF page 1, Adaptation
  - id: drainage
    kind: descriptive
    statement: Waterlogging increases disease and yield risk in Victoria’s lentil guidance.
    applicability:
      conditions: Victorian field-grain context; no universal irrigation dose.
    evidence:
    - source_id: victoria-lentil
      relation: supports
      locator: Climate
  - id: disease-signs
    kind: descriptive
    statement: Victoria describes black stem lesions with wilting for ascochyta and soft collar rot followed
      by fluffy grey mould for botrytis.
    applicability:
      conditions: Scouting clues for lentil, not diagnostic confirmation from appearance alone.
    evidence:
    - source_id: victoria-lentil
      relation: supports
      locator: Diseases
  relations:
  - predicate: applies_to
    target: /crops/lentil.md
---

# Care for grain lentils

Keep the [establishment record](sow-lentil.md). Inspect the bed and developing pods, retaining observations separately from proposed causes. Soil-test and inoculant decisions remain with sowing; no universal fertilizer or watering schedule is supplied here.

<a id="weeds"></a>
Control weeds before establishment; lentils compete poorly and can be damaged by cultivation after sowing.[^nrcs-lentil]

<a id="water-stage"></a>
Drought and heat during flowering and seed set can reduce lentil yield.[^nrcs-lentil]

<a id="drainage"></a>
Waterlogging increases disease and yield risk in Victoria’s lentil guidance.[^victoria-lentil]

<a id="disease-signs"></a>
Victoria describes black stem lesions with wilting for ascochyta and soft collar rot followed by fluffy grey mould for botrytis.[^victoria-lentil]

For wilting, distinguish dry soil from saturation, then examine roots and stem bases for lesions or decay. Record affected area, growth stage and recent weather. Lesions or mould require local diagnosis before treatment; water-stress evidence alone does not identify a pathogen. Review drainage or water availability with local guidance and assess later growth separately from already damaged tissue.

No historic herbicide, fungicide or desiccant recommendation has been adopted. For unresolved nutrient symptoms, seek local soil/plant and nodulation assessment rather than assuming all legumes fix adequate nitrogen. Irrigation amounts, disease rotation design and pest interventions remain regional research tasks. Follow [harvest and cleaning](harvest-lentil.md) as pods change. [Crop card](../crops/lentil.md).


[^nrcs-lentil]: [Pavek and McGee — USDA NRCS Plant Guide for lentil (January 2016)](https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_lecu2.pdf).
[^victoria-lentil]: [Agriculture Victoria — Growing lentil in Victoria (updated July 2026)](https://agriculture.vic.gov.au/crops-and-horticulture/grains-pulses-and-cereals/growing-grains-pulses-and-cereals/growing-lentil-in-victoria).
