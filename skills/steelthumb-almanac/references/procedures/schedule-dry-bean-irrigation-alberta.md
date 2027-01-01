---
type: Procedure
title: Schedule established dry-bean irrigation in southern Alberta
description: A stage-dependent field schedule conditional on calibrated profile measurements
  and application equipment.
status: draft
sources:
- id: alberta-bean
  title: Alberta Agriculture and Forestry — Irrigation Scheduling for Dry Bean in
    Southern Alberta, Agdex 142/561-1, revised December 2011; web reviewed August
    2017
  resource: https://www1.agriculture.alberta.ca/%24Department/deptdocs.nsf/all/agdex13368
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: vegetative
    kind: recommendation
    statement: Use a 30-cm management root zone before flowering.
    applicability:
      conditions: Established irrigated dry common beans in southern Alberta mineral
        soil with suitable drainage and characterized root-zone water capacity; not
        an Ontario or container schedule.
    evidence:
    - source_id: alberta-bean
      relation: supports
      locator: Irrigation Scheduling Strategy, vegetative stage
    quantity:
      property: vegetative management depth
      value: 30
      unit: cm
      basis: soil-profile depth before flowering
  - id: flowering
    kind: recommendation
    statement: At flowering, extend monitoring to 60 cm.
    applicability:
      conditions: Established irrigated dry common beans in southern Alberta mineral
        soil with suitable drainage and characterized root-zone water capacity; not
        an Ontario or container schedule.
    evidence:
    - source_id: alberta-bean
      relation: supports
      locator: Irrigation Scheduling Strategy, maximum root extension
    quantity:
      property: flowering management depth
      value: 60
      unit: cm
      basis: soil-profile depth from flowering
  - id: trigger
    kind: recommendation
    statement: Normally irrigate before remaining available soil water falls below
      60%.
    applicability:
      conditions: Established irrigated dry common beans in southern Alberta mineral
        soil with suitable drainage and characterized root-zone water capacity; not
        an Ontario or container schedule.
    evidence:
    - source_id: alberta-bean
      relation: supports
      locator: Irrigation Scheduling Strategy and Conclusion
    quantity:
      property: remaining available water trigger
      value: 60
      unit: '%'
      basis: fraction of plant-available water capacity; not VWC
  - id: humid-podfill
    kind: recommendation
    statement: During cloudy, humid pod fill with white-mould risk, the source permits
      depletion to about 50% remaining available water.
    applicability:
      conditions: Established irrigated dry common beans in southern Alberta mineral
        soil with suitable drainage and characterized root-zone water capacity; not
        an Ontario or container schedule.
    evidence:
    - source_id: alberta-bean
      relation: supports
      locator: Mould
    quantity:
      property: conditional remaining available water
      value: 50
      unit: '%'
      basis: pod fill with white-mould-conducive weather only
  - id: stop
    kind: recommendation
    statement: Irrigation may stop when at least 80% of pods show yellowing or striping.
    applicability:
      conditions: Established irrigated dry common beans in southern Alberta mineral
        soil with suitable drainage and characterized root-zone water capacity; not
        an Ontario or container schedule.
    evidence:
    - source_id: alberta-bean
      relation: supports
      locator: Soil Texture, stopping cue
    quantity:
      property: pod yellowing stopping cue
      value: 80
      unit: '%'
      basis: proportion of pods, not leaves or dry-seed moisture
  - id: refill
    kind: recommendation
    statement: Replenish the appropriate management root zone toward field capacity.
    applicability:
      conditions: Established irrigated dry common beans in southern Alberta mineral
        soil with suitable drainage and characterized root-zone water capacity; not
        an Ontario or container schedule.
    evidence:
    - source_id: alberta-bean
      relation: supports
      locator: Conclusion
  - id: reserve
    kind: recommendation
    statement: Before flowering, build water reserves toward field capacity in the
      30–60 cm layer.
    applicability:
      conditions: Southern Alberta established dry beans during vegetative growth;
        suitable drainage and soil profile.
    quantity:
      property: deeper reserve layer
      min: 30
      max: 60
      unit: cm
      basis: depth below soil surface, not a water application depth
    evidence:
    - source_id: alberta-bean
      relation: supports
      locator: Irrigation Scheduling Strategy, vegetative-stage water storage paragraph
  relations:
  - predicate: applies_to
    target: /crops/dry-common-bean.md
---

# Schedule established dry-bean irrigation in southern Alberta

For established [dry common beans](../crops/dry-common-bean.md) in southern Alberta soil, after emergence. This source-based field schedule assumes adequate drainage, crop nutrition and effective roots. It does not establish a preplant watering method or a container schedule.

Before starting, identify cultivar and stage, actual rooting restrictions, soil zones and the irrigation system's measured capacity and application efficiency. Establish profile water measurements using [the interpretation guide](../guides/interpret-soil-water-for-irrigation.md). Have a local plan for converting a net soil deficit into an application that infiltrates without runoff. If these inputs are missing, obtain local irrigation advice before using the percentage triggers.

## Monitor the correct stage and depth

<a id="vegetative"></a>
Use a 30-cm management root zone before flowering.[^alberta-bean]

<a id="reserve"></a>
Before flowering, build water reserves toward field capacity in the 30–60 cm layer.[^alberta-bean]

<a id="flowering"></a>
At flowering, extend monitoring to 60 cm.[^alberta-bean]

These are management depths, not instructions to bury a single sensor at the bottom and ignore the rest of the profile. Check whether compaction, shallow soil or poor drainage prevents the assumed root development; such a site needs an adjusted local plan. Record profile readings and recent rainfall, not surface appearance alone.

<a id="trigger"></a>
Normally irrigate before remaining available soil water falls below 60%.[^alberta-bean]

<a id="refill"></a>
Replenish the appropriate management root zone toward field capacity.[^alberta-bean]

Calculate the current profile deficit, account for forecast rain and the system's delivery delay, and apply the locally calibrated amount. Avoid translating the trigger into a weekly fixed volume. Editorial follow-up: record delivered water and inspect for runoff or ponding; if either occurs, pause and reassess delivery and drainage. Recheck soil-water storage using the measurement plan before repeating an application.

## Preserve the pod-fill exception and stopping stage

<a id="humid-podfill"></a>
During cloudy, humid pod fill with white-mould risk, the source permits depletion to about 50% remaining available water.[^alberta-bean]

This exception is not a new season-long trigger. Establish the growth stage and disease-risk context with local advice before selecting it; irrigation adjustment is not a cure for an established infection.

<a id="stop"></a>
Irrigation may stop when at least 80% of pods show yellowing or striping.[^alberta-bean]

Record the observed maturity condition. This is an irrigation-stopping cue, not a storage-moisture specification or permission to eat uncooked seed. Follow the separately scoped [harvest task](harvest-and-shell-dry-common-bean.md) and [food-preparation guide](../guides/dry-common-bean-food-preparation.md); a complete local harvest/storage route still needs work.

[Source scope and unresolved transfer questions](../sources/dry-bean-alberta-irrigation-research.md). The Ontario sowing and nutrient-sampling routes do not inherit these water settings.

[^alberta-bean]: [Alberta Agriculture and Forestry, Irrigation Scheduling for Dry Bean in Southern Alberta, Agdex 142/561-1](https://www1.agriculture.alberta.ca/%24Department/deptdocs.nsf/all/agdex13368).
