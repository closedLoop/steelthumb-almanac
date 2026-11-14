---
type: Procedure
title: Establish food emmer
description: Hulled-seed establishment decisions and lodging risk from LTZ guidance.
status: draft
sources:
- id: ltz-emmer
  title: LTZ Augustenberg — Emmer
  resource: https://ltz.landwirtschaft-bw.de/,Lde/Startseite/Kulturpflanzen/Emmer
- id: ltz-emmer2019
  title: 'Martina Reinsch — Emmer, Hinweise zum Pflanzenbau: Ökologischer Landbau, LTZ, September 2019'
  resource: https://ltz.landwirtschaft-bw.de/site/pbs-bw-mlr-root/get/documents_E-1276802920/MLR.LEL/PB5Documents/ltz_ka/Service/Schriftenreihen/Hinweise%20zum%20Pflanzenbau/%C3%96kolandbau/HinweisePflanzenbau_Emmer_DL/Pflanzenbau%20Emmer.pdf
- id: uvm-emmer2022
  title: Heather Darby and Sophia Wilcox Warren — 2022 Spring Emmer Variety Trial, UVM Extension, April
    2023
  resource: https://www.uvm.edu/d10-files/documents/2024-08/2022_Spring_Emmer_Variety_Trial.pdf
- id: aau-emmer-thesis
  title: Kassahun Tesfaye — Morphological and Biochemical Diversity of Emmer Wheat in Ethiopia, Addis
    Ababa University thesis; date unresolved
  resource: https://etd.aau.edu.et/items/435cf21b-f714-480e-80c3-60326456cb2e
