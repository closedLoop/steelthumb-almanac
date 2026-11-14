---
type: Guide
title: 'Arugula microgreens: Milan floating-system evidence'
description: Experimental growing conditions and their limits for adapting a home hydroponic route.
status: draft
sources:
- id: bulgari-microgreens-2021
  title: Bulgari, Negri, Santoro and Ferrante (2021), Quality Evaluation of Indoor-Grown Microgreens Cultivated
    on Three Different Substrates
  resource: https://air.unimi.it/retrieve/fb83e901-f789-4646-b494-ac4a92f8a8a1/Bulgari_horticulturae_microgreens_2021.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: design
    kind: descriptive
    statement: The Milan experiment grew rocket microgreens on coconut fiber, vermiculite and jute in
      a floating system.
    applicability:
      conditions: University of Milan MEG chamber experiment; rocket (Eruca sativa), two basil types and
        three substrates; experimental conditions, not proven optima.
    evidence:
    - source_id: bulgari-microgreens-2021
      relation: supports
      locator: §2.1, PDF pages 2–3
  - id: temperature
    kind: descriptive
    statement: The chamber temperature was 20°C.
    applicability:
      conditions: University of Milan MEG chamber experiment; rocket (Eruca sativa), two basil types and
        three substrates; experimental conditions, not proven optima.
    evidence:
    - source_id: bulgari-microgreens-2021
      relation: supports
      locator: §2.1, PDF page 2
    quantity:
      property: chamber_temperature
      unit: degC
      value: 20
      basis: Experimental chamber air; not root-zone temperature.
  - id: humidity
    kind: descriptive
    statement: Chamber relative humidity was 60–70%.
    applicability:
      conditions: University of Milan MEG chamber experiment; rocket (Eruca sativa), two basil types and
        three substrates; experimental conditions, not proven optima.
    evidence:
    - source_id: bulgari-microgreens-2021
      relation: supports
      locator: §2.1, PDF page 2
    quantity:
      property: relative_humidity
      unit: '%'
      min: 60
      max: 70
      basis: Experimental chamber; not a universal humidity target.
  - id: light
    kind: descriptive
    statement: Reported light intensity was 65 µmol m⁻² s⁻¹ with a 12/12 light/dark cycle.
    applicability:
      conditions: University of Milan MEG chamber experiment; rocket (Eruca sativa), two basil types and
        three substrates; experimental conditions, not proven optima.
    evidence:
    - source_id: bulgari-microgreens-2021
      relation: supports
      locator: §2.1, PDF page 2; Figure 2, page 3
    quantity:
      property: reported_photon_flux_density
      unit: umol/m2/s
      value: 65
      basis: Reported intensity; spectral integration band and measurement height not specified in the
        inspected methods.
  - id: photoperiod
    kind: descriptive
    statement: The light period occupied 12 hours of the daily experimental cycle.
    applicability:
      conditions: University of Milan MEG chamber experiment; rocket (Eruca sativa), two basil types and
        three substrates; experimental conditions, not proven optima.
    evidence:
    - source_id: bulgari-microgreens-2021
      relation: supports
      locator: §2.1, PDF page 2
    quantity:
      property: light_duration
      unit: h/day
      value: 12
      basis: Reported 12/12 cycle; not a tested comparison of photoperiods.
  - id: seed
    kind: descriptive
    statement: Each 11 × 9 × 6.5 cm aluminum tray received 2 g seed and approximately 20 g substrate.
    applicability:
      conditions: University of Milan MEG chamber experiment; rocket (Eruca sativa), two basil types and
        three substrates; experimental conditions, not proven optima.
    evidence:
    - source_id: bulgari-microgreens-2021
      relation: supports
      locator: §2.1, PDF page 3
    quantity:
      property: seed_mass
      unit: g
      value: 2
      basis: Per reported 11 × 9 × 6.5 cm tray; dimensions are container dimensions, not substrate fill
        depth.
  - id: solution
    kind: descriptive
    statement: Each tank contained 2.5 L half-strength Hoagland nutrient solution.
    applicability:
      conditions: University of Milan MEG chamber experiment; rocket (Eruca sativa), two basil types and
        three substrates; experimental conditions, not proven optima.
    evidence:
    - source_id: bulgari-microgreens-2021
      relation: supports
      locator: §2.1, PDF page 3
    quantity:
      property: initial_solution_volume
      unit: L
      value: 2.5
      basis: Per 35 × 27 × 15 cm experimental tank; not a daily irrigation amount.
  - id: harvest
    kind: descriptive
    statement: For yield measurements, shoots were cut at the base without substrate.
    applicability:
      conditions: University of Milan MEG chamber experiment; rocket (Eruca sativa), two basil types and
        three substrates; experimental conditions, not proven optima.
    evidence:
    - source_id: bulgari-microgreens-2021
      relation: supports
      locator: §2.2, PDF page 3
  - id: yield
    kind: descriptive
    statement: Rocket on jute had the highest reported yield, 3201.09 g/m², within this experiment.
    applicability:
      conditions: University of Milan MEG chamber experiment; rocket (Eruca sativa), two basil types and
        three substrates; experimental conditions, not proven optima.
    evidence:
    - source_id: bulgari-microgreens-2021
      relation: supports
      locator: §4.1, PDF page 5; Figure 3
    quantity:
      property: experimental_fresh_yield
      unit: g/m2
      value: 3201.09
      basis: Reported trial mean; not a guaranteed home-tray yield or a fresh-mass-per-seed conversion.
