---
type: Procedure
title: Harden cabbage seedlings using Kenyan SHEP guidance
description: A nursery-to-field transition task with source timing and unresolved local controls.
status: draft
sources:
- id: shep-cabbage-2019
  title: MOALF, AFA/HCD and JICA — SHEP PLUS Cabbage Production, revised 2019, version 6
  resource: https://www.jica.go.jp/activities/issues/agricul/shep/materials/__icsFiles/afieldfile/2025/07/09/KAMISHIBAI-Kenya_9.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: start
    kind: recommendation
    statement: Begin hardening cabbage seedlings one to two weeks before transplanting.
    applicability:
      conditions: Kenyan SHEP 2019 outdoor cabbage nursery guidance; actual cultivar, local weather and
        transplant plan must be resolved.
    evidence:
    - source_id: shep-cabbage-2019
      relation: supports
      locator: Section 3.2, slide 13/33, PDF p. 198
  - id: reduce
    kind: recommendation
    statement: During hardening, reduce watering frequency and the shade over the nursery.
    applicability:
      conditions: Kenyan SHEP 2019 outdoor cabbage nursery guidance; actual cultivar, local weather and
        transplant plan must be resolved.
    evidence:
    - source_id: shep-cabbage-2019
      relation: supports
      locator: Section 3.2, slide 13/33, PDF p. 198
  relations:
  - predicate: applies_to
    target: /crops/cabbage.md
---

# Harden cabbage seedlings using Kenyan SHEP guidance

Prepare established, identified [heading cabbage](../crops/cabbage.md) seedlings for a planned field move. Have adjustable nursery shade, water access and an agreed local transplant date. This task begins with a functioning nursery; it does not supply a sowing or nutrient recipe. Confirm a local plan for the pace of water/shade reduction before starting.

<a id="start"></a>
Begin hardening cabbage seedlings one to two weeks before transplanting.[^shep-cabbage-2019]

<a id="reduce"></a>
During hardening, reduce watering frequency and the shade over the nursery.[^shep-cabbage-2019]

## Monitor and follow up

Editorial implementation: compare seedling condition and nursery moisture before and after changes. If plants deteriorate, pause further reduction and review moisture, exposure and root condition with local nursery guidance; deterioration alone does not establish its cause. Record adjustments and response separately from the source recommendation.

The manual does not specify water volumes, shade percentages, a daily schedule or a measured completion threshold. Do not interpret reduced frequency as an instruction to withhold all water. Reassess readiness with the local transplant plan rather than using elapsed days alone. The [Kenyan establishment notes](../guides/cabbage-kenya-establishment.md) preserve the source’s age basis and layout, but placement depth and full aftercare remain unresolved. [Evidence limits](../sources/cabbage-kenya-research.md).

[^shep-cabbage-2019]: [MOALF, AFA/HCD and JICA — SHEP PLUS Cabbage Production, revised 2019, version 6](https://www.jica.go.jp/activities/issues/agricul/shep/materials/__icsFiles/afieldfile/2025/07/09/KAMISHIBAI-Kenya_9.pdf).
