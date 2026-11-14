---
type: Guide
title: Lentil in Indian rice-fallow systems
description: Choose between relay and sequential establishment while retaining unresolved local inputs.
status: draft
sources:
- id: iipr-lentil-rice-fallow
  title: ICAR–Indian Institute of Pulses Research — Division of Crop Production
  resource: https://www.icar-iipr.org.in/cproduction/
- id: singh-lentil-2016
  title: A. K. Singh, A. K. Singh, Anupam Mishra, Lakhan Singh and S. K. Dubey (2016) — Improving lentil
    productivity and profitability through farmer participatory action research in India
  resource: https://epubs.icar.org.in/index.php/IJAgS/article/download/62107/25364/156467
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: relay
    kind: recommendation
    statement: IIPR’s rice–pulse relay system broadcasts pulse seed 7–10 days before rice harvest.
    applicability:
      conditions: ICAR-IIPR rainfed rice-fallow guidance for India; lentil included among listed pulses;
        not a stand-alone garden-bed calendar.
    evidence:
    - source_id: iipr-lentil-rice-fallow
      relation: supports
      locator: Section 5, Agro-technologies for rainfed rice-fallow of India, I. relay cropping
    quantity:
      property: relay_sowing_lead_time
      unit: day
      min: 7
      max: 10
      basis: Before rice harvest; not days before frost or after lentil emergence.
  - id: stubble
    kind: recommendation
    statement: The relay guidance retains 20–30 cm of rice stubble to conserve soil moisture.
    applicability:
      conditions: ICAR-IIPR rainfed rice-fallow guidance for India; lentil included among listed pulses;
        not a stand-alone garden-bed calendar.
    evidence:
    - source_id: iipr-lentil-rice-fallow
      relation: supports
      locator: Section 5.I, rice stubble bullet
    quantity:
      property: retained_rice_stubble_height
      unit: cm
      min: 20
      max: 30
      basis: Rice residue height in the relay arrangement, not lentil cutting height.
  - id: sequential
    kind: recommendation
    statement: For sequential rice–lentil cropping, IIPR describes zero-tillage sowing immediately after
      rice harvest.
    applicability:
      conditions: ICAR-IIPR rainfed rice-fallow guidance for India; lentil included among listed pulses;
        not a stand-alone garden-bed calendar.
    evidence:
    - source_id: iipr-lentil-rice-fallow
      relation: supports
      locator: Section 5.II, Rice–lentil/chickpea/pea sequential cropping
  - id: duration
    kind: recommendation
    statement: The sequential system calls for medium- or short-duration pulse varieties with multiple
      disease resistance.
    applicability:
      conditions: ICAR-IIPR rainfed rice-fallow guidance for India; lentil included among listed pulses;
        not a stand-alone garden-bed calendar.
    evidence:
    - source_id: iipr-lentil-rice-fallow
      relation: supports
      locator: Section 5.II, variety bullet
  - id: bihar-context
    kind: descriptive
    statement: The study describes Bihar lentil sowing as floodwater recedes, alongside rice–lentil and
      maize–lentil sequences.
    applicability:
      conditions: Historical Indian study, interventions in 2010–11 and 2011–12; regional observations,
        not current universal cultivation advice.
    evidence:
    - source_id: singh-lentil-2016
      relation: supports
      locator: Printed page 1288, Lentil based cropping systems, Bihar paragraph
  - id: bengal-context
    kind: descriptive
    statement: In Murshidabad and Nadia, West Bengal, the study describes lentils grown using residual
      moisture in paddy fields.
    applicability:
      conditions: Historical Indian study, interventions in 2010–11 and 2011–12; regional observations,
        not current universal cultivation advice.
    evidence:
    - source_id: singh-lentil-2016
      relation: supports
      locator: Printed page 1288, West Bengal paragraph
  - id: study-design
    kind: descriptive
    statement: The study selected districts purposively and combined farmer interviews with on-farm interventions;
      it was not a randomized sample of all Indian lentil growers.
    applicability:
      conditions: Historical Indian study, interventions in 2010–11 and 2011–12; regional observations,
        not current universal cultivation advice.
    evidence:
    - source_id: singh-lentil-2016
      relation: supports
      locator: Printed page 1287, Materials and Methods
