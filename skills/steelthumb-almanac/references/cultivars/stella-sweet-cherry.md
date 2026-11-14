---
type: Cultivar
title: Stella sweet cherry
description: Self-fertile sweet cherry with a documented wet-weather splitting limitation.
status: draft
sources:
- id: rhs-stella
  title: RHS — Prunus avium Stella plant profile
  resource: https://www.rhs.org.uk/plants/59056/prunus-avium-stella-f/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: RHS identifies Stella as a Prunus avium cultivar bearing large, dark cherries.
    applicability:
      conditions: Named nursery cultivar; not an identification key for unknown fruit.
    evidence:
    - source_id: rhs-stella
      relation: supports
      locator: Title and introductory description
  - id: fertility
    kind: descriptive
    statement: Stella is self-fertile.
    applicability:
      conditions: RHS cultivar description; does not establish fruit set without pollen transfer or local
        climate suitability.
    evidence:
    - source_id: rhs-stella
      relation: supports
      locator: Introductory description
  - id: splitting
    kind: descriptive
    statement: Stella fruit is prone to splitting during wet weather.
    applicability:
      conditions: Cultivar-specific susceptibility; not a diagnosis of all fruit damage.
    evidence:
    - source_id: rhs-stella
      relation: supports
      locator: Introductory description
  relations:
  - predicate: cultivar_of
    target: /crops/sweet-cherry.md
---

# Stella sweet cherry

<a id="identity"></a>
RHS identifies Stella as a Prunus avium cultivar bearing large, dark cherries.[^rhs-stella]

<a id="fertility"></a>
Stella is self-fertile.[^rhs-stella]

<a id="splitting"></a>
Stella fruit is prone to splitting during wet weather.[^rhs-stella]

## Choose and use the tree

Retain the nursery's cultivar and rootstock labels. Resolve local chilling, flowering frost exposure, mature space and rootstock suitability before purchase. Self-fertility does not supply these missing decisions. RHS's general size and maturity fields are not adopted as rootstock-specific spacing or first-bearing predictions.

Follow the [sweet-cherry crop hub](../crops/sweet-cherry.md) for scoped establishment and care. Use [bird protection](../procedures/net-sweet-cherries-against-birds.md) for reachable fruit and the [harvest procedure](../procedures/harvest-sweet-cherries.md) for maturity checks. Netting does not resolve the splitting limitation. Confirm ripe appearance with the supplier and taste mature fruit; a UK calendar is not a worldwide harvest instruction.

No named donor recommendation, regional yield, chilling requirement, rootstock trial or protected/soilless protocol is established here. [Source inspection](../sources/stella-and-cherry-bird-protection-research.md).


[^rhs-stella]: [RHS — Prunus avium Stella plant profile](https://www.rhs.org.uk/plants/59056/prunus-avium-stella-f/details).