- id: lk-kaernten-hulled2021
  title: Dominik Sima — Die Produktionstechnik, Landwirtschaftskammer Kärnten, 12 September 2021
  resource: https://ktn.lko.at/die-produktionstechnik%2B2400%2B3491449
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rate
    kind: recommendation
    statement: LTZ specifies sowing emmer in its hulls at 150–200 kg/ha.
    applicability:
      conditions: LTZ Augustenberg emmer field guidance, Baden-Württemberg, undated page inspected 2026-09-28.
        Winter and spring material need matching local seasons; not a container or soilless protocol.
    evidence:
    - source_id: ltz-emmer
      relation: supports
      locator: Aussaat
    quantity:
      property: seeding_mass_rate
      unit: kg/ha
      min: 150
      max: 200
      basis: Hulled sowing material; not naked kernel mass, live-seed count or final plant population.
  - id: blockages
    kind: descriptive
    statement: Strongly hairy hulls can block drill tubes or coulters.
    applicability:
      conditions: LTZ Augustenberg emmer field guidance, Baden-Württemberg, undated page inspected 2026-09-28.
        Winter and spring material need matching local seasons; not a container or soilless protocol.
    evidence:
    - source_id: ltz-emmer
      relation: supports
      locator: Aussaat
  - id: lodging
    kind: descriptive
    statement: LTZ cautions that fertilization can increase yield while jeopardizing standing ability.
    applicability:
      conditions: LTZ Augustenberg emmer field guidance, Baden-Württemberg, undated page inspected 2026-09-28.
        Winter and spring material need matching local seasons; not a container or soilless protocol.
    evidence:
    - source_id: ltz-emmer
      relation: supports
      locator: Düngung
  - id: rate-qualification
    kind: recommendation
    statement: The organic guide treats the mass seeding range as a rough orientation and directs growers
      to cultivar-specific recommendations.
    applicability:
      conditions: LTZ September 2019 organic emmer guidance, Germany; named cultivar and winter/spring
        habit must be retained. Field machinery guidance, not a household or soilless trial.
    evidence:
    - source_id: ltz-emmer2019
      relation: supports
      locator: Printed page 4 — Saatdichte und Saatmenge
  - id: harrow-stage
    kind: recommendation
    statement: The guide permits resuming weed-harrowing from the three-leaf stage.
    applicability:
      conditions: LTZ September 2019 organic emmer guidance, Germany; named cultivar and winter/spring
        habit must be retained. Field machinery guidance, not a household or soilless trial.
    evidence:
    - source_id: ltz-emmer2019
      relation: supports
      locator: Printed page 4 — Unkrautregulierung
    quantity:
      property: weed_harrow_restart_stage
      unit: leaf
      value: 3
      basis: Crop developmental stage, not days after sowing; operating depth and speed unspecified.
  - id: vermont-layout
    kind: descriptive
    statement: The trial was sown on April 25 in 6-inch rows.
    applicability:
      conditions: Eight spring-emmer varieties, Borderview Research Farm, Alburgh, Vermont, 2022, Covington
        silty clay loam following corn; four replicated blocks. Fixed trial practices, not an optimized
        rate or successful food-quality guarantee.
    evidence:
    - source_id: uvm-emmer2022
      relation: supports
      locator: PDF page 2 — Materials and Methods, planting paragraph
    quantity:
      property: row_spacing
      unit: in
      value: 6
      basis: Spring-emmer trial layout; the planting date is an observed event, not a universal calendar.
  - id: vermont-rate
    kind: descriptive
    statement: The trial used a seeding rate of 125 lb/acre.
    applicability:
      conditions: Eight spring-emmer varieties, Borderview Research Farm, Alburgh, Vermont, 2022, Covington
        silty clay loam following corn; four replicated blocks. Fixed trial practices, not an optimized
        rate or successful food-quality guarantee.
    evidence:
    - source_id: uvm-emmer2022
      relation: supports
      locator: PDF page 2 — Materials and Methods, planting paragraph
    quantity:
      property: seeding_mass_rate
      unit: lb/acre
      value: 125
      basis: Mass rate; the methods do not explicitly specify hull condition or germination correction.
  - id: arsi-bale-seed
    kind: descriptive
    statement: The surveyed farmers planted emmer with its hulls.
    applicability:
      conditions: Historical interviews and field observations in emmer-growing communities of Arsi and
        Bale, southeastern Ethiopia, thesis section 4.3.1; publication date unresolved. Describes surveyed
        practices, not tested recommendations or all Ethiopian farms.
    evidence:
    - source_id: aau-emmer-thesis
      relation: supports
      locator: Printed page 79, Land preparation and planting
  - id: arsi-bale-weeds
    kind: descriptive
    statement: The thesis reports weed infestation from both farmer accounts and field observations, while
      some farmers also identified leaf rust as a problem.
    applicability:
      conditions: Historical interviews and field observations in emmer-growing communities of Arsi and
        Bale, southeastern Ethiopia, thesis section 4.3.1; publication date unresolved. Describes surveyed
        practices, not tested recommendations or all Ethiopian farms.
    evidence:
    - source_id: aau-emmer-thesis
      relation: supports
      locator: Printed pages 79–80, Disease and weed management
  - id: austrian-depth
    kind: recommendation
    statement: The Carinthian article gives emmer a sowing depth of 2–4 cm.
    applicability:
      conditions: Carinthian organic field guidance, Austria, September 2021; the article distinguishes
        winter and spring emmer material. Regional field depth, not a home-container trial.
    evidence:
    - source_id: lk-kaernten-hulled2021
      relation: supports
      locator: Anbau und Kulturführung, second paragraph
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 4
      basis: Regional guidance for emmer; winter/spring habit and actual seed/soil conditions must be
        matched.
  relations:
  - predicate: applies_to
    target: /crops/emmer.md
---

# Establish food emmer

## Purpose and prerequisites

Establish a named, locally appropriate emmer grain crop. Obtain seed-lot germination, hull condition, field history and soil-test interpretation. Choose winter or spring material before obtaining the local sowing calendar. Arrange harvest and dehulling capacity before scaling.

## Supported decisions

<a id="rate"></a>
LTZ specifies sowing emmer in its hulls at 150–200 kg/ha.[^ltz-emmer]

<a id="blockages"></a>
Strongly hairy hulls can block drill tubes or coulters.[^ltz-emmer]

<a id="lodging"></a>
LTZ cautions that fertilization can increase yield while jeopardizing standing ability.[^ltz-emmer]

## Organic-guide qualifications

<a id="rate-qualification"></a>
The organic guide treats the mass seeding range as a rough orientation and directs growers to cultivar-specific recommendations.[^ltz-emmer2019]

<a id="harrow-stage"></a>
The guide permits resuming weed-harrowing from the three-leaf stage.[^ltz-emmer2019]

