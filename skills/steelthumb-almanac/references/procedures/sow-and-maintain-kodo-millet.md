---
type: Procedure
title: Sow and maintain kodo millet
description: An Indian line-sown field route with local nutrient and irrigation inputs still required.
status: draft
sources:
- id: iimr-kodo
  title: 'Recommended package of practices: Kodo millet — ICAR-IIMR, undated'
  resource: https://www.millets.res.in/technologies/3-Recommended_Package_of_Practices-Kodo_Millet.pdf
- id: iimr-gap
  title: Good Agricultural Practices Manual for Sustainable Millets Production in India — Gangaiah and
    Tara Satyavathi, December 2025
  resource: https://www.millets.res.in/pub/2026/GAP-English.pdf
- id: tnau-kodo
  title: Kodo millet (Varagu) — TNAU, undated
  resource: https://agritech.tnau.ac.in/agriculture/minormillets_varagu.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Sow with the monsoon; the package gives late June to early July for Madhya Pradesh and
      Chhattisgarh.
    applicability:
      conditions: ICAR-IIMR Indian kodo-millet field guidance; undated package, cultivar to be selected
        locally.
    evidence:
    - source_id: iimr-kodo
      relation: supports
      locator: PDF p. 1, Season
  - id: rate
    kind: recommendation
    statement: Use 10 kg/ha for the package’s line-sown route.
    applicability:
      conditions: ICAR-IIMR Indian kodo-millet field guidance; undated package, cultivar to be selected
        locally.
    evidence:
    - source_id: iimr-kodo
      relation: supports
      locator: PDF p. 1, Seed rate
    quantity:
      property: seed_rate
      unit: kg/ha
      value: 10
      basis: Line sowing, not broadcasting.
  - id: layout
    kind: recommendation
    statement: The package spaces rows 22.5 cm apart and plants 10 cm apart.
    applicability:
      conditions: ICAR-IIMR Indian kodo-millet field guidance; undated package, cultivar to be selected
        locally.
    evidence:
    - source_id: iimr-kodo
      relation: supports
      locator: PDF p. 1, Spacing
    quantity:
      property: row_spacing
      unit: cm
      value: 22.5
      basis: Within-row plant spacing is separately 10 cm.
  - id: soil
    kind: recommendation
    statement: The manual favors deep, fertile loam with drainage and adequate moisture.
    applicability:
      conditions: ICAR-IIMR December 2025 manual, Chapter 8; Indian field-grown kodo millet, not a controlled-system
        protocol.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 8, Soil, printed p. 96
  - id: depth
    kind: recommendation
    statement: The manual gives a sowing depth of 3–4 cm.
    applicability:
      conditions: ICAR-IIMR December 2025 manual, Chapter 8; Indian field-grown kodo millet, not a controlled-system
        protocol.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 8, Seed rate and spacing, printed p. 97
    quantity:
      property: sowing_depth
      unit: cm
      min: 3
      max: 4
      basis: Indian field manual depth; confirm actual cultivar and soil conditions.
  - id: weed
    kind: recommendation
    statement: Hand-weed around 20 and 35 days after sowing, with two or three inter-cultivations.
    applicability:
      conditions: ICAR-IIMR Indian kodo-millet field guidance; undated package, cultivar to be selected
        locally.
    evidence:
    - source_id: iimr-kodo
      relation: supports
      locator: PDF p. 2, Weed control
    quantity:
      property: first_hand_weeding
      unit: day
      value: 20
      basis: Approximate days after sowing; second round around day 35.
  - id: drain
    kind: recommendation
    statement: Drain excess rainwater during heavy, continuous rain.
    applicability:
      conditions: ICAR-IIMR December 2025 manual, Chapter 8; Indian field-grown kodo millet, not a controlled-system
        protocol.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 8, Irrigation management, printed p. 98
  - id: smut
    kind: descriptive
    statement: Head-smut panicles develop a creamy covering that ruptures to reveal a black spore mass.
    applicability:
      conditions: ICAR-IIMR December 2025 manual, Chapter 8; Indian field-grown kodo millet, not a controlled-system
        protocol.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 8, Head smut, printed p. 99
  - id: tnau-layout
    kind: recommendation
    statement: TNAU instead gives 45 cm rows and 10 cm plants.
    applicability:
      conditions: TNAU Tamil Nadu line planting, undated; separate alternative to ICAR layout.
    evidence:
    - source_id: tnau-kodo
      relation: supports
      locator: Spacing
    quantity:
      property: row_spacing
      unit: cm
      value: 45
      basis: TNAU line route; plants 10 cm apart.
  relations:
  - predicate: applies_to
    target: /crops/kodo-millet.md
