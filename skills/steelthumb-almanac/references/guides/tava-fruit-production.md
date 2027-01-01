---
type: Guide
title: 'Tava fruit production: layout, care and evidence limits'
description: Fruit-oriented planning and sorting guidance with the original yield
  estimate explicitly distinguished from measurements.
status: draft
sources:
- id: thomson-thaman-tava2006
  title: Lex A. J. Thomson and Randolph R. Thaman — Pometia pinnata (tava), version
    2.1, April 2006; in C. R. Elevitch (ed.), Species Profiles for Pacific Island
    Agroforestry, Permanent Agriculture Resources
  resource: https://raskisimani.com/wp-content/uploads/2013/01/pometia-pinnata-tava-soapberry-family.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: spacing
    kind: descriptive
    statement: The profile suggests 8–9 × 8–9 m as likely suitable for commercial
      fruit production.
    applicability:
      conditions: Thomson and Thaman 2006 Pacific agroforestry profile; identified
        Pometia pinnata. Local selection, field conditions and home-orchard performance
        unresolved.
    evidence:
    - source_id: thomson-thaman-tava2006
      relation: supports
      locator: Printed p. 12, Commercial cultivation — Spacing — Fruit
    quantity:
      property: square_orchard_spacing
      unit: m
      min: 8
      max: 9
      basis: Suggested interval on each axis, not experimentally established optimum.
  - id: weeds
    kind: recommendation
    statement: Prioritize weed control, including vine removal, during the first 2–3
      years.
    applicability:
      conditions: Thomson and Thaman 2006 Pacific agroforestry profile; identified
        Pometia pinnata. Local selection, field conditions and home-orchard performance
        unresolved.
    evidence:
    - source_id: thomson-thaman-tava2006
      relation: supports
      locator: Printed p. 13, Management objectives — Fruit and timber
    quantity:
      property: early_weed_control_period
      unit: year
      min: 2
      max: 3
      basis: Early establishment emphasis; not a direction to stop weeding thereafter.
  - id: estimate
    kind: descriptive
    statement: The authors estimate 2–8 metric tonnes of fruit per hectare per year
      for mature plantations of good fruiting types.
    applicability:
      conditions: Thomson and Thaman 2006 Pacific agroforestry profile; identified
        Pometia pinnata. Local selection, field conditions and home-orchard performance
        unresolved.
    evidence:
    - source_id: thomson-thaman-tava2006
      relation: supports
      locator: Printed p. 13, Yields
    quantity:
      property: estimated_fruit_yield
      unit: t/ha/year
      min: 2
      max: 8
      basis: Author estimate; passage explicitly states that documented yield information
        is absent. Not an observed harvest or confidence interval.
  - id: sort
    kind: recommendation
    statement: Remove damaged or rotting fruits from the collected lot to limit spoilage
      of neighbouring fruits.
    applicability:
      conditions: Thomson and Thaman 2006 Pacific agroforestry profile; identified
        Pometia pinnata. Local selection, field conditions and home-orchard performance
        unresolved.
    evidence:
    - source_id: thomson-thaman-tava2006
      relation: supports
      locator: Printed p. 13, On-farm processing
---

# Tava fruit production: layout, care and evidence limits

For a food planting of [tava](../crops/tava.md), identify the planting material and objective before borrowing a forest-management setting. This guide adds limited field and postharvest decisions to the [nursery evidence](tava-nursery-evidence.md); it is not a complete orchard procedure.

## Layout and establishment care

<a id="spacing"></a>The profile suggests 8–9 × 8–9 m as likely suitable for commercial fruit production.[^thomson-thaman-tava2006] Retain the tentative wording. The dimensions do not prove suitability for a particular garden, cultivar, pruning system or property boundary. Resolve local mature space and access before planting.

<a id="weeds"></a>Prioritize weed control, including vine removal, during the first 2–3 years.[^thomson-thaman-tava2006] Assess the actual competing growth and obtain a suitable local removal method; this statement prescribes neither a herbicide nor a schedule of automatic clearing.

If a young tree is being overtopped, distinguish visible competing vegetation from unexplained decline before selecting an intervention. Record what was present, any advised action and subsequent growth. These are editorial observation questions, not a diagnosis or a predicted response.

## Read the yield evidence correctly

<a id="estimate"></a>The authors estimate 2–8 metric tonnes of fruit per hectare per year for mature plantations of good fruiting types.[^thomson-thaman-tava2006] The same passage says documented yield information is absent. Do not label this a trial result, promise a garden harvest, or scale it to a single tree without a separately justified model. No YieldEstimate calculation or household production forecast is supplied here.

## Sort collected fruit

<a id="sort"></a>Remove damaged or rotting fruits from the collected lot to limit spoilage of neighbouring fruits.[^thomson-thaman-tava2006] Apply this only after an appropriate harvest and identification process; the guide does not provide the collection technique or a maturity test. Keep questionable material separate pending assessment. Sorting does not establish a remaining storage life or validate preservation.

## Remaining decisions

Obtain the root-ball-matched planting method, field water/nutrient inputs, fruit-selection performance, pollination requirements, pruning method and physical harvest/readiness evidence. The source's timber-pruning limits are not a fruit-tree pruning recipe. Its general fertilizer language supplies no product formulation or application rate. A mentioned bottled-fruit product does not supply a preservation process.

The [source record](../sources/tava-research.md) names the inspected scope. No new grower outcome, food-safety validation or worldwide system suitability is asserted.

[^thomson-thaman-tava2006]: [Lex A. J. Thomson and Randolph R. Thaman — Pometia pinnata (tava), version 2.1, April 2006; in C. R. Elevitch (ed.), Species Profiles for Pacific Island Agroforestry, Permanent Agriculture Resources](https://raskisimani.com/wp-content/uploads/2013/01/pometia-pinnata-tava-soapberry-family.pdf).
