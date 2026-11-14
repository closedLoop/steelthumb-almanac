---
type: Guide
title: Observe climate around protected raspberries
description: Sensor placement and interpretation before selecting local operating settings.
status: draft
sources:
- id: slu-nilsson-2011
  title: Thilda Nilsson — Odling av hallon under tak, LTJ-fakultetens faktablad 2011:9, SLU
  resource: https://pub.epsilon.slu.se/5686/1/nilsson_t_110210_6.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sensor
    kind: recommendation
    statement: Place temperature sensors within the crop near the tunnel or greenhouse center, shaded
      from direct sunlight.
    applicability:
      conditions: Swedish protected raspberry production advisory, 2011; historical regional recommendations,
        not a current cultivar trial or all-climate recipe.
    evidence:
    - source_id: slu-nilsson-2011
      relation: supports
      locator: p. 4 — continuation of Klimatstyrning
  - id: humidity
    kind: recommendation
    statement: Calibrate electronic humidity measurement equipment annually.
    applicability:
      conditions: Swedish protected raspberry production advisory, 2011; historical regional recommendations,
        not a current cultivar trial or all-climate recipe.
    evidence:
    - source_id: slu-nilsson-2011
      relation: supports
      locator: p. 4 — continuation of Klimatstyrning
    quantity:
      property: humidity_calibration_interval
      unit: year
      value: 1
      basis: Source advisory; actual instrument procedures and shorter manufacturer intervals still apply.
  - id: light
    kind: recommendation
    statement: Use photon-based measurements when assessing light available for plant photosynthesis.
    applicability:
      conditions: Swedish protected raspberry production advisory, 2011; historical regional recommendations,
        not a current cultivar trial or all-climate recipe.
    evidence:
    - source_id: slu-nilsson-2011
      relation: supports
      locator: p. 4 — continuation of Klimatstyrning
---

# Observe climate around protected raspberries

Use with the [Swedish greenhouse-pot route](../systems/raspberry-greenhouse-pots-sweden.md) or the [soil-grown tunnel](../systems/in-ground-raspberry-high-tunnel.md). These are observation decisions; they do not supply a universal ventilation or heating controller.

<a id="sensor"></a>
Place temperature sensors within the crop near the tunnel or greenhouse center, shaded from direct sunlight.[^slu-nilsson-2011]

<a id="humidity"></a>
Calibrate electronic humidity measurement equipment annually.[^slu-nilsson-2011]

<a id="light"></a>
Use photon-based measurements when assessing light available for plant photosynthesis.[^slu-nilsson-2011]

Editorial measurement plan: retain instrument model, units, location, height, shading arrangement, calibration record and timestamps. Follow the instrument's actual calibration procedure. Record vent/heater state and outside weather with internal readings; compare several crop positions when deciding whether one location represents the whole structure. Sensor contact with foliage, direct sun exposure or a changed placement can confound comparisons.

Keep light measurements distinct from photoperiod and from human brightness units. This guide does not define a target photon flux, daily light integral or integration method. A measurement alone is not a crop-response threshold.

For heat-associated leaf damage, compare temperature history, moisture and emitter function before inferring a cause. Use [cane-decline triage](raspberry-care-and-cane-decline.md) for the distinction between spent canes and replacement decline. The observed pattern may require a separate pest or disease assessment. Record the action taken and subsequent condition without calling an untested adjustment effective.

The [2011 source](../sources/raspberry-sweden-research.md) discusses climate ranges and multiple controls, but original experiments and cultivar-specific response curves have not been reviewed here. Those settings remain research leads rather than automatically executable thresholds.


[^slu-nilsson-2011]: [Thilda Nilsson — Odling av hallon under tak, LTJ-fakultetens faktablad 2011:9, SLU](https://pub.epsilon.slu.se/5686/1/nilsson_t_110210_6.pdf).
