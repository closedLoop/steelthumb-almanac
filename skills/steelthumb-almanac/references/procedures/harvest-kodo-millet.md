---
type: Procedure
title: Harvest kodo millet and assess processing needs
description: Observable field cues and cutting, with drying, dehulling and food-lot assessment still unresolved.
status: draft
sources:
- id: iimr-gap2019
  title: Manual on Good Agricultural Practices in Millets — ICAR-IIMR, 2019
  resource: https://www.millets.res.in/pub/2019/GAP_manual.pdf
- id: iimr-gap
  title: Good Agricultural Practices Manual for Sustainable Millets Production in India — Gangaiah and
    Tara Satyavathi, December 2025
  resource: https://www.millets.res.in/pub/2026/GAP-English.pdf
- id: kodo-review
  title: 'Kodo poisoning: cause, science and management — Deepika et al., online 2021, journal issue 2022'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9206982/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ripe
    kind: descriptive
    statement: The 2019 manual identifies brown, visibly drying panicles as kodo maturity cues.
    applicability:
      conditions: Indian field manual; cultivar-specific timing not supplied.
    evidence:
    - source_id: iimr-gap2019
      relation: supports
      locator: Printed p. 27 / PDF p. 35, Kodo millet table
  - id: cut
    kind: recommendation
    statement: Cut mature kodo plants at ground level.
    applicability:
      conditions: Indian field manual, 2019.
    evidence:
    - source_id: iimr-gap2019
      relation: supports
      locator: Printed p. 27 / PDF p. 35, Kodo millet table
  - id: hull
    kind: recommendation
    statement: Remove the hard grain covering before cooking.
    applicability:
      conditions: ICAR-IIMR December 2025 manual, Chapter 8; Indian field-grown kodo millet, not a controlled-system
        protocol.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 8, introductory paragraph, printed p. 95
  - id: contamination
    kind: descriptive
    statement: The manual links poisoning incidents to fungal infection when maturity and harvest coincided
      with rain.
    applicability:
      conditions: ICAR-IIMR December 2025 manual, Chapter 8; Indian field-grown kodo millet, not a controlled-system
        protocol.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 8, Kodo millet poisoning, printed p. 100
  relations:
  - predicate: applies_to
    target: /crops/kodo-millet.md
---

# Harvest kodo millet and assess processing needs

Before harvest, arrange cutting tools, a clean collection surface and a protected drying area. Confirm the [crop and cultivar](../crops/kodo-millet.md). Secure a processor able to handle the actual seed lot and a calibrated grain-moisture method; calendar maturity is not a storage endpoint.

## Recognize and collect

<a id="ripe"></a>
The 2019 manual identifies brown, visibly drying panicles as kodo maturity cues.[^iimr-gap2019]

<a id="cut"></a>
Cut mature kodo plants at ground level.[^iimr-gap2019]

Check heads across the planting, distinguishing ordinary ripening from the [abnormal panicle signs](sow-and-maintain-kodo-millet.md#smut). Use the local cultivar’s harvest advice if heads differ markedly. A clean collection sheet and separate labeled lots are editorial handling adaptations. Record rain exposure and any damaged or abnormal heads; keep those separate pending assessment.

## Dry, separate and obtain a processing decision

<a id="hull"></a>
Remove the hard grain covering before cooking.[^iimr-gap]

<a id="contamination"></a>
The manual links poisoning incidents to fungal infection when maturity and harvest coincided with rain.[^iimr-gap]

The manual describes mechanical threshing, but does not provide household tool settings or a dehulling endpoint.[^iimr-gap2019] Obtain a demonstration: check grain left in heads, losses with chaff, broken kernels and remaining hulls. Drying, threshing and dehulling are different operations; cutting a brown panicle completes none of the later steps.

Do not use this draft to approve a suspect lot for food or feed. Seek local grain-quality advice for rain-affected or visibly abnormal material. No washing, cooking or milling rescue protocol has been established here. The reviewed food-science paper explicitly extrapolates some processing measures from other grains and toxins; it is not a validation of home detoxification.[^kodo-review]

A numerical moisture endpoint needs its basis, representative sampling and a kodo-calibrated method before use. The current sources do not supply that complete measurement route. Arrange prompt controlled drying and protection against rewetting with the processor; record measurements and conditions. Storage duration and food preparation remain separate unresolved tasks. See [source limitations](../sources/kodo-millet-research.md).


[^iimr-gap2019]: [Manual on Good Agricultural Practices in Millets — ICAR-IIMR, 2019](https://www.millets.res.in/pub/2019/GAP_manual.pdf).
[^iimr-gap]: [Good Agricultural Practices Manual for Sustainable Millets Production in India — Gangaiah and Tara Satyavathi, December 2025](https://www.millets.res.in/pub/2026/GAP-English.pdf).

[^kodo-review]: [Kodo poisoning: cause, science and management — Deepika et al., online 2021, journal issue 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9206982/).
