---
type: Procedure
title: Assess and harvest arracacha in the Peruvian field route
description: INIA sampling, lifting and root-separation guidance with maturity limits retained.
status: draft
sources:
- id: inia-arr2009
  title: 'INIA — Accesiones promisorias, volumen 1: Arracacha (2009)'
  resource: https://pgc-snia.inia.gob.pe/server/api/core/bitstreams/b527b9e3-d1fb-4079-8ada-2f4c29c67a0f/content
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: assess
    kind: recommendation
    statement: Assess harvest readiness by sampling roots in different parts of the field or observing
      foliage yellowing.
    applicability:
      conditions: INIA 2009 Peruvian arracacha chapter; field harvest guidance, not a universal maturity
        calendar.
    evidence:
    - source_id: inia-arr2009
      relation: supports
      locator: Printed p.16, harvest paragraph
  - id: lift
    kind: recommendation
    statement: Two people facing each other use digging bars to loosen soil and lever up the whole plant
      with its roots.
    applicability:
      conditions: INIA 2009 Peruvian arracacha chapter; field harvest guidance, not a universal maturity
        calendar.
    evidence:
    - source_id: inia-arr2009
      relation: supports
      locator: Printed p.16, harvest paragraph
    quantity:
      property: harvest_team_size
      unit: person
      value: 2
      basis: People operating digging bars in the described manual lifting method.
  - id: separate
    kind: recommendation
    statement: Detach roots with a knife, working from the lateral roots toward the center.
    applicability:
      conditions: INIA 2009 Peruvian arracacha chapter; field harvest guidance, not a universal maturity
        calendar.
    evidence:
    - source_id: inia-arr2009
      relation: supports
      locator: Printed p.16, root separation paragraph
  relations:
  - predicate: applies_to
    target: /crops/arracacha.md
---

# Assess and harvest arracacha in the Peruvian field route


## Scope and prerequisites

For identified cultivated [arracacha](../crops/arracacha.md). Retain accession, planting date and field history. Have digging bars, a knife and a coordinated two-person team. The source supplies no universal size threshold or planting-to-harvest interval; use local accession and intended-use guidance to interpret sampled roots.

## Assess, lift and separate

<a id="assess"></a>
Assess harvest readiness by sampling roots in different parts of the field or observing foliage yellowing.[^inia-arr2009]

<a id="lift"></a>
Two people facing each other use digging bars to loosen soil and lever up the whole plant with its roots.[^inia-arr2009]

<a id="separate"></a>
Detach roots with a knife, working from the lateral roots toward the center.[^inia-arr2009]

## Interpret observations and follow up

Editorial decision: record root development in sampled locations rather than relying on a single declining plant. Distinguish general seasonal yellowing from localized wilt or decay by recording distribution, soil moisture and recent weather, and seek diagnosis for unexplained decline. Yellowing alone does not identify its cause or establish food suitability.

Coordinate the lifting action and keep hands clear of moving tools. Record mechanical damage separately from pre-existing defects. This procedure ends at root separation; washing, storage and cooking require their own evidence. Do not transplant this readiness cue into every Brazilian cultivar or climate without local comparison.

[Brazilian lifting method](lift-arracacha-brazil.md) · [Source inspection](../sources/arracacha-research.md).


[^inia-arr2009]: [INIA — Accesiones promisorias, volumen 1: Arracacha (2009)](https://pgc-snia.inia.gob.pe/server/api/core/bitstreams/b527b9e3-d1fb-4079-8ada-2f4c29c67a0f/content).