Use this qualification when interpreting the [hulled-seed rate](#rate); it is not a calibrated prescription for an unidentified seed lot. The harrowing stage does not supply machine depth, speed, soil-condition criteria or a complete weed plan. Obtain those locally and distinguish crop stage from weed stage before operating. The PDF still does not supply sowing depth or row spacing.

## Vermont spring-emmer trial branch

<a id="vermont-layout"></a>
The trial was sown on April 25 in 6-inch rows.[^uvm-emmer2022]

<a id="vermont-rate"></a>
The trial used a seeding rate of 125 lb/acre.[^uvm-emmer2022]

This trial supplies a documented row layout but not sowing depth or a complete watering/nutrient plan. Do not convert its mass rate to live seeds without seed-lot data, or average it with the German hulled-mass reference. The cultivar comparison did not test alternative row widths or rates. The [reported food-quality failure](harvest-and-dehull-emmer.md#vermont-outcome) must remain part of interpreting this production example.

## Arsi–Bale field observations

<a id="arsi-bale-seed"></a>
The surveyed farmers planted emmer with its hulls.[^aau-emmer-thesis]

<a id="arsi-bale-weeds"></a>
The thesis reports weed infestation from both farmer accounts and field observations, while some farmers also identified leaf rust as a problem.[^aau-emmer-thesis]

This survey adds a regional seed-form record and reasons to retain weed and disease monitoring. It provides no tested control threshold or current treatment. The source’s farmer explanations for crop hardiness do not establish immunity, and its reported resource constraints do not establish an optimal fertilizer or labor plan.

## Carinthian depth reference

<a id="austrian-depth"></a>
The Carinthian article gives emmer a sowing depth of 2–4 cm.[^lk-kaernten-hulled2021]

This is a separate regional depth reference, not evidence that the Vermont trial or German guidance used that depth. Retain the seasonal habit of the actual emmer lot and obtain a locally suitable planting plan.

## Inspect and follow up

Editorial delivery check: inspect the seed path and compare emergence in gapped and normally established rows. Stop and resolve blockages before continuing sowing. Do not diagnose every gap as disease or compensate for failed delivery by increasing the nominal rate.

A soil assessment and local nutrient plan remain necessary; no fertilizer amount is established here. For a flattened stand, record weather, growth stage and field pattern, and investigate with local expertise rather than treating lodging as proof of excess fertilizer. Keep observations and later actions separate.

The Carinthian branch supplies a depth reference; locally suitable layout, water management and a complete weed/disease plan remain unresolved. The Vermont branch documents one experimental layout. The mass rate does not supply these missing operations. [Crop](../crops/emmer.md) · [Harvest planning](harvest-and-dehull-emmer.md) · [Sources](../sources/emmer-research.md).


[^ltz-emmer]: [LTZ Augustenberg — Emmer](https://ltz.landwirtschaft-bw.de/,Lde/Startseite/Kulturpflanzen/Emmer).

[^ltz-emmer2019]: [Martina Reinsch — Emmer, Hinweise zum Pflanzenbau: Ökologischer Landbau, LTZ, September 2019](https://ltz.landwirtschaft-bw.de/site/pbs-bw-mlr-root/get/documents_E-1276802920/MLR.LEL/PB5Documents/ltz_ka/Service/Schriftenreihen/Hinweise%20zum%20Pflanzenbau/%C3%96kolandbau/HinweisePflanzenbau_Emmer_DL/Pflanzenbau%20Emmer.pdf).

[^uvm-emmer2022]: [Heather Darby and Sophia Wilcox Warren — 2022 Spring Emmer Variety Trial, UVM Extension, April 2023](https://www.uvm.edu/d10-files/documents/2024-08/2022_Spring_Emmer_Variety_Trial.pdf).

[^aau-emmer-thesis]: [Kassahun Tesfaye — Morphological and Biochemical Diversity of Emmer Wheat in Ethiopia, Addis Ababa University thesis; date unresolved](https://etd.aau.edu.et/items/435cf21b-f714-480e-80c3-60326456cb2e).

[^lk-kaernten-hulled2021]: [Dominik Sima — Die Produktionstechnik, Landwirtschaftskammer Kärnten, 12 September 2021](https://ktn.lko.at/die-produktionstechnik%2B2400%2B3491449).