---

# Sow and maintain kodo millet

## Select the field route

Have identified [kodo millet](../crops/kodo-millet.md) seed, a prepared bed, a local nutrient plan, a means to respond to moisture shortage and a drying/processing plan before sowing. Obtain seed-lot germination guidance; this draft has no temperature-linked emergence deadline.

<a id="season"></a>
Sow with the monsoon; the package gives late June to early July for Madhya Pradesh and Chhattisgarh.[^iimr-kodo]

<a id="rate"></a>
Use 10 kg/ha for the package’s line-sown route.[^iimr-kodo]

<a id="layout"></a>
The package spaces rows 22.5 cm apart and plants 10 cm apart.[^iimr-kodo]

<a id="soil"></a>
The manual favors deep, fertile loam with drainage and adequate moisture.[^iimr-gap]

<a id="depth"></a>
The manual gives a sowing depth of 3–4 cm.[^iimr-gap]

Use the named package’s line layout and rate; the newer manual supplies the depth. This institutional combination is disclosed, not a tested home-plot recipe. Mark rows, measure depth and retain sowing date. Decide with the local adviser how the rate and seed viability translate to the actual bed. 

<a id="tnau-layout"></a>
TNAU instead gives 45 cm rows and 10 cm plants.[^tnau-kodo]

Do not average the two layouts.

## Maintain and investigate

<a id="weed"></a>
Hand-weed around 20 and 35 days after sowing, with two or three inter-cultivations.[^iimr-kodo]

<a id="drain"></a>
Drain excess rainwater during heavy, continuous rain.[^iimr-gap]

<a id="smut"></a>
Head-smut panicles develop a creamy covering that ruptures to reveal a black spore mass.[^iimr-gap]

Inspect soil moisture and drainage, distinguish standing water from a drying root zone, and arrange local irrigation amounts and triggers. The manual’s field intervals do not specify water volume, so they are not a complete irrigation schedule here. Use soil analysis and local product directions to choose nutrients rather than copying a field fertilizer dose into a pot. Keep weeds distinguishable from marked crop rows when hoeing.

For an abnormal panicle, distinguish the described membrane/spore mass from ordinary brown, drying seed heads. Photograph affected and unaffected plants, retain the cultivar and stage, and seek plant-disease identification. Keep affected material separate from the food lot pending advice. No fungicide, hot-water treatment or home rescue method is supplied. Record whether new heads develop the same signs; ordinary brown maturity does not certify food quality.

## Follow-up and remaining inputs

Record emergence, spacing after establishment, weed dates, rainfall/irrigation and panicle condition. Confirm nutrient inputs, moisture response and cultivar maturity locally. Continue to [harvest](harvest-kodo-millet.md); [source notes](../sources/kodo-millet-research.md) retain alternatives. Pots and water-culture systems need their own evidence.


[^iimr-kodo]: [Recommended package of practices: Kodo millet — ICAR-IIMR, undated](https://www.millets.res.in/technologies/3-Recommended_Package_of_Practices-Kodo_Millet.pdf).
[^iimr-gap]: [Good Agricultural Practices Manual for Sustainable Millets Production in India — Gangaiah and Tara Satyavathi, December 2025](https://www.millets.res.in/pub/2026/GAP-English.pdf).

[^tnau-kodo]: [Kodo millet (Varagu) — TNAU, undated](https://agritech.tnau.ac.in/agriculture/minormillets_varagu.html).
