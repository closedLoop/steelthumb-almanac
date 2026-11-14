---
type: Procedure
title: Sow and maintain little millet
description: Tamil Nadu line route with disclosed ICAR supplements and local input gaps.
status: draft
sources:
- id: tnau-little
  title: Little millet (Samai) — TNAU
  resource: https://agritech.tnau.ac.in/agriculture/minormillets_samai.html
- id: iimr-little
  title: Little Millet, Extension Folder 3 — Ronanki, Sangappa, Ganapathy and Tonapi, ICAR-IIMR, undated
  resource: https://www.millets.res.in/technologies/brochures/Little_Millet_Brochure.pdf
- id: iimr-gap
  title: Good Agricultural Practices Manual for Sustainable Millets Production in India — Gangaiah and
    Tara Satyavathi, ICAR-IIMR, December 2025
  resource: https://www.millets.res.in/pub/2026/GAP-English.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: TNAU lists June–July for Coimbatore/Erode hill slopes and July–August for Dharmapuri.
    applicability:
      conditions: TNAU Tamil Nadu little-millet field guidance.
    evidence:
    - source_id: tnau-little
      relation: supports
      locator: Season and Varieties
  - id: rate
    kind: recommendation
    statement: For line planting, TNAU gives 10 kg/ha.
    applicability:
      conditions: TNAU Tamil Nadu little-millet field guidance.
    evidence:
    - source_id: tnau-little
      relation: supports
      locator: Seeds and sowing
    quantity:
      property: seed_rate
      unit: kg/ha
      value: 10
      basis: Line planting, distinct from the separately listed drill rate.
  - id: layout
    kind: recommendation
    statement: Use 25 cm rows with plants 10 cm apart.
    applicability:
      conditions: TNAU Tamil Nadu little-millet field guidance.
    evidence:
    - source_id: tnau-little
      relation: supports
      locator: Spacing
    quantity:
      property: row_spacing
      unit: cm
      value: 25
      basis: TNAU line route; within-row spacing 10 cm.
  - id: care
    kind: recommendation
    statement: Weed at 15 and 40 days after sowing; thin before day 20.
    applicability:
      conditions: TNAU Tamil Nadu little-millet field guidance.
    evidence:
    - source_id: tnau-little
      relation: supports
      locator: Weeding and Thinning
    quantity:
      property: thinning_deadline
      unit: day
      value: 20
      basis: Before day 20 after sowing; weed dates also counted from sowing.
  - id: soil
    kind: recommendation
    statement: The ICAR brochure prefers deep, fertile loam rich in organic matter.
    applicability:
      conditions: ICAR-IIMR Indian little-millet field guidance; Extension Folder 3, undated.
    evidence:
    - source_id: iimr-little
      relation: supports
      locator: PDF page 2, Soils
  - id: depth
    kind: recommendation
    statement: The brochure specifies 2–3 cm sowing depth.
    applicability:
      conditions: ICAR-IIMR Indian little-millet field guidance; Extension Folder 3, undated.
    evidence:
    - source_id: iimr-little
      relation: supports
      locator: PDF page 2, Spacing
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 3
      basis: Brochure field depth; not an optimum established for every cultivar.
  - id: fertility
    kind: recommendation
    statement: Base fertilizer application on a soil test.
    applicability:
      conditions: ICAR-IIMR Indian little-millet field guidance; Extension Folder 3, undated.
    evidence:
    - source_id: iimr-little
      relation: supports
      locator: PDF page 2, Manuring and fertilization
  - id: dead-heart
    kind: descriptive
    statement: Shoot fly and stem borers can both cause drying of the central shoot.
    applicability:
      conditions: ICAR-IIMR 2025 Indian little-millet guidance.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 6, Shoot fly and Stem borer, printed p. 84
  relations:
  - predicate: applies_to
    target: /crops/little-millet.md
---

# Sow and maintain little millet

## Choose seed and local season

Obtain labeled [little millet](../crops/little-millet.md) seed, a prepared bed, markers, a fine seed scale and hand-weeding tools. Confirm cultivar and season with the supplier or local extension adviser. Plan water access and a soil-based nutrient application before sowing.

<a id="season"></a>
TNAU lists June–July for Coimbatore/Erode hill slopes and July–August for Dharmapuri.[^tnau-little]

<a id="rate"></a>
For line planting, TNAU gives 10 kg/ha.[^tnau-little]

<a id="layout"></a>
Use 25 cm rows with plants 10 cm apart.[^tnau-little]

<a id="care"></a>
Weed at 15 and 40 days after sowing; thin before day 20.[^tnau-little]

Mark rows and measure seed for the actual area. Seed mass is not a guarantee of the resulting plant count; confirm germination and thinning directions for the seed lot. Hand cultivation of a small plot is an editorial tool adaptation of the field route.

## Site, depth and input decisions

<a id="soil"></a>
The ICAR brochure prefers deep, fertile loam rich in organic matter.[^iimr-little]

<a id="depth"></a>
The brochure specifies 2–3 cm sowing depth.[^iimr-little]

<a id="fertility"></a>
Base fertilizer application on a soil test.[^iimr-little]

These ICAR additions were not tested as a single package with TNAU's route. The brochure uses wider row options, while the 2025 GAP manual specifies 22.5 cm rows and 8 kg/ha for line sowing. Choose a local recommendation rather than averaging. The manual's depth ceiling of 5 cm is not an instruction to sow at that depth. Retain the chosen source, cultivar and moisture conditions in the planting record.

Water amounts, seedbed-moisture monitoring and the nutrient product/application method remain local decisions. General tolerance of drought or wet ground does not establish a flooded-bed or hydroponic procedure. Ask for cultivar-specific advice where those conditions are expected.

## Investigate a dead central shoot

<a id="dead-heart"></a>
Shoot fly and stem borers can both cause drying of the central shoot.[^iimr-gap]

Check whether the center dries while outer leaves remain alive, or whether the entire plant wilts. Record crop age and inspect affected stems for tunnelling or larvae with a local adviser; the symptom alone does not distinguish these pests. Preserve photographs or a sample for identification before choosing a response. Record new affected plants after the advised action. No pesticide prescription or guaranteed rescue is established here.

Track emergence, weed pressure and moisture, then obtain the missing maturity cues before [harvest](harvest-and-process-little-millet.md). [Source comparison](../sources/little-millet-research.md).


[^tnau-little]: [Little millet (Samai) — TNAU](https://agritech.tnau.ac.in/agriculture/minormillets_samai.html).
[^iimr-little]: [Little Millet, Extension Folder 3 — Ronanki, Sangappa, Ganapathy and Tonapi, ICAR-IIMR, undated](https://www.millets.res.in/technologies/brochures/Little_Millet_Brochure.pdf).
[^iimr-gap]: [Good Agricultural Practices Manual for Sustainable Millets Production in India — Gangaiah and Tara Satyavathi, ICAR-IIMR, December 2025](https://www.millets.res.in/pub/2026/GAP-English.pdf).
