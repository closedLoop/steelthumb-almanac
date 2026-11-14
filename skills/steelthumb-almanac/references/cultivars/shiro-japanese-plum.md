---
type: Cultivar
title: Shiro Japanese plum
description: Named fruit and pollination context without an inferred universal donor.
status: draft
sources:
- id: rhs-shiro
  title: RHS — Prunus salicina Shiro
  resource: https://www.rhs.org.uk/plants/150322/prunus-salicina-shiro/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fruit
    kind: descriptive
    statement: Shiro has yellow skin and flesh.
    applicability:
      conditions: UK RHS named cultivar account.
    evidence:
    - source_id: rhs-shiro
      relation: supports
      locator: Description
  - id: pollination
    kind: descriptive
    statement: RHS says Shiro may set some fruit alone but benefits significantly from cross-pollination
      with another Japanese plum.
    applicability:
      conditions: UK advisory; no named donor or local bloom overlap established.
    evidence:
    - source_id: rhs-shiro
      relation: supports
      locator: Description
  - id: frost
    kind: recommendation
    statement: RHS recommends a warm sheltered site for Shiro and notes its early blossom is vulnerable
      to frost.
    applicability:
      conditions: UK cultivar advice; not a pot-root hardiness threshold.
    evidence:
    - source_id: rhs-shiro
      relation: supports
      locator: Description; Cultivation
  relations:
  - predicate: cultivar_of
    target: /crops/japanese-plum.md
---

# Shiro Japanese plum

<a id="fruit"></a>
Shiro has yellow skin and flesh.[^rhs-shiro]

<a id="pollination"></a>
RHS says Shiro may set some fruit alone but benefits significantly from cross-pollination with another Japanese plum.[^rhs-shiro]

<a id="frost"></a>
RHS recommends a warm sheltered site for Shiro and notes its early blossom is vulnerable to frost.[^rhs-shiro]

Use the [crop hub](../crops/japanese-plum.md). Before planting, obtain nursery rootstock, locally suitable donor and bloom-overlap information. The source lists the name as a synonym; accepted nomenclature and pedigree remain to be checked. Its mature dimensions and July season are not exported to other climates or pots.

For a tree without fruit, distinguish absence of bloom, flowers without set, and later loss in the [care guide](../guides/japanese-plum-care.md). Protection methods and locally appropriate material remain unresolved; a frost warning does not supply a covering protocol. [Source notes](../sources/japanese-plum-research.md).


[^rhs-shiro]: [RHS — Prunus salicina Shiro](https://www.rhs.org.uk/plants/150322/prunus-salicina-shiro/details).