---

# Arugula microgreens: Milan floating-system evidence

This guide helps assess evidence for [arugula microgreens](../crops/arugula-microgreens.md). It describes a controlled experiment separately from the [supplier substrate-tray procedure](../procedures/grow-arugula-microgreens.md). Copying one environmental setting into that procedure does not reproduce this experiment.

## What was tested

<a id="design"></a>
The Milan experiment grew rocket microgreens on coconut fiber, vermiculite and jute in a floating system.[^bulgari-microgreens-2021]

<a id="temperature"></a>
The chamber temperature was 20°C.[^bulgari-microgreens-2021]

<a id="humidity"></a>
Chamber relative humidity was 60–70%.[^bulgari-microgreens-2021]

<a id="light"></a>
Reported light intensity was 65 µmol m⁻² s⁻¹ with a 12/12 light/dark cycle.[^bulgari-microgreens-2021]

<a id="photoperiod"></a>
The light period occupied 12 hours of the daily experimental cycle.[^bulgari-microgreens-2021]

<a id="seed"></a>
Each 11 × 9 × 6.5 cm aluminum tray received 2 g seed and approximately 20 g substrate.[^bulgari-microgreens-2021]

<a id="solution"></a>
Each tank contained 2.5 L half-strength Hoagland nutrient solution.[^bulgari-microgreens-2021]

<a id="harvest"></a>
For yield measurements, shoots were cut at the base without substrate.[^bulgari-microgreens-2021]

<a id="yield"></a>
Rocket on jute had the highest reported yield, 3201.09 g/m², within this experiment.[^bulgari-microgreens-2021]

## Interpretation and practical limits

The study compared substrates and crop types. Its fixed light and temperature settings are not evidence that these settings maximize arugula performance. The reported yield is evidence of a particular experiment, not a forecast for another cultivar, tray, lamp or season. Figure 3 presents means and standard errors; it does not supply a complete pairwise substrate ranking for rocket. Do not infer that every substrate difference is statistically significant from bar heights.

The methods report two growing cycles and six biological replicates for the summarized values. The cross-species growing interval does not resolve a rocket-specific harvest day or leaf stage. The harvest photograph is not a species-specific maturity standard. Retain the supplier route’s own stage cue when following that route.

## Decisions still required before replication

- Obtain seed cultivar/lot and substrate grade, actual fill depth and wetting procedure. Container height is not fill depth; equal substrate masses do not establish equal volumes.
- Resolve the exact Hoagland formulation and preparation basis, source-water chemistry, working pH/EC, solution replacement and aeration/contact arrangement. The recipe name alone is insufficient for a reproducible nutrient procedure.
- Obtain spectrum proportions, measurement geometry and lamp placement. Figure 2 shows blue, red and far-red peaks; its plot does not supply a complete calibration recipe. The reported photon unit is retained without inventing a spectral integration band.
- Specify hygiene, physical harvest stage and postharvest handling using the [shared handling guide](microgreen-water-and-handling.md) and further crop-specific evidence. This trial does not validate a pathogen-control treatment.

Keep records of material, solution preparation, environment, emergence, harvest stage and measured fresh mass before comparing outcomes. These are proposed records, not supplied garden observations. Aquaponics, aeroponics and outdoor climate transfer remain unassessed. [Source inspection](../sources/arugula-floating-research.md).


[^bulgari-microgreens-2021]: [Bulgari, Negri, Santoro and Ferrante (2021), Quality Evaluation of Indoor-Grown Microgreens Cultivated on Three Different Substrates](https://air.unimi.it/retrieve/fb83e901-f789-4646-b494-ac4a92f8a8a1/Bulgari_horticulturae_microgreens_2021.pdf).
