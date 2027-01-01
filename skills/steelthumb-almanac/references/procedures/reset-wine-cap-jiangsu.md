---
type: Procedure
title: Reset a Jiangsu wine-cap bed between flushes
description: A post-flush sequence with prerequisite casing and operating inputs kept explicit.
status: draft
sources:
- id: jiangsu-winecap-2024
  title: Jiangsu Administration for Market Regulation — DB32/T 4950–2024, 大球盖菇栽培技术规程
  resource: https://dbba.sacinfo.org.cn/portal/download/618d77e4b8b118c73e5d814c1e28d401b291bd00deb00afaec14313a4387aaf1
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: surface
    kind: recommendation
    statement: After a flush, clean the bed surface, level the casing and increase ventilation.
    applicability:
      conditions: Jiangsu DB32/T 4950–2024 seasonal wine-cap bed after completion of a flush; established
        casing and matched operating plan required, not initial incubation or annual substrate renewal.
    evidence:
    - source_id: jiangsu-winecap-2024
      relation: supports
      locator: 6.2, printed p. 4
  - id: rest
    kind: recommendation
    statement: Withhold watering for 3–5 days, then resume spraying and fruiting management.
    applicability:
      conditions: Jiangsu DB32/T 4950–2024 seasonal wine-cap bed after completion of a flush; established
        casing and matched operating plan required, not initial incubation or annual substrate renewal.
    evidence:
    - source_id: jiangsu-winecap-2024
      relation: supports
      locator: 6.2, printed p. 4
    quantity:
      property: between_flush_water_withholding_period
      min: 3
      max: 5
      unit: day
      basis: Rest after completion of a harvested flush; not time from inoculation, time between every
        picking, or a guaranteed interval to another harvest.
  relations:
  - predicate: applies_to
    target: /crops/wine-cap.md
---

# Reset a Jiangsu wine-cap bed between flushes

Use this task only after finishing a flush on an established [Jiangsu wine-cap bed](../guides/wine-cap-jiangsu-fruiting.md). Picking a few mushrooms is not automatically completion of a flush. The [crop profile](../crops/wine-cap.md) keeps the regional branches separate. Retain the [harvest record](harvest-wine-cap-jiangsu.md), bed identity, original casing specification and normal water/ventilation plan.

Before starting, have compatible casing material and the ability to manage and measure the growing environment. If the original casing or its preparation is unknown, resolve it with the grower before adding material. Consult [initial material/casing planning](../guides/wine-cap-jiangsu-materials.md) for the inspected specifications and sequencing gap. This task does not supply a new casing recipe or authorize using arbitrary garden soil.

## Surface and rest

<a id="surface"></a>
After a flush, clean the bed surface, level the casing and increase ventilation.[^jiangsu-winecap-2024]

Restore the documented existing surface rather than treating this as an instruction to add a new substrate layer. Neither replacement quantity nor a new casing depth is set here. Resolve those details for actual depressions and the matched material. This is distinct from the [North Spore annual renewal branch](care-for-wine-cap-bed.md#renew).

<a id="rest"></a>
Withhold watering for 3–5 days, then resume spraying and fruiting management.[^jiangsu-winecap-2024]

Use the end of the harvested flush as the recorded starting event. Keep the [fruiting-control guide](../guides/wine-cap-jiangsu-fruiting.md) available for the return to that phase; its fruiting ventilation duration is not a supplied setting for this rest phase. Spray volume, equipment capacity and a rule for choosing the endpoint within the stated interval remain unresolved. Obtain the matched grower’s operating instructions rather than inventing them from the number of days.

## Observe the next response

Record casing condition, environmental readings, rest start/end and actual spraying. If the surface condition becomes abnormal or the bed fails to resume fruiting, distinguish a timing error from unresolved water/ventilation or stock problems before repeating the sequence. Seek assessment with the bed record; do not diagnose failure from absence of mushrooms alone or automatically add fertilizer/spawn.

The source sequence does not establish guaranteed subsequent yield or a number of successful harvests in a home bed. Return to [harvest](harvest-wine-cap-jiangsu.md) only when identified mushrooms reach the appropriate stage. Full establishment, casing treatment and room commissioning still require separate work. [Source review](../sources/wine-cap-jiangsu-research.md).

[^jiangsu-winecap-2024]: [Jiangsu Administration for Market Regulation — DB32/T 4950–2024, 大球盖菇栽培技术规程](https://dbba.sacinfo.org.cn/portal/download/618d77e4b8b118c73e5d814c1e28d401b291bd00deb00afaec14313a4387aaf1).
