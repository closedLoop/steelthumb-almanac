---
type: Procedure
title: Transplant and care for arracacha in Brazilian field beds
description: Initial pre-rooted transplant route with placement, moisture and ridge-care distinctions.
status: draft
sources:
- id: embrapa-arr-plant
  title: 'Embrapa — Mandioquinha-salsa: Plantio (June 2008)'
  resource: https://sistemasdeproducao.cnptia.embrapa.br/FontesHTML/Mandioquinha/MandioquinhaSalsa/plantio.html
- id: embrapa-arr-water
  title: 'Embrapa — Mandioquinha-salsa: Irrigação (June 2008)'
  resource: https://sistemasdeproducao.cnptia.embrapa.br/FontesHTML/Mandioquinha/MandioquinhaSalsa/irrigacao.html
- id: embrapa-arr-care
  title: 'Embrapa — Mandioquinha-salsa: Tratos culturais (June 2008)'
  resource: https://sistemasdeproducao.cnptia.embrapa.br/FontesHTML/Mandioquinha/MandioquinhaSalsa/tratos_culturais.html
- id: embrapa-arr-climate
  title: 'Embrapa — Mandioquinha-salsa: Clima (June 2008)'
  resource: https://sistemasdeproducao.cnptia.embrapa.br/FontesHTML/Mandioquinha/MandioquinhaSalsa/clima.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: select
    kind: recommendation
    statement: Select healthy, vigorous pre-rooted plants for transplanting; discard flowering nursery
      plants.
    applicability:
      conditions: Embrapa June 2008 Brazilian field guidance; pre-rooted planting material, with local
        cultivar and seasonal selection still required.
    evidence:
    - source_id: embrapa-arr-plant
      relation: supports
      locator: Pré-enraizamento em canteiros, selection paragraphs
  - id: layout
    kind: recommendation
    statement: Use 70–80 cm between ridges and 30–40 cm between plants, adjusted for variety, site and
      season.
    applicability:
      conditions: Embrapa June 2008 Brazilian field guidance; pre-rooted planting material, with local
        cultivar and seasonal selection still required.
    evidence:
    - source_id: embrapa-arr-plant
      relation: supports
      locator: Opening layout paragraph
    quantity:
      property: ridge_spacing
      unit: cm
      min: 70
      max: 80
      basis: Between ridges; within-row spacing 30–40 cm is separately stated.
  - id: white-clones
    kind: recommendation
    statement: For vigorous white-root clones, allow at least 1 m between ridges and 50 cm between plants.
    applicability:
      conditions: Embrapa June 2008 Brazilian field guidance; pre-rooted planting material, with local
        cultivar and seasonal selection still required.
    evidence:
    - source_id: embrapa-arr-plant
      relation: supports
      locator: Second paragraph
    quantity:
      property: minimum_ridge_spacing
      unit: m
      value: 1
      basis: Vigorous white-root clones; 50 cm between plants.
  - id: collar
    kind: recommendation
    statement: Set pre-rooted transplants with the collar at the soil–air interface.
    applicability:
      conditions: Embrapa June 2008 Brazilian field guidance; pre-rooted planting material, with local
        cultivar and seasonal selection still required.
    evidence:
    - source_id: embrapa-arr-plant
      relation: supports
      locator: Second paragraph and Pré-enraizamento em canteiros, transplant paragraph
  - id: water
    kind: recommendation
    statement: Transplant into moist, unsaturated soil and irrigate lightly immediately afterward; use
      light, frequent irrigation during establishment.
    applicability:
      conditions: Embrapa June 2008 Brazilian field guidance; pre-rooted planting material, with local
        cultivar and seasonal selection still required.
    evidence:
    - source_id: embrapa-arr-water
      relation: supports
      locator: Manejo de irrigação, first paragraph
  - id: later-water
    kind: recommendation
    statement: After establishment, space irrigations farther apart and increase the amount per irrigation.
    applicability:
      conditions: Embrapa June 2008 Brazilian field guidance; pre-rooted planting material, with local
        cultivar and seasonal selection still required.
    evidence:
    - source_id: embrapa-arr-water
      relation: supports
      locator: Manejo de irrigação, first paragraph
  - id: weed
    kind: recommendation
    statement: Control weeds especially during the first four months, before the canopy closes the row
      spaces.
    applicability:
      conditions: Embrapa June 2008 Brazilian field guidance; pre-rooted planting material, with local
        cultivar and seasonal selection still required.
    evidence:
    - source_id: embrapa-arr-care
      relation: supports
      locator: Opening paragraph
    quantity:
      property: priority_weeding_period
      unit: month
      value: 4
      basis: First four months of field crop establishment; canopy development varies.
  - id: ridges
    kind: recommendation
    statement: Repair rain-eroded ridges without piling excess soil around plant bases; do not earth up
      as for potatoes.
    applicability:
      conditions: Embrapa June 2008 Brazilian field guidance; pre-rooted planting material, with local
        cultivar and seasonal selection still required.
    evidence:
    - source_id: embrapa-arr-care
      relation: supports
      locator: Ridge repair paragraph
  - id: season
    kind: descriptive
    statement: Embrapa reports establishment losses under hot, rainy summer conditions and damage from
      repeated severe frosts.
    applicability:
      conditions: Embrapa June 2008 Brazilian field guidance; pre-rooted planting material, with local
        cultivar and seasonal selection still required.
    evidence:
    - source_id: embrapa-arr-climate
      relation: supports
      locator: Summer planting and frost paragraphs
  relations:
  - predicate: applies_to
    target: /crops/arracacha.md
