---
type: Procedure
title: Sow and maintain proso millet for grain
description: Separate regional depth choices and a field establishment route with local input decisions.
status: draft
sources:
- id: iimr-gap
  title: Good Agricultural Practices Manual for Sustainable Millets Production in India — B. Gangaiah
    and C. Tara Satyavathi, ICAR-IIMR, December 2025
  resource: https://www.millets.res.in/pub/2026/GAP-English.pdf
- id: unl-proso
  title: Producing and Marketing Proso Millet in the Great Plains — Lyon and colleagues, Nebraska Extension
    EC137, 2008
  resource: https://extensionpubs.unl.edu/publication/ec137/2008/pdf/view/ec137-2008.pdf
- id: adaptive-juosves
  title: Millet, Juosves — Adaptive Seeds
  resource: https://www.adaptiveseeds.com/product/grains/millet-juosves-organic/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Sow at monsoon onset; Tamil Nadu/Andhra Pradesh irrigated rabi sowing is September–October.
    applicability:
      conditions: ICAR-IIMR 2025 Indian grain guidance.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 7, Sowing windows, printed p. 89
  - id: layout
    kind: recommendation
    statement: Space rows 25 cm apart and plants 10 cm apart.
    applicability:
      conditions: ICAR-IIMR 2025 Indian grain guidance.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 7, Seed rate and spacing, printed p. 89
    quantity:
      property: row_spacing
      unit: cm
      value: 25
      basis: Indian line route; plant spacing 10 cm.
  - id: rate
    kind: recommendation
    statement: Use 10 kg/ha for line sowing.
    applicability:
      conditions: ICAR-IIMR 2025 Indian grain guidance.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 7, Seed rate and spacing, printed p. 89
    quantity:
      property: seed_rate
      unit: kg/ha
      value: 10
      basis: Line sowing, not broadcasting.
  - id: depth-moist
    kind: recommendation
    statement: In moist high-rainfall or irrigated conditions, sow 1.5–2 cm deep.
    applicability:
      conditions: ICAR-IIMR 2025 Indian grain guidance.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 7, Seed rate and spacing, printed p. 89
    quantity:
      property: sowing_depth
      unit: cm
      min: 1.5
      max: 2
      basis: Favourable soil moisture in high-rainfall or irrigated areas.
  - id: depth-dry
    kind: recommendation
    statement: For rainfed low-rainfall conditions, the manual specifies 3–4 cm depth.
    applicability:
      conditions: ICAR-IIMR 2025 Indian grain guidance.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 7, Seed rate and spacing, printed p. 89
    quantity:
      property: sowing_depth
      unit: cm
      min: 3
      max: 4
      basis: Indian dryland branch; not a universal depth.
  - id: weed
    kind: recommendation
    statement: Keep the field weed-free during the first 4–5 weeks after sowing.
    applicability:
      conditions: ICAR-IIMR 2025 Indian grain guidance.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 7, Weed management, printed p. 89
    quantity:
      property: initial_weed_control_period
      unit: week
      min: 4
      max: 5
      basis: Counted from sowing.
  - id: mulch
    kind: recommendation
    statement: Organic mulch helps conserve soil moisture.
    applicability:
      conditions: ICAR-IIMR 2025 Indian grain guidance.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 7, Water management, printed p. 90
  - id: unl-depth
    kind: recommendation
    statement: Firmly pack seed and cover with ½–¾ inch of soil.
    applicability:
      conditions: Nebraska EC137, 2008 Great Plains field guidance; not a current cultivar trial.
    evidence:
    - source_id: unl-proso
      relation: supports
      locator: Printed p. 9, planting equipment paragraph
    quantity:
      property: sowing_depth
      unit: in
      min: 0.5
      max: 0.75
      basis: Great Plains drilled establishment; separate from Indian dryland depth.
  - id: crust
    kind: descriptive
    statement: Heavy rain can bury seed too deeply or create an emergence-blocking surface crust.
    applicability:
      conditions: Nebraska EC137, 2008 Great Plains field guidance; not a current cultivar trial.
    evidence:
    - source_id: unl-proso
      relation: supports
      locator: Printed p. 9, Emergence Problems
  - id: juosves-season
    kind: recommendation
    statement: Direct-sow Juosves after frost danger passes and soil reaches 65°F.
    applicability:
      conditions: Adaptive Seeds Juosves proso selection; supplier directions, not an independent regional
        trial.
    evidence:
    - source_id: adaptive-juosves
      relation: supports
      locator: Growing and Seed Saving
    quantity:
      property: soil_temperature
      unit: °F
      value: 65
      basis: Supplier soil condition; measurement depth unspecified.
  - id: juosves-layout
    kind: recommendation
    statement: Use 2–6 inch plant centers in prepared, weed-free soil.
    applicability:
      conditions: Adaptive Seeds Juosves proso selection; supplier directions, not an independent regional
        trial.
    evidence:
    - source_id: adaptive-juosves
      relation: supports
      locator: Growing and Seed Saving
    quantity:
      property: plant_spacing
      unit: in
      min: 2
      max: 6
      basis: Supplier center spacing; not burial depth or separate row spacing.
  relations:
  - predicate: applies_to
    target: /crops/proso-millet.md
