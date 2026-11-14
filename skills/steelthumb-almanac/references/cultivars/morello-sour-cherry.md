---
type: Cultivar
title: Morello sour cherry
description: Named cooking cherry with UK wall-fan guidance.
status: draft
sources:
- id: rhs-morello
  title: RHS — Prunus cerasus Morello plant profile
  resource: https://www.rhs.org.uk/plants/63690/prunus-cerasus-morello-c/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Morello is a self-fertile Prunus cerasus cultivar with dark-red acid fruit used for cooking
      and preserves.
    applicability:
      conditions: Named Morello cultivar, not every cherry described as morello-type.
    evidence:
    - source_id: rhs-morello
      relation: supports
      locator: Title; introductory description
  - id: site
    kind: recommendation
    statement: RHS lists Morello for sun or partial shade and fan training against a south-, west- or
      north-facing wall in moist, well-drained soil.
    applicability:
      conditions: UK site guidance; not a guarantee for deep shade or every climate.
    evidence:
    - source_id: rhs-morello
      relation: supports
      locator: Position; Cultivation
  relations:
  - predicate: cultivar_of
    target: /crops/sour-cherry.md
---

# Morello sour cherry

<a id="identity"></a>
Morello is a self-fertile Prunus cerasus cultivar with dark-red acid fruit used for cooking and preserves.[^rhs-morello]

<a id="site"></a>
RHS lists Morello for sun or partial shade and fan training against a south-, west- or north-facing wall in moist, well-drained soil.[^rhs-morello]

## Select the nursery tree

Confirm the cultivar, rootstock, eventual fan dimensions and local flowering conditions before purchase. Self-fertility does not eliminate the need for pollen transfer. The profile's general size and maturity fields are not adopted as rootstock-specific spacing or first-bearing promises.

The [sour-cherry hub](../crops/sour-cherry.md) links existing regional tasks. For an already formed fan, use [UK replacement pruning](../procedures/prune-established-acid-cherry-fan-uk.md). Initial wall supports, planting, formative training and container performance need separate guidance. The Minnesota bare-root method retains its own regional scope.

Use [harvest maturity checks](../procedures/harvest-sour-cherries.md) rather than a calendar alone. Culinary use is not a canning recipe or permission to eat kernels. [Source limits](../sources/morello-fan-pruning-research.md).


[^rhs-morello]: [RHS — Prunus cerasus Morello plant profile](https://www.rhs.org.uk/plants/63690/prunus-cerasus-morello-c/details).
