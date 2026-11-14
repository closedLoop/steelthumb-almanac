---
type: Guide
title: Chickpea in California field production
description: Regional season, seed-class and establishment decisions with explicit home-garden transfer
  limits.
status: draft
sources:
- id: ucanr-chickpea-2019
  title: Long, Leinfelder-Miles et al. — Garbanzo Bean (Chickpea) Production in California, UC ANR 8634
    (March 2019)
  resource: https://beans.ucdavis.edu/sites/g/files/dgvnsk13961/files/inline-files/315099.pdf
- id: victoria-chickpea
  title: Agriculture Victoria — Growing chickpea in Victoria (17 July 2026)
  resource: https://agriculture.vic.gov.au/crops-and-horticulture/grains-pulses-and-cereals/growing-grains-pulses-and-cereals/growing-chickpea-in-victoria
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: classes
    kind: descriptive
    statement: UC distinguishes large cream-colored kabuli seed from smaller, multicolored desi seed.
    applicability:
      conditions: UC ANR 2019 California commercial field guidance, principally Central Valley; not an
        Oakland garden trial or container protocol.
    evidence:
    - source_id: ucanr-chickpea-2019
      relation: supports
      locator: p. 3, Variety selection
  - id: season
    kind: descriptive
    statement: The manual favors December–January planting in the Central Valley; it also describes a
      conditional February–early March opportunity.
    applicability:
      conditions: UC ANR 2019 California commercial field guidance, principally Central Valley; not an
        Oakland garden trial or container protocol.
    evidence:
    - source_id: ucanr-chickpea-2019
      relation: supports
      locator: p. 5, Planting date, rate, and method — Timing
  - id: drainage
    kind: recommendation
    statement: Avoid low ground where water stands; manage winter drainage carefully on clay soil.
    applicability:
      conditions: UC ANR 2019 California commercial field guidance, principally Central Valley; not an
        Oakland garden trial or container protocol.
    evidence:
    - source_id: ucanr-chickpea-2019
      relation: supports
      locator: p. 4, Site selection
  - id: depth
    kind: recommendation
    statement: The field sowing depth is 1–2 inches; the deeper 3–5-inch option is restricted to loam
      and depends on depth to moisture.
    applicability:
      conditions: UC ANR 2019 California commercial field guidance, principally Central Valley; not an
        Oakland garden trial or container protocol.
    evidence:
    - source_id: ucanr-chickpea-2019
      relation: supports
      locator: p. 6, Depth
    quantity:
      property: field_sowing_depth
      unit: inch
      min: 1
      max: 2
      basis: Normal field depth; conditional deeper loam option remains in statement.
  - id: inoculant
    kind: recommendation
    statement: UC recommends annual inoculation with a chickpea-compatible strain and warns that direct
      contact with fungicide-treated seed can reduce inoculant viability.
    applicability:
      conditions: UC ANR 2019 California commercial field guidance, principally Central Valley; not an
        Oakland garden trial or container protocol.
    evidence:
    - source_id: ucanr-chickpea-2019
      relation: supports
      locator: p. 6, Inoculants
  - id: water-planning
    kind: descriptive
    statement: UC bases irrigation frequency on planting time, rainfall, soil water-holding capacity and
      crop water use.
    applicability:
      conditions: UC ANR 2019 California commercial field production; not a pot watering threshold or
        diagnosis of an individual plant.
    evidence:
    - source_id: ucanr-chickpea-2019
      relation: supports
      locator: p. 9, Irrigation management
  - id: harvest-moisture
    kind: descriptive
    statement: The California manual identifies 10–12% seed moisture as optimal at commercial grain harvest.
    applicability:
      conditions: UC ANR 2019 California grain quality and processor storage; not a validated household
        food-safety limit.
    evidence:
    - source_id: ucanr-chickpea-2019
      relation: supports
      locator: p. 16, Harvesting and Markets
    quantity:
      property: harvest_moisture
      unit: percent
      min: 10
      max: 12
      basis: Seed moisture content; passage does not specify wet/dry basis or measurement calibration.
  - id: warehouse-moisture
    kind: descriptive
    statement: The manual specifies 8–10% seed moisture for warehouse storage to prevent discoloration.
    applicability:
      conditions: UC ANR 2019 California grain quality and processor storage; not a validated household
        food-safety limit.
    evidence:
    - source_id: ucanr-chickpea-2019
      relation: supports
      locator: p. 16, Harvesting and Markets
    quantity:
      property: warehouse_moisture
      unit: percent
      min: 8
      max: 10
      basis: Seed moisture content; passage does not specify wet/dry basis or measurement calibration.
