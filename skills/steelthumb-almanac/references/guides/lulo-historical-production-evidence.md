---
type: Guide
title: Lulo historical production evidence
description: Use an older Colombian manual without mistaking provisional settings for a complete current
  route.
status: draft
sources:
- id: corpoica-lulo
  title: Jorge A. Bernal E., Oscar Córdoba G., Germán Franco, Mauricio Londoño B., Jorge E. Rodríguez
    O. and Norman Guevara M. — Cultivo del lulo (Solanum quitoense Lam.); Corpoica course compilation,
    1999
  resource: https://repository.agrosavia.co/server/api/core/bitstreams/13b20b80-7984-48c0-ad61-3646f59e52e8/content
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: hybrids
    kind: descriptive
    statement: The manual describes breeding crosses involving S. hirtum and S. quitoense, followed by
      backcrossing.
    applicability:
      conditions: Historical Colombian Corpoica manual in a 1999 course compilation; not current global
        recommendations.
    evidence:
    - source_id: corpoica-lulo
      relation: supports
      locator: Introgresión genética, PDF/printed pp. 7–8
  - id: drainage
    kind: descriptive
    statement: The manual describes moist growing conditions but excludes waterlogged sites.
    applicability:
      conditions: Historical Colombian Corpoica manual in a 1999 course compilation; not current global
        recommendations.
    evidence:
    - source_id: corpoica-lulo
      relation: supports
      locator: Ecología — Clima, PDF/printed p. 11
  - id: depth
    kind: descriptive
    statement: The historical seedbed instructions specify 1 cm sowing depth.
    applicability:
      conditions: Historical Colombian Corpoica manual in a 1999 course compilation; not current global
        recommendations.
    evidence:
    - source_id: corpoica-lulo
      relation: supports
      locator: Siembra, PDF/printed p. 14
    quantity:
      property: historical_seedbed_depth
      unit: cm
      value: 1
      basis: Descriptive setting in historical Colombian seedbed route; not a validated modern packet
        instruction.
  - id: spacing
    kind: descriptive
    statement: The authors state that optimal planting distances were not defined and should depend on
      site and management.
    applicability:
      conditions: Historical Colombian Corpoica manual in a 1999 course compilation; not current global
        recommendations.
    evidence:
    - source_id: corpoica-lulo
      relation: supports
      locator: Distancias de siembra, PDF/printed p. 15
  - id: nutrition
    kind: descriptive
    statement: The authors state that fertilizer recommendations depend on soil conditions and previous
      management.
    applicability:
      conditions: Historical Colombian Corpoica manual in a 1999 course compilation; not current global
        recommendations.
    evidence:
    - source_id: corpoica-lulo
      relation: supports
      locator: Fertilización, PDF/printed p. 16
  - id: harvest
    kind: descriptive
    statement: The manual describes hand collection at the partly yellow pintón stage for handling and
      transport.
    applicability:
      conditions: Historical Colombian Corpoica manual in a 1999 course compilation; not current global
        recommendations.
    evidence:
    - source_id: corpoica-lulo
      relation: supports
      locator: Cosecha, printed p. 18 / PDF p. 19
---

# Lulo historical production evidence

The [crop hub](../crops/naranjilla.md) covers fruit of identified Solanum quitoense. This guide explains what an older production manual contributes and which decisions still require evidence.

<a id="hybrids"></a>
The manual describes breeding crosses involving S. hirtum and S. quitoense, followed by backcrossing.[^corpoica-lulo]

<a id="drainage"></a>
The manual describes moist growing conditions but excludes waterlogged sites.[^corpoica-lulo]

<a id="depth"></a>
The historical seedbed instructions specify 1 cm sowing depth.[^corpoica-lulo]

<a id="spacing"></a>
The authors state that optimal planting distances were not defined and should depend on site and management.[^corpoica-lulo]

<a id="nutrition"></a>
The authors state that fertilizer recommendations depend on soil conditions and previous management.[^corpoica-lulo]

<a id="harvest"></a>
The manual describes hand collection at the partly yellow pintón stage for handling and transport.[^corpoica-lulo]

## Material and transfer decisions

Keep a hybrid's identity separate from ordinary seed-grown S. quitoense. The manual's breeding account is not proof that any nursery plant has resistance or a particular shade requirement. Its accounts of related species do not authorize identifying or eating an unknown Solanum.

The seed-depth value is one component of a historical seedbed route. It does not supply a complete modern nursery hygiene method, substrate treatment, emergence guarantee or transplant plan. Likewise, site elevation and regional climate descriptions cannot be converted directly into greenhouse controls. Before sowing, obtain current instructions for the identified lot and a locally appropriate growing system.

The source reports several planting geometries and nutrient regimes. Do not average them or interpret a cited response from one soil as a universal feed dose. Future authoring should choose one complete region/material route and retain its soil, shade, irrigation and support decisions.

## Harvest and diagnosis boundaries

The described market harvest stage serves transport; it is not an assurance of immediate eating quality or a validated storage process. The [Ecuadorian harvest task](../procedures/harvest-naranjilla.md) now supplies initial hair removal and handling, while retaining its different market-color stage. Direct-use maturity and food preparation remain unresolved. Juice and preserved-product mentions are records of use, not instructions for safe processing.

For future troubleshooting, distinguish failure to emerge, nursery decline, flowering without set and loss of developing fruit. Record material identity, stage, moisture, site and visible damage before assigning a cause. This guide supplies questions, not a diagnosis or chemical treatment. Source anomalies and excluded older prescriptions are recorded in the [audit](../sources/lulo-research.md).


[^corpoica-lulo]: [Jorge A. Bernal E., Oscar Córdoba G., Germán Franco, Mauricio Londoño B., Jorge E. Rodríguez O. and Norman Guevara M. — Cultivo del lulo (Solanum quitoense Lam.); Corpoica course compilation, 1999](https://repository.agrosavia.co/server/api/core/bitstreams/13b20b80-7984-48c0-ad61-3646f59e52e8/content).
