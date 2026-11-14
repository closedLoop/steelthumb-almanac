---
type: GrowingSystem
title: Stevia in ebb-and-flow culture
description: Reported rockwool-based hydroponic arrangement and missing operational inputs.
status: draft
sources:
- id: stevia-led-2025
  title: Aljafer, Alrajhi, Anderson von Trampe, Vevers, Fauset and Rihan — The Impact of LED Light Spectra
    on Stevia rebaudiana, Biology 14:108, 2025
  resource: https://doi.org/10.3390/biology14020108
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: descriptive
    statement: The study used cuttings from purchased Stevia rebaudiana plants; it did not identify a
      named cultivar.
    applicability:
      conditions: Reported Plymouth controlled-environment experiment; unnamed nursery material; descriptive
        settings, not a validated cultivation recommendation.
    evidence:
    - source_id: stevia-led-2025
      relation: supports
      locator: Section 2.1
  - id: system
    kind: descriptive
    statement: Rooted cuttings in rockwool were moved to an ebb-and-flow hydroponic system under artificial
      lighting.
    applicability:
      conditions: Reported Plymouth controlled-environment experiment; unnamed nursery material; descriptive
        settings, not a validated cultivation recommendation.
    evidence:
    - source_id: stevia-led-2025
      relation: supports
      locator: Sections 2.1–2.2
  - id: temperature
    kind: descriptive
    statement: The reported air-temperature setting was 24 ± 2°C.
    applicability:
      conditions: Reported Plymouth controlled-environment experiment; unnamed nursery material; descriptive
        settings, not a validated cultivation recommendation.
    evidence:
    - source_id: stevia-led-2025
      relation: supports
      locator: Section 2.2
    quantity:
      property: reported_air_temperature
      unit: degC
      min: 22
      max: 26
      basis: Reported 24 ± 2°C range in the experiment; not an independently optimized range.
  - id: photoperiod
    kind: descriptive
    statement: The experiment used a 16-hour light period and an 8-hour dark period.
    applicability:
      conditions: Reported Plymouth controlled-environment experiment; unnamed nursery material; descriptive
        settings, not a validated cultivation recommendation.
    evidence:
    - source_id: stevia-led-2025
      relation: supports
      locator: Section 2.2
    quantity:
      property: reported_light_duration
      unit: hour/day
      value: 16
      basis: Experimental light cycle, paired with 8-hour darkness.
  - id: ppfd
    kind: descriptive
    statement: Reported photosynthetic photon flux density was 160 µmol m⁻² s⁻¹.
    applicability:
      conditions: Reported Plymouth controlled-environment experiment; unnamed nursery material; descriptive
        settings, not a validated cultivation recommendation.
    evidence:
    - source_id: stevia-led-2025
      relation: supports
      locator: Section 2.2
    quantity:
      property: reported_ppfd
      unit: umol/m2/s
      value: 160
      basis: Experimental setting; not proof of a universal optimum.
---

# Stevia in ebb-and-flow culture

<a id="material"></a>
The study used cuttings from purchased Stevia rebaudiana plants; it did not identify a named cultivar.[^stevia-led-2025]

<a id="system"></a>
Rooted cuttings in rockwool were moved to an ebb-and-flow hydroponic system under artificial lighting.[^stevia-led-2025]

<a id="temperature"></a>
The reported air-temperature setting was 24 ± 2°C.[^stevia-led-2025]

<a id="photoperiod"></a>
The experiment used a 16-hour light period and an 8-hour dark period.[^stevia-led-2025]

<a id="ppfd"></a>
Reported photosynthetic photon flux density was 160 µmol m⁻² s⁻¹.[^stevia-led-2025]

This is evidence that the study cultivated stevia in the specified arrangement. It is not a complete household growing procedure or a comparative claim against soil, aquaponics or aeroponics. The paper's named nursery is a provenance detail, not proof that plants currently sold by that nursery have the same genotype.

## What must be resolved before operation

| Input | Missing decision |
| --- | --- |
| Irrigation | Flood depth, duration, frequency, drain-back and reservoir management |
| Nutrients | Actual formulation/dilution for the delivered product, pH, EC and replenishment method |
| Plant material | Identified clone or seed lot, rooted-cutting readiness and uniformity |
| Geometry | Plant density, usable root volume, reservoir capacity and canopy clearance |
| Light | Reproducible spectral output and spatial distribution; treatment labels alone are insufficient |
| Crop endpoint | Unambiguous start event, harvest readiness/action and repeat-harvest plan |

Editorial readiness record: obtain equipment operating instructions and a supported nutrient/irrigation schedule, record water quality and plant identity, and define monitoring and failure responses before beginning a grow. Do not fill these gaps with an unrelated soil watering interval. A dry cube, persistent saturation and a failed pump require different checks; a complete crop-specific response has not been established from this paper.

[Study interpretation](../guides/stevia-hydroponic-evidence.md) explains why no winning light treatment is adopted. [Stevia hub](../crops/stevia.md) · [Source audit](../sources/stevia-hydroponic-research.md).


[^stevia-led-2025]: [Aljafer, Alrajhi, Anderson von Trampe, Vevers, Fauset and Rihan — The Impact of LED Light Spectra on Stevia rebaudiana, Biology 14:108, 2025](https://doi.org/10.3390/biology14020108).