---

# Transplant and care for arracacha in Brazilian field beds


## Scope and prerequisites

For identified [arracacha](../crops/arracacha.md), starting with pre-rooted stock. A [2021 nursery management branch](preroot-arracacha-nursery-brazil.md) is available for prepared offsets. Obtain local planting-season and cultivar advice, prepared ridges, irrigation access and a soil-based fertility plan before planting. Ridge construction dimensions and nursery offset-cutting instructions are not supplied here. Direct-planted unrooted offsets are a different source branch; do not substitute its approximate planting depth for transplant collar placement.

## Select and transplant

<a id="select"></a>
Select healthy, vigorous pre-rooted plants for transplanting; discard flowering nursery plants.[^embrapa-arr-plant]

<a id="layout"></a>
Use 70–80 cm between ridges and 30–40 cm between plants, adjusted for variety, site and season.[^embrapa-arr-plant]

<a id="white-clones"></a>
For vigorous white-root clones, allow at least 1 m between ridges and 50 cm between plants.[^embrapa-arr-plant]

<a id="collar"></a>
Set pre-rooted transplants with the collar at the soil–air interface.[^embrapa-arr-plant]

The source links closer or wider layouts to crop vigor and season; these ranges are not an experimentally proven optimum for every accession. Record the selected geometry and reason.

## Maintain

<a id="water"></a>
Transplant into moist, unsaturated soil and irrigate lightly immediately afterward; use light, frequent irrigation during establishment.[^embrapa-arr-water]

<a id="later-water"></a>
After establishment, space irrigations farther apart and increase the amount per irrigation.[^embrapa-arr-water]

<a id="weed"></a>
Control weeds especially during the first four months, before the canopy closes the row spaces.[^embrapa-arr-care]

<a id="ridges"></a>
Repair rain-eroded ridges without piling excess soil around plant bases; do not earth up as for potatoes.[^embrapa-arr-care]

<a id="season"></a>
Embrapa reports establishment losses under hot, rainy summer conditions and damage from repeated severe frosts.[^embrapa-arr-climate]

Irrigation volume and interval need soil moisture, weather, root depth and delivery-system inputs. This is not a fixed daily watering prescription. No fertilizer dose is inferred from the nursery recommendations.

## Investigate and follow up

Editorial triage: distinguish a flowering stalk from leaf wilting, and record whether wilting follows transplanting, frost, dry soil or saturated soil. Inspect for crown/root decay when decline persists; obtain local diagnosis rather than assigning a pathogen from wilting alone. Check collar position and recent ridge repairs if crown growth appears excessive relative to storage roots. Record the observation, any correction and subsequent growth separately.

Continue to [lifting](lift-arracacha-brazil.md) only after resolving the local cultivar's harvest-readiness decision. [Source review](../sources/arracacha-research.md) retains the older source date and missing production inputs.


[^embrapa-arr-plant]: [Embrapa — Mandioquinha-salsa: Plantio (June 2008)](https://sistemasdeproducao.cnptia.embrapa.br/FontesHTML/Mandioquinha/MandioquinhaSalsa/plantio.html).
[^embrapa-arr-water]: [Embrapa — Mandioquinha-salsa: Irrigação (June 2008)](https://sistemasdeproducao.cnptia.embrapa.br/FontesHTML/Mandioquinha/MandioquinhaSalsa/irrigacao.html).
[^embrapa-arr-care]: [Embrapa — Mandioquinha-salsa: Tratos culturais (June 2008)](https://sistemasdeproducao.cnptia.embrapa.br/FontesHTML/Mandioquinha/MandioquinhaSalsa/tratos_culturais.html).
[^embrapa-arr-climate]: [Embrapa — Mandioquinha-salsa: Clima (June 2008)](https://sistemasdeproducao.cnptia.embrapa.br/FontesHTML/Mandioquinha/MandioquinhaSalsa/clima.html).
