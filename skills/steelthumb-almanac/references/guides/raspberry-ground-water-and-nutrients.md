---
type: Guide
title: Raspberry ground water and nutrient decisions
description: Use local measurements to choose irrigation and feeding for soil-grown rows.
status: draft
sources:
- id: umn-rasp-water
  title: Annie Klodd — Irrigation and nutrient management for raspberries, UMN (reviewed 2026)
  resource: https://extension.umn.edu/agriculture/specialty-crops/commercial-fruit-production/raspberry-farming/irrigation-and-nutrient-management-for-raspberries
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water-quality
    kind: recommendation
    statement: Establish a water supply and test its quality before selecting a raspberry planting site.
    applicability:
      conditions: Minnesota soil-grown raspberry production.
    evidence:
    - source_id: umn-rasp-water
      relation: supports
      locator: Irrigation
  - id: drip
    kind: recommendation
    statement: Prefer drip irrigation over overhead watering to reduce wetting of the canopy.
    applicability:
      conditions: Ground-grown raspberries; not a guarantee against foliar disease.
    evidence:
    - source_id: umn-rasp-water
      relation: supports
      locator: Irrigation
  - id: testing
    kind: recommendation
    statement: Determine nutrient needs with soil and plant-tissue analysis rather than using one fertilizer
      rate for every planting.
    applicability:
      conditions: Plant age, bearing type, soil and growing environment affect requirements.
    evidence:
    - source_id: umn-rasp-water
      relation: supports
      locator: Nutrient management
  - id: excess-n
    kind: descriptive
    statement: Excess nitrogen can increase vegetative growth while reducing fruiting laterals and can
      cause leaf burn.
    applicability:
      conditions: Possible excess-nutrient response; symptoms alone do not establish the cause.
    evidence:
    - source_id: umn-rasp-water
      relation: supports
      locator: Fertilization
---

# Raspberry ground water and nutrient decisions

<a id="water-quality"></a>
Establish a water supply and test its quality before selecting a raspberry planting site.[^umn-rasp-water]

<a id="drip"></a>
Prefer drip irrigation over overhead watering to reduce wetting of the canopy.[^umn-rasp-water]

<a id="testing"></a>
Determine nutrient needs with soil and plant-tissue analysis rather than using one fertilizer rate for every planting.[^umn-rasp-water]

<a id="excess-n"></a>
Excess nitrogen can increase vegetative growth while reducing fruiting laterals and can cause leaf burn.[^umn-rasp-water]

Use with [Minnesota row planting](../procedures/plant-raspberry-ground-rows-minnesota.md) and the [raspberry hub](../crops/raspberry.md). A compact pot's feed cadence is not a ground-row nutrient program.

Editorial irrigation record: keep rainfall, recent applications, root-zone moisture, soil type and fruiting stage together. Check emitter delivery at several points and compare wet/dry patches before changing runtime. A pump setting or emitter flow alone does not establish water delivered to the root zone. If growth declines in persistently wet ground, investigate drainage/root health rather than treating all wilt as drought.

For weak growth, leaf burn or a vigorous canopy with little fruit, review the fertilizer record, bearing type and previous pruning alongside moisture. Submit samples following the local laboratory's actual collection instructions and interpret them for the crop and stage. Do not diagnose nitrogen excess from appearance alone. Record any supported input change and inspect subsequent growth.

Exact irrigation volume/runtime, nutrient amounts, amendments and fertigation setup remain site-specific inputs. The inspected source's soil-type examples and nitrogen table are not adopted as universal recipes. This guide does not supply greenhouse or hydroponic solution settings. [Cane-decline triage](raspberry-care-and-cane-decline.md#cane-check), [harvest](../procedures/harvest-raspberries.md) and [source limitations](../sources/raspberry-ground-research.md).


[^umn-rasp-water]: [Annie Klodd — Irrigation and nutrient management for raspberries, UMN (reviewed 2026)](https://extension.umn.edu/agriculture/specialty-crops/commercial-fruit-production/raspberry-farming/irrigation-and-nutrient-management-for-raspberries).
