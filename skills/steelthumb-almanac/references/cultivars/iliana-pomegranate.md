---
type: Cultivar
title: Iliana pomegranate
description: A named IVIA hybrid with an early-maturity observation from the Castellón trial.
status: draft
sources:
- id: paz-pom-2021
  title: Paz, Pardo, Gaspar and Bartual — Comportamiento agronómico de nuevas variedades de granado (2021)
  resource: https://redivia.gva.es/bitstream/handle/20.500.11939/7824/2021_Paz_Comportamiento.pdf?sequence=1&isAllowed=y
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Iliana is identified as the IVIA hybrid H-681.
    applicability:
      conditions: Vila-real experimental station, Plana Baixa, Castellón, Spain; planting May 2016 and
        first three commercial crops reported in 2021.
    evidence:
    - source_id: paz-pom-2021
      relation: supports
      locator: PDF p.2, Material vegetal
  - id: early
    kind: descriptive
    statement: Iliana reached commercial maturity earliest among the tested cultivars, in the first week
      of September at this site.
    applicability:
      conditions: Vila-real experimental station, Plana Baixa, Castellón, Spain; planting May 2016 and
        first three commercial crops reported in 2021.
    evidence:
    - source_id: paz-pom-2021
      relation: supports
      locator: PDF p.3, Resultados y discusión; Fig.1
  relations:
  - predicate: cultivar_of
    target: /crops/pomegranate.md
---

# Iliana pomegranate

<a id="identity"></a>
Iliana is identified as the IVIA hybrid H-681.[^paz-pom-2021]

<a id="early"></a>
Iliana reached commercial maturity earliest among the tested cultivars, in the first week of September at this site.[^paz-pom-2021]

A cultivar of [pomegranate](../crops/pomegranate.md). The reported calendar is an observation from the cited experimental planting, not a promised local picking date. Confirm nursery identity and evaluate local season length, maturity and fruit quality before choosing it for a new site.

[Trial interpretation](../guides/pomegranate-castellon-trial-evidence.md) preserves study design and unresolved reporting issues. [General picking procedure](../procedures/harvest-pomegranates.md) supplies separately sourced harvest actions; its maturity cues were not validated specifically for Iliana by this trial. Named nursery stock, cold tolerance, disease response, propagation, pruning and container suitability remain open.

No worldwide earliness ranking, yield forecast, sensory superiority or commercial recommendation is inferred. [Source inspection](../sources/pomegranate-castellon-research.md).


[^paz-pom-2021]: [Paz, Pardo, Gaspar and Bartual — Comportamiento agronómico de nuevas variedades de granado (2021)](https://redivia.gva.es/bitstream/handle/20.500.11939/7824/2021_Paz_Comportamiento.pdf?sequence=1&isAllowed=y).
