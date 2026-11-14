---
type: Procedure
title: Care for moth bean and investigate mosaic symptoms
description: Water-context and symptom checks with explicit local diagnosis and response needs.
status: draft
sources:
- id: moth-2024
  title: M. S. Meena, J. P. Mishra and H. N. Meena — Popularization of mothbean cultivation in Rajasthan,
    Indian Farming 74(3), 2024
  resource: https://epubs.icar.org.in/index.php/IndFarm/article/download/149850/54147
- id: niti-moth
  title: NITI Aayog — Strategies and Pathways for Accelerating Growth in Pulses towards the Goal of Atmanirbharta,
    2025
  resource: https://www.niti.gov.in/node/1853
- id: cazri-moth
  title: D. Kumar, compiler — Production Technology for Moth bean in India, CAZRI, citation 2002
  resource: https://cazri.res.in/English/publications/KrishiKosh/92.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: waterlogging
    kind: descriptive
    statement: Moth bean is sensitive to waterlogging.
    applicability:
      conditions: Rajasthan monsoon-crop context; drought adaptation does not imply saturation tolerance.
    evidence:
    - source_id: moth-2024
      relation: supports
      locator: PDF page 4, printed page 24, Challenges experienced
  - id: dry-spell
    kind: recommendation
    statement: NITI describes a pod-formation irrigation as potentially useful during prolonged dry spells.
    applicability:
      conditions: Rainfed Indian moth bean; quantity and trigger must be resolved locally.
    evidence:
    - source_id: niti-moth
      relation: supports
      locator: Section 3.5.10, printed page 107
  - id: mosaic
    kind: descriptive
    statement: Yellow mosaic symptoms include alternating yellow and green leaf patches with stunting.
    applicability:
      conditions: A pattern for investigation, not laboratory identification.
    evidence:
    - source_id: cazri-moth
      relation: supports
      locator: PDF page 29, printed page 18, Yellow Mosaic Virus — Symptoms
  relations:
  - predicate: applies_to
    target: /crops/moth-bean.md
---

# Care for moth bean and investigate mosaic symptoms

Keep the cultivar, sowing date, rainfall, watering and soil records available. Inspect drainage, weeds, leaf pattern and crop stage. Dryland adaptation does not remove the need to observe the actual root zone.

<a id="waterlogging"></a>
Moth bean is sensitive to waterlogging.[^moth-2024]

<a id="dry-spell"></a>
NITI describes a pod-formation irrigation as potentially useful during prolonged dry spells.[^niti-moth]

<a id="mosaic"></a>
Yellow mosaic symptoms include alternating yellow and green leaf patches with stunting.[^cazri-moth]

Editorial response: where water remains ponded, first identify the drainage obstruction and obtain a feasible drainage response; do not add irrigation to that patch because another part of the plot is dry. During an extended dry spell, determine soil moisture and pod stage with local advice before selecting irrigation amount. Record any action and inspect subsequent pod development.

For yellowing, distinguish patterned mosaic from uniformly dry leaves near the [mature harvest cue](harvest-moth-bean.md#collect), spots or damaged roots. Record patch distribution and inspect both leaf surfaces for insects. Seek local plant-health confirmation before assigning a virus or choosing vector treatment; a colour pattern alone is insufficient. Mark affected areas, compare new growth and retain the diagnosis for future cultivar selection. This is a referral workflow, not an asserted cure.

Editorial weed management: inspect competition and remove manageable weeds without unnecessary root disturbance; a tested home-plot frequency is not established here. Disease-specific removal decisions, current resistant cultivars, nutrient inputs, irrigation amounts and other pest differentials remain open. Old bulletin pesticide recipes are not current treatment instructions. [Crop hub](../crops/moth-bean.md) · [Sources](../sources/moth-bean-research.md).


[^moth-2024]: [M. S. Meena, J. P. Mishra and H. N. Meena — Popularization of mothbean cultivation in Rajasthan, Indian Farming 74(3), 2024](https://epubs.icar.org.in/index.php/IndFarm/article/download/149850/54147).
[^niti-moth]: [NITI Aayog — Strategies and Pathways for Accelerating Growth in Pulses towards the Goal of Atmanirbharta, 2025](https://www.niti.gov.in/node/1853).
[^cazri-moth]: [D. Kumar, compiler — Production Technology for Moth bean in India, CAZRI, citation 2002](https://cazri.res.in/English/publications/KrishiKosh/92.pdf).
