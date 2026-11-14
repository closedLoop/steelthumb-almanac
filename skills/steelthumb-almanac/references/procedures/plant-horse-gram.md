---
type: Procedure
title: Plant horse gram using a scoped regional plan
description: Separate Tamil Nadu timing from a documented PHG-9 establishment method.
status: draft
sources:
- id: tnau-horse
  title: TNAU — Horsegram crop production
  resource: https://agritech.tnau.ac.in/agriculture/pulses_horsegram.html
- id: phg-trial
  title: G. Rajesh Naik and colleagues — Bio-Efficacy of Post-Emergent Herbicides on Weed Dynamics, Yield
    and Economics of Horsegram, Mysore Journal of Agricultural Sciences 56(3), 2022
  resource: https://www.uasbangalore.edu.in/images/2022-3rd-Issue/25.pdf?download=1
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: TNAU lists November rainfed sowing for Tamil Nadu districts except the Nilgiris and Kanyakumari.
    applicability:
      conditions: Source branch lists CO 1, Paiyur 1 and Paiyur 2; not a worldwide planting calendar.
    evidence:
    - source_id: tnau-horse
      relation: supports
      locator: Season and Varieties
  - id: trial-depth
    kind: descriptive
    statement: A Bengaluru kharif 2020 experiment sowed PHG-9 at 2–3 cm depth in 30 cm rows.
    applicability:
      conditions: Sandy-loam research site, PHG-9; reported method, not comparative depth optimization.
    evidence:
    - source_id: phg-trial
      relation: supports
      locator: PDF page 2, printed page 238, Material and Methods
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 3
      basis: Depth below soil surface in the PHG-9 experiment.
  - id: trial-rate
    kind: descriptive
    statement: The same PHG-9 experiment used 25 kg of seed per hectare.
    applicability:
      conditions: Mass seeding rate; does not state final plants per metre or per station.
    evidence:
    - source_id: phg-trial
      relation: supports
      locator: PDF page 2, printed page 238, Material and Methods
    quantity:
      property: seed_mass_rate
      unit: kg/ha
      value: 25
      basis: Experimental PHG-9 seed mass per planted area.
  relations:
  - predicate: applies_to
    target: /crops/horse-gram.md
---

# Plant horse gram using a scoped regional plan

## Prerequisites and route choice

Have labeled grain-purpose seed, local cultivar/season guidance, a measured plot, soil assessment, water access, depth marker and labels. Confirm the actual seed germination and treatment label. Resolve the site's light/exposure, drainage, moisture and nutrition with local advice. Obtain a compatible inoculant decision and current product directions rather than using an old generic packet mass.

<a id="season"></a>
TNAU lists November rainfed sowing for Tamil Nadu districts except the Nilgiris and Kanyakumari.[^tnau-horse]

<a id="trial-depth"></a>
A Bengaluru kharif 2020 experiment sowed PHG-9 at 2–3 cm depth in 30 cm rows.[^phg-trial]

<a id="trial-rate"></a>
The same PHG-9 experiment used 25 kg of seed per hectare.[^phg-trial]

The field study's sowing method is available as an explicitly scoped starting point for PHG-9 research. It is not paired automatically with TNAU's named varieties or November calendar. If adapting it to a garden, document that adaptation and confirm local suitability first. Editorial execution: measure the plot, calculate the seed mass for the applicable area, mark rows, sow at the selected supported depth, cover and label. Keep seed mass, germination and final stand as separate observations. Obtain within-row placement from the supplier or local extension before claiming a complete hand-dibbling layout.

Check emergence and distinguish missing seed from dry, decayed or ungerminated seed before resowing gaps. Record rainfall/watering and assess whether the seed zone remained suitable. The trial does not provide a home watering schedule or test the method across cultivars. Local nutrient amounts, seed-lot stand, inoculation and irrigation remain open; complete those inputs before execution. Continue [care](care-for-horse-gram.md) and [harvest](harvest-horse-gram.md). [Crop hub](../crops/horse-gram.md).


[^tnau-horse]: [TNAU — Horsegram crop production](https://agritech.tnau.ac.in/agriculture/pulses_horsegram.html).
[^phg-trial]: [G. Rajesh Naik and colleagues — Bio-Efficacy of Post-Emergent Herbicides on Weed Dynamics, Yield and Economics of Horsegram, Mysore Journal of Agricultural Sciences 56(3), 2022](https://www.uasbangalore.edu.in/images/2022-3rd-Issue/25.pdf?download=1).