---

# Chickpea in California field production

Use this guide to distinguish a California field-production context from the [supplier nursery route](../procedures/sow-chickpea.md). The Oakland anchor needs local coastal evidence before receiving a calendar. Regional proximity alone does not establish applicability.

## Decisions before planting

<a id="classes"></a>
UC distinguishes large cream-colored kabuli seed from smaller, multicolored desi seed.[^ucanr-chickpea-2019]

<a id="season"></a>
The manual favors December–January planting in the Central Valley; it also describes a conditional February–early March opportunity.[^ucanr-chickpea-2019]

<a id="drainage"></a>
Avoid low ground where water stands; manage winter drainage carefully on clay soil.[^ucanr-chickpea-2019]

<a id="depth"></a>
The field sowing depth is 1–2 inches; the deeper 3–5-inch option is restricted to loam and depends on depth to moisture.[^ucanr-chickpea-2019]

<a id="inoculant"></a>
UC recommends annual inoculation with a chickpea-compatible strain and warns that direct contact with fungicide-treated seed can reduce inoculant viability.[^ucanr-chickpea-2019]

Do not substitute field depth for nursery-cell depth. The seasonal branch also cannot be combined with a frost-relative indoor start without an explicit local plan. Record site drainage, cultivar, seed treatment and intended green or grain harvest before selecting a route; this is an editorial planning aid.

## Water and grain-quality decisions

<a id="water-planning"></a>
UC bases irrigation frequency on planting time, rainfall, soil water-holding capacity and crop water use.[^ucanr-chickpea-2019]

<a id="harvest-moisture"></a>
The California manual identifies 10–12% seed moisture as optimal at commercial grain harvest.[^ucanr-chickpea-2019]

<a id="warehouse-moisture"></a>
The manual specifies 8–10% seed moisture for warehouse storage to prevent discoloration.[^ucanr-chickpea-2019]

Investigate the [flowering moisture clue](../procedures/care-for-chickpea.md#flowering-water) alongside other causes of empty pods. No irrigation volume is inferred from that symptom.

The two moisture ranges refer to different stages. Victoria's separate harvest guidance is around 13%.[^victoria-chickpea] Do not average the regional values or treat any of them as a universal storage-safety threshold. Before using a moisture number at home, obtain a chickpea-calibrated measurement method with an explicit basis, representative sampling, drying conditions, packaging and storage duration. These remain unresolved. Commercial warehouse practices are not household instructions.

## Missing execution inputs

Obtain current regional cultivar advice and the exact inoculant label, including compatibility, application method, rate, storage and expiry. This guide does not turn the historical manual's commercial product rates into a home recipe. Its inoculation recommendation differs from the older Garden Organic leaflet's residual-inoculum account; retain the difference pending local evidence.

The field manual is not a complete Oakland bed, pot, greenhouse or soilless procedure. Local irrigation, weed management, rotation and a household grain-drying endpoint remain required. For failed establishment distinguish ungerminated seed from dead seedlings, and retain observations of moisture and visible damage for local diagnosis. Use [care checks](../procedures/care-for-chickpea.md) and [harvest guidance](../procedures/harvest-chickpea.md) within their own scopes.

[Source inspection and conflicts](../sources/chickpea-research.md). No cultivar superiority, pesticide program, yield forecast or current market claim is adopted from the 2019 publication.


[^ucanr-chickpea-2019]: [Long, Leinfelder-Miles et al. — Garbanzo Bean (Chickpea) Production in California, UC ANR 8634 (March 2019)](https://beans.ucdavis.edu/sites/g/files/dgvnsk13961/files/inline-files/315099.pdf).

[^victoria-chickpea]: [Agriculture Victoria — Growing chickpea in Victoria (17 July 2026)](https://agriculture.vic.gov.au/crops-and-horticulture/grains-pulses-and-cereals/growing-grains-pulses-and-cereals/growing-chickpea-in-victoria), Harvest.
