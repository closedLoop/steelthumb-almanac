---
type: Procedure
title: 'Establish pigeon pea: Kenyan planning and sowing decisions'
description: Duration-specific layout and rainfed timing with depth and nutrition conflicts left explicit.
status: draft
sources:
- id: np-pigeon
  title: NParks — Cajanus cajan, record updated 20 August 2021
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/6/9/6971
- id: kalro-timps
  title: KALRO TIMPs — Pigeonpea, undated HTML
  resource: https://kalrotimps.com/timps/17
- id: kalro-2019
  title: Rael Karimi, Catherine Muriithi and Daniel Mutisya — Pigeon Pea Technologies, Innovations and
    Management Practices, April 2019
  resource: https://keep.kalro.org/appfiles/media/vc_files/PIGEON-PEAS-1.pdf
- id: elrp-2023
  title: ELRP — Sustainable Agricultural Livelihood Restoration, Rehabilitation and Resilience in Kenya,
    February 2023
  resource: https://kalro.org/elrp/docfiles/ELRP-Training-Manual-Final.pdf
- id: tnau-redgram
  title: 'Tamil Nadu Agricultural University — Crop Production: Pulses: Redgram, undated'
  resource: https://agritech.tnau.ac.in/agriculture/CropProduction/Pulses/pulses_redgram.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: drainage
    kind: recommendation
    statement: Choose well-drained ground and manage surface water to prevent waterlogging.
    applicability:
      conditions: Kenyan pigeon-pea sole-crop planning; maturity class, named seed and local agro-climatic
        advice required.
    evidence:
    - source_id: kalro-timps
      relation: supports
      locator: Good Agricultural Practices, Land preparation
  - id: rain
    kind: recommendation
    statement: For rainfed pigeon pea, plant at the onset of rains.
    applicability:
      conditions: Kenyan pigeon-pea sole-crop planning; maturity class, named seed and local agro-climatic
        advice required.
    evidence:
    - source_id: elrp-2023
      relation: supports
      locator: Printed p.53 / PDF p.68, Planting continuation
  - id: short
    kind: descriptive
    statement: The KALRO TIMPs web page gives a short-duration sole-crop layout of 0.75 m × 0.30 m.
    applicability:
      conditions: Kenyan pigeon-pea sole-crop planning; maturity class, named seed and local agro-climatic
        advice required.
    evidence:
    - source_id: kalro-timps
      relation: supports
      locator: Planting, recommended spacing under pure stand
    quantity:
      property: short_duration_layout_first_dimension
      unit: m
      value: 0.75
      basis: Source layout 0.75 × 0.30 m; dimension ordering not independently specified.
  - id: medium
    kind: descriptive
    statement: The KALRO TIMPs web page gives medium-duration sole crops 1.2 m × 0.5 m.
    applicability:
      conditions: Kenyan pigeon-pea sole-crop planning; maturity class, named seed and local agro-climatic
        advice required.
    evidence:
    - source_id: kalro-timps
      relation: supports
      locator: Planting, recommended spacing under pure stand
    quantity:
      property: medium_duration_layout_first_dimension
      unit: m
      value: 1.2
      basis: Source layout 1.2 × 0.5 m; not a container footprint.
  - id: long
    kind: descriptive
    statement: The KALRO TIMPs web page gives long-duration sole crops 1.5 m × 0.5 m.
    applicability:
      conditions: Kenyan pigeon-pea sole-crop planning; maturity class, named seed and local agro-climatic
        advice required.
    evidence:
    - source_id: kalro-timps
      relation: supports
      locator: Planting, recommended spacing under pure stand
    quantity:
      property: long_duration_layout_first_dimension
      unit: m
      value: 1.5
      basis: Source layout 1.5 × 0.5 m; sole crop, not an intercrop.
  - id: soil-test
    kind: recommendation
    statement: Use soil analysis before choosing fertilizer inputs.
    applicability:
      conditions: Kenyan pigeon-pea sole-crop planning; maturity class, named seed and local agro-climatic
        advice required.
    evidence:
    - source_id: kalro-timps
      relation: supports
      locator: Soil Fertility Management, Fertilizer management
  relations:
  - predicate: applies_to
    target: /crops/pigeon-pea.md
---

# Establish pigeon pea: Kenyan planning and sowing decisions

Prepare labeled seed with a known duration class, a drained site, water/rainfall plan and local soil-test advice. Select sole cropping here; intercrop geometry must be designed as a separate route. NParks lists full sun for the crop.[^np-pigeon]

<a id="drainage"></a>
Choose well-drained ground and manage surface water to prevent waterlogging.[^kalro-timps]

<a id="rain"></a>
For rainfed pigeon pea, plant at the onset of rains.[^elrp-2023]

<a id="short"></a>
The KALRO TIMPs web page gives a short-duration sole-crop layout of 0.75 m × 0.30 m.[^kalro-timps]

<a id="medium"></a>
The KALRO TIMPs web page gives medium-duration sole crops 1.2 m × 0.5 m.[^kalro-timps]

<a id="long"></a>
The KALRO TIMPs web page gives long-duration sole crops 1.5 m × 0.5 m.[^kalro-timps]

<a id="soil-test"></a>
Use soil analysis before choosing fertilizer inputs.[^kalro-timps]

## Resolve before sowing

The 2019 KALRO inventory instead gives short-duration crops 1 × 0.3 m; its medium and long patterns agree with the web page.[^kalro-2019] Retain the selected source and confirm the arrangement and dimension ordering locally instead of averaging the short-duration alternatives. Population also needs a final plants-per-position decision.

ELRP's 2023 manual says about 10 cm sowing depth without a cultivar/soil-specific explanation. That isolated value is withheld here pending a current seed packet or the dedicated extension manual. The web page does not supply another depth. [Recovered farmer-training and KEPHIS trial settings](../guides/pigeon-pea-kenyan-sowing-evidence.md) now add separately scoped depth and stand evidence. This route still requires the actual local depth and thinning instruction before planting; it is not a complete universal sowing prescription.

Nutrition also conflicts: ELRP advises top-dressing, whereas the TIMPs web page advises against it. Use soil-test and local extension interpretation rather than combining doses. No branded soil additive, herbicide or seed treatment is adopted from these pages. Record source/cultivar, sowing date, depth and emergence; compare losses with actual soil moisture and seed quality. Continue [care](care-for-pigeon-pea.md) and the chosen [green](harvest-green-pigeon-peas.md) or [dry](harvest-dry-pigeon-peas.md) harvest. [Crop hub](../crops/pigeon-pea.md).


[^np-pigeon]: [NParks — Cajanus cajan, record updated 20 August 2021](https://www.nparks.gov.sg/florafaunaweb/flora/6/9/6971).
[^kalro-timps]: [KALRO TIMPs — Pigeonpea, undated HTML](https://kalrotimps.com/timps/17).
[^kalro-2019]: [Rael Karimi, Catherine Muriithi and Daniel Mutisya — Pigeon Pea Technologies, Innovations and Management Practices, April 2019](https://keep.kalro.org/appfiles/media/vc_files/PIGEON-PEAS-1.pdf).
[^elrp-2023]: [ELRP — Sustainable Agricultural Livelihood Restoration, Rehabilitation and Resilience in Kenya, February 2023](https://kalro.org/elrp/docfiles/ELRP-Training-Manual-Final.pdf).
[^tnau-redgram]: [Tamil Nadu Agricultural University — Crop Production: Pulses: Redgram, undated](https://agritech.tnau.ac.in/agriculture/CropProduction/Pulses/pulses_redgram.html).