---

# Sow and maintain proso millet for grain

## Select the field route

Start with labeled [proso millet](../crops/proso-millet.md) seed, row markers, a fine seed scale and weed-management access. Choose a cultivar suited to the remaining season. Obtain a local soil-based nutrient recommendation and rainfall/irrigation plan before sowing; the field sources do not establish a transferable pot recipe.

<a id="season"></a>
Sow at monsoon onset; Tamil Nadu/Andhra Pradesh irrigated rabi sowing is September–October.[^iimr-gap]

<a id="layout"></a>
Space rows 25 cm apart and plants 10 cm apart.[^iimr-gap]

<a id="rate"></a>
Use 10 kg/ha for line sowing.[^iimr-gap]

<a id="depth-moist"></a>
In moist high-rainfall or irrigated conditions, sow 1.5–2 cm deep.[^iimr-gap]

<a id="depth-dry"></a>
For rainfed low-rainfall conditions, the manual specifies 3–4 cm depth.[^iimr-gap]

<a id="weed"></a>
Keep the field weed-free during the first 4–5 weeks after sowing.[^iimr-gap]

<a id="mulch"></a>
Organic mulch helps conserve soil moisture.[^iimr-gap]

Prepare the chosen field seedbed, mark rows, measure the seed quantity for the sown area and distribute within rows. Plant spacing and seed mass are distinct inputs: confirm thinning and germination expectations with the supplier. Select burial depth for actual soil moisture and local guidance; a dryland depth is not permission to bury seed deeply in wet soil. Manual weeding in a home bed is an editorial adaptation of the field weed-free objective. Mulch does not replace checking seedbed moisture; material, placement and thickness require local advice.

## Juosves supplier option

<a id="juosves-season"></a>
Direct-sow Juosves after frost danger passes and soil reaches 65°F.[^adaptive-juosves]

<a id="juosves-layout"></a>
Use 2–6 inch plant centers in prepared, weed-free soil.[^adaptive-juosves]

Obtain the named seed and confirm planting depth, soil-temperature measurement depth and water/nutrient inputs with the supplier. Its broad low-input wording does not provide amounts. The field depths above have not been tested here in combination with the supplier layout. Do not turn the supplier calendar into a global season recommendation.

## Great Plains alternative and emergence checks

<a id="unl-depth"></a>
Firmly pack seed and cover with ½–¾ inch of soil.[^unl-proso]

<a id="crust"></a>
Heavy rain can bury seed too deeply or create an emergence-blocking surface crust.[^unl-proso]

Do not average regional depths. Nebraska's machinery context does not establish the best hand-sowing depth for every cultivar. After rain, compare actual burial depth and surface crust with adjacent emerged patches. Carefully inspect a small failed patch for seeds or trapped seedlings before deciding it needs more water or reseeding. Record whether seed has germinated beneath a crust; obtain local advice on loosening versus reseeding without injuring emerging plants. Check subsequent emergence after the advised action. Lack of emergence alone does not identify crusting or disease.

Record emergence, rain, surface moisture and weed pressure. If weak seedlings remain loosely attached, seek crop advice on seedbed/root development rather than automatically adding fertilizer. Local fertility, establishment water amounts, germination interval and named cultivar suitability remain open. Continue to [harvest assessment](harvest-proso-millet.md); [source limits](../sources/proso-millet-research.md).


[^iimr-gap]: [Good Agricultural Practices Manual for Sustainable Millets Production in India — B. Gangaiah and C. Tara Satyavathi, ICAR-IIMR, December 2025](https://www.millets.res.in/pub/2026/GAP-English.pdf).
[^unl-proso]: [Producing and Marketing Proso Millet in the Great Plains — Lyon and colleagues, Nebraska Extension EC137, 2008](https://extensionpubs.unl.edu/publication/ec137/2008/pdf/view/ec137-2008.pdf).

[^adaptive-juosves]: [Millet, Juosves — Adaptive Seeds](https://www.adaptiveseeds.com/product/grains/millet-juosves-organic/).
