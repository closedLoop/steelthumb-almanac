---
type: Guide
title: Interpret soil-water readings for irrigation
description: Distinguish volumetric readings, available-water fractions and depth-integrated
  deficits.
status: draft
sources:
- id: alberta-soil
  title: Alberta — Soil Moisture and Temperature Consideration, Plant Available Water
    section; accessed 2026-12-31
  resource: https://www1.agric.gov.ab.ca/%24department/deptdocs.nsf/all/crop1272
- id: umn-sensors
  title: University of Minnesota Extension — Soil moisture sensors for irrigation
    scheduling; accessed 2026-12-31
  resource: https://extension.umn.edu/natural-resources/conservation/agricultural-soil-and-water/irrigation/soil-moisture-sensors-for-irrigation-scheduling
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: available
    kind: descriptive
    statement: Plant-available water is the water held between field capacity and
      permanent wilting point.
    applicability:
      conditions: Mineral-soil water interpretation, not a container-substrate calibration.
    evidence:
    - source_id: alberta-soil
      relation: supports
      locator: Plant Available Water
  - id: depletion
    kind: descriptive
    statement: Percentage depletion is 100 × [1 − (current VWC − PWP)/(FC − PWP)],
      using matching volumetric units.
    applicability:
      conditions: Calibrated volumetric water content (VWC), field capacity (FC) and
        permanent wilting point (PWP) for the same soil layer.
    evidence:
    - source_id: umn-sensors
      relation: supports
      locator: Soil water deficits and crop stress, equation figure
---

# Interpret soil-water readings for irrigation

Use this before applying a crop threshold stated as a percentage of available water. Have calibrated readings, the soil layer thickness and locally established field-capacity and wilting-point values on the same measurement basis. A generic meter's numbered wet/dry scale does not supply those inputs.

<a id="available"></a>
Plant-available water is the water held between field capacity and permanent wilting point.[^alberta-soil]

<a id="depletion"></a>
Percentage depletion is 100 × [1 − (current VWC − PWP)/(FC − PWP)], using matching volumetric units.[^umn-sensors]

Remaining available water is 100 minus that depletion percentage. Do not insert a gravimetric percentage, an uncalibrated sensor reading or water tension in kPa directly into this volumetric calculation. Check units and calibration with the instrument provider or local adviser first.

## Worked arithmetic, not a field observation

Assume one uniform layer has FC = 30% VWC, PWP = 10% VWC and current VWC = 22%. Remaining available water is (22 − 10)/(30 − 10) = 0.60, or 60%; depletion is 40%. **The sensor reading is 22% VWC, not 60% VWC.** These are synthetic teaching inputs, not recommended soil targets.

For a 300-mm-thick layer, the deficit to field capacity is (0.30 − 0.22) × 300 = 24 mm of water. This follows the Extension depth-times-water-content method.[^umn-sensors] Where layers differ, calculate each layer's water depths and sum them; do not average percentages from unequal layers without accounting for their available-water capacity. A single shallow probe does not establish the state of a deeper profile.

A profile deficit is a net soil-water amount, not automatically the amount to deliver at the pump. Rainfall, application efficiency, infiltration and equipment capacity affect the application plan. A millimetre of uniformly applied water corresponds arithmetically to one litre per square metre, but runoff or uneven delivery means that volume is not all stored in the intended root zone.

## Checks before using a crop threshold

Reject mixed units, FC at or below PWP, and values inconsistent with the field observations. Investigate sensor placement, contact, calibration, layer boundaries and drainage before using a surprising result to increase watering. Keep different soil zones separate. Obtain a suitable local measurement plan if the required profile cannot be characterized.

After an irrigation event, record actual application and rain, then reassess profile moisture using the measurement method's equilibration guidance. Compare observed storage with the expected change; unexplained differences need investigation before repeating the dose.

[Southern Alberta dry-bean schedule](../procedures/schedule-dry-bean-irrigation-alberta.md) uses its own crop-specific thresholds. This arithmetic guide does not validate their transfer to other climates, pots or hydroponics.

[^alberta-soil]: [Alberta, Soil Moisture and Temperature Consideration](https://www1.agric.gov.ab.ca/%24department/deptdocs.nsf/all/crop1272).
[^umn-sensors]: [University of Minnesota Extension, Soil moisture sensors for irrigation scheduling](https://extension.umn.edu/natural-resources/conservation/agricultural-soil-and-water/irrigation/soil-moisture-sensors-for-irrigation-scheduling).
