---
type: Procedure
title: Investigate suspected rust on oregano
description: Observe rust-like signs, obtain identification and choose a scoped response.
status: draft
sources:
- id: rhs-oregano-grow
  title: RHS Advice Team — How to Grow Oregano; date unspecified
  resource: https://www.rhs.org.uk/herbs/oregano/grow-your-own
- id: rhs-mint-rust
  title: RHS Advice Team — Mint rust; date unspecified, inspected September 28, 2026
  resource: https://www.rhs.org.uk/disease/mint-rust
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: host
    kind: descriptive
    statement: Mint rust can affect oregano.
    applicability:
      conditions: RHS UK mint-rust guidance, linked explicitly from its oregano growing guide; cultivated
        culinary oregano, not a laboratory diagnosis.
    evidence:
    - source_id: rhs-oregano-grow
      relation: supports
      locator: Problem Solving, main paragraph
  - id: cause
    kind: descriptive
    statement: Mint rust is caused by the fungus Puccinia menthae.
    applicability:
      conditions: RHS UK mint-rust guidance, linked explicitly from its oregano growing guide; cultivated
        culinary oregano, not a laboratory diagnosis.
    evidence:
    - source_id: rhs-mint-rust
      relation: supports
      locator: What is mint rust?
  - id: signs
    kind: descriptive
    statement: Mint rust may produce pale distorted spring shoots and dusty orange pustules on stems and
      leaves, later yellow or black; tissue death and leaf loss may follow.
    applicability:
      conditions: RHS UK mint-rust guidance, linked explicitly from its oregano growing guide; cultivated
        culinary oregano, not a laboratory diagnosis.
    evidence:
    - source_id: rhs-mint-rust
      relation: supports
      locator: Symptoms
  - id: remove
    kind: recommendation
    statement: For affected plants, RHS advises prompt removal before black resting spores develop and
      contaminate soil.
    applicability:
      conditions: RHS UK mint-rust guidance, linked explicitly from its oregano growing guide; cultivated
        culinary oregano, not a laboratory diagnosis.
    evidence:
    - source_id: rhs-mint-rust
      relation: supports
      locator: Control — Non-chemical control, first sentence
  relations:
  - predicate: applies_to
    target: /crops/oregano.md
---

# Investigate suspected rust on oregano

Use for labeled [culinary oregano](../crops/oregano.md) with leaf spots, unusual stem growth or leaf loss. Keep a camera or hand lens, the stock label and recent care history available. This procedure supports investigation and response selection; it is not a visual identification key for every leaf disease.

## Establish the candidate

<a id="host"></a>
Mint rust can affect oregano.[^rhs-oregano-grow]

<a id="cause"></a>
Mint rust is caused by the fungus Puccinia menthae.[^rhs-mint-rust]

<a id="signs"></a>
Mint rust may produce pale distorted spring shoots and dusty orange pustules on stems and leaves, later yellow or black; tissue death and leaf loss may follow.[^rhs-mint-rust]

Editorial observation steps:

1. Photograph the whole plant, affected shoots and both leaf surfaces. Record dates, distribution, visible pustules and whether new leaves also develop signs.
2. Compare the pattern above with simple yellowing, holes or wilt. Those observations alone do not establish rust. Check the [care task](tend-oregano.md) for wet-medium and harvest-related decline; more than one problem may be present.
3. If rust-like signs are present, obtain identification from a local plant-health service, retaining clear photographs or samples as that service requests. Record suspected and confirmed identifications separately. If the pattern is unclear, keep investigating rather than assign a pathogen from color alone.

## Respond to identified affected plants

<a id="remove"></a>
For affected plants, RHS advises prompt removal before black resting spores develop and contaminate soil.[^rhs-mint-rust]

Editorial implementation: once the identification supports this response, remove the affected plant from its growing position and obtain local advice for handling its plant debris and growing medium. Do not assume that removing a few marked leaves implements the whole-plant recommendation. Record the action, inspect remaining plants and any subsequent growth, and seek follow-up diagnosis if signs recur. No fixed replant interval or soil-disinfection method is established here.

The RHS page also discusses garden-mint rhizomes and a heat treatment. Those passages are not a tested oregano treatment and are not transferred to this crop. The page's discussion of systemic infection in mint explicitly retains uncertainty; this collection does not turn that into a confirmed oregano mechanism.

No fungicide recipe is supplied. The inspected UK source's product-availability statements are jurisdiction- and time-dependent and do not establish options elsewhere. Product labels and current local guidance would need separate review before a chemical branch could be authored. This procedure also makes no food-safety determination about symptomatic leaves and does not replace [harvest guidance](harvest-oregano.md).

## Record the outcome and remaining questions

Record observations, identification, removal and later condition separately. An apparent improvement after removal is not an efficacy trial. Local diagnostic criteria, host-specific epidemiology, disposal, replanting and system-specific controls remain open. [Source notes](../sources/oregano-research.md).


[^rhs-oregano-grow]: [RHS Advice Team — How to Grow Oregano; date unspecified](https://www.rhs.org.uk/herbs/oregano/grow-your-own).
[^rhs-mint-rust]: [RHS Advice Team — Mint rust; date unspecified, inspected September 28, 2026](https://www.rhs.org.uk/disease/mint-rust).