---

# Lentil in Indian rice-fallow systems

This guide adds an Indian rice-based production context to the [grain-lentil collection](../crops/lentil.md). It applies where rice harvest and remaining soil moisture govern the next crop. It does not supply a calendar for a bed with no preceding rice crop.

## Choose the crop sequence

<a id="relay"></a>
IIPR’s rice–pulse relay system broadcasts pulse seed 7–10 days before rice harvest.[^iipr-lentil-rice-fallow]

<a id="stubble"></a>
The relay guidance retains 20–30 cm of rice stubble to conserve soil moisture.[^iipr-lentil-rice-fallow]

<a id="sequential"></a>
For sequential rice–lentil cropping, IIPR describes zero-tillage sowing immediately after rice harvest.[^iipr-lentil-rice-fallow]

<a id="duration"></a>
The sequential system calls for medium- or short-duration pulse varieties with multiple disease resistance.[^iipr-lentil-rice-fallow]

The two sowing events are alternatives. Relay sowing happens into the standing rice crop; sequential sowing follows its removal. Record expected rice harvest, actual lentil sowing, cultivar and the moisture condition at establishment. Those records are an editorial planning aid, not a supplied field outcome.

## Inputs still needed before execution

Obtain a local rice-fallow package that specifies the lentil cultivar, viable seed rate, seed placement, inoculant handling, water management and weed/disease controls for the chosen sequence. The institute page gives a relative increase for relay seed rate without a lentil-specific baseline here; this guide therefore does not invent grams for a garden plot. Its combined pulse seed-treatment and nutrient bullets are not a complete product-specific lentil protocol.

Do not import the US spring soil-temperature trigger or drill depth from [the existing sowing procedure](../procedures/sow-lentil.md) into a broadcast rice relay by assumption. Likewise, retained rice stubble is not a container mulch specification.

For failed establishment, record whether seed remained ungerminated or seedlings subsequently died, and examine local moisture, seed viability and visible damage before assigning a cause. Regional diagnosis and a replacement-sowing decision remain necessary. The [care](../procedures/care-for-lentil.md) and [hand-harvest](../procedures/harvest-lentil.md) pages provide separately scoped evidence; their existence does not validate this entire Indian route.

## Evidence limits

The institute webpage is production guidance, not the full methods/data of a rice–lentil trial. Its irrigation research summary omits enough experiment detail that no comparative performance or garden watering dose is adopted. Field fertility, crop establishment, household drying/storage and cultural food preparations remain open. [Source inspection](../sources/lentil-research.md).


[^iipr-lentil-rice-fallow]: [ICAR–Indian Institute of Pulses Research — Division of Crop Production](https://www.icar-iipr.org.in/cproduction/).


## Regional moisture context from a field study

<a id="bihar-context"></a>
The study describes Bihar lentil sowing as floodwater recedes, alongside rice–lentil and maize–lentil sequences.[^singh-lentil-2016]

<a id="bengal-context"></a>
In Murshidabad and Nadia, West Bengal, the study describes lentils grown using residual moisture in paddy fields.[^singh-lentil-2016]

<a id="study-design"></a>
The study selected districts purposively and combined farmer interviews with on-farm interventions; it was not a randomized sample of all Indian lentil growers.[^singh-lentil-2016]

These observations make the preceding crop and remaining moisture part of route selection. They do not authorize planting into standing floodwater or prescribe an irrigation amount. Record the actual water condition; obtain a locally applicable establishment method before turning a historical cropping description into an action.

The paper's integrated-management comparison does not specify the irrigation dates, water amounts or complete treatment recipes needed to reproduce it. Its treatment rows use different farmer-practice baselines. Their reported gains must not be added into an expected garden response, nor attributed to the separate IIPR webpage's sprinkler treatment. A dated local package or the original treatment records are still required.

[^singh-lentil-2016]: [A. K. Singh, A. K. Singh, Anupam Mishra, Lakhan Singh and S. K. Dubey (2016) — Improving lentil productivity and profitability through farmer participatory action research in India](https://epubs.icar.org.in/index.php/IJAgS/article/download/62107/25364/156467), DOI [10.56093/ijas.v86i10.62107](https://doi.org/10.56093/ijas.v86i10.62107).
