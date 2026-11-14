---
type: Procedure
title: Harvest bulb fennel
description: Recognize the selected size cue and physically remove Florence fennel bases.
status: draft
sources:
- id: rhs-florence-fennel
  title: RHS Advice Team — How to Grow Florence Fennel (undated)
  resource: https://www.rhs.org.uk/vegetables/florence-fennel/grow-your-own
- id: usu-fennel
  title: Utah State University Extension — How to Grow Fennel in Your Garden
  resource: https://extension.usu.edu/yardandgarden/research/fennel-in-the-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: size
    kind: recommendation
    statement: RHS usually harvests at 10–15 cm across, before elongation and flowering.
    applicability:
      conditions: Florence/bulb fennel; UK RHS outdoor direct-sown route unless Utah source scope is specified.
        Not herb-fennel seed production.
    evidence:
    - source_id: rhs-florence-fennel
      relation: supports
      locator: Harvesting
    quantity:
      property: harvest_base_width
      unit: cm
      min: 10
      max: 15
      basis: UK ordinary mature-bulb cue, not baby harvest.
  - id: cut
    kind: recommendation
    statement: Dig up the plant or cut just below the swollen base, leaving roots in place.
    applicability:
      conditions: Florence/bulb fennel; UK RHS outdoor direct-sown route unless Utah source scope is specified.
        Not herb-fennel seed production.
    evidence:
    - source_id: rhs-florence-fennel
      relation: supports
      locator: Harvesting
  - id: regrowth
    kind: descriptive
    statement: The remaining base may provide leafy shoots, but not another bulb.
    applicability:
      conditions: Florence/bulb fennel; UK RHS outdoor direct-sown route unless Utah source scope is specified.
        Not herb-fennel seed production.
    evidence:
    - source_id: rhs-florence-fennel
      relation: supports
      locator: Harvesting
  - id: utah-cue
    kind: recommendation
    statement: Utah recommends harvesting a firm base less than 4 inches across.
    applicability:
      conditions: USU Utah home-garden guidance for Florence fennel; not a universal climate response
        or hydroponic prescription.
    evidence:
    - source_id: usu-fennel
      relation: supports
      locator: How to Harvest and Store Fennel
    quantity:
      property: harvest_base_width
      unit: in
      value: 4
      basis: 'Strict upper boundary: less than 4 inches, with firmness; separate Utah cue.'
  relations:
  - predicate: applies_to
    target: /crops/bulb-fennel.md
---

# Harvest bulb fennel

Identify the [bulb fennel crop](../crops/bulb-fennel.md), cultivar and intended harvest size. Have a ruler and suitable digging tool or sharp knife. This procedure keeps regional harvest cues separate rather than averaging them.

## UK route

<a id="size"></a>
RHS usually harvests at 10–15 cm across, before elongation and flowering.[^rhs-florence-fennel]

<a id="cut"></a>
Dig up the plant or cut just below the swollen base, leaving roots in place.[^rhs-florence-fennel]

<a id="regrowth"></a>
The remaining base may provide leafy shoots, but not another bulb.[^rhs-florence-fennel]

## Separate Utah reference

<a id="utah-cue"></a>
Utah recommends harvesting a firm base less than 4 inches across.[^usu-fennel]

The Utah cue is smaller than the UK ordinary mature-base range. Keep the source, cultivar and culinary endpoint with any observation; do not promise identical texture at one universal diameter. The physical removal action above is from RHS if used with the Utah size cue. Record date, width, firmness, stalk elongation and any injury. Leafy regrowth is not a second bulb crop. A storage regimen, seed harvest, pollen collection and preservation are separate tasks not established here. [Source review](../sources/bulb-fennel-research.md).


[^rhs-florence-fennel]: [RHS Advice Team — How to Grow Florence Fennel (undated)](https://www.rhs.org.uk/vegetables/florence-fennel/grow-your-own).
[^usu-fennel]: [Utah State University Extension — How to Grow Fennel in Your Garden](https://extension.usu.edu/yardandgarden/research/fennel-in-the-garden).
